# The general store and post office: story

**Draft 1 (2026-11-30), not yet agreed with Colton.** Only the "Santa's visit" section is agreed. The names,
hours and zones here are proposals; the numbered questions at the bottom are what Colton needs to answer.
`story.yaml` is the same story as timed scenes, and `python scripts/season.py general-store` loads the whole
season onto the board (preview any night with
`python scripts/show.py story general-store --dry-run --date 12-24`). Change both files together.

**Merged as a draft (Colton, 2026-11-30: "merge when ready").** The open questions at the bottom are still
open, and everything they touch is a placeholder. Colton builds the lights one building at a time. When he
gets to this one he will bring better photos, measurements and the lighting specs, and the zones, pixel
counts and brightness levels here get finalized then.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), a busier one on Friday and Saturday nights, and Christmas Eve, Christmas Day and New Year's Eve have
their own. The whole season uses 47 of the board's 64 timers with hourly catch-up.

## What it looks like

Green clapboard store with a sign reading "Post Office  General Store  Post Office". The tall gabled part on
the left has two big shop windows with the shop door between them, and two arched windows above. A long roof
slopes down to the right over a lower wing with its own door and one small window. A barber pole stands
between the two doors.

## Who lives and works here

**Hattie and Amos Calloway.** They live in the rooms over the shop.

- **Hattie** keeps the store. She knows what everyone in the village is buying for everyone else and has
  never once let it slip. She leaves **one lamp burning in the shop window all night, every night**, so that
  anyone with a late letter can find the mail slot.
- **Amos** is the postmaster, and the village barber too: the barber chair sits in the corner of the post
  office, which is why the pole stands by that door ("a shave and a stamp"). All December he keeps a separate
  bag for the letters to Santa, and sorts it himself by one lamp after the window closes.
- **The potbelly stove** in the middle of the store is where the village sits to warm up, and on Saturday
  nights, to play checkers. Its glow is the faint light up the chimney.

## Rooms

Proposed from the photo. Pixel counts are placeholders until the building is measured. Segment names are the
WLED segments in `village.yaml`.

![Proposed light zones](zones.jpg)

| Room (segment) | Pixels | What it is | Notes for lighting |
|---|---|---|---|
| `store` | 0-3 | The shop floor: two big shop windows and the shop door | The biggest, most visible windows. Bright when busy. After closing it drops to one pixel: Hattie's window lamp, which is also what the building shows when no story is playing. |
| `post_office` | 4-5 | The low right wing: post office counter and barber chair | Its own door and the small window. Needs a baffle from the store so it can close on its own. |
| `upstairs` | 6-7 | The Calloways' rooms | The two arched windows. Lit only after the shop shuts. |
| `chimney` | 8 | One pixel shining up the chimney | Faint stove flicker while a fire is lit, off overnight. Bright only during Santa's visit (village rule). No chimney shows in the photo: see question 2. |

## Weeknights (Sunday to Thursday)

Shopkeepers' hours: closed at 7, in bed before 10, up before everyone else.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The lamps are lit, the shop is busy | Store and post office warm, a faint stove glow up the chimney |
| 6:00 PM | The post office window closes. Amos sorts the letters to Santa | Post office drops to one lamp |
| 6:45 PM | The Santa letters are bagged | Post office dark |
| 7:00 PM | Closing time. Hattie counts the till | Store dims |
| 7:15 PM | Shop shut, supper upstairs | Store down to the one window lamp; upstairs warm |
| 8:15 PM | Amos reads the paper aloud | Upstairs lamp |
| 9:30 PM | A candle to bed | Upstairs candle |
| 9:45 PM | Asleep, stove banked | Upstairs and chimney dark. The window lamp stays lit all night |

## Weekend nights (Friday and Saturday)

The whole village comes to town. The shop stays open two hours later and the barber chair is busy.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The busiest evenings of the week | Store bright, post office warm, stove glow |
| 6:00 PM | Mail window closes, haircuts before Sunday | Post office bright |
| 7:30 PM | Last shave. Amos sorts the letters to Santa | Post office drops to one lamp |
| 8:00 PM | Checkers by the stove, shoppers thin out | Post office dark, store warm, stove glow a little stronger |
| 9:00 PM | Closing time. Hattie counts a heavy till | Store dims |
| 9:15 PM | Shop shut, a late supper | Window lamp; upstairs warm |
| 10:15 PM | Feet up by the lamp | Upstairs lamp |
| 11:00 PM | A candle to bed | Upstairs candle |
| 11:15 PM | Asleep | Upstairs and chimney dark, window lamp stays |

## Christmas Eve

The busiest day of the year. The church service runs from 5:30 to 6:30 PM and the hush begins at 10:40 PM
(`houses/church/STORY.md`). Amos goes to church; Hattie keeps the shop open through the service for anyone who
forgot something. The rush comes when church lets out, and so do the last few letters to Santa, pressed into
Amos's hand on the church steps.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The busiest day of the year | Store and post office bright, stove glow |
| 5:30 PM | Amos locks the post office and walks to church, Hattie minds a quiet shop | Post office dark, store turned down |
| 6:30 PM | Church lets out, last-minute shoppers pour in. Amos stamps the very last letters to Santa | Store bright, post office one lamp |
| 7:15 PM | The Santa bag is sealed | Post office dark |
| 8:30 PM | The last shopper leaves | Store dims |
| 8:45 PM | Shop shut, supper upstairs, one small present wrapped | Window lamp; upstairs warm |
| 9:30 PM | A candle to bed | Upstairs candle |
| 10:00 PM | Asleep. The stove is let go cold for Santa | Upstairs and chimney dark |
| 10:30 PM | Hattie puts out the window lamp, the one night of the year she does. Santa doesn't need help finding the mail | Building completely dark, ten minutes before the hush |
| 12:03:49 AM | **Santa is in the post office**, checking for letters he missed | Store glows soft gold; post office and chimney red |
| 12:03:53 to 12:03:59 AM | The twinkle. "Nope. Got them all." | Post office and chimney flick green, red, green |
| 12:04:02 AM | Up the chimney | Windows dark, the chimney flares bright |
| 12:04:05 AM | Gone | Building dark |
| 12:05:05 AM | Goodnight | Store and post office in a soft glow until morning |

## Christmas Day

The one day of the year the shop is shut, and the one night the rooms over it are full. Hattie and Amos host
Christmas dinner for the village's single folks: **Silas Tuttle** from the farm, **Elias Pike** from the
station, **Mr. Finch** from the church and **Mr. Gimble** the toymaker (Colton, 2026-11-30). The Whitlocks host the
families. Hattie knows every gift in the village, so her table is where the secrets finally come out.

| Story time | Scene | What the windows show |
|---|---|---|
| 7:00 AM | The one morning they sleep in | Upstairs warm, stove glow |
| 7:30 AM | Amos finds a thank-you note from Santa in the mail slot | Post office lamp |
| 8:00 AM | Christmas breakfast upstairs | Post office dark |
| 9:30 AM | Daylight | Everything fades out |
| 4:00 PM | Window lamp lit, Hattie is cooking for six | Window lamp; upstairs warm, stove glow |
| 5:00 PM | Silas, Elias, Mr. Finch and Mr. Gimble come in through the shop and up the stairs | Store dim, upstairs bright |
| 5:30 PM | Christmas dinner by candlelight | Upstairs full candle; store back to the window lamp |
| 7:00 PM | The secrets come out: Hattie finally tells who bought what for whom | Upstairs bright, stove glow a little stronger |
| 8:30 PM | The guests head home through the shop | Store dim, upstairs warm |
| 8:45 PM | Just the two of them, and the dishes | Window lamp; upstairs lamp |
| 9:30 PM | A candle to bed | Upstairs candle |
| 10:00 PM | Asleep. The shop opens again in the morning | Window lamp only |

## New Year's Eve (Dec 31)

A short day. They try to stay awake, and come down to the shop door at midnight.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | A short day at the shop | Store and post office warm, stove glow |
| 6:00 PM | Early closing, both sides | Post office dark, store dims |
| 6:15 PM | Supper upstairs | Window lamp; upstairs warm |
| 9:00 PM | Trying to stay awake | Upstairs lamp |
| 11:55 PM | Down to the shop door to hear the church bell | Store warm |
| 12:00 AM | **Happy New Year!** | Every window blazes for two minutes, in step with the Victorian (the chimney stays low) |
| 12:02 AM | Waving to the neighbors from the boardwalk | Store warm, upstairs lamp |
| 12:20 AM | A candle to bed | Window lamp; upstairs candle |
| 12:40 AM | Asleep in the new year | Window lamp only |

## Ties to the rest of the village

- **The window lamp** is the one light in the village that is on all night, every night, except during the
  hush on Christmas Eve.
- **The letters to Santa** pass through Amos's hands every evening. Other buildings' stories can send their
  children here with a letter.
- **The morning deliveries.** At 5:55 AM Nell Birdwell from the cottage carries in the bread she baked before
  dawn (the cottage's story, PR #13), and Silas Tuttle's milk cans arrive from the farm (the farm's story,
  PR #11). This building has no morning scene for it: Hattie's window lamp is still burning, which is how
  they find the door in the dark.
- **Christmas dinner** for the village's single folks is here, above the store: Silas Tuttle (farm), Elias
  Pike (train station), Mr. Finch (church) and Mr. Gimble (toy shoppe). Their own buildings should be quiet from about
  5:00 to 8:30 PM on Christmas Day. The Whitlocks host the families.
- **New Year's midnight** fires at the same minute as the Victorian's.
- **The chimney** follows the village rule: a faint stove flicker all month, bright only in Santa's scenes.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 8 of 9. Third of the three quick stops.

**What the lights do:** A quick glow with a red and green twinkle.

**Chimney light (Colton, 2026-11-30; the chimney is hollow):** One chimney light. A quick red and green flare. Like every chimney light it stays low or
moderate all month (a faint fire glow when a fire is lit) and goes really bright only during Santa's visit.

**What the bedtime story says about it:**

- It is also the post office, where the village kids mailed their letters to Santa.
- Santa checks that he didn't miss any letters. "Nope. Got them all."

**Other things the village story already says about this building:**

- Stays open late on Christmas Eve for last-minute shoppers, like the toy shoppe, then closes before the hush.

**As scripted in `story.yaml` (scenes marked `santa: true`, built on the shared rules from PR #17):**

- The store's slot is 12:03:49 to 12:04:05 AM, right after the school (12:03:25) and the library (12:03:38).
- The red and green twinkle is in `post_office`, where the letters were, with `store` glowing soft gold beside
  it. The chimney twinkles red and green with it, then flares as he leaves.
- Proposed, not agreed: Santa leaves a thank-you note for Amos in the mail slot; Amos finds it on Christmas
  morning.
- The building is fully dark from 10:30 PM, so it sits inside the hush (10:40 PM at the church).

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## Open questions

Each has a suggested answer; "yes to all" keeps the draft as written.

1. **The zones.** Store (two big windows and the shop door), post office (right door and small window),
   upstairs (two arched windows), chimney. Suggested: yes. Are there windows on the sides or back that should
   belong to a zone?
2. **The chimney.** The village story gives this building one chimney light, but no chimney shows in the
   photo. Is there one on the back slope? Suggested: if there is none, drop the `chimney` zone here and take
   the general store off the chimney list in `VILLAGE_STORY.md`.
3. **Who is here.** Hattie and Amos Calloway, living upstairs; Amos is postmaster and barber. Suggested: keep,
   or give me your names.
4. **Hours.** Weeknights: post office closes 6:00, store 7:00, asleep 9:45. Friday and Saturday: store open
   until 9:00, asleep 11:15. Suggested: keep.
5. **Christmas Eve.** Fitted to the church draft: service 5:30 to 6:30 PM, store open until 8:30 PM, dark by
   10:30 PM (the hush is 10:40). Suggested: keep.
6. **The window lamp.** One pixel in the shop window on all night, every night but Christmas Eve, and as the
   powered-up look. Suggested: keep. The other choice is a fully dark building overnight.
7. **Christmas dinner.** Answered (Colton, 2026-11-30): the Calloways host the village's single folks above
   the store; they do not go to the Whitlocks'.
8. **Santa's thank-you note** in the mail slot on Christmas morning, and the twinkle sitting in the post
   office side. Suggested: keep both, and add a line to the bedtime story when the visit is built.
