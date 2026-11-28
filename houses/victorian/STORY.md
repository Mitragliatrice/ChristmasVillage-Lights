# The Victorian: story

**Draft for discussion (2026-11-28).** Nothing here is decided yet: names, who sleeps where, and the timing
are all placeholders to react to. `story.yaml` is the same story as timed scenes, and
`python scripts/season.py victorian` loads the whole December season onto the board (preview any night with
`python scripts/show.py story victorian --dry-run --date 12-24`).

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), a later one on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's
Eve have their own.

## Who lives here

A big family on Christmas Eve, three generations under one roof:

- **The parents.**
- **The children** (two or three), too excited to sleep.
- **Grandmother**, who reads by candlelight before bed.
- **The watcher**: the eldest child, who has claimed the turret to keep a lamp in the window for Santa.

## Rooms

From the BUILD.md pixel map (17 pixels; the strip wraps onto angled wings for the side windows). Downstairs is one open space; the
upstairs bedrooms are baffled from each other, with a floor shelf between the floors. Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `family` (ground left) | 0-4 | Family room with the fireplace | Front bay and door; pixel 4 (on the left wing) lights the left six-pane window. Open plan with the dining room (no baffle downstairs): when one is lit the other glows a little, which reads as real open-plan light. |
| `dining` (ground right) | 5-7 | Dining room / sunroom | Same open space as the family room. Only shows through the right-side bay. The front-row pixels sit behind the solid front panels as room fill; the wing pixel aims out the side bay. Seen from the side, so a strong candle look reads better than a dim one. |
| `bed_right` (upstairs right gable) | 8-10 | Parents' room | Front right gable; glows out the right-side gable window. |
| `bed_center` (center gable) | 11-12 | Children's room | Center front window, the most visible: the nightlight lives here. |
| `bed_left` (upstairs left gable) | 13-14 | Grandmother's room | Candle look. |
| `turret` (back-left) | 15-16 | The watcher's lookout | One pixel per level (15 lower, 16 upper). First lit at dusk, last out at night. |

## Weeknights (Sunday to Thursday)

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
| 1:00 AM | The watcher falls asleep | Turret fades out |

## Weekend nights (Friday and Saturday)

Neighbors visit and everyone stays up about an hour later.

| Story time | Scene | What the windows show |
|---|---|---|
| 4:30 PM | Turret lamp lit | Turret, low lamp |
| 5:00 PM | Everyone home | Family room warm |
| 6:00 PM | A late, slow supper | Dining candle, family dims |
| 7:00 PM | The neighbors come over | Family room bright, dining dark |
| 9:00 PM | Children upstairs, late for once | Children's room lamp |
| 9:30 PM | Children's lights out | Nightlight; grandmother's candle |
| 10:30 PM | Grandmother's candle out | Her room dark |
| 11:00 PM | Neighbors go home | Family room fireplace |
| 11:30 PM | Parents go up | Family fades, parents' lamp |
| 12:00 AM | Parents asleep | Only the turret, low |
| 1:30 AM | The watcher falls asleep | House dark |

## Christmas Eve

Everyone stays up later, and the children don't really sleep.

| Story time | Scene | What the windows show |
|---|---|---|
| 4:30 PM | Turret lamp lit early | Turret lamp, full |
| 5:00 PM | Everyone home, the tree is lit | Family room bright |
| 5:30 PM | Christmas Eve feast | Dining room full candle, family dims |
| 7:00 PM | Carols by the fire | Dining dark, family fireplace |
| 8:30 PM | Children sent to bed | Children's room lamp |
| 9:00 PM | Lights out, mostly | Children's nightlight |
| 9:30 PM | Grandmother reads one more story | Grandmother's candle |
| 10:15 PM | Grandmother to bed | Her room dark |
| 11:00 PM | Parents fill the stockings | Family room lamp |
| 11:45 PM | Everyone pretends to be asleep | Fire very low, nightlight off, turret low |
| 12:00 AM | **Santa passes** | Every window flashes as the sweep crosses the village, then back |
| 12:05 AM | The children peek | Children's room lamp, quickly |
| 12:15 AM | Back to bed before they're caught | Children's room dark |
| 1:00 AM | Fire out | Family room fades |
| 1:30 AM | The watcher finally sleeps | Turret fades, house dark |

## Christmas Day

The one day the house lights up in the morning.

| Story time | Scene | What the windows show |
|---|---|---|
| 6:00 AM | The children wake first | Children's room bright |
| 6:10 AM | Everyone down to the tree | Family room bright, turret lamp |
| 8:00 AM | Christmas breakfast | Dining warm |
| 9:30 AM | Daylight | Everything fades out |
| 4:00 PM | Dusk, guests arrive | Family bright, turret lamp, guest room (grandmother's) dim |
| 5:00 PM | Christmas dinner | Dining full candle |
| 7:00 PM | Games by the fire | Family fireplace |
| 8:30 PM | Tired children to bed | Children's nightlight |
| 9:30 PM | Grandmother to bed | Her candle, out at 10 |
| 10:30 PM | Parents go up | Family fades, parents' lamp |
| 11:00 PM | Everyone asleep | House dark |

## New Year's Eve (Dec 31)

The family throws a party. The children are allowed up until midnight for once, and the turret watcher looks
out for fireworks instead of Santa.

| Story time | Scene | What the windows show |
|---|---|---|
| 4:30 PM | Turret lamp lit | Turret lamp |
| 5:00 PM | Getting ready for the party | Family room warm, parents' room lamp |
| 6:00 PM | Guests arrive, candlelit buffet | Family room bright, dining full candle |
| 8:30 PM | Dancing in the family room | Family bright, dining candle a little lower |
| 10:00 PM | Grandmother turns in early | Her candle, out at 10:30 |
| 11:55 PM | Everyone gathers for the countdown | Big fire, turret full |
| 12:00 AM | **Happy New Year!** | Every window blazes for two minutes |
| 12:02 AM | Back to the party | Family bright, dining candle |
| 12:30 AM | Guests head home | Dining dark, fire |
| 1:00 AM | Parents go up | Family fades, parents' lamp until 1:15 |
| 1:30 AM | The watcher sleeps after the fireworks | House dark |

Every house's midnight scene fires at the same minute (boards keep time over WiFi), so if other houses get a
New Year's scene too, the whole village lights up at once.

## Ties to the rest of the village

- The turret lamp is the first light in the village at dusk and the last one out: the Victorian "opens" and
  "closes" the evening.
- The Santa sweep should look like it's answering the turret's lamp.

## Open questions

1. Is this a family on Christmas Eve, or something else (an inn, a boarding house, a doctor's home)?
   Do they have a name?
2. Who sleeps in which bedroom? Is the turret a person's lookout, a study, a sewing room?
3. ~~Real time or a compressed loop?~~ Decided 2026-11-28: real times of day all season, run by the board itself.
4. ~~Same story every night?~~ Decided: a weeknight story and a weekend story, plus Christmas Eve and Christmas Day.
5. Is the Christmas Eve / Christmas Day version above right? (Morning lights on Christmas Day, the children
   peeking after Santa.) New Year's Eve is a new draft too.
6. Season dates: Nov 25 to Jan 6 in `village.yaml`. Change to when the village actually goes up and comes down.
