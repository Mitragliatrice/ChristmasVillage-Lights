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

From the BUILD.md pixel map (18 pixels; the strip wraps onto angled wings for the side windows). Downstairs is one open space; the
upstairs bedrooms are baffled from each other, with a floor shelf between the floors. Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `family` (ground left) | 0-4 | Family room with the fireplace | Front bay and door; pixel 0 (on the left wing) lights the left six-pane window. Open plan with the dining room (no baffle downstairs): when one is lit the other glows a little, which reads as real open-plan light. |
| `dining` (ground right) | 5-7 | Dining room / sunroom | Same open space as the family room. Only shows through the right-side bay. The front-row pixels sit behind the solid front panels as room fill; the wing pixel aims out the side bay. Seen from the side, so a strong candle look reads better than a dim one. |
| `bed_right` (upstairs right gable) | 8-10 | Parents' room | Front right gable; glows out the right-side gable window. |
| `bed_center` (center gable) | 11-12 | Children's room | Center front window, the most visible. The nightlight lives here: one pixel (11) at a moderate level, because a whole room at minimum brightness dims in visible steps. It is also what the house shows when no story is playing. |
| `bed_left` (upstairs left gable) | 13-14 | Grandmother's room | Candle look. |
| `turret` (back-left) | 15-16 | The watcher's lookout | One pixel per level (15 lower, 16 upper). First lit at dusk, last out at night. |
| `chimney` | 17 | The family room fireplace's chimney | Not a room: one pixel shining up the hollow chimney, shielded from the rooms, last in the chain. See "The chimney light". |

## The chimney light

Added 2026-11-30 (Colton). The chimney belongs to the family room fireplace, so it follows the fire:

| The fire | Chimney | Level (of 255) |
|---|---|---|
| No fire | Dark | off |
| Fire lit | Faint flickering fire glow | 90 |
| Fire burning lower (children in bed) | Fainter | 70 |
| Fire banked, parents gone up | Embers, for about half an hour to an hour | 45 |
| A big fire (New Year's countdown) | The most it ever shows on an ordinary night | 110 |
| **Santa** (Christmas Eve only) | Bright gold as he arrives, white flare as he leaves | 255 |

Santa's scenes also run the whole board at full power (everything else all season runs at about a third), so
Santa's 255 is nearly three times brighter than 255 would be on any other night. The scripts enforce the rule: a chimney above 120 is refused unless the scene is marked as Santa's
(`santa: true`), and "every window" scenes (`all`) never light it. Levels are guesses until the bench test.

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Dusk. The watcher lights the turret lamp | Turret only, low warm lamp |
| 5:30 PM | Everyone home | Family room warm |
| 5:45 PM | Supper | Dining room candle flicker, family room dims |
| 6:45 PM | Supper's over, fire lit | Dining dark, family room fireplace flicker, chimney glow |
| 7:30 PM | Children go up for a story | Children's room lamp |
| 8:00 PM | Children's lights out | Children's room drops to a nightlight, fire and chimney burn lower |
| 8:30 PM | Grandmother reads in bed | Grandmother's room candle |
| 9:15 PM | Grandmother's candle out | Her room dark |
| 10:00 PM | Parents bank the fire and go up | Family room fades out slowly, chimney down to embers, parents' room lamp |
| 10:30 PM | Parents asleep | Parents' room dark |
| 11:00 PM | Only the turret watch is left | Nightlight off, chimney dark, turret lamp low |
| 12:00 AM | The watcher falls asleep (it's a school night) | Turret fades out |

## Weekend nights (Friday and Saturday)

Neighbors visit (the Marlowes from the blue house) and everyone stays up about an hour later.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Turret lamp lit | Turret, low lamp |
| 5:30 PM | Everyone home | Family room warm |
| 6:00 PM | A late, slow supper | Dining candle, family dims |
| 7:00 PM | The neighbors come over, a fire for company | Family room bright, dining dark, chimney glow |
| 9:00 PM | Children upstairs, late for once | Children's room lamp |
| 9:30 PM | Children's lights out | Nightlight; grandmother's candle |
| 10:30 PM | Grandmother's candle out | Her room dark |
| 11:00 PM | Neighbors go home | Family room fireplace, chimney lower |
| 11:30 PM | Parents go up | Family fades, chimney embers, parents' lamp |
| 12:00 AM | Parents asleep | Chimney dark, only the turret, low |
| 1:30 AM | The watcher falls asleep | House dark |

## Christmas Eve

The evening follows the village story ([`VILLAGE_STORY.md`](../../VILLAGE_STORY.md)): church first, home to
the fire, early to bed, the hush, then Santa at midnight.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Turret lamp lit early | Turret lamp, full |
| 5:15 PM | Everyone walks to the church service (5:30 to 6:30 PM) | House nearly dark: one dim lamp downstairs, turret lamp |
| 6:45 PM | Home from church, the fire is lit | Family room bright, chimney glow |
| 7:00 PM | Christmas Eve supper | Dining room full candle, family room dim |
| 7:45 PM | Stockings hung by the fire, so close that Grandmother moves them back | Dining dark, family room fireplace |
| 8:15 PM | Children sent to bed early | Children's room lamp |
| 8:45 PM | Lights out; Grandmother reads them one more story | Children's nightlight, Grandmother's candle, fire lower |
| 9:15 PM | Grandmother to bed | Her room dark |
| 9:30 PM | Parents bank the fire and go up | Family room fades, chimney embers, parents' lamp |
| 10:00 PM | Parents asleep, the fire is out | Parents' room and chimney dark. Nightlight and turret lamp only |
| 10:40 PM | **The hush** | Nightlight off. Only the little lamp in the tower, low |
| 12:01:15 AM | **Santa sees the lamp** | Turret lamp brightens; the chimney lights bright gold in answer |
| 12:01:22 AM | Down the chimney, his bag opens | Family room glows red; chimney eases back |
| 12:01:28 AM | He fills every stocking, and Grandmother's too | Family room turns from red to gold |
| 12:01:38 AM | Up the chimney | Family room fades out; the chimney flares white |
| 12:01:43 AM | Gone | Chimney dark, turret lamp back to low |
| 12:01:52 AM | The children heard something. They peek | Children's window flicks on |
| 12:02:00 AM | Missed him. Back to bed before Mom and Dad find out | Children's window off |
| 12:05:05 AM | Goodnight | A soft glow until morning: family room dim, nightlight, turret lamp low |

Nobody in the family is awake for the visit: the parents do not fill the stockings (Santa does), and the
watcher has fallen asleep beside the lamp. The glow at the end stays on until Christmas morning's 6:00 AM scene.

## Christmas Day

The one day the house lights up in the morning.

| Story time | Scene | What the windows show |
|---|---|---|
| 6:00 AM | The children wake first | Children's room bright |
| 6:10 AM | Everyone down to the tree, a morning fire | Family room bright, turret lamp, chimney glow |
| 8:00 AM | Christmas breakfast | Dining warm |
| 9:30 AM | Daylight | Everything fades out |
| 4:00 PM | Dusk, the first guests arrive (the Marlowes from the blue house; Miss Pennyfeather from the library comes about 5:15) | Family bright, turret lamp, guest room (grandmother's) dim |
| 5:00 PM | Christmas dinner | Dining full candle |
| 7:00 PM | Games by the fire | Family fireplace, chimney glow |
| 8:30 PM | Tired children to bed | Children's nightlight |
| 9:30 PM | Grandmother to bed | Her candle, out at 10 |
| 10:30 PM | Parents go up | Family fades, chimney embers, parents' lamp |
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
| 11:55 PM | Everyone gathers for the countdown | Big fire, chimney at its ordinary-night most, turret full |
| 12:00 AM | **Happy New Year!** | Every window blazes for two minutes (the chimney does not: bright is for Santa) |
| 12:02 AM | Back to the party | Family bright, dining candle |
| 12:30 AM | Guests head home | Dining dark, fire |
| 1:00 AM | Parents go up | Family fades, chimney embers, parents' lamp until 1:15 |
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
The Christmas Eve table above is this visit as timed scenes (refit 2026-11-30); the seconds come from the
midnight timetable in `VILLAGE_STORY.md`, so if the route order changes, this house's seven visit scenes move
with it.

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

**Settled in the 2026-11-30 refit (suggested answers, Colton can change any of them):**

- The family goes to the church service, 5:30 to 6:30 PM (the church's story). They leave at 5:15 and are home
  at 6:45; the feast becomes a supper after church, and "carols by the fire" is gone (the carols are at church).
- The parents no longer fill the stockings at 11:00 PM. The children hang them at 7:45 and Santa fills them.
- The children's peek is 9 seconds after Santa leaves this house, not at a fixed 12:05 AM.
- After the hush starts (10:40 PM, the same minute as the rest of the village) nothing but the low turret lamp is lit until Santa arrives.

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
5. **Special nights:** Christmas Day and New Year's Eve as written above. Christmas Eve was refit to the
   village Santa story on 2026-11-30 (see "Santa's visit").
6. **Season:** Nov 25 to Jan 6 (Twelfth Night).
7. **When no story is playing** (just powered up, daytime, lost): the children's one-pixel nightlight.
8. **Chimney light (2026-11-30):** one pixel up the chimney, last in the chain; a faint glow when a fire is
   lit, bright only for Santa.
9. Real times of day all season, run by the board itself. Ordinary nights have plain "supper"; only Dec 24 is
   Christmas Eve.
