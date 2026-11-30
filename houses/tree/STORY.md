# The town tree: story

**Agreed with Colton 2026-11-30.** `story.yaml` is the same story as
timed scenes, and `python scripts/season.py tree` loads the whole season onto the board (preview any night with
`python scripts/show.py story tree --dry-run --date 12-24`). Levels are guesses until the tree is on the bench.
When the story changes, change both files.

The season runs from Nov 25 to Jan 6. One story repeats on weeknights (Sunday to Thursday), a busier one on
weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's Eve have their own.

## What it looks like

Ceramic Christmas tree with snow-tipped branches and colored plastic peg bulbs (red, blue, gold, green, purple
and clear). All the bulbs are lit by one light inside, so it can only dim, brighten and shimmer as a whole.
Warm white inside works best, because the pegs supply the color. It stands in the open snow in front of the
Victorian, with the couple in the dark coat and the pink shawl beside it and the snowman builders nearby.

## Who looks after it

Nobody lives in the tree. It belongs to the whole village, and two people tend it:

- **Walt and Ada Pruitt, the tree keepers.** They are the couple who stand beside it. They planted it as a
  seedling the winter they were married, and every dusk since they have walked out arm in arm to light it.
  Walt turns it down again at bedtime. He has never once turned it all the way up, because it has a rule.
- **The bulbs.** There is one bulb for every child in the village. A new baby gets a new bulb, hung by Ada.
  The children all know which one is theirs.
- **The carolers** practice under it on weeknights, and on Friday and Saturday the whole village comes out to
  the square: sleigh rides, snowmen and a carol sing.

**The rule of the tree:** it is kept low all December. Nobody turns it up on Christmas Eve either. After Santa
has been to every house, it turns itself up, all the way, and that is how the village knows he came. Walt
and Ada find it blazing on Christmas morning and pretend to be surprised every year.

**It is never dark.** After Walt turns it down, one small watch light stays on until morning, so anyone
walking home late can find the square. That watch light is also what the tree shows whenever no story is
playing (just powered up, daytime, lost).

## Rooms

| Room (WLED segment) | Whose / what it is | Notes for lighting |
|---|---|---|
| `tree` | The one light inside | Placeholder (3 pixels, not measured). Everything is told with level and shimmer. |

## The tree's five levels

Percent is of the tree's own full level, so the gap between an ordinary night and Christmas Eve is easy to see.

| Level | About | When |
|---|---|---|
| Watch light | one pixel | Overnight, every night, and the idle look |
| Turned down | 20% | After Walt turns it down |
| Glow | 35% | The ordinary evening level |
| Shimmer | 45 to 60% | Carols and gatherings. The whole tree flickers gently together, like candlelight |
| **Full** | **100%** | **Only after Santa on Christmas Eve, until Christmas morning** |

The most it reaches on any other night is 70%, for two minutes at New Year's midnight.

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the tree does |
|---|---|---|
| Sunset | Walt and Ada light the tree | Slow fade up to a glow |
| 6:00 PM | The carolers practice by the tree | Gentle shimmer, a little brighter |
| 7:00 PM | Carolers head home, the square is quiet | Steady glow |
| 9:00 PM | Walt turns the tree down for the night | Turned down |
| 11:00 PM | The watch light | One small light until morning |

## Weekend nights (Friday and Saturday)

The whole village comes out to the square.

| Story time | Scene | What the tree does |
|---|---|---|
| Sunset | Walt and Ada light the tree | Slow fade up to a glow |
| 6:00 PM | The square fills up: sleigh rides, snowmen | Brighter steady glow |
| 7:00 PM | The village carol sing | Shimmer, the brightest an ordinary night gets (55%) |
| 8:30 PM | The crowd thins out | Steady glow |
| 10:30 PM | Walt turns the tree down, late | Turned down |
| 12:00 AM | The watch light | One small light until morning |

## Christmas Eve

Fits the village's Christmas Eve in `VILLAGE_STORY.md`: church, everyone home, early bedtime, the hush, Santa.
The church's story sets the service at 5:30 to 6:30 PM, and the finale times come from the midnight timetable there (the church bell and the tree share 12:04:35 AM).

| Story time | Scene | What the tree does |
|---|---|---|
| Sunset | Walt and Ada light the tree as always | Glow |
| 5:30 PM | Everybody is at church. The tree waits alone in the empty square | Turned down |
| 6:35 PM | Walking home, the village stops for one last carol | Shimmer |
| 7:30 PM | Early bedtime. Walt turns it down, and Ada looks back at it twice | Turned down |
| 9:30 PM | The hush | Way down low: the watch light only |
| 12:00 AM | **Santa's visit begins** (about 5 minutes, building by building) | Stays low |
| 12:04:35 AM | **He was here.** The church bell rings once | Swells to full over 25 seconds, shimmering |
| 12:05:05 AM | Goodnight. Every other building settles to a soft glow | Steady at full, all night |

## Christmas Day

| Story time | Scene | What the tree does |
|---|---|---|
| 6:00 AM | The village wakes to the shining tree. Children run out to find their bulbs | Still at full |
| 9:30 AM | Daylight | Settles to a glow |
| 5:00 PM | Dusk. Nobody needs to light it today | A soft Christmas shimmer (60%) |
| 9:00 PM | Walt turns the tree down | Turned down |
| 11:00 PM | The watch light | One small light until morning |

## New Year's Eve (Dec 31)

| Story time | Scene | What the tree does |
|---|---|---|
| Sunset | Walt and Ada light the tree | Glow |
| 6:00 PM | The carolers sing the old year out | Gentle shimmer |
| 7:00 PM | Everyone is at parties, the square is quiet | Steady glow |
| 11:30 PM | The village gathers in the square | Brighter glow |
| 11:55 PM | The countdown | Quickening shimmer |
| 12:00 AM | **Happy New Year!** | Lively shimmer at 70% for two minutes: bright, but not Christmas bright |
| 12:02 AM | Everyone says goodnight | Glow |
| 12:45 AM | Walt turns the tree down | Turned down |
| 1:30 AM | The watch light | One small light until morning |

The midnight scene fires at the same minute as the Victorian's, so the village lights up together.

## Ties to the rest of the village

- The tree and the Victorian's turret lamp come on together at sunset: the lamp in the tower and the tree in
  the square open the evening.
- On weeknights the tree's watch light outlasts the turret lamp (out at midnight), so the village is never
  completely dark in season.
- The carolers and the sleigh are figurines without lights of their own; the tree's shimmer is their scene.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Not a stop. It is the finale.

**What the lights do:** Hush: turned down low. Finale: swells to full brightness and shimmers, then stays bright all night.

**What the bedtime story says about it:**

- During the hush the tree is turned way down low.
- After Santa leaves: "the town tree... there it goes. That's how the village knows he came. The tree only shines like that one night a year."

**Other things the village story already says about this building:**

- So the tree must never be at full brightness on any other night of the season. Ordinary nights stay well below it.

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

**How this story builds on it:**

- The tree turning itself up is the village's own legend (the rule of the tree, above), which is why
  "the tree only shines like that one night a year".
- Part 11 of the bedtime story says so: "Nobody turns it up. Not even Walt, and he's the one who looks after
  it. It just knows."

**How full is full:** stories normally run with the board's master level at about a third. The finale scenes
are marked `santa: true`, which lifts the master level to full, so the tree after Santa is about three times
brighter than its segment level alone could make it. That holds until 9:30 AM on Christmas morning. The
percentages in the levels table are of the ordinary master level, so the real gap is bigger than it reads.

**Not built yet:** the visit as one shared route. Until it is, the finale times here are copied from the
midnight timetable and have to move by hand if the route or a part's length changes.

## When the tree is built

Colton is building the lights one building at a time (2026-11-30). When he gets to the tree he will bring
better photos, measurements (the light hole and the space inside) and the lighting specs. That is when the
pixel count, the LED type (warm white wanted) and the single `tree` segment in `village.yaml` stop being
placeholders, and when the levels above get tuned on the bench.

## Ideas, not decided

- The tree may also hold the story's shared audio (opening, hush, finale, music loop).
- An Advent build: the tree a touch brighter each Sunday of December. It would need a small addition to
  `season.py` (date ranges inside a story), so it is left out for now.

## Decisions (Colton, 2026-11-30)

1. **The keepers:** Walt and Ada Pruitt, the couple figurine beside the tree. They planted it and light it
   every dusk.
2. **The bulbs:** one for every child in the village.
3. **Never dark:** a single small watch light overnight, which is also the lost / idle look.
4. **Levels:** ordinary nights top out at 55% and New Year's midnight at 70%. Tune on the bench.
5. **Christmas morning:** the tree stays at full until 9:30 AM, so the children wake up to it, then never again.
6. **Christmas Day evening:** a soft shimmer at 60%.
7. **Bedtime story:** the "nobody turns it up" line is in part 11.
