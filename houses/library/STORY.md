# The library: story

**Agreed with Colton 2026-11-30** (see "Decisions" at the bottom). `story.yaml` is the same story as timed scenes
(preview any night with `python scripts/show.py story library --dry-run --date 12-24`). The building is not
measured: the rooms and pixel counts below are proposed from a photo.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), a later one on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's
Eve have their own.

**Still to come:** Colton is building the lights one building at a time. When he gets to the library he will
bring better photos, measurements and the lighting specs, and the rooms and pixel counts below get finalized
then. Until then they are placeholders proposed from one photo.

## What it looks like

Maroon brick building with four white columns, grey steps and "Library" in gold letters. A gold quill feather
sits on a white plaque in the gable. Double brown doors under a fan window, a big latticed window above the
doors, one small window either side between the columns, and small windows high on the side walls. No chimney
shows in the photo. (Colton's first list called it a bank; there is no bank.)

## Who lives or works here

- **Miss Pennyfeather, the librarian.** The gold feather over the door is hers: the village named the place
  for the books and the plaque for her. She lives in two small rooms upstairs, behind the big window. She
  knows what every child in the village is reading, and she has never once gone to sleep on time, because
  there is always one more chapter.
- **The story hour children.** Every evening at half past five she reads aloud in the children's corner.
- **The Book Society.** A handful of grown-ups who meet on Friday and Saturday nights in the reading room and
  never agree about the ending.

What makes this building different from the houses: it is the only place in the village where the lights are
about *closing up*. At closing time she walks the rooms with the day's returned books, and the windows light
and go dark one after another as she shelves her way to the stairs.

## Rooms

Proposed from the photo; nothing is measured. Six pixels. Downstairs is one hall, so it needs two short
baffles to keep the three front windows separate, and a floor shelf under the upstairs rooms.

| Room (segment) | Pixels | Window | Whose / what it is | Notes for lighting |
|---|---|---|---|---|
| `children` | 0 | Small front window, left of the doors | The children's corner: picture books, cushions, story hour | The brightest window at 5:30. On Christmas Eve this is where the new book appears. |
| `desk` | 1 | Fan window over the doors | Miss Pennyfeather's desk lamp, just inside the doors | The "open" sign: full while the library is open, one low pixel after closing until she is asleep. Also the look when no story is playing. |
| `reading` | 2 | Small front window, right of the doors | The reading room: long table, newspapers, the Book Society | Steady warm light, never a flicker (no fire in a library). |
| `upstairs` | 3-5 | Big latticed window over the doors, plus the high side windows | Miss Pennyfeather's rooms | Lamp when she goes up, then a reading candle that gets lower and lower. |

**Two chimney lights (Colton, 2026-11-30, after a closer look: the library has two hollow chimneys).** One
pixel up each, `chimney_down` and `chimney_up`, wired last. They follow the village chimney rule: low or off
all month, bright only for Santa. No ordinary-night fire glow is written yet; add it when the library is built.

## Weeknights (Sunday to Thursday)

The library is open until 7.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Lamplighting, still open | Desk lamp, reading room warm, children's corner dim |
| 5:30 PM | Story hour | Children's corner bright |
| 6:15 PM | The children go home | Children's corner dims |
| 7:00 PM | Closing time. She shelves the picture books | Reading room dims, children's corner lamp |
| 7:20 PM | Then the reading room, turning lamps down behind her | Children's corner dark, reading room lamp |
| 7:40 PM | Stamping the day's cards at the desk | Reading room dark, only the desk lamp |
| 8:00 PM | She goes upstairs | Desk drops to one low pixel, upstairs lamp |
| 9:00 PM | Reading in bed | Upstairs candle |
| 10:30 PM | Just one more chapter | Candle lower |
| 11:15 PM | The book slides off the quilt | Upstairs dark |
| 11:30 PM | The door lamp burns out | Library dark |

## Weekend nights (Friday and Saturday)

The Book Society meets and the library stays open until 9:30.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Lamplighting, still open | Desk lamp, reading room warm, children's corner dim |
| 5:30 PM | A long story hour, two chapters | Children's corner bright |
| 6:45 PM | The children go home | Children's corner dims |
| 7:00 PM | The Book Society arrives | Reading room bright, children's corner dark |
| 9:00 PM | They argue about the ending | Reading room lamp |
| 9:30 PM | Closing time. She shelves the picture books | Reading room dims, children's corner lamp |
| 9:50 PM | Then the reading room, and the Society's teacups | Children's corner dark, reading room lamp |
| 10:10 PM | She goes upstairs | Reading room dark, desk one low pixel, upstairs lamp |
| 11:00 PM | Reading in bed, no work tomorrow | Upstairs candle |
| 12:30 AM | Just one more chapter | Candle lower |
| 1:00 AM | Asleep at last | Library dark |

## Christmas Eve

The library closes at 4 and Miss Pennyfeather goes to the church with everyone else. Every Christmas Eve,
before bed, she makes a gap on the children's shelf exactly one book wide. She has never said why.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Closed early, she is at church | Only the desk lamp, low |
| 6:45 PM | Home from the service | Upstairs lamp |
| 7:45 PM | She makes the gap on the children's shelf | Children's corner lamp, desk lamp |
| 8:15 PM | Lamps out downstairs, up to bed early | Children's corner dark, desk one low pixel, upstairs candle |
| 9:15 PM | No extra chapter tonight | Upstairs dark |
| 10:00 PM | The door lamp goes out | Library fully dark, ready for the hush |
| 12:03:38 AM | **Santa is inside**, his bag opens in the children's corner | Children's corner red |
| 12:03:43 AM | **One new book goes into the gap** | Children's corner gold, a little gold in the fan window |
| 12:03:49 AM | **Gone** | Library dark again |
| 12:05:05 AM | Goodnight: one new book on the shelf | Children's corner, one low pixel, until morning |

The Santa times are the library's share of part 9 in the midnight timetable in `VILLAGE_STORY.md` (12:03:25 to
12:04:05 AM, shared with the school before it and the general store after it).

The church bell calls everyone at sunset and the service runs 5:30 to 6:30 PM (proposed in
`houses/church/STORY.md`), so she is home by 6:45 PM.

## Christmas Day

The library is closed, except for one hour.

| Story time | Scene | What the windows show |
|---|---|---|
| 7:00 AM | Miss Pennyfeather wakes | Upstairs lamp |
| 7:10 AM | She comes down and finds the new book in the gap | Children's corner bright, desk lamp |
| 7:30 AM | She reads it first, in the best chair | Reading room lamp, children's corner dim |
| 9:30 AM | Daylight | Everything fades out |
| 4:00 PM | The door is unlocked for one hour: come and see which book it is | Children's corner bright, desk lamp, reading room dim |
| 5:15 PM | She locks up and goes to Christmas dinner at the Whitlocks' | Only the desk, one low pixel |
| 8:00 PM | Home again | Upstairs lamp |
| 8:30 PM | In bed with the new book | Upstairs candle |
| 10:30 PM | Asleep | Library dark |

## New Year's Eve (Dec 31)

The Read-In: everyone brings the book they never finished, and the village reads the old year out together.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Lamplighting | Desk lamp, reading room warm, children's corner dim |
| 5:30 PM | The last story hour of the year | Children's corner bright |
| 6:30 PM | A quiet evening before the Read-In | Reading room lamp, children's corner dim |
| 8:00 PM | The Read-In begins | Reading room bright, children's corner lamp, upstairs dim |
| 10:00 PM | The little ones fall asleep on the cushions | Children's corner dims |
| 11:55 PM | Everyone turns to the last page | Reading room lamp |
| 12:00 AM | **Happy New Year!** | Every window blazes for two minutes, the same minute as the Victorian |
| 12:02 AM | They close their books | Reading room warm, children's corner dim |
| 12:30 AM | Everyone goes home, the shelving can wait | Desk one low pixel, upstairs lamp |
| 1:00 AM | One page of something new, then asleep | Library dark |

## Ties to the rest of the village

- The library is dark by 10 PM on Christmas Eve, so it adds nothing to the hush.
- New Year's midnight fires at the same minute as the Victorian's.
- On Christmas Day Miss Pennyfeather is one of the Whitlocks' dinner guests at the Victorian (their guests
  arrive from 4:00 PM; she comes after her open hour, at 5:15 PM). The Victorian's story does not name its
  guests yet.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 7 of 9. Second of the three quick stops.

**What the lights do:** A quick glow.

**What the bedtime story says about it:**

- Santa leaves one new book. There is always exactly one new book on Christmas morning, and nobody knows who put it there.

**Other things the village story already says about this building:**

- The librarian leaves a space on the shelf, just one book wide. She says it's for dusting. (Added to part 9
  of the bedtime story, 2026-11-30.)

**Also agreed (Colton, 2026-11-30):**

- The quick glow starts in the children's corner (`children`), red and gold, because that is where the book
  goes. Afterwards that window keeps one low pixel as the library's soft Christmas glow.
- Miss Pennyfeather leaves a gap on the shelf every Christmas Eve, one book wide.
- Two chimneys (Colton, 2026-11-30). Santa has this building figured out: down one chimney, up the other.
  The first chimney flares gold as he arrives and the second as he leaves (12:03:49 to 12:03:52 AM).

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## Ideas, not decided

- The mystery book could be a running detail: which book it is this year.
- A green-shaded desk lamp: tint the fan window slightly green so the library reads differently from every
  house.

## Decisions (Colton, 2026-11-30)

1. **The librarian:** Miss Pennyfeather, named for the gold feather over the door, living upstairs.
2. **Rooms:** children's corner left, desk lamp in the fan window, reading room right, her rooms upstairs.
   Six pixels until the building is measured.
3. **Hours:** open until 7 on weeknights and 9:30 on Friday and Saturday; her candle out at 11:15 PM and
   1:00 AM.
4. **After closing:** the door lamp stays as one low pixel until she is asleep. It is also the look when no
   story is playing.
5. **Chimney:** two chimney lights. Colton looked again on 2026-11-30 and the library has two hollow chimneys
   (this replaces the earlier "no chimney light").
6. **Christmas Day dinner:** she is one of the Whitlocks' guests at the Victorian.
7. **The gap on the shelf** is part of the story, and its line is in the bedtime story.
8. **Green desk lamp:** try it at the bench test and decide by eye. Until then the desk lamp is plain warm.
9. **Christmas Eve service:** 5:30 to 6:30 PM, as the church's story proposes for the whole village.
