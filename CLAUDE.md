# ChristmasVillage-Lights

Smart lighting for a ceramic Christmas village (hand-painted Byron Molds style houses with open bottoms).
Every house gets its own tiny WiFi controller running WLED, a 3D-printed light module, and RGBW pixels
aimed at its windows. The whole village is scripted together (bedtime sequences, Santa flyover, etc.).

**Read `PLAN.md` before doing anything.** It holds every design decision and the reasoning behind it.
Don't reverse a decision in PLAN.md without asking Colton first. When a decision changes, update PLAN.md
in the same commit.

## How work happens here

- **One house at a time.** Each house is built unique to itself, then saved so it can be reproduced exactly
  (family members have identical villages).
- Each house lives in `houses/<slug>/`, copied from `houses/_template/`.
- Shared, reusable OpenSCAD parts go in `lib/`. House files only set measurements/options and call lib modules.
  If a house needs something new and it could help other houses, add it to `lib/`, not the house file.
- Units are **millimeters** everywhere in OpenSCAD.
- **Each house has a storyline**, discussed with Colton while the house is built: `STORY.md` in words,
  `story.yaml` as timed scenes (a nightly story plus Christmas Eve / Christmas Day). `scripts/season.py` loads
  it onto the house's board for the whole December season, so the lights follow the story. Change both together.
  Every building also has a part in the village story (`VILLAGE_STORY.md`, Santa's Christmas Eve visit); its
  STORY.md has a "Santa's visit" section that must stay in step with it.
- After a house is built and working: export STLs to `houses/<slug>/stl/`, back up WLED `cfg.json` and
  `presets.json` to `houses/<slug>/wled/` (strip WiFi credentials), fill in `BUILD.md`, add the house to
  `village.yaml`.

## Repo layout

```
CLAUDE.md        this file
PLAN.md          design decisions (source of truth)
VILLAGE_STORY.md the story all buildings share: the building list, Santa's Christmas Eve visit, the bedtime story
STANDARDS.md     pins, wire colors, pixel indexing, test procedure
BOM.md           parts list with links
village.yaml     every house: slug, hostname, data pin, charger port, pixel count, segments, versions
lib/             shared OpenSCAD library (panel, channels, clips, arms, wings, labels)
houses/
  _template/     copy this to start a new house
  <slug>/
    house.scad   this house's measurements + options only
    stl/         exported print-ready parts
    wled/        cfg.json + presets.json backups
    BUILD.md     pixel map, wire lengths, pins, photos, notes
    STORY.md     the house's storyline in words (who lives there, the evening scene by scene)
    story.yaml   the same story as timed scenes; scripts/show.py story <slug> plays it
scripts/         village-wide orchestration (Python, WLED JSON API)
```

## Naming

The house slug is used everywhere: folder name, printed label on the panel, WLED device name,
and hostname `village-<slug>` (e.g. `village-victorian`).

## Colton

Solo developer, comfortable with Python and Claude Code. Prints on a Bambu Lab H2C (multi-color) in PETG
(the village is stored in a hot attic). Prefers concrete answers and visuals when explaining physical layouts.
