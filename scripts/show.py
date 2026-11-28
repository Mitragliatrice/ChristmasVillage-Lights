#!/usr/bin/env python3
"""Village light shows over the WLED JSON API.

Shows:
  evening   every house on, warm white, staggered by show.wake_rank
  bedtime   houses go to bed in show.bedtime_rank order, room by room (show.bedtime_segments,
            default: rooms in reverse room order). Houses with show.bedtime: stay_lit are left on.
  morning   houses wake in show.wake_rank order (bakery first), room by room in room order
  santa     a bright sweep across the village, left to right by show.x, each house flashing and then
            returning to exactly what it was showing before

Each show is built as a timeline of (time, house, request) first, then played. --dry-run prints the
timeline and sends nothing, so it works without any hardware.

Usage:
  python scripts/show.py bedtime --dry-run
  python scripts/show.py bedtime --step 30          # 30 s between rooms
  python scripts/show.py santa --duration 6
  python scripts/show.py evening victorian bakery   # only some houses
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass, field

import village as vlib
import wled

CAPTURE = "capture"  # special actions (not plain state POSTs)
RESTORE = "restore"
SANTA_COLOR = [255, 255, 255, 255]  # RGB + W all on: the crisp "sleigh passing" flash
SANTA_TREE_COLOR = [255, 40, 0]


@dataclass(order=True)
class Event:
    t: float
    seq: int
    slug: str = field(compare=False)
    label: str = field(compare=False)
    payload: dict | str = field(compare=False)  # dict = POST /json/state; CAPTURE / RESTORE = special


def tt(seconds: float) -> int:
    """WLED transition time is in units of 100 ms."""
    return max(0, round(seconds * 10))


def _seg_ids(house) -> list[int]:
    return list(range(max(1, len(house.segments))))


def _seg_name(house, i: int) -> str:
    return house.segments[i].name if house.segments else house.slug


class Timeline:
    def __init__(self):
        self.events: list[Event] = []

    def add(self, t: float, house, label: str, payload):
        self.events.append(Event(round(t, 3), len(self.events), house.slug, label, payload))

    def sorted(self) -> list[Event]:
        return sorted(self.events)

    @property
    def duration(self) -> float:
        return max((e.t for e in self.events), default=0.0)


def _rank(house, key: str, default: int = 99) -> float:
    return house.show.get(key, default)


def evening(houses, step: float = 2.0, transition: float = 3.0) -> Timeline:
    tl = Timeline()
    for n, house in enumerate(sorted(houses, key=lambda h: (_rank(h, "wake_rank"), h.slug))):
        segs = [{"id": i, "on": True, "bri": 255, "col": [wled.segment_color(house)]} for i in _seg_ids(house)]
        tl.add(n * step, house, "lights on",
               {"on": True, "bri": house.default_bri, "tt": tt(transition), "seg": segs})
    return tl


def bedtime(houses, step: float = 20.0, transition: float = 4.0, house_gap: float | None = None) -> Timeline:
    """Room by room. `house_gap` is the pause between one house finishing and the next starting."""
    house_gap = step if house_gap is None else house_gap
    tl = Timeline()
    t = 0.0
    sleepers = [h for h in houses if h.show.get("bedtime") != "stay_lit"]
    for house in sorted(sleepers, key=lambda h: (_rank(h, "bedtime_rank"), h.slug)):
        order = house.show.get("bedtime_segments")
        ids = [house.segment_index(n) for n in order] if order else list(reversed(_seg_ids(house)))
        for n, i in enumerate(ids):
            if n:
                t += step
            tl.add(t, house, f"{_seg_name(house, i)} off",
                   {"tt": tt(transition), "seg": [{"id": i, "on": False}]})
        tl.add(t + transition, house, "house off (all rooms dark)", {"on": False})
        t += transition + house_gap
    return tl


def morning(houses, step: float = 10.0, transition: float = 4.0, house_gap: float | None = None) -> Timeline:
    house_gap = step if house_gap is None else house_gap
    tl = Timeline()
    t = 0.0
    for house in sorted(houses, key=lambda h: (_rank(h, "wake_rank"), h.slug)):
        ids = _seg_ids(house)
        # Master on with every room off, then rooms come on one at a time.
        tl.add(t, house, "wake up", {"on": True, "bri": house.default_bri,
                                     "seg": [{"id": i, "on": False} for i in ids]})
        for n, i in enumerate(ids):
            if n:
                t += step
            tl.add(t, house, f"{_seg_name(house, i)} on",
                   {"tt": tt(transition), "seg": [{"id": i, "on": True, "bri": 255,
                                                   "col": [wled.segment_color(house)]}]})
        t += house_gap
    return tl


def santa(houses, duration: float = 6.0, flash: float = 0.8) -> Timeline:
    """Sweep left to right. A house at show.x = 0.5 flashes halfway through `duration`."""
    tl = Timeline()
    for house in houses:
        tl.add(0.0, house, "remember current look", CAPTURE)
    for house in sorted(houses, key=lambda h: (h.show.get("x", 0.5), h.slug)):
        t = round(float(house.show.get("x", 0.5)) * duration, 3)
        color = SANTA_COLOR if house.led_type in wled.RGBW_TYPES else SANTA_TREE_COLOR
        segs = [{"id": i, "on": True, "bri": 255, "col": [color]} for i in _seg_ids(house)]
        tl.add(t, house, "sleigh flash", {"on": True, "bri": 255, "tt": 0, "seg": segs})
        tl.add(t + flash, house, "back to normal", RESTORE)
    return tl


SHOWS = {"evening": evening, "bedtime": bedtime, "morning": morning, "santa": santa}

# Fields copied when restoring a captured segment.
SEG_RESTORE_KEYS = ("id", "on", "bri", "col", "fx", "sx", "ix", "pal", "c1", "c2", "c3", "rev", "mi")


def restore_payload(captured: dict, transition: float = 1.0) -> dict:
    out = {"on": captured.get("on", True), "bri": captured.get("bri", 128), "tt": tt(transition)}
    out["seg"] = [{k: s[k] for k in SEG_RESTORE_KEYS if k in s} for s in captured.get("seg", [])]
    return out


class Player:
    """Plays a timeline. In dry-run mode nothing is sent and (unless realtime) nothing waits."""

    def __init__(self, clients: dict[str, wled.WLEDClient], *, dry_run=False, realtime=False,
                 sleep=time.sleep, clock=time.monotonic, log=print):
        self.clients = clients
        self.dry_run = dry_run
        self.realtime = realtime or not dry_run
        self.sleep = sleep
        self.clock = clock
        self.log = log
        self.captured: dict[str, dict] = {}
        self.unreachable: set[str] = set()

    def play(self, timeline: Timeline) -> int:
        start = self.clock()
        for ev in timeline.sorted():
            if self.realtime:
                wait = ev.t - (self.clock() - start)
                if wait > 0:
                    self.sleep(wait)
            if ev.slug in self.unreachable:
                continue
            self._do(ev)
        return len(self.unreachable)

    def _do(self, ev: Event):
        prefix = f"t+{ev.t:7.2f}s  {ev.slug:<12} {ev.label}"
        if self.dry_run:
            body = ev.payload if isinstance(ev.payload, str) else json.dumps(ev.payload, separators=(",", ":"))
            if ev.payload == RESTORE:
                body = "POST /json/state <state remembered at t+0>"
            elif ev.payload == CAPTURE:
                body = "GET /json/state"
            else:
                body = f"POST /json/state {body}"
            self.log(f"{prefix:<52} {body}")
            return
        client = self.clients[ev.slug]
        try:
            if ev.payload == CAPTURE:
                self.captured[ev.slug] = client.state()
            elif ev.payload == RESTORE:
                if ev.slug in self.captured:
                    client.set_state(restore_payload(self.captured[ev.slug]))
            else:
                client.set_state(ev.payload)
            self.log(prefix)
        except wled.WLEDError as e:
            self.unreachable.add(ev.slug)
            self.log(f"{prefix}  FAILED ({e}); skipping {ev.slug} for the rest of the show")


def build(show: str, houses, args) -> Timeline:
    if show == "santa":
        return santa(houses, duration=args.duration, flash=args.flash)
    if show == "evening":
        return evening(houses, step=args.step if args.step is not None else 2.0, transition=args.transition)
    fn = SHOWS[show]
    default_step = 20.0 if show == "bedtime" else 10.0
    return fn(houses, step=args.step if args.step is not None else default_step, transition=args.transition)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("show", choices=sorted(SHOWS))
    vlib.add_common_args(p)
    p.add_argument("--step", type=float, help="seconds between rooms (bedtime 20, morning 10, evening 2)")
    p.add_argument("--transition", type=float, default=4.0, help="fade time in seconds")
    p.add_argument("--duration", type=float, default=6.0, help="santa: seconds for the full sweep")
    p.add_argument("--flash", type=float, default=0.8, help="santa: seconds each house stays flashed")
    p.add_argument("--realtime", action="store_true", help="with --dry-run, wait real time between steps")
    args = p.parse_args(argv)

    _, houses = vlib.houses_from_args(args)
    timeline = build(args.show, houses, args)
    clients = {h.slug: wled.WLEDClient(h.address, timeout=args.timeout) for h in houses}
    mode = "DRY RUN, nothing sent" if args.dry_run else "live"
    print(f"{args.show}: {len(timeline.events)} steps over {timeline.duration:.1f}s across "
          f"{len({e.slug for e in timeline.events})} houses ({mode})")
    player = Player(clients, dry_run=args.dry_run, realtime=args.realtime)
    failed = player.play(timeline)
    if failed:
        print(f"{failed} house(s) unreachable: {', '.join(sorted(player.unreachable))}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
