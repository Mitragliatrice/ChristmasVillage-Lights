#!/usr/bin/env python3
"""Load each house's December stories onto its own board, so the village runs all season with no computer.

For every house with a story.yaml this compiles:
  - one WLED preset per scene (the rooms' looks), plus Santa's flash and the "back to normal" after it
  - one playlist per night (nightly, and each date in story.yaml like 12-24 / 12-25) that steps through
    the scene presets with the right gaps
  - WLED timers that start the right night on the right dates of the season (village.yaml `season:`),
    using the board's WiFi clock (NTP, season.timezone). A first scene `at: sunset` gets a WLED sunset
    timer (season.latitude / longitude). Every hour until the night ends there is a catch-up timer that
    sets every room to where the story is and plays on, so a board that rebooted rejoins the story.
  - boot preset 1: the house's idle look (a dim nightlight), shown whenever no story is playing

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
import math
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
TH_SUNSET = 254          # timer "hour" that means sunset; `min` is then the offset (fcn_declare.h)
CATCH_UP_CHOICES = [60, 90, 120, 180, 240, 0]  # minutes between catch-up timers, first that fits

# WLED time zone indexes (wled00/ntp.cpp TZ_* in v16.0.1).
WLED_TIMEZONES = {"UTC": 0, "UK": 1, "CET": 2, "EET": 3, "US-EST": 4, "US-CST": 5, "US-MST": 6,
                  "US-AZ": 7, "US-PST": 8}
# Hours from UTC during the season (winter, so no daylight saving). Only used to predict sunset here.
TZ_WINTER_UTC_OFFSET = {"UTC": 0, "UK": 0, "CET": 1, "EET": 2, "US-EST": -5, "US-CST": -6, "US-MST": -7,
                        "US-AZ": -7, "US-PST": -8}


class SeasonError(ValueError):
    pass


@dataclass
class Compiled:
    slug: str
    presets: dict[str, dict]
    timers: list[dict]
    calendar: list[tuple[dt.date, storylib.Night]]
    playlists: dict[str, int] = field(default_factory=dict)  # night key -> the preset its start timer runs
    rows: list[tuple] = field(default_factory=list)  # (start, end, label, night) for the printed calendar
    notes: list[str] = field(default_factory=list)
    catch_up: int = 0  # minutes between catch-up timers (0 = none)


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
        base = story.night_for(date, weekend=is_weekend(d, season))
        nights[date] = storylib.Night(date, f"{base.name} + Santa", base.scenes)
    return nights


def _resolve_fx(payload: dict, fx_ids: dict[str, int]) -> dict:
    for seg in payload.get("seg", []):
        if isinstance(seg.get("fx"), str):
            if seg["fx"] not in fx_ids:
                raise SeasonError(f"effect {seg['fx']!r} is not on this board")
            seg["fx"] = fx_ids[seg["fx"]]
    return payload


def sunset_minutes(d: dt.date, lat: float, lon: float, utc_offset_hours: float) -> int:
    """Local clock time of sunset, in minutes after midnight. Same method as WLED (ntp.cpp getSunriseUTC),
    so this matches what the board works out to within a minute or two."""
    rad, deg = math.radians, math.degrees
    n = math.floor(275 * d.month / 9) - math.floor((d.month + 9) / 12) * (
        1 + math.floor((d.year - 4 * math.floor(d.year / 4) + 2) / 3)) + d.day - 30
    lng_hour = lon / 15
    t = n + (18 - lng_hour) / 24
    m = 0.9856 * t - 3.289
    l = (m + 1.916 * math.sin(rad(m)) + 0.02 * math.sin(rad(2 * m)) + 282.634) % 360
    ra = deg(math.atan(0.91764 * math.tan(rad(l)))) % 360
    ra = (ra + math.floor(l / 90) * 90 - math.floor(ra / 90) * 90) / 15
    sin_dec = 0.39782 * math.sin(rad(l))
    cos_dec = math.cos(math.asin(sin_dec))
    cos_h = (math.sin(rad(-0.83)) - sin_dec * math.sin(rad(lat))) / (cos_dec * math.cos(rad(lat)))
    if not -1 <= cos_h <= 1:
        raise SeasonError(f"the sun doesn't set at latitude {lat} on {d}")
    ut = (deg(math.acos(cos_h)) / 15 + ra - 0.06571 * t - 6.622 - lng_hour) % 24
    return round(((ut + utc_offset_hours) % 24) * 60)


def location(season: dict) -> tuple[float, float] | None:
    lat, lon = season.get("latitude"), season.get("longitude")
    if lat is None or lon is None:
        return None
    return float(lat), float(lon)


def _rotate(mask: int, shift: int) -> int:
    """Weekday bits moved `shift` days later (a Friday night's 12:30 AM timer fires on Saturday)."""
    shift %= 7
    return ((mask << shift) | (mask >> (7 - shift))) & 0b1111111


class _TooBig(Exception):
    pass


def compile_house(house: vlib.House, story: storylib.Story, season: dict,
                  fx_ids: dict[str, int] | None = None, year: int | None = None) -> Compiled:
    """Catch-up timers are spaced as closely as the board has room for (season.catch_up_minutes: auto),
    or exactly as asked (a number of minutes; 0 for none)."""
    want = season.get("catch_up_minutes", "auto")
    tries = CATCH_UP_CHOICES if want in ("auto", None) else [int(want)]
    for every in tries:
        try:
            return _compile(house, story, season, fx_ids, year, every)
        except _TooBig as e:
            last = e
    raise SeasonError(f"{house.slug}: {last}. Use fewer special dates, or a larger season.catch_up_minutes.")


def _compile(house, story, season, fx_ids, year, every: int) -> Compiled:
    fx_ids = fx_ids or dict(storylib.FX_FALLBACK_IDS)
    year = year or season_year()
    nights = nights_with_santa(story, season, year)
    santa = season.get("santa") or {}
    presets: dict[str, dict] = {"0": {}}

    # Preset 1 is what the board shows when it powers up and whenever no story is playing: the house's
    # idle look. It also carries the segment layout, like the one provision.py saves.
    boot = wled.build_segments_state(house)
    idle = storylib.full_payload(house, storylib.idle_rooms(house, story))
    by_id = {seg["id"]: seg for seg in _resolve_fx(idle, fx_ids)["seg"]}
    for seg in boot["seg"]:
        seg.update(by_id.get(seg["id"], {}))
    boot["n"] = wled.BOOT_PRESET_NAME
    presets[str(wled.BOOT_PRESET_ID)] = boot

    next_id = FIRST_SCENE_PRESET
    out = Compiled(house.slug, presets, [], [], catch_up=every)

    def add(payload: dict) -> int:
        nonlocal next_id
        if next_id > MAX_PRESET_ID:
            raise _TooBig(f"more than {MAX_PRESET_ID} presets needed")
        presets[str(next_id)] = _resolve_fx(payload, fx_ids)
        next_id += 1
        return next_id - 1

    # Which night runs on each date of the season (real weekdays for this season's year).
    dates = season_dates(season["start"], season["end"], year)
    out.calendar = [(d, nights.get(mmdd(d)) or story.night_for(mmdd(d), weekend=is_weekend(d, season)))
                    for d in dates]
    for (d, night), (_, nxt) in zip(out.calendar, out.calendar[1:]):
        if night.end - DAY > nxt.start:
            raise SeasonError(f"{house.slug}: the {night.name} story on {mmdd(d)} runs until "
                              f"{storylib.format_clock(night.end)}, past the next night's start "
                              f"({storylib.format_clock(nxt.start)})")
    nights_dates: dict[str, list[dt.date]] = {}
    for d, night in out.calendar:
        nights_dates.setdefault(night.key, []).append(d)

    # Sunset: needs the board's location, and has to come before the night's next scene all season.
    loc = location(season)
    tz = season["timezone"]
    if tz not in WLED_TIMEZONES:
        raise SeasonError(f"unknown timezone {tz!r} (known: {', '.join(WLED_TIMEZONES)})")

    def sunset_on(d: dt.date) -> int:
        return sunset_minutes(d, loc[0], loc[1], TZ_WINTER_UTC_OFFSET[tz])

    uses_sunset = [n for n in nights.values() if n.scenes[0].sunset is not None and n.key in nights_dates]
    if uses_sunset:
        if loc is None:
            raise SeasonError(f"{house.slug}: the story starts at sunset, so the board needs to know where "
                              "it is. Set season.latitude and season.longitude (one decimal is plenty) in "
                              "village.yaml or village.local.yaml.")
        for night in uses_sunset:
            if len(night.scenes) < 2:
                continue
            worst = max(nights_dates[night.key], key=sunset_on)
            late = sunset_on(worst) + night.scenes[0].sunset
            if late >= night.scenes[1].minutes:
                raise SeasonError(
                    f"{house.slug}: {night.name}: on {mmdd(worst)} the sunset scene comes at "
                    f"{storylib.format_clock(late)}, not before the next scene at "
                    f"{storylib.format_clock(night.scenes[1].minutes)}. Move that scene later.")
        sets = [sunset_on(d) for d in dates]
        out.notes.append(f"sunset in {season.get('city') or 'the village'} ({loc[0]:.1f}, {loc[1]:.1f}): {storylib.format_clock(min(sets))} to "
                         f"{storylib.format_clock(max(sets))} over the season")

    # One preset per scene, plus Santa's flash. `events` = (story minutes, preset id, transition).
    regular = [n.key for n in story.regular_nights()]
    # Runs of dates ("12-26..01-06") before single dates: a single date inside a run has to win on its night,
    # and WLED applies the later timer.
    order = regular + sorted((k for k in nights if k not in regular), key=lambda k: (".." not in k, k))
    events: dict[str, list[tuple[float, int, int]]] = {}
    for key in order:
        night = nights[key]
        ev = []
        for n, sc in enumerate(night.scenes):
            payload = storylib.night_scene_payload(house, night.scenes, n)
            payload["n"] = f"{key} {sc.at} {sc.name}"[:48]
            ev.append((float(sc.minutes), add(payload), payload["tt"]))
        if key == santa.get("date") and night.has_santa:
            out.notes.append(f"Santa's visit on {key} is scripted in this house's story (no flash sweep)")
        elif key == santa.get("date"):
            at = storylib.parse_clock(santa["at"])
            offset = float(house.show.get("x", 0.5)) * float(santa["duration"])
            if at < night.start:
                raise SeasonError(f"{house.slug}: Santa at {santa['at']} comes before the {key} night starts")
            flash = storylib.santa_payload(house)
            flash["n"] = f"{key} santa flash"
            restore = storylib.full_payload(house, storylib.room_states(house, night.scenes, at), fade=1.0)
            restore["n"] = f"{key} after santa"
            t = at + offset / 60
            ev.append((t, add(flash), 0))
            ev.append((t + float(santa["flash"]) / 60, add(restore), 10))
            out.notes.append(f"Santa passes at {storylib.format_clock(at)} + {offset:.1f}s on {key}")
        ev.sort(key=lambda e: e[0])
        events[key] = ev

    snapshots: dict[str, int] = {}
    resumes: dict[tuple[str, int], int] = {}

    def resume(key: str, m: int) -> int:
        """Preset that puts the house where night `key` is at story minute `m` and plays on from there:
        a snapshot of every room, then the rest of the night's scenes as a playlist."""
        night = nights[key]
        if m < night.start:
            return wled.BOOT_PRESET_ID
        if (key, m) in resumes:
            return resumes[key, m]
        here = [sc for sc in night.scenes if sc.minutes == m]
        rooms, master = storylib.board_states(house, night.scenes, m)
        snap = storylib.full_payload(house, rooms, fade=here[0].fade if here else 2.0, master=master)
        body = json.dumps(_resolve_fx(snap, fx_ids), sort_keys=True)
        if body not in snapshots:
            snap["n"] = f"{key} as of {storylib.format_clock(m)}"[:48]
            snapshots[body] = add(snap)
        chain = [(float(m), snapshots[body], snap["tt"])] + [e for e in events[key] if e[0] > m]
        if len(chain) == 1:
            pid = chain[0][1]
        else:
            ps, durs, trans = [], [], []
            for (t, p, tr), nxt in zip(chain, chain[1:]):
                gap = max(1, round((nxt[0] - t) * 600))
                first = True
                while gap > 0:
                    chunk = min(gap, MAX_DUR_TENTHS)
                    ps.append(p)
                    durs.append(chunk)
                    trans.append(tr if first else 0)
                    gap -= chunk
                    first = False
            if len(ps) > MAX_PLAYLIST_ENTRIES:
                raise SeasonError(f"{house.slug}: {key} playlist has {len(ps)} entries "
                                  f"(max {MAX_PLAYLIST_ENTRIES})")
            pid = add({"n": f"{key} from {storylib.format_clock(m)}: {night.name}"[:48], "on": True,
                       "playlist": {"ps": ps, "dur": durs, "transition": trans, "repeat": 1,
                                    "end": chain[-1][1]}})
        resumes[key, m] = pid
        return pid

    # Triggers: when a timer (re)starts each night. ("sunset", offset) or ("clock", story minute).
    # A night gets one at its start, and then one every `every` minutes on the clock until it ends, so a
    # board that rebooted (or was fiddled with in the app) rejoins the story at the next one.
    def triggers(key: str) -> list[tuple[str, int]]:
        night = nights[key]
        out_t: list[tuple[str, int]] = []
        begin = night.start
        if night.scenes[0].sunset is not None:
            out_t.append(("sunset", night.scenes[0].sunset))
            begin = night.scenes[1].minutes if len(night.scenes) > 1 else None
        if begin is not None:
            out_t.append(("clock", begin))
            if every:
                g = (begin // every + 1) * every
                while g < night.end:
                    out_t.append(("clock", g))
                    g += every
        return out_t

    def timer(trig, preset: int, start: dt.date, end: dt.date, dow: int):
        kind, v = trig
        shift = v // DAY if kind == "clock" else 0
        start, end = start + dt.timedelta(days=shift), end + dt.timedelta(days=shift)
        hour, minute = (TH_SUNSET, v) if kind == "sunset" else ((v % DAY) // 60, v % 60)
        out.timers.append({"en": 1, "hour": hour, "min": minute, "macro": preset, "dow": _rotate(dow, shift),
                           "start": {"mon": start.month, "day": start.day},
                           "end": {"mon": end.month, "day": end.day}})

    def own_preset(key: str, trig) -> int:
        kind, v = trig
        if kind == "sunset":
            return events[key][0][1] if nights[key].scenes[0].sunset is not None else None
        return resume(key, v)

    # Regular nights first: their timers cover the whole season (weeknights / weekend by weekday mask).
    # Special dates come after and, for their date, answer every one of those timers too. When two timers
    # fire in the same minute WLED applies the later one in the list (ntp.cpp checkTimers), so the special
    # night wins on its date without cutting the season into separate date ranges.
    wk_mask = storylib.weekday_mask(season.get("weekend_nights", []))
    all_days = 0b1111111
    split = bool(story.weekend and wk_mask)
    base_trigs: list[tuple[str, int]] = []
    for key in regular:
        dow = (wk_mask if key == "weekend" else all_days & ~wk_mask) if split else all_days
        for trig in triggers(key):
            timer(trig, own_preset(key, trig), dates[0], dates[-1], dow)
            if trig not in base_trigs:
                base_trigs.append(trig)
        out.playlists[key] = own_preset(key, [t for t in triggers(key) if t[0] == "clock"][0]) \
            if any(t[0] == "clock" for t in triggers(key)) else events[key][0][1]
    # A run of dates is one set of timers over its first to last date (a single date inside it comes later
    # in the list and answers the run's timers too, so it wins on its own night).
    run_trigs: dict[str, list[tuple[str, int]]] = {}
    for key in [k for k in order if k not in regular]:
        if key not in nights_dates:
            continue  # a special date outside the season
        d, last = nights_dates[key][0], nights_dates[key][-1]
        own = triggers(key)
        answer = list(base_trigs)
        if ".." in key:
            run_trigs[key] = own
        else:
            around = story.range_for(key)
            answer += run_trigs.get(around.key, []) if around else []
        for trig in own + [t for i, t in enumerate(answer) if t not in own and t not in answer[:i]]:
            preset = own_preset(key, trig)
            if preset is None:  # a regular night's sunset timer, on a date whose own story has no sunset scene
                # (for a run of dates: worked out for its first date; sunset moves a few minutes over a run)
                preset = resume(key, sunset_on(d) + trig[1]) if loc else wled.BOOT_PRESET_ID
            timer(trig, preset, d, last, all_days)
        clock = [t for t in own if t[0] == "clock"]
        out.playlists[key] = own_preset(key, clock[0]) if clock else events[key][0][1]

    if len(out.timers) > MAX_TIMERS:
        raise _TooBig(f"needs {len(out.timers)} timers, WLED has {MAX_TIMERS}")

    # Rows for the printed calendar: each special date, and each run of regular dates in between.
    runs: list[list] = []
    for d, night in out.calendar:
        if night.key in regular and runs and runs[-1][2] is None:
            runs[-1][1] = d
        elif ".." in night.key and runs and runs[-1][2] is night:
            runs[-1][1] = d
        else:
            runs.append([d, d, None if night.key in regular else night])
    for start, end, night in runs:
        if night is not None:
            out.rows.append((start, end, night.name, night))
        elif split:
            out.rows.append((start, end, f"weeknights ({_days(all_days & ~wk_mask)})", nights["nightly"]))
            out.rows.append((start, end, f"weekend ({_days(wk_mask)})", nights["weekend"]))
        else:
            out.rows.append((start, end, "every night", nights["nightly"]))
    return out


def timer_cfg(compiled: Compiled, season: dict) -> dict:
    timezone = season["timezone"]
    if timezone not in WLED_TIMEZONES:
        raise SeasonError(f"unknown timezone {timezone!r} (known: {', '.join(WLED_TIMEZONES)})")
    ntp = {"en": True, "tz": WLED_TIMEZONES[timezone]}
    loc = location(season)
    if loc:
        ntp["lt"], ntp["ln"] = loc  # WLED works out sunset from these
    # WLED clears its timer list and rebuilds it from `ins`, so this replaces every timer on the board.
    return {"timers": {"ins": list(compiled.timers)}, "if": {"ntp": ntp}}


def _days(mask: int) -> str:
    names = [d.capitalize() for i, d in enumerate(storylib.WEEKDAYS) if mask >> i & 1]
    return ", ".join(names)


def print_calendar(compiled: Compiled, log=print) -> None:
    catch = f"catch-up every {compiled.catch_up} min" if compiled.catch_up else "no catch-up"
    log(f"{compiled.slug}: {len(compiled.presets) - 1} of {MAX_PRESET_ID} presets, "
        f"{len(compiled.timers)} of {MAX_TIMERS} timers, {catch}")
    for start, end, label, night in compiled.rows:
        span = start.strftime("%b %d") + ("" if start == end else " - " + end.strftime("%b %d"))
        begin = "sunset" if night.scenes[0].sunset is not None else storylib.format_clock(night.start)
        log(f"  {span:<17} {label:<38} {begin} to "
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
    cfg = timer_cfg(compiled, season)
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
                (out / "timers.json").write_text(json.dumps(timer_cfg(compiled, season), indent=1) + "\n")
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
