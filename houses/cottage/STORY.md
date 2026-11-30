# The cottage: story

**Agreed with Colton 2026-11-30 (see "Decisions").** `story.yaml` is the same
story as timed scenes, and `python scripts/season.py cottage` loads the whole season onto the board (preview
any night with `python scripts/show.py story cottage --dry-run --date 12-24`). The rooms and pixel counts are
proposed from one photo of the front and are placeholders until the cottage is measured. Brightness and colors
are guesses until the first-house bench test. The "Santa's visit" section was agreed earlier and is unchanged.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), a later one on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's
Eve have their own.

## What it looks like

Cream cottage, one story under a long shingled roof, with a green door, two six-pane windows with green
shutters (one each side of the door), a small window in the door, a slanted wooden cellar door by the front
steps, and two hollow brick chimneys, one at each end of the roof.

## Who lives here

**Otis and Nell Birdwell**, an old couple whose children are grown and gone.

- **Nell** bakes the village's bread. She goes to bed before anyone else and is up at 5 AM, so the cottage
  is the first house dark every night and the first one lit every morning. She keeps apples and preserves in
  the cellar under the slanted door.
- **Otis** is a woodcarver. He keeps the woodpile, lights the parlor fire every evening, and whittles beside
  it. (The toys he carves could go to the toy shoppe: an idea for that building's story, not decided.)

**Why two chimneys matter here.** The left chimney is the parlor hearth. The right one is Nell's cookstove,
which is almost never cold, because there is always bread. That is the chimney Santa picked "once", years ago:
he came down into a kitchen full of rising dough. He doesn't like to talk about it. Ever since, on Christmas
Eve Nell leaves gingerbread on the parlor mantel, so he can follow his nose to the right chimney. (He still
tries the wrong one first. A cold stove on Christmas Eve is the toy shoppe's story, not the cottage's:
Colton, 2026-11-30.)

## Rooms

Proposed from the photo of the front. A baffle between the two rooms keeps them separate.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `parlor` (left of the door) | 0-1 | The front room with the hearth. Otis's chair | Left front window. The small door window sits on this side of the baffle, so it glows with the parlor. This is the "front room" that turns red and gold when Santa is inside. |
| `kitchen` (right of the door) | 2-3 | Nell's kitchen and cookstove | Right front window. A one-pixel lamp here is what the cottage shows when no story is playing. |
| `chimney_parlor` (left chimney) | 4 | The parlor fire | One pixel aimed up the hollow chimney, shielded from the rooms. Faint flicker while the parlor fire is lit. The right chimney for Santa. |
| `chimney_kitchen` (right chimney) | 5 | The cookstove | Same. Faint flicker while the stove is going. The wrong chimney. |

There is no bedroom segment: the bedroom is at the back, and back windows don't get their own light. Bedtime
shows as the parlor fire burning down and going out.

**Chimney rule.** On every night in `story.yaml` a chimney only flickers while its fire is lit, and never
above 90 of 255 (most of the time 35 to 75). The chimneys go bright only in Santa's visit (the scripts cap a
chimney at 120 outside scenes marked `santa: true`).

## Weeknights (Sunday to Thursday)

Early to bed, and up before dawn.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Dusk. Nell starts supper | Kitchen warm, kitchen chimney faint |
| 5:30 PM | Otis brings in wood and lights the parlor fire | Parlor firelight, parlor chimney faint |
| 6:00 PM | Supper at the kitchen table | Kitchen candle, parlor fire lower |
| 6:45 PM | Tomorrow's dough set to rise by the stove | Kitchen dim, kitchen chimney barely glowing |
| 7:00 PM | Whittling and knitting by the fire | Parlor lamp, parlor chimney a little stronger |
| 8:15 PM | Nell checks the dough and turns the lamp down | Kitchen and its chimney dark |
| 8:30 PM | Lamp out, the fire burns down | Parlor low firelight |
| 9:00 PM | Bakers go to bed early | House dark, the first in the village |
| 5:00 AM | Nell lights the stove | Kitchen lamp, kitchen chimney faint |
| 5:20 AM | Bread in the oven | Kitchen warm, kitchen chimney at its strongest (still moderate) |
| 5:55 AM | The bread is out and Nell carries it to the general store | House dark again |

## Weekend nights (Friday and Saturday)

Nell bakes double in the afternoon, so they stay up for checkers and pie and nobody gets up at 5.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The last of the double baking | Kitchen warm, kitchen chimney moderate |
| 5:30 PM | Otis lights the parlor fire | Parlor firelight, parlor chimney faint |
| 6:15 PM | A slow supper | Kitchen candle, parlor fire lower |
| 7:15 PM | Checkers by the fire | Parlor warm and bright, kitchen dim |
| 8:30 PM | Pie, and a rematch | Kitchen warm again |
| 9:00 PM | The stove is banked for the night | Kitchen and its chimney dark, parlor lamp |
| 10:15 PM | Lamp out, the fire burns down | Parlor low firelight |
| 10:45 PM | Late for the Birdwells | House dark |

## Christmas Eve

Fits the village's Christmas Eve in `VILLAGE_STORY.md`. The service runs 5:30 to 6:30 PM, as proposed in
`houses/church/STORY.md`; the church bell calls everyone at sunset.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The last Christmas baking, for the whole village | Kitchen bright, kitchen chimney moderate |
| 5:20 PM | Off to church, one lamp left in the kitchen window | One pixel in the kitchen, chimney barely glowing |
| 6:45 PM | Home through the snow, Otis lights the fire | Parlor firelight, kitchen warm |
| 7:15 PM | Gingerbread on the mantel and a candle in the window | Parlor candle, kitchen dim |
| 8:30 PM | Nell banks the stove and checks the gingerbread on the mantel one more time | Kitchen and its chimney dark |
| 8:45 PM | Candle out, the fire burns down | Parlor low firelight |
| 9:00 PM | "There goes the cottage" | House dark, first in the village, and dark through the hush |
| 12:00:35 AM | **Santa's visit** (below), 40 seconds | Wrong chimney, right chimney, parlor red and gold |
| 12:05:05 AM | Goodnight: a soft Christmas glow for the rest of the night | Parlor low firelight, parlor chimney faint |

## Christmas Day

| Story time | Scene | What the windows show |
|---|---|---|
| 6:30 AM | Nell is up: cinnamon rolls instead of bread | Kitchen warm, kitchen chimney faint |
| 7:00 AM | The plate on the mantel is empty, and something is left beside it | Parlor bright |
| 9:30 AM | Daylight | Everything fades out |
| 4:30 PM | The grandchildren come up from the afternoon train | Both rooms bright, both chimneys glowing: the only night both fires burn all evening |
| 5:30 PM | Christmas dinner, the kitchen table pulled out long | Kitchen full candle, parlor dim |
| 7:00 PM | Otis tells stories by the fire | Parlor firelight, kitchen dim |
| 8:30 PM | Grandchildren asleep on quilts by the fire | One pixel in the parlor, chimney faint |
| 9:30 PM | Everyone asleep | House dark |

## New Year's Eve (Dec 31)

They mean to stay up this year. They don't.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | A New Year's cake in the oven | Kitchen warm |
| 5:30 PM | Otis lights the parlor fire | Parlor firelight |
| 6:00 PM | Supper | Kitchen candle |
| 7:00 PM | "This year we are staying up" | Parlor warm and bright |
| 9:30 PM | Both asleep in their chairs | Parlor low firelight |
| 11:00 PM | The fire burns out on its own | House dark |
| 12:00 AM | **Happy New Year!** The noise wakes them and they run to the windows | Both windows blaze, the same minute as the Victorian |
| 12:02 AM | Nell bangs a pot on the step | Both rooms warm |
| 12:15 AM | Back to bed | House dark. The bread is late on New Year's morning |

## Ties to the rest of the village

- The cottage is the first house dark at night and the first lit in the morning. The Victorian's turret lamp
  is the first light at dusk and the last one out, so between them the village is almost never fully dark.
- Nell's bread goes to the general store before dawn (for that building's story to pick up or ignore).
- The grandchildren arrive by train on Christmas afternoon (same, for the train station).
- New Year's midnight fires at the same minute as the Victorian's.
- Otis is teaching Ben Marlowe at the blue house woodworking, and carved the headboard of the cradle Ben is
  building for baby June (from the blue house's draft story, PR #12; no lights here depend on it).

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 2 of 9. The first house Santa visits.

**What the lights do:** A glow arrives up high, then the front room turns red and gold, then fades.

**Chimney light (Colton, 2026-11-30; the chimney is hollow):** Two chimney lights, one per chimney. The wrong chimney lights first, goes out, then the right one lights. Like every chimney light it stays low or
moderate all month (a faint fire glow when a fire is lit) and goes really bright only during Santa's visit.

**What the bedtime story says about it:**

- It has two chimneys, so Santa has to remember which one. He picked wrong once. He doesn't like to talk about it.
- The room glows because a little light spills out of Santa's bag every time he opens it. This is the first time the story explains the red and gold glow, so every later house inherits it.

**Other things the village story already says about this building:**

- One of the first houses to go dark at bedtime on Christmas Eve ("There goes the cottage").

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

### The cottage's 40 seconds (in `story.yaml`, Christmas Eve)

The cottage's slot in the midnight timetable (`VILLAGE_STORY.md`) is 12:00:35 to 12:01:15 AM. These scenes are
marked `santa: true`: the board runs at full brightness for them, and they are the only scenes where a chimney
goes bright.

| Time | Lights | In the story |
|---|---|---|
| 12:00:35 | Cottage dark | "First house: the little cottage with the green door." |
| 12:00:38 | `chimney_kitchen` snaps to full | He picks the wrong one. Again. |
| 12:00:42 | `chimney_kitchen` out. The kitchen window stays dark | Then he smells the gingerbread, from the other chimney |
| 12:00:47 | `chimney_parlor` rises to full gold | "The glow up high" |
| 12:00:52 | `parlor` turns red, `chimney_parlor` drops back | "See the room glow? That's the magic from his bag." |
| 12:00:58 | `parlor` turns slowly to gold | He finds the gingerbread |
| 12:01:06 | `parlor` fades out, `chimney_parlor` flares white | Up the chimney |
| 12:01:11 | `chimney_parlor` out, cottage dark | "And he's gone." |

## Ideas, not decided

- A line for part 5 of the bedtime story, after "He doesn't like to talk about it": "It was the kitchen
  chimney. There was a lot of bread dough." Not added to `VILLAGE_STORY.md`; Colton's call.
- Otis carves toys for the toy shoppe.

## Decisions (Colton, 2026-11-30)

Colton's answer to all seven draft questions was to follow the suggested answers.

1. **Who lives here:** Otis and Nell Birdwell, the village baker and her woodcarver husband, no children at
   home.
2. **The wrong chimney:** the right chimney (seen from the front) is the kitchen stove and the wrong one; the
   left is the parlor hearth and the right one for Santa. He "picked wrong once" and landed in the bread dough.
3. **The 5 AM bake:** kept. The kitchen lights from 5:00 to 5:55 AM on weeknight mornings. The cost is that
   the board's catch-up after a power blip is every 90 minutes, not 60.
4. **Bedtime:** dark at 9:00 PM on weeknights and Christmas Eve, 10:45 PM on weekends. On Christmas Eve that is
   ahead of the blue house (9:15 PM in its draft).
5. **Rooms:** two rooms (parlor, kitchen) and one light up each chimney.
6. **Church on Christmas Eve:** they leave at 5:20 PM and are home at 6:45 PM, for the 5:30 to 6:30 PM service.
7. **When no story is playing:** one pixel in the kitchen window.

## Open

- **Built later (Colton, 2026-11-30):** he builds the lights one building at a time. When he gets to the
  cottage there will be better photos, measurements and the lighting specs, and the rooms, pixel counts and
  brightness here get finalized then. Until that point they are placeholders.
- The photo shows only the front. If measuring the cottage finds a window on an end wall or the back, it
  joins the room on that side.
