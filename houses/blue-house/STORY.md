# The blue house: story

**Agreed with Colton 2026-11-30** (see "Decisions" at the bottom). `story.yaml` is the same story as timed
scenes, and `python scripts/season.py blue-house` loads the whole season onto the board (preview any night with
`python scripts/show.py story blue-house --dry-run --date 12-24`). The rooms and pixel counts are proposed from
one photo and are not measured yet. Brightness and colors are guesses until the bench test.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), another on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's Eve
have their own.

## What it looks like

Blue and white clapboard house with a mansard roof. A square tower stands in the middle of the front, with the
front door and its porch at the bottom, one window above the door and a dormer in the tower's cap. To the right
of the tower is a bay window with a gable window above it. A lower mansard wing runs off to the left. One
chimney stands at the back right.

## Who lives here

The Marlowes, the youngest family in the village. This is their first Christmas in the blue house, and their
first Christmas with a baby.

- **Ben Marlowe**, a bookkeeper who rides the evening train home, which is why the hall lamp is lit for him at
  dusk. He has never built anything in his life. Every evening in December he slips up to the little workshop at
  the top of the tower to build a cradle, because June has outgrown her basket, and Clara is not supposed to
  know. Otis Birdwell, the woodcarver at the cottage, is teaching him, and carved the headboard himself. That is
  why it takes Ben the whole month.
- **Clara Marlowe**, who plays the piano in the bay window after supper. She knows about the cradle.
- **June**, the baby, born in June. She keeps her own hours, so the nursery lamp comes back on in the small
  hours when every other house is dark.

They are the couple walking arm in arm in front of the house. On weekends they are the neighbors who visit the
Whitlocks next door.

## Rooms

Proposed from the photo. Segment names are the WLED segments in `village.yaml` (placeholder pixel counts,
11 pixels in all).

| Room (segment) | Pixels (guess) | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `parlor` (ground right) | 3 | The bay window: piano and fireplace | The biggest glass on the house. Fireplace look when the fire is lit, a steady lamp when Clara plays. |
| `hall` (ground center) | 1 | Front door glass and the transom over it, under the porch | The hall lamp. First light at dusk, and the one light left on when the family is out. |
| `kitchen` (ground left wing) | 2 | Kitchen | The left wing's windows are not visible in the photo. If it has none, this room goes away. |
| `bedroom` (upstairs right) | 2 | Ben and Clara's room | The gable window over the bay. |
| `nursery` (tower, second floor) | 1 | June's room | The window over the front door. The nightlight lives here, and it is what the house shows when no story is playing. |
| `attic` (tower dormer) | 1 | Ben's workshop | The highest window. Lit late on weeknights while the cradle is being built. |
| `chimney` | 1 | A pixel aimed up the hollow chimney | A faint fire glow when the parlor fire is lit, never more than low. Bright only in Santa's visit. |

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Clara starts supper and lights the hall lamp for Ben | Kitchen warm, hall lamp low |
| 5:40 PM | Ben is home and lights the parlor fire | Hall lamp up, parlor fire, chimney glow |
| 6:00 PM | Supper in the kitchen | Hall lamp turned down |
| 6:45 PM | Clara plays the piano, Ben washes up | Parlor steady lamp, kitchen dim |
| 7:15 PM | June's bath and bedtime | Kitchen dark, nursery lamp |
| 7:45 PM | June asleep | Nursery nightlight, parlor fire |
| 8:15 PM | Ben slips up to the workshop, Clara reads by the fire | Attic lamp, parlor fire lower, hall dark |
| 9:30 PM | Clara banks the fire and goes up | Parlor fades out, chimney down to embers, bedroom lamp |
| 10:00 PM | Clara asleep | Bedroom dark |
| 10:30 PM | Ben puts down his tools | Attic dark, chimney dark |
| 12:30 AM | June wakes and Clara rocks her | Nursery lamp, low |
| 12:50 AM | Back to sleep | Nursery nightlight for the rest of the night |

## Weekend nights (Friday and Saturday)

The Marlowes go next door. The Victorian's weekend story has the neighbors over from 7:00 to 11:00 PM, so the
blue house empties just before 7 and fills again just after 11.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Clara starts supper and lights the hall lamp | Kitchen warm, hall lamp low |
| 5:40 PM | Ben is home, an early supper | Hall lamp up, parlor fire, chimney glow |
| 6:30 PM | Getting ready, June bundled up | Kitchen dark, bedroom and nursery lamps |
| 6:55 PM | Off to the Whitlocks | Everything dark except the hall lamp, chimney embers |
| 11:05 PM | Home again through the snow | Hall lamp up, nursery lamp, chimney dark |
| 11:20 PM | June asleep in a minute, parents go up | Nursery nightlight, hall dark, bedroom lamp |
| 11:50 PM | Everyone asleep | Only the nightlight |

## Christmas Eve

Fits the village's Christmas Eve in `VILLAGE_STORY.md`: church, home, early bed, the hush, then Santa. The
village's service runs 5:30 to 6:30 PM (set by the church's story).

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Hall lamp lit, dressing for church, June in her Christmas bonnet | Hall lamp low, bedroom and nursery lamps |
| 5:20 PM | Everyone at the church service (5:30 to 6:30) | Only the hall lamp, low |
| 6:45 PM | Home through the snow, fire lit, a late supper | Hall lamp, kitchen warm, parlor fire, chimney glow |
| 7:35 PM | June's first stocking is hung, Clara plays one carol | Parlor bright, kitchen dark |
| 8:15 PM | June to bed | Nursery lamp, parlor fire |
| 8:30 PM | June asleep. Ben ties the bow on the cradle | Nursery nightlight, attic lamp |
| 9:00 PM | The cradle is carried down and set by the tree | Attic dark, parlor steady lamp |
| 9:15 PM | Early to bed: "there goes the blue house" | Parlor and hall fade out. Only the nightlight and chimney embers |
| 10:40 PM | The hush | Nightlight and embers out. Not a light in the house |
| 12:02:05 AM | **Santa**, quick as a wink down the chimney | Chimney flashes bright |
| 12:02:08 AM | His bag opens in the parlor | Parlor red, chimney gold |
| 12:02:13 AM | Tiptoe to the front door, he leaves something there | Parlor gold, hall gold |
| 12:02:19 AM | Up the chimney | Parlor dark, chimney flares |
| 12:02:23 AM | Gone, and the baby never woke | Dark again, except the hall lamp very low (something is by the door) |
| 12:05:05 AM | Goodnight | Soft glow: parlor low, nightlight, chimney embers, hall lamp very low |
| 2:00 AM | June wakes, the first in the village to see what Santa left | Nursery lamp, low |
| 2:25 AM | Back to sleep | Nightlight. The soft glow stays all night |

## Christmas Day

| Story time | Scene | What the windows show |
|---|---|---|
| 6:30 AM | June wakes everyone, as usual | Nursery and bedroom lamps |
| 6:45 AM | Down to the tree, and what is that by the door? | Hall lamp, parlor bright, chimney glow |
| 8:00 AM | Christmas breakfast | Kitchen warm, hall dark |
| 9:30 AM | Daylight | Everything fades out |
| 3:50 PM | Off to Christmas dinner at the Whitlocks (their guests arrive at 4:00) | Hall lamp only |
| 8:00 PM | Home, June fast asleep on Ben's shoulder | Hall lamp up, nursery lamp |
| 8:15 PM | June in her new cradle, a last fire for two | Nightlight, parlor fire, chimney glow |
| 9:30 PM | Parents go up | Parlor fades, chimney embers, bedroom lamp |
| 10:00 PM | Everyone asleep | Only the nightlight |

## New Year's Eve (Dec 31)

New parents trying to stay up until midnight.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Supper started, hall lamp lit | Kitchen warm, hall lamp low |
| 5:40 PM | Ben is home, fire lit | Hall lamp, parlor fire, chimney glow |
| 6:45 PM | Piano and singing, June claps along | Parlor bright, kitchen dark |
| 7:30 PM | June to bed | Nursery lamp |
| 7:50 PM | June asleep. Her parents mean to see midnight this year | Nightlight, parlor fire |
| 10:30 PM | They fall asleep by the fire | Parlor fire burns low, chimney embers |
| 11:55 PM | June wakes them just in time | Nursery lamp, fire back up |
| 12:00 AM | **Happy New Year!** All three at the tower window | Every window blazes for two minutes, with the Victorian (the chimney stays low) |
| 12:02 AM | One more look at the fireworks | Nursery lamp, parlor fire low |
| 12:20 AM | Everyone asleep | Only the nightlight |

## Ties to the rest of the village

- **The Whitlocks (Victorian):** the Marlowes are the neighbors who visit on weekend nights, and their guests
  on Christmas Day. The times match the Victorian's story.
- **The Birdwells (cottage):** Otis, the village's woodcarver, is teaching Ben and carved the cradle's
  headboard. Ben is a beginner, not a second woodworker.
- **The church:** the house is down to its hall lamp during the Christmas Eve service.
- **Bedtime order on Christmas Eve:** the cottage goes dark first, then the blue house at 9:15 PM. The
  cottage's story needs to go dark before that.
- **The hush:** from 10:40 PM (the village hush, set by the church) on Christmas Eve the house is completely dark, the nightlight too.
- **New Year's midnight** fires at the same minute as the Victorian's.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 4 of 9. A quick one.

**What the lights do:** A quick glow, in and out.

**Chimney light (Colton, 2026-11-30; the chimney is hollow):** One chimney light. A quick flash down and up: he is fast here. Like every chimney light it stays low or
moderate all month (a faint fire glow when a fire is lit) and goes really bright only during Santa's visit.

**What the bedtime story says about it:**

- Santa is getting fast by now: in and out.
- He left something by the door there too, "but I'm not telling you what". What it is has deliberately not been decided; this house's story can answer it (or keep the secret).

**Other things the village story already says about this building:**

- Goes dark right after the cottage at bedtime on Christmas Eve ("There goes the blue house").

**What this house's story adds (Colton, 2026-11-30):**

- Why he is fast here: there is a baby asleep upstairs, and Santa does not wake babies.
- The quick glow is in the `parlor`, and the `hall` lamp is left on very low afterward, because what he left
  is by the door.
- What he left: a little red sled with "June" painted on it, too long for the chimney. The bedtime story can
  keep saying "I'm not telling you what"; the answer is here for whoever asks.

The visit is written as scenes marked `santa: true` in `story.yaml`, at this house's slot in the midnight
timetable in `VILLAGE_STORY.md` (12:02:05 to 12:02:25 AM). The old flash sweep is no longer added here.

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## Decisions (Colton, 2026-11-30)

1. **Who lives here:** the Marlowes. Ben, Clara and baby June, on their first Christmas in the house. Ben is a
   bookkeeper and a beginner at woodwork, building a cradle for June with lessons from Otis Birdwell at the
   cottage. Otis stays the village's only woodworker.
2. **Rooms:** the seven in the table, until the house is measured.
3. **What Santa left by the door:** a red sled for June, too long for the chimney. The bedtime story keeps the
   secret.
4. **Night feeding:** 12:30 AM on weeknights, none on weekends, 2:00 AM on Christmas Eve.
5. **Weekends:** the Marlowes visit the Whitlocks, and the blue house waits with its hall lamp from 6:55 to
   11:05 PM. They are also the Whitlocks' Christmas Day guests.
6. **Christmas Eve:** the service is 5:30 to 6:30 PM (from the church's story), and the blue house goes dark
   at 9:15 PM, after the cottage at 9:00.
7. **When no story is playing** (just powered up, daytime, lost): June's one-pixel nightlight in the tower
   window.

## Open

- Colton is building the lights one building at a time. When he gets to the blue house he will bring better
  photos (the left side and the back too), measurements and the lighting specs. That is when the rooms and
  pixel counts are finalized, including whether the left wing has windows (the `kitchen` is a guess until
  then), and the story's scenes are adjusted to the real rooms.

## Timers

`python scripts/season.py blue-house --dry-run` (2026-11-30): 59 of 64 timers, 141 of 250 presets, catch-up
every 60 minutes.
