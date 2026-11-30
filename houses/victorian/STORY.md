# The Victorian: story

**Agreed with Colton 2026-11-29.** `story.yaml` is the same story as timed scenes, and
`python scripts/season.py victorian` loads the whole December season onto the board (preview any night with
`python scripts/show.py story victorian --dry-run --date 12-24`). Brightness and colors are still guesses
until the first-house bench test.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), a later one on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's
Eve have their own.

## Who lives here

The Whitlock family, three generations under one roof:

- **The parents**, the last ones up.
- **The children** (two or three), in the center room with a nightlight.
- **Grandmother**, who reads by candlelight before bed.
- **The watcher**: the eldest child, who has claimed the turret to keep a lamp in the window for Santa.

## Rooms

From the BUILD.md pixel map (17 pixels; the strip wraps onto angled wings for the side windows). Downstairs is one open space; the
upstairs bedrooms are baffled from each other, with a floor shelf between the floors. Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `family` (ground left) | 0-4 | Family room with the fireplace | Front bay and door; pixel 0 (on the left wing) lights the left six-pane window. Open plan with the dining room (no baffle downstairs): when one is lit the other glows a little, which reads as real open-plan light. |
| `dining` (ground right) | 5-7 | Dining room / sunroom | Same open space as the family room. Only shows through the right-side bay. The front-row pixels sit behind the solid front panels as room fill; the wing pixel aims out the side bay. Seen from the side, so a strong candle look reads better than a dim one. |
| `bed_right` (upstairs right gable) | 8-10 | Parents' room | Front right gable; glows out the right-side gable window. |
| `bed_center` (center gable) | 11-12 | Children's room | Center front window, the most visible. The nightlight lives here: one pixel (11) at a moderate level, because a whole room at minimum brightness dims in visible steps. It is also what the house shows when no story is playing. |
| `bed_left` (upstairs left gable) | 13-14 | Grandmother's room | Candle look. |
| `turret` (back-left) | 15-16 | The watcher's lookout | One pixel per level (15 lower, 16 upper). First lit at dusk, last out at night. |

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Dusk. The watcher lights the turret lamp | Turret only, low warm lamp |
| 5:30 PM | Everyone home | Family room warm |
| 5:45 PM | Supper | Dining room candle flicker, family room dims |
| 6:45 PM | Supper's over, fire lit | Dining dark, family room fireplace flicker |
| 7:30 PM | Children go up for a story | Children's room lamp |
| 8:00 PM | Children's lights out | Children's room drops to a nightlight, fire burns lower |
| 8:30 PM | Grandmother reads in bed | Grandmother's room candle |
| 9:15 PM | Grandmother's candle out | Her room dark |
| 10:00 PM | Parents bank the fire and go up | Family room fades out slowly, parents' room lamp |
| 10:30 PM | Parents asleep | Parents' room dark |
| 11:00 PM | Only the turret watch is left | Nightlight off, turret lamp low |
| 12:00 AM | The watcher falls asleep (it's a school night) | Turret fades out |

## Weekend nights (Friday and Saturday)

Neighbors visit and everyone stays up about an hour later.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Turret lamp lit | Turret, low lamp |
| 5:30 PM | Everyone home | Family room warm |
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
| Sunset | Turret lamp lit early | Turret lamp, full |
| 5:30 PM | Everyone home, the tree is lit | Family room bright |
| 6:00 PM | Christmas Eve feast | Dining room full candle, family dims |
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
| Sunset | Turret lamp lit | Turret lamp |
| 5:30 PM | Getting ready for the party | Family room warm, parents' room lamp |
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
- Santa's visit is now a whole-village story: see "Santa's visit" below and
  [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md).

## Santa's visit (agreed, keep these)

From the village story (Colton, 2026-11-29). This house is **stop 3 of 9**, after the farm and the cottage.
The visit is not built yet, so the Christmas Eve table above still shows the old midnight sweep.

**What the lights do:** the turret lamp brightens, the fireplace room (`family`) glows red and gold, then
fades. A pause. Then the children's window (`bed_center`) flicks on, then off.

**Chimney light (Colton, 2026-11-30; the chimney is hollow):** One chimney light. It lights as Santa arrives, answering the turret lamp, and flares as he leaves. Like every chimney light it stays low or
moderate all month (a faint fire glow when a fire is lit) and goes really bright only during Santa's visit.

**What the bedtime story says about this house:**

- Earlier that evening the Whitlock kids hang their stockings so close to the fireplace that Grandmother has
  to move them back.
- At bedtime the oldest Whitlock leaves a lamp in the tower window, "just a little one, so Santa would know
  the way". During the hush that lamp is one of only three lights left in the village (with the church bell
  tower and the town tree).
- Santa sees the lamp and smiles, "because somebody was thinking of him".
- He fills every stocking, "and Grandmother's too".
- The children hear something and peek from the middle upstairs window. They miss him, and get back to bed
  quickly "before Mom and Dad find out".

**To settle when this house's Christmas Eve is next touched:**

- The village story has nearly everybody at the church service early in the evening, with houses dim until
  people walk home. The Christmas Eve table above has a feast at 6:00 and carols by the fire at 7:00, with no
  service. One of them has to move.
- The village goes to bed early and hushes before Santa. Above, the parents fill the stockings at 11:00 PM,
  which Santa now does himself in the story.
- The children's peek moves from a fixed 12:05 AM to right after Santa leaves this house.

If this house's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## Decisions (Colton, 2026-11-29)

1. **Who lives here:** the Whitlock family, three generations.
2. **Who sleeps where:** parents in the right bedroom (two windows, last ones up), children in the center
   (the most visible window, where they peek on Christmas Eve), grandmother on the left with her candle. The
   turret is the eldest child's lookout.
3. **Lights out:** on weeknights the last bedroom goes dark at 10:30 PM and the turret at midnight. Weekends
   and the special nights run to 1:30 AM.
4. **Dusk:** the turret lamp at actual sunset, everyone home at 5:30 PM (sunset in Eagle Mountain is 5:02 to
   5:17 PM over the season).
5. **Special nights:** Christmas Eve, Christmas Day and New Year's Eve as written above. Santa's visit itself
   is being designed village-wide (see "Ties to the rest of the village").
6. **Season:** Nov 25 to Jan 6 (Twelfth Night).
7. **When no story is playing** (just powered up, daytime, lost): the children's one-pixel nightlight.
8. Real times of day all season, run by the board itself. Ordinary nights have plain "supper"; only Dec 24 is
   Christmas Eve.
