# The school build sheet

## Measurements (mm)

- Bottom opening inside width x depth:
- Floor heights (to window centers):
- Windows by wall (front / left / right / back):
- Extras (turret, gable, steeple heights):
- Fit clearance used:

## Pixel map

**Proposed from a photo (2026-11-30), not measured.** See `layout.svg` and STORY.md "Rooms". Numbers are WLED
order; the wiring route is decided when the school is measured.

| Pixel # (0-based) | Location | WLED segment |
|---|---|---|
| 0 | Right wall, front window | `class` |
| 1 | Right wall, middle window | `class` |
| 2 | Left wall, middle window | `class` |
| 3 | Left wall, front window | `class` |
| 4 | Right wall, back window | `desk` |
| 5 | Left wall, back window | `desk` |
| 6 | Middle of the room, low (the stove) | `stove` |
| 7 | Under the bell cupola, shining up, last in the chain | `chimney_bell` |

To check on the ceramic: three windows on the right wall too? A window in the back wall? Is the cupola open
to the inside?

## Wiring

- Data pin:
- Lead wire lengths (board to strip):
- Riser wire lengths:
- Turret/gable pixel wire lengths:
- Joint count:

## WLED

- WLED version / lib version:
- LED type (SK6812 RGBW for houses, RGB for the tree), color order:
- Current limit (ABL):
- Segments / presets: see `wled/`

## Photos and notes
