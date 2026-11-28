# The Victorian: story

**Draft for discussion (2026-11-28).** Nothing here is decided yet: names, who sleeps where, and the timing
are all placeholders to react to. `story.yaml` is the same story as timed scenes, and
`python scripts/show.py story victorian` plays it (`--dry-run` to read it without lights).

## Who lives here

A big family on Christmas Eve, three generations under one roof:

- **The parents.**
- **The children** (two or three), too excited to sleep.
- **Grandmother**, who reads by candlelight before bed.
- **The watcher**: the eldest child, who has claimed the turret to keep a lamp in the window for Santa.

## Rooms

From the BUILD.md pixel map (16 pixels, with side-aimed wing pixels). Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `family` (ground left) | 0-3 | Family room with the fireplace | Front bay and door; glows out the left six-pane window (no pixel of its own in v1). No floor divider, so a bright family room glows a little upstairs: keep it dim once the children are "asleep". |
| `dining` (ground right) | 4-6 | Dining room / sunroom | Only shows through the right-side bay. Pixels 4-5 sit behind the solid front panels as room fill; pixel 6 aims out the side bay. Seen from the side, so a strong candle look reads better than a dim one. |
| `bed_right` (upstairs right gable) | 7-9 | Parents' room | Front right gable; glows out the right-side gable window. |
| `bed_center` (center gable) | 10-11 | Children's room | Center front window, the most visible: the nightlight lives here. |
| `bed_left` (upstairs left gable) | 12-13 | Grandmother's room | Candle look. |
| `turret` (back-left) | 14-15 | The watcher's lookout | One pixel per level (14 lower, 15 upper). First lit at dusk, last out at night. |

## The evening

| Story time | Scene | What the windows show |
|---|---|---|
| 4:30 PM | Dusk. The watcher lights the turret lamp | Turret only, low warm lamp |
| 5:00 PM | Everyone home | Family room warm |
| 5:45 PM | Christmas Eve supper | Dining room candle flicker, family room dims |
| 6:45 PM | Supper's over, fire lit | Dining dark, family room fireplace flicker |
| 7:30 PM | Children go up for a story | Children's room lamp |
| 8:00 PM | Children's lights out | Children's room drops to a nightlight, fire burns lower |
| 8:30 PM | Grandmother reads in bed | Grandmother's room candle |
| 9:15 PM | Grandmother's candle out | Her room dark |
| 10:00 PM | Parents bank the fire and go up | Family room fades out slowly, parents' room lamp |
| 10:30 PM | Parents asleep | Parents' room dark |
| 11:00 PM | Only the turret watch is left | Nightlight off, turret lamp low |
| ~midnight | Santa's sweep passes | (village-wide `show.py santa`) |
| 1:00 AM | The watcher falls asleep | Turret fades out |

## Ties to the rest of the village

- The turret lamp is the first light in the village at dusk and the last one out: the Victorian "opens" and
  "closes" the evening.
- The Santa sweep should look like it's answering the turret's lamp.

## Open questions

1. Is this a family on Christmas Eve, or something else (an inn, a boarding house, a doctor's home)?
   Do they have a name?
2. Who sleeps in which bedroom? Is the turret a person's lookout, a study, a sewing room?
3. Should the story run at the real times of day (lights follow the actual evening, `--clock wall`), or as a
   compressed loop you start when guests are over (default: one story hour = 60 seconds)?
4. Same story every night of the season, or does it build toward Christmas Eve?
5. Anything the house should do when Santa passes (a window flashes, the children's room lights up)?
