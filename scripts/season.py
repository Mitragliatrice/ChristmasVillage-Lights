#!/usr/bin/env python3
"""Load each house's December stories onto its own board, so the village runs all season with no computer.

For every house with a story.yaml this compiles:
  - one WLED preset per scene (the rooms' looks), plus Santa's flash and the "back to normal" after it
  - one playlist per night (nightly, and each date in story.yaml like 12-24 / 12-25) that steps through
    the scene presets with the right gaps
  - WLED timers that start the right playlist at the night's first scene, on the right dates of the
    season (village.yaml `season:`), using the board's WiFi clock (NTP, season.timezone)

Then it uploads presets.json, sets the timers and time zone, reboots, and reads it all back.

Usage:
  python scripts/season.py --dry-run                 # calendar + what each board gets, no hardware
  python scripts/season.py victorian --dry-run --out /tmp/vic   # also write the compiled files
  python scripts/season.py victorian                 # push to the board

Limits (WLED v16.0.1 source, ESP32-C3): 64 timers (wled00/const.h WLED_MAX_TIMERS), presets 1-250,
100 playlist entries. Timer date ranges may wrap past New Year. Playlist durations are 32-bit.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

import story as storylib
import village as vlib
import wled

MAX_TIMERS = 64          # WLED_MAX_TIMERS on ESP32 in v16.0.1 (16 on ESP8266)
MAX_PRESET_ID = 250
MAX_PLAYLIST_ENTRIES = 100
MAX_DUR_TENTHS = 42949670  # v16.0.1 caps each playlist entry at this many tenths (stored as ms in 32 bits)
FIRST_SCENE_PRESET = 10
DAY = 24 * 60

# WLED time zone indexes (wled00/ntp.cpp TZ_* in v16.0.1).
WLED_TIMEZONES = {"UTC": 0, "UK": 1, "CET": 2, "EET": 3, "US-EST": 4, "US-CST": 5, "US-MST": 6,
                  "US-AZ": 7, "US-PST": 8}


class SeasonError(ValueError):
    pass


@dataclass
class Compiled:
    slug: str
    presets: dict[str, dict]
    timers: list[dict]
    calendar: list[tuple[dt.date, storylib.Night]]
    playlists: dict[str, int] = field(default_factory=dict)  # night key -> playlist preset id
    timer_labels: list[tuple] = field(default_factory=list)  # (start, end, label, night) per timer
    notes: list[str] = field(default_factory=list)


def season_year(today: dt.date | None = None) -> int:
    """The year the season starts in: this year from July on, otherwise last year (we're in January)."""
    today = today or dt.date.today()
    return today.year if today.month >= 7 else today.year - 1


def season_dates(start: str, end: str, year: int | None = None) -> list[dt.date]:
    """Every date from start to end (MM-DD), wrapping past New Year."""
    year = year or season_year()
    s = dt.date(year, *map(int, storylib.parse_mmdd(start).split("-")))
    e = dt.date(year, *map(int, storylib.parse_mmdd(end).split("-")))
    if e < s:
        e = e.replace(year=year + 1)
    days = (e - s).days + 1
    return [s + dt.timedelta(days=i) for i in range(days)]


def mmdd(d: dt.date) -> str:
    return f"{d.month:02d}-{d.day:02d}"


def is_weekend(d: dt.date, season: dict) -> bool:
    return storylib.WEEKDAYS[d.weekday()] in [str(x).lower()[:3] for x in season.get("weekend_nights", [])]


def nights_with_santa(story: storylib.Story, season: dict, year: int | None = None) -> dict[str, storylib.Night]:
    """story nights keyed by 'nightly' / 'weekend' / MM-DD. If Santa's date has no night of its own, it gets
    a copy of that date's regular night (weeknight or weekend, for this year) so the flash is added there only."""
    nights = {n.key: n for n in story.nights()}
    santa = season.get("santa") or {}
    date = santa.get("date")
    if date and date not in nights:
        year = year or season_year()
        d = dt.date(year if int(date[:2]) >= 7 else year + 1, int(date[:2]), int(date[3:]))
        base = story.night_for(None, weekend=is_weekend(d, season))
        nights[date] = storylib.Night(date, f"{base.name} + Santa", base.scenes)
    return nights


def _resolve_fx(payload: dict, fx_ids: dict[str, int]) -> dict:
    for seg in payload.get("seg", []):
        if isinstance(seg.get("fx"), str):
            if seg["fx"] not in fx_ids:
                raise SeasonError(f"effect {seg['fx']!r} is not on this board")
            seg["fx"] = fx_ids[seg["fx"]]
    return payload


def compile_house(house: vlib.House, story: storylib.Story, season: dict,
                  fx_ids: dict[str, int] | None = None, year: int | None = None) -> Compiled:
    fx_ids = fx_ids or dict(storylib.FX_FALLBACK_IDS)
    year = year or season_year()
    nights = nights_with_santa(story, season, year)
    santa = season.get("santa") or {}
    presets: dict[str, dict] = {"0": {}}

    boot = wled.build_segments_state(house)
    boot["n"] = wled.BOOT_PRESET_NAME
    presets[str(wled.BOOT_PRESET_ID)] = boot

    next_id = FIRST_SCENE_PRESET
    out = Compiled(house.slug, presets, [], [])

    def add(payload: dict) -> int:
        nonlocal next_id
        if next_id > MAX_PRESET_ID:
            raise SeasonError(f"{house.slug}: more than {MAX_PRESET_ID} presets needed")
        presets[str(next_id)] = _resolve_fx(payload, fx_ids)
        next_id += 1
        return next_id - 1

    regular = [n.key for n in story.regular_nights()]
    for key in regular + sorted(k for k in nights if k not in regular):
        night = nights[key]
        base = night.start
        events: list[tuple[int, int, int]] = []  # (t tenths after the first scene, preset id, transition)
        for n, sc in enumerate(night.scenes):
            payload = storylib.scene_payload(house, sc, first=(n == 0))
            payload["n"] = f"{key} {sc.at} {sc.name}"[:48]
            events.append(((sc.minutes - base) * 600, add(payload), payload["tt"]))

        if key == santa.get("date"):
            at = storylib.parse_clock(santa["at"])
            offset = float(house.show.get("x", 0.5)) * float(santa["duration"])
            t = round((at - base) * 600 + offset * 10)
            if t < 0:
                raise SeasonError(f"{house.slug}: Santa at {santa['at']} comes before the {key} night starts")
            flash = storylib.santa_payload(house)
            flash["n"] = f"{key} santa flash"
            rooms = storylib.room_states(house, night.scenes, at)
            restore = storylib.full_payload(house, rooms, fade=1.0)
            restore["n"] = f"{key} after santa"
            events.append((t, add(flash), 0))
            events.append((t + round(float(santa["flash"]) * 10), add(restore), 10))
            out.notes.append(f"Santa passes at {storylib.format_clock(at)} + {offset:.1f}s on {key}")

        events.sort(key=lambda e: e[0])
        ps, durs, trans = [], [], []
        for (t, pid, tr), nxt in zip(events, events[1:]):
            gap = max(1, nxt[0] - t)
            first = True
            while gap > 0:
                chunk = min(gap, MAX_DUR_TENTHS)
                ps.append(pid)
                durs.append(chunk)
                trans.append(tr if first else 0)
                gap -= chunk
                first = False
        last_pid = events[-1][1]
        if not ps:
            ps, durs, trans = [last_pid], [10], [events[-1][2]]
        if len(ps) > MAX_PLAYLIST_ENTRIES:
            raise SeasonError(f"{house.slug}: {key} playlist has {len(ps)} entries (max {MAX_PLAYLIST_ENTRIES})")
        pl_id = add({"n": f"night {key}: {night.name}"[:48], "on": True,
                     "playlist": {"ps": ps, "dur": durs, "transition": trans, "repeat": 1, "end": last_pid}})
        out.playlists[key] = pl_id

    # Which night runs on each date of the season (real weekdays for this season's year).
    dates = season_dates(season["start"], season["end"], year)
    out.calendar = [(d, nights.get(mmdd(d)) or story.night_for(None, weekend=is_weekend(d, season)))
                    for d in dates]
    for (d, night), (_, nxt) in zip(out.calendar, out.calendar[1:]):
        if night.end - DAY > nxt.start:
            raise SeasonError(f"{house.slug}: the {night.name} story on {mmdd(d)} runs until "
                              f"{storylib.format_clock(night.end)}, past the next night's start "
                              f"({storylib.format_clock(nxt.start)})")

    # Timers: one per special date, and for each run of regular dates one timer, or two weekday-masked
    # timers (weeknights / weekend) when the story has a weekend version. WLED date ranges wrap past New Year.
    special = {k for k in nights if k not in regular}
    runs: list[list] = []
    for d in dates:
        key = mmdd(d) if mmdd(d) in special else "regular"
        if runs and runs[-1][2] == key == "regular":
            runs[-1][1] = d
        else:
            runs.append([d, d, key])
    wk_mask = storylib.weekday_mask(season.get("weekend_nights", []))
    all_days = 0b1111111

    def timer(start, end, key, dow, label):
        night = nights[key]
        out.timers.append({"en": 1, "hour": night.start // 60, "min": night.start % 60,
                           "macro": out.playlists[key], "dow": dow,
                           "start": {"mon": start.month, "day": start.day},
                           "end": {"mon": end.month, "day": end.day}})
        out.timer_labels.append((start, end, label, night))

    for start, end, key in runs:
        if key != "regular":
            timer(start, end, key, all_days, nights[key].name)
        elif story.weekend and wk_mask:
            timer(start, end, "nightly", all_days & ~wk_mask, f"weeknights ({_days(all_days & ~wk_mask)})")
            timer(start, end, "weekend", wk_mask, f"weekend ({_days(wk_mask)})")
        else:
            timer(start, end, "nightly", all_days, "every night")
    if len(out.timers) > MAX_TIMERS:
        raise SeasonError(f"{house.slug}: needs {len(out.timers)} timers, WLED has {MAX_TIMERS}.")
    return out


def timer_cfg(compiled: Compiled, timezone: str) -> dict:
    if timezone not in WLED_TIMEZONES:
        raise SeasonError(f"unknown timezone {timezone!r} (known: {', '.join(WLED_TIMEZONES)})")
    # WLED clears its timer list and rebuilds it from `ins`, so this replaces every timer on the board.
    return {"timers": {"ins": list(compiled.timers)}, "if": {"ntp": {"en": True, "tz": WLED_TIMEZONES[timezone]}}}


def _days(mask: int) -> str:
    names = [d.capitalize() for i, d in enumerate(storylib.WEEKDAYS) if mask >> i & 1]
    return ", ".join(names)


def print_calendar(compiled: Compiled, log=print) -> None:
    log(f"{compiled.slug}: {len(compiled.presets) - 1} presets, {len(compiled.timers)} of {MAX_TIMERS} timers")
    for start, end, label, night in compiled.timer_labels:
        span = start.strftime("%b %d") + ("" if start == end else " - " + end.strftime("%b %d"))
        log(f"  {span:<17} {label:<38} {storylib.format_clock(night.start)} to "
            f"{storylib.format_clock(night.end)}, {len(night.scenes)} scenes")
    for note in compiled.notes:
        log(f"  {note}")


def parse_board_time(text: str) -> dt.datetime | None:
    """info.time looks like "2026-12-1, 16:30:05" (plus " PM" when the board is set to 12-hour display)."""
    try:
        date, clock = str(text).split(", ")
        y, mo, d = (int(x) for x in date.split("-"))
        parts = clock.split(" ")
        h, mi, s = (int(x) for x in parts[0].split(":"))
        if len(parts) > 1:
            h = h % 12 + (12 if parts[1].upper() == "PM" else 0)
        return dt.datetime(y, mo, d, h, mi, s)
    except (ValueError, IndexError):
        return None


def check_clock(client: wled.WLEDClient, *, now=dt.datetime.now, sleep=time.sleep, tries: int = 10) -> str | None:
    """The stories only run if the board knows the date and time. Returns a problem, or None if it's right.

    Compares the board's local time with this computer's (same time zone assumed). After a reboot the
    board needs a few seconds to hear back from the internet time server, so this polls for a while.
    """
    board = None
    for _ in range(tries):
        board = parse_board_time(client.info().get("time", ""))
        if board and board.year >= 2024:
            break
        sleep(3)
    if board is None:
        return "couldn't read the board's clock (info.time)"
    if board.year < 2024:
        return (f"the board has no clock (it says {board:%Y-%m-%d}). It gets time from the internet over "
                "WiFi; check that its WiFi has internet access. Stories will not start until it does.")
    off = abs((board - now()).total_seconds())
    if off > 300:
        return (f"the board's clock says {board:%Y-%m-%d %H:%M}, this computer says {now():%Y-%m-%d %H:%M}. "
                "Check season.timezone in village.yaml.")
    return None


def check_segments(house, client: wled.WLEDClient) -> None:
    """Scene presets address rooms by segment number, so the board's segments must match village.yaml."""
    got = [(s.get("start"), s.get("stop")) for s in client.state().get("seg", []) if s.get("stop")]
    want = [(s.start, s.stop) for s in house.segments] or [(0, house.pixel_count)]
    if got != want:
        raise wled.WLEDError(f"{house.slug}: the board's segments {got} don't match village.yaml {want}. "
                             f"Run provision.py {house.slug} first.")


def push(house, client: wled.WLEDClient, compiled_for, season: dict, pinned: str | None, *,
         sleep=time.sleep, log=print, now=dt.datetime.now) -> list[str]:
    info = client.info()
    if pinned and info.get("ver") != pinned:
        raise wled.WLEDError(f"{house.slug}: board runs WLED {info.get('ver')}, village.yaml pins {pinned}")
    check_segments(house, client)
    fx_ids = dict(storylib.FX_FALLBACK_IDS)
    try:
        names = client.get_json("/json/eff")
        fx_ids = {n: i for i, n in enumerate(names) if isinstance(n, str)}
    except wled.WLEDError:
        log("  warning: couldn't read the board's effect list, using built-in effect ids")
    compiled = compiled_for(fx_ids)
    print_calendar(compiled, log)
    body = json.dumps(compiled.presets, separators=(",", ":")).encode()
    client.upload_file("/presets.json", body)
    cfg = timer_cfg(compiled, season["timezone"])
    client.set_cfg(cfg)
    log("  rebooting so the board loads the new presets")
    client.reboot()
    sleep(3)
    client.wait_online(timeout=60, sleep=sleep)
    problems = [f"cfg {p}" for p in wled.diff_subset(cfg, client.cfg())]
    got = client.presets()
    problems += [f"presets {p}" for p in wled.diff_subset(compiled.presets, got)]
    clock = check_clock(client, now=now, sleep=sleep)
    if clock:
        problems.append(f"clock: {clock}")
    return problems


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    vlib.add_common_args(p)
    p.add_argument("--out", help="also write the compiled presets.json and timers.json here (one house)")
    p.add_argument("--allow-placeholder", action="store_true", help="push to houses marked placeholder")
    args = p.parse_args(argv)
    village, houses = vlib.houses_from_args(args)
    season = village.season

    failed = 0
    for house in houses:
        try:
            st = storylib.load_story(house)
            if st is None:
                print(f"{house.slug}: no story.yaml yet, skipped")
                continue
            compiled = compile_house(house, st, season)
            if args.out:
                out = Path(args.out)
                out.mkdir(parents=True, exist_ok=True)
                (out / "presets.json").write_text(json.dumps(compiled.presets, indent=1) + "\n")
                (out / "timers.json").write_text(json.dumps(timer_cfg(compiled, season["timezone"]), indent=1) + "\n")
            if args.dry_run:
                print_calendar(compiled)
                continue
            if house.placeholder and not args.allow_placeholder:
                print(f"{house.slug}: skipped, marked placeholder in village.yaml (--allow-placeholder)")
                failed += 1
                continue
            client = wled.WLEDClient(house.address, timeout=args.timeout)
            problems = push(house, client, lambda fx, h=house, s=st: compile_house(h, s, season, fx),
                            season, village.wled_version)
        except (storylib.StoryError, SeasonError, wled.WLEDError) as e:
            print(f"{house.slug}: FAILED: {e}")
            failed += 1
            continue
        if problems:
            failed += 1
            print(f"{house.slug}: board did not take everything:")
            for prob in problems[:20]:
                print(f"    {prob}")
        else:
            print(f"{house.slug}: season loaded")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
