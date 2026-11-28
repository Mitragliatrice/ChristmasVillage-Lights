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
| `show.py <show>` | `story` (each house's own storyline), `evening`, `bedtime` (room by room), `morning` (bakery first), `santa` (sweep left to right). |
| `story.py` | Loads `houses/<slug>/story.yaml` and the named looks (candle, fireplace, nightlight, ...). |
| `season.py [slugs]` | Load each house's December stories onto its board: presets per scene, a playlist per night, WLED timers by date, NTP time zone. `--dry-run` prints the season calendar. |
| `ota.py [slugs]` | Update every house to the pinned WLED version, one at a time, stopping on the first failure. |

Every script takes house slugs (default: all houses), `--dry-run`, `--hosts FILE` and `--village FILE`.
**`--dry-run` touches no hardware**: provision/backup/ota run against a simulated WLED device and print every
request they would send; `show.py --dry-run` prints the timeline instantly (add `--realtime` to watch it at
real speed).

```bash
python scripts/show.py bedtime --dry-run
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
own stories (`dates:` in story.yaml), weekend nights can have a later one (`weekend:`, Fri + Sat by default),
and Santa's sweep (`village.yaml` `season.santa`) is added to Christmas Eve. WLED 16 allows 64 timers per board;
`season.py --dry-run` shows how many a house uses.

`season.py` checks two things before and after loading a board: its segments must match `village.yaml` (run
`provision.py <slug>` first, and re-run `season.py` after any re-provision), and its clock must be right
(it gets time over WiFi; no clock means no stories).

While the season is running, a night's story is a WLED playlist, and three things interrupt it
(checked in the WLED 16.0.1 source):

- **Turning the house off** in the WLED app pauses the story until it is turned back on. Stories never turn the
  house off themselves; dark rooms are dark segments with the house still "on".
- **Picking an effect or preset in the app** stops that night's story. The next evening's timer starts fresh.
- **A reboot or power blip** mid-evening shows the boot preset (all rooms warm white) until the next evening.

Running a live show from this folder (`show.py evening|bedtime|morning|story`) also takes over from the
board's story for that night. `show.py santa` does not: its flash only touches brightness and color.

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
| `bedtime_rank` | Lower goes to bed earlier. |
| `wake_rank` | Lower wakes earlier (evening lights-on uses it too). |
| `bedtime_segments` | Room order for bedtime. Default: rooms in reverse room order. |
| `bedtime: stay_lit` | House is skipped by bedtime (church, bank on their own schedules, the tree). |

Segments use WLED's ranges: `stop` is exclusive (`{start: 0, stop: 3}` is pixels 0, 1, 2).

## Tests

```bash
python -m pytest scripts/tests -q
```

The tests use `wled.FakeWLED`, an in-memory WLED device, and fail if anything tries real network access.
