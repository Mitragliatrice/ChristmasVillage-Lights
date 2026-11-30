# Village-wide scripts (WLED JSON API)

Python 3.10+. Only dependency is PyYAML (pytest for the tests).

```bash
pip install -r scripts/requirements.txt
```

| Script | What it does |
|---|---|
| [`FLASHING.md`](FLASHING.md) | Flash a XIAO ESP32-C3 with the pinned WLED via install.wled.me |
| `provision.py <slug>` | Push a house's WLED config from `village.yaml`: name, hostname, GPIO10, SK6812 RGBW GRB, pixel count, LED mA, ABL, segments (boot preset 1). Reads it back and reports anything the device didn't take. |
| `backup.py [slugs]` | Save `cfg.json` + `presets.json` to `houses/<slug>/wled/`, with SSID, IPs, mDNS name and logins stripped. Never downloads `wsec.json`. |
| `show.py <show>` | Try things from a computer: `story` previews or plays a house's storyline, `santa` tests the sweep left to right. |
| `story.py` | Loads `houses/<slug>/story.yaml` and the named looks (candle, fireplace, nightlight, ...). |
| `season.py [slugs]` | Load each house's December stories onto its board: presets per scene, playlists, WLED timers by date (sunset start, catch-up after a reboot), time zone and location. `--dry-run` prints the season calendar. |
| `ota.py [slugs]` | Update every house to the pinned WLED version, one at a time, stopping on the first failure. |

Every script takes house slugs (default: all houses), `--dry-run`, `--hosts FILE` and `--village FILE`.
**`--dry-run` touches no hardware**: provision/backup/ota run against a simulated WLED device and print every
request they would send; `show.py --dry-run` prints the timeline instantly (add `--realtime` to watch it at
real speed).

```bash
python scripts/show.py story victorian --dry-run
python scripts/show.py santa --dry-run --duration 8
python scripts/provision.py victorian --dry-run --allow-placeholder
python scripts/ota.py --dry-run
```

## Addresses

Each house is reached at `village-<slug>.local` (mDNS) unless `hosts.local.yaml` at the repo root (gitignored)
lists an IP for it:

```yaml
victorian: 192.168.1.50
```

Family copies keep their own hosts file and pass it with `--hosts`.

## House stories

Every house has `houses/<slug>/STORY.md` (the story in words) and `story.yaml` (timed scenes). Format and the
list of looks: `houses/_template/story.yaml`.

The season (late Nov to early Jan) runs on the boards themselves: `season.py` turns each story into WLED
presets, playlists and dated timers, so no computer stays on. Christmas Eve and Christmas Day can have their
own stories (`dates:` in story.yaml; `"12-26..01-06"` gives a run of dates one story), weekend nights can have a later one (`weekend:`, Fri + Sat by default),
and Santa's sweep (`village.yaml` `season.santa`) is added to Christmas Eve, unless the building scripts its
own visit with scenes marked `santa: true` (the Victorian does).

- **Sunset.** A night's first scene can be `at: sunset`. The board works out the real sunset from
  `season.latitude` / `season.longitude`, so dusk moves through the season while every later scene (supper,
  bedtimes) stays at its clock time. `season.py` refuses a story whose second scene could come before sunset.
- **Catch-up.** Besides its start, each night gets a timer every hour (`season.catch_up_minutes`) that puts
  every room where the story is at that moment and plays on from there. A board that lost power, or that
  someone changed in the app, is back in its story at the next one. `auto` uses the closest spacing that fits
  WLED's 64 timers per board; `season.py --dry-run` shows the spacing and the timer count.
- **Idle look.** When no story is playing (just powered up, daytime, outside the season) a house shows its
  idle look: `idle:` in story.yaml, else how a weeknight ends, else a one-pixel nightlight. It is boot preset 1.
- **A copy somewhere else.** `village.local.yaml` (gitignored, next to village.yaml) overrides anything under
  `season:` for that copy: `season: {timezone: US-CST, city: Chicago, latitude: 41.9, longitude: -87.6}`.

`season.py` checks two things before and after loading a board: its segments must match `village.yaml` (run
`provision.py <slug>` first, and re-run `season.py` after any re-provision), and its clock must be right
(it gets time over WiFi; no clock means no stories).

While the season is running, a night's story is a WLED playlist, and three things interrupt it
(checked in the WLED 16.0.1 source):

- **Turning the house off** in the WLED app pauses the story until it is turned back on. Stories never turn the
  house off themselves; dark rooms are dark segments with the house still "on".
- **Picking an effect or preset in the app** stops the story until the next catch-up timer (within the hour).
- **A reboot or power blip** shows the idle look until the next catch-up timer.

Playing a story live from this folder (`show.py story` without `--dry-run`) also takes over from the board's
own story until its next catch-up timer. `show.py santa` does not: its flash only touches brightness and color.

With no house named, every script except `--dry-run` skips houses still at `status: planned`, so a
village-wide `ota.py` or `backup.py` doesn't stop on a house that isn't built yet.

```bash
python scripts/season.py --dry-run                          # the season calendar for every house
python scripts/season.py victorian                          # load it onto the board
python scripts/show.py story victorian --dry-run --date 12-24   # preview one night
python scripts/show.py story victorian --dry-run --date weekend # the weekend story
python scripts/show.py story victorian --dry-run            # one story hour = 60 s
python scripts/show.py story --hour 20                      # whole village, faster
python scripts/show.py story --clock wall                   # real times of day; catches up if started late
python scripts/show.py story --clock wall --now 21:00 --dry-run
```

Effects are named in story.yaml (`Candle`, `Fire Flicker`); the player looks up each device's effect ids
from `/json/eff`, so they survive WLED renumbering.

## Show settings in village.yaml

Each house can have a `show:` block:

| Key | Meaning |
|---|---|
| `x` | Left-to-right position in the village, 0 to 1. Santa reaches a house at `x * duration`. |

Segments use WLED's ranges: `stop` is exclusive (`{start: 0, stop: 3}` is pixels 0, 1, 2).

## Tests

```bash
python -m pytest scripts/tests -q
```

The tests use `wled.FakeWLED`, an in-memory WLED device, and fail if anything tries real network access.
