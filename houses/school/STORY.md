# The school: story

**Draft 1 (2026-11-30), merged with Colton's go-ahead. The questions at the bottom are still open, and what they ask about is a placeholder until he answers.** Colton is building the lights one building at a time. When he gets to the school there will be better photos, measurements and the lighting specs, and the zones, pixel counts and this story get finalized then. `story.yaml` is the same
story as timed scenes, and `python scripts/season.py school` loads the whole December season onto the board
(preview any night with `python scripts/show.py story school --dry-run --date 12-23`). Brightness and colors
are guesses until the first-house bench test. Only the "Santa's visit" section was agreed before this draft
(Colton, 2026-11-29).

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), another on weekend nights (Friday and Saturday), and the last day of school, Christmas Eve,
Christmas Day and New Year's Eve have their own.

## What it looks like

Red one-room schoolhouse with white trim, a snowy roof and a red bell cupola with open arches near the front
of the ridge. A small white porch covers the front door on the gable end. Three windows run down the long
side in the photo (the other long side is assumed to match). It has no chimney. It sits beside the church.

![proposed light zones](layout.svg)

## Who works here

Nobody lives here, so this building keeps school hours, not family hours. It is the first building in the
village to go dark most nights.

- **Miss Bell, the schoolteacher.** She rings the bell herself, and yes, she has heard the joke. She boards
  in the village and walks home after she has marked the day's papers and banked the stove.
- **The village children**, the Whitlocks from the brick Victorian among them. This December they are
  rehearsing the Christmas pageant they will give at the church on Christmas Eve.
- **The families**, who come on Friday and Saturday nights to paint scenery and sew costumes. On those nights
  the schoolhouse is the village hall.

## Rooms

It is one room, lit as zones so the light can move through it. Eight pixels, proposed from the photo, not
measured. Segment names are the WLED segments in `village.yaml`.

| Zone (segment) | Pixels | What it is | Notes for lighting |
|---|---|---|---|
| `class` | 0-3 | The pupils' benches: the front and middle windows on both sides | The big light. Warm for lessons, bright for a full house, blue moonlight when the room is empty. |
| `desk` | 4-5 | Miss Bell's desk at the back: the back pair of windows | Her lamp. When only this is lit the other windows glow a little, which is right for one lamp in one room. It is also the "stage" for the run-through. When no story is playing, one pixel here stays on low. |
| `stove` | 6 | The potbelly stove in the middle of the room, aimed low | A fire flicker that colors the whole room orange when the lamps are down. Lit, lower, embers, out. |
| `chimney_bell` | 7 | Shines up into the open bell cupola | The school's version of a chimney light, named so the shared chimney rules apply to it (never above 120 of 255 outside Santa's visit). A low glow for a few minutes when the bell is rung, moderate at New Year, and really bright only for Santa. |

## Weeknights (Sunday to Thursday)

School lets out late in December because of the pageant. (On Sundays it is the carol singers who practice.)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset + 5 min | Lamps lit for the end of pageant rehearsal | Whole room warm, desk lamp, stove burning |
| 5:25 PM | Miss Bell rings the children home | A low glow in the bell cupola; the room dims |
| 5:28 PM | The bell is still | Cupola dark |
| 5:40 PM | Marking papers by the desk lamp | Only the back windows and the stove |
| 6:45 PM | She banks the stove and walks home | Desk dark, stove down to embers |
| 7:30 PM | Embers out | Faint blue moonlight on the empty desks |
| 10:30 PM | The schoolhouse sleeps | Dark |

## Weekend nights (Friday and Saturday)

The schoolhouse is the village hall. Everyone who isn't visiting somewhere else is here getting the pageant
ready.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset + 5 min | Miss Bell lights the lamps and stokes the stove | Room dim, desk lamp, stove burning |
| 6:30 PM | Families arrive to paint scenery and sew costumes | Whole room bright |
| 7:30 PM | The run-through: lamps down, except at the stage end | Front windows dim, back windows bright |
| 8:15 PM | Applause, lamps up, cocoa by the stove | Whole room warm, stove roaring |
| 9:00 PM | Everyone walks home, Miss Bell sweeps up | Room dim, desk lamp |
| 9:30 PM | She locks up | Only the stove's embers |
| 10:15 PM | Embers out | Moonlight |
| 11:30 PM | The schoolhouse sleeps | Dark |

## The last day of school (Dec 23)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset + 5 min | The last rehearsal, in costume | Whole room bright, stove roaring |
| 5:25 PM | School's out! Miss Bell rings and rings | The cupola glows its strongest of the month (still only moderate) |
| 5:30 PM | The children are gone | Cupola dark, room dim |
| 5:45 PM | She writes a Christmas card for every pupil | Desk lamp and stove |
| 8:00 PM | She banks the stove and locks up for the holiday | Embers |
| 8:45 PM | Embers out | Dark, with no moonlight: tomorrow the school stays dark |

## Christmas Eve

| Story time | Scene | What the windows show |
|---|---|---|
| All evening | School is out. The children give their pageant at the church (service 5:30 to 6:30 PM) | Dark |
| 11:30 PM | The hush | Dark |
| 12:03:25 AM | **Santa's visit**, 13 seconds (see below) | Cupola gold, back windows red and gold, cupola flares |
| 12:05:05 AM | Goodnight | A soft glow in the schoolroom for the rest of the night |

## Christmas Day

| Story time | Scene | What the windows show |
|---|---|---|
| Until dusk | Last night's soft glow | Faint, lost in daylight |
| Sunset + 5 min | Miss Bell stops by on her way to Christmas dinner | Desk lamp |
| 5:25 PM | New chalk on her desk! She writes "Merry Christmas" on the board for the children to find | Room dim, desk lamp |
| 5:45 PM | Lamp out, off to dinner | Dark |

## New Year's Eve (Dec 31)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset + 5 min | School is out for the holiday | Dark |
| 11:40 PM | Miss Bell and the older children come to ring in the New Year | Desk lamp, room dim |
| 11:55 PM | Everyone gathers at the bell rope | Room warm, cupola low |
| 12:00 AM | **Happy New Year!** The school bell answers the church bell | Every window blazes for two minutes, the cupola at a moderate glow |
| 12:02 AM | The last echoes | Room warm, cupola dark |
| 12:20 AM | Lamp out, home to bed | Dark |

The midnight scene fires at the same minute as the Victorian's and the church's.

## Christmas break (Dec 26 to Jan 6): not built yet

School should be out. The story format has no way to give a run of dates its own story without spending the
board's timers on every date, so **for now these nights replay the weeknight and weekend stories** (question
1). What it should be, once the season tool can take a date range: each evening at 6:00 Miss Bell stops in for
twenty minutes to feed the stove so the ink doesn't freeze, and the school is dark by 7:00.

## Ties to the rest of the village

- **The Victorian.** The turret lamp is still the first light in the village: the schoolroom lamps come on
  five minutes after sunset. The Whitlock children are rung home at 5:25 and "everyone home" there is 5:30.
- **The library** (its draft). Story hour starts at 5:30, so some children run from the school bell straight
  to Miss Pennyfeather.
- **The church.** The pageant rehearsed here all month is given at the Christmas Eve service, which is why
  the school is dark that night. At New Year the school bell and the church bell ring together.
- **The carolers** (church draft) are out from 7:15 to 8:45 PM on weekend nights, while the hall is full.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 6 of 9. First of three quick stops in a row (school, library, general store).

**What the lights do:** A quick glow.

**What the bedtime story says about it:**

- Santa leaves new chalk for the teacher.

**Other things the village story already says about this building:**

- Dark on Christmas Eve: school is out.

**How this story builds on it (proposed, questions 4 and 5):**

- The teacher has a name, Miss Bell, and she finds the chalk on Christmas Day.
- The school has no chimney, so Santa comes down the bell rope. The quick glow becomes: the cupola lights as
  he arrives, the back windows (`desk`) glow red and gold while he sets the chalk on her desk, the cupola
  flares as he leaves, dark again.
- Its slot in the midnight visit is **12:03:25 to 12:03:38 AM** (the library follows at 12:03:38, the store at
  12:03:49). It is written as `santa: true` scenes in `story.yaml`:

  | Time | Scene | What the lights do |
  |---|---|---|
  | 12:03:25 | Santa at the bell cupola | Cupola lights gold, bright |
  | 12:03:28 | Down the bell rope, his bag opens by the desk | Back windows red, cupola lower |
  | 12:03:31 | New chalk for the teacher | Back windows gold |
  | 12:03:34 | Up the rope, he almost rings the bell | Back windows dark, cupola flares white |
  | 12:03:37 | Gone | Dark by 12:03:38 |
  | 12:05:05 | Goodnight | The soft glow, with the rest of the village |

`VILLAGE_STORY.md` is not changed by this draft. If Colton takes these, its part 9 and the school row change
with it.

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## The board

`python scripts/season.py school --dry-run` (2026-11-30): 54 of 64 timers with hourly catch-up, 91 presets.
The Christmas break as a date range would take about 9 more timers.

## Open questions for Colton (suggested answers in bold)

1. **Christmas break.** Should the school go quiet from Dec 26 to Jan 6 (a twenty-minute visit to feed the
   stove, then dark)? That needs a small addition to the season tool so a run of dates can share one story.
   **Suggested: yes, as a follow-up.** Until then those nights replay the term-time stories.
2. **The zones.** Eight pixels: four for the classroom, two for the desk end, one stove, one up the cupola.
   **Suggested: yes, and confirm when the school is measured.** Things to check on the ceramic: does the other
   long wall have three windows too, is there a window in the back wall, and is the cupola open to the inside
   so a light can shine up it?
3. **A light in the bell cupola**, treated like a chimney light (low when the bell rings, bright only for
   Santa). **Suggested: yes, if the cupola is open to the inside.** If it is not, drop the `chimney_bell` zone and the
   story still works.
4. **The teacher's name: Miss Bell.** **Suggested: keep it.** The kids will remember it.
5. **Santa comes down the bell rope**, and the line for the bedtime story above. **Suggested: yes.**
6. **Lit before the turret?** Rehearsal would look longer if the lamps came on 30 minutes before sunset, but
   then the school, not the Victorian's turret, would be the first light in the village.
   **Suggested: keep the turret first.**
7. **Moonlight.** After Miss Bell goes home the empty room shows a faint blue until 10:30 PM (11:30 on
   weekends). **Suggested: keep it, and judge it on the real house.** The other choice is plain dark from
   7:30 PM.
8. **Christmas morning.** The soft glow after Santa stays on, faintly, until Miss Bell arrives at dusk.
   Turning it off at 8 AM costs about ten timers. **Suggested: leave it.**
