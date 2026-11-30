# The toy shoppe: story

**Draft for Colton, 2026-11-30.** Only the "Santa's visit" section is agreed (2026-11-29). Everything else here
is a proposal, with the questions at the bottom. `story.yaml` is the same story as timed scenes, and
`python scripts/season.py toy-shoppe` loads the whole season onto the board (preview any night with
`python scripts/show.py story toy-shoppe --dry-run --date 12-24`). The zones and pixel counts are guesses until
the building is measured, and brightness and colors are guesses until the bench test. When the story changes,
change both files.

The season runs from Nov 25 to Jan 6. One story repeats on weeknights (Sunday to Thursday), a later one on
weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's Eve have their own. The
board uses 51 of its 64 timers, with hourly catch-up.

## What it looks like

A blue one-story shop under a steep snowy roof, with a big red brick chimney, a bay display window on the left
of the front, a "Toy Shoppe" sign over brown double doors, and a yellow-shuttered window on the right side.

## Who lives and works here

**Mr. Pennywhistle, the toymaker.** He has kept the shop longer than anyone in the village can remember, and he
lives in the back room behind it: a workbench, a cot, and an iron stove whose pipe runs up the big red chimney.
He sells toys in the front all day and builds them in the back all evening.

Two things about him that the village does not know:

- **He is one of Santa's oldest friends.** Every Christmas Eve Santa lands on the roof by the big red chimney
  and the two of them get to work (the agreed part, below).
- **His toys are not quite ordinary.** Every night at eight o'clock on the dot, while his back is turned at the
  bench, the toys in the display window wake up for one minute. A faint twinkle of color in the bay window, and
  then they hold still again. It is a small taste, all month, of what happens on Christmas Eve.

## Rooms

Proposed zones (WLED segments in `village.yaml`). Nothing is measured yet, so the pixel counts are placeholders.

| Room (segment) | Pixels | What it is | Notes for lighting |
|---|---|---|---|
| `display` | 0-2 | The bay display window | The face of the shop and the most visible window. Bright in store hours, a soft lamp after closing, one pixel as a nightlight overnight. The toys' eight o'clock minute happens here. |
| `shop` | 3-4 | The shop floor | Shows through the double doors and the right side window. Lit only while the shop is open. |
| `workshop` | 5 | The toymaker's back room | Workbench, cot and stove. Lit in the evening while he works. Needs a baffle from the front, or it just glows out the back, which is fine. |
| `chimney` | 6 | One pixel up the big red chimney | The stove's glow: low or moderate all month, never more. Really bright only during Santa's visit, when color pours out of it. |

## Store hours

| Night | Open until |
|---|---|
| Sunday to Thursday | 6:00 PM |
| Friday and Saturday | 7:30 PM |
| Christmas Eve | 8:30 PM, with a break for the church service |
| Christmas Day | Closed |
| New Year's Eve | 7:00 PM |

The shop is already open when the lamps come on at sunset.

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The shop lamps are lit. Open | Display window bright, shop warm, a lamp in the back, a low stove glow in the chimney |
| 6:00 PM | Closing time, he sweeps up | Shop dims, display window drops to a soft lamp |
| 6:15 PM | Closed. Supper by the stove | Shop dark, candle flicker in the back, chimney glows a little more |
| 7:00 PM | Back to the bench | Back room bright |
| 8:00 PM | **The toys wake up** | Faint colored twinkle in the display window for one minute |
| 8:01 PM | They hold still again | Display window back to the soft lamp |
| 9:30 PM | He puts down his tools | Back room low |
| 9:45 PM | The toymaker goes to bed | Back room dark |
| 10:30 PM | The stove burns out | Chimney dark. One pixel left in the display window as a nightlight, all night |

## Weekend nights (Friday and Saturday)

Families come after supper, so the shop stays open late, and he makes up the lost bench time afterward.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Open late tonight | Display and shop bright, stove stoked |
| 7:30 PM | The last family leaves | Shop dims, display window soft |
| 7:45 PM | Closed. A late supper | Shop dark, candle in the back |
| 8:00 PM | **The toys wake up** | One minute of faint color in the display window |
| 8:30 PM | A long night at the bench | Back room bright |
| 11:00 PM | He puts down his tools | Back room low |
| 11:15 PM | Bed | Back room dark |
| 12:00 AM | The stove burns out | Chimney dark, window nightlight |

## Christmas Eve

The busiest day of the year, and the one night the toymaker does not go to bed.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The busiest day of the year | Everything bright, stove stoked |
| 5:20 PM | "Back after the carols." He walks to the church with everyone else (the service is 5:30 to 6:30) | Shop very dim, back room dark, display window soft |
| 6:30 PM | Open again for the last-minute shoppers walking home | Everything bright |
| 8:30 PM | The last customer. The door is locked | Shop dark, display window soft |
| 8:45 PM | He clears the bench and lays out tools for two | Back room bright |
| 9:30 PM | He lets the stove go out, the one night of the year he does | Chimney fades to dark, back room low |
| 10:00 PM | Lamp out. He waits in the dark | Back room dark, window nightlight |
| 10:30 PM | Ready for the hush (it begins at 10:40) | The shop is completely dark, nightlight too |
| 12:00 AM | **Santa's visit** (below) | Dark, then the brightest minute of the year, then a soft glow |
| After | A soft Christmas glow | Display window and shop in soft red-gold all night, a low glow in the chimney |

The eight o'clock minute does not happen tonight. The toys are saving it.

The village-wide visit is not built yet, so `story.yaml` carries a stand-in on whole minutes (Santa lands at
12:02, the magic at 12:03, up the chimney at 12:04, the glow from 12:05) plus the real second-by-second shape
in `santa_visit` for when it is built. The old flash sweep still runs at midnight.

## Christmas Day

| Story time | Scene | What the windows show |
|---|---|---|
| 6:00 AM | Closed. The toymaker sleeps in while the houses wake up | Only the soft glow in the display window |
| 8:30 AM | He wakes at last and lights the stove | Back room lamp, chimney glow |
| 9:30 AM | Daylight | Everything fades out |
| 4:45 PM | Dusk. Closed. He has gone out to Christmas dinner | Display window soft, nothing else |
| 8:00 PM | **The toys left in the window have a party** | Two minutes of color, a little brighter than usual |
| 8:30 PM | Home again, a fire in the stove | Candle in the back, chimney glow |
| 9:30 PM | An early night. He has earned it | Back room dark |
| 10:30 PM | The stove burns out | Window nightlight |

## New Year's Eve (Dec 31)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Party hats and noisemakers in the window | Everything bright |
| 7:00 PM | Sold out of noisemakers. Closing time | Shop dims, then dark; display window soft |
| 7:15 PM | Supper by the stove | Candle in the back |
| 8:00 PM | **The toys wake up** | One minute of faint color |
| 8:30 PM | He starts on next Christmas already | Back room bright |
| 11:55 PM | He comes to the shop door for the countdown | Shop warm |
| 12:00 AM | **Happy New Year!** | Shop and back room blaze for two minutes, the toys twinkle along (same minute as the Victorian) |
| 12:02 AM | Back inside | Shop dark, display soft, back room low |
| 12:30 AM | Bed | Back room dark |
| 1:00 AM | The stove burns out | Window nightlight |

## Ties to the rest of the village

- The display window is never fully dark in the season except during the Christmas Eve hush. Its nightlight is
  also what the board shows when no story is playing.
- The chimney is the tell. All month it shows only a low stove glow, and it goes dark on Christmas Eve at 9:30
  because Santa is coming down it. So when it lights at midnight, it means something.
- Color belongs to Santa's visit. The only color on other nights is the toys' faint minute at eight, kept dim
  so it reads as a hint and does not spend the magic early.
- On Christmas Eve he is at the church with everyone else. The service is 5:30 to 6:30 PM and the hush begins
  at 10:40 PM (proposed in the church's story); the shop is dark ten minutes before that.
- The cottage's draft story has Walter Birdwell carving toys for the shop. Not written into this story yet;
  it fits if Colton keeps it there.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 5 of 9. The showpiece of the whole visit.

**What the lights do:** Every color, pulsing and sparkling, building to the brightest point of the show, then settling to a soft glow. Colton: "I want it to look like magic is happening. Colors, pulsing, the whole shebang." It is the only building that goes bright.

**Chimney light (Colton, 2026-11-30; the chimney is hollow):** One chimney light in the big red chimney. Color pours out of it while the magic is happening inside, the brightest chimney of the night. Like every chimney light it stays low or
moderate all month (a faint fire glow when a fire is lit) and goes really bright only during Santa's visit.

**What the bedtime story says about it:**

- Santa does not leave presents here. This is where he stops for help.
- The toymaker is one of Santa's oldest friends. Every Christmas Eve Santa lands on the roof by the big red chimney and the two of them get to work.
- The colors are real Christmas magic working: wheels going on trains, bows tying themselves, paint drying in one second flat.
- Santa's bag was half empty when he went in and is full again when he leaves, "enough for every kid in the world".

**Other things the village story already says about this building:**

- Stays open late on Christmas Eve for last-minute shoppers, then closes before the hush.

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

### The visit, second by second (proposed)

About 60 seconds, `santa_visit` in `story.yaml`. It starts from a completely dark shop.

| Seconds | What happens | What the lights do |
|---|---|---|
| 0 | Santa lands by the big red chimney | The chimney lights red and gold. Nothing else |
| 5 | Down he goes. His bag opens in the workshop | Back room red and gold |
| 12 | The two of them get to work | Back room starts pulsing through colors, the chimney follows |
| 22 | The magic spills into the shop | Shop pulses, the toys in the window start to twinkle |
| 32 | Wheels on trains, bows tying themselves | Fast colored sparkle everywhere, the board at full brightness |
| 44 | Every color there is | Racing rainbow in every window, color pouring out of the chimney. The brightest moment of the show |
| 52 | The bag is full | Everything swells to bright gold-white |
| 56 | Up the chimney | Windows drop to a soft glow, the chimney flares |
| 60 | He is gone | Soft red-gold glow in the windows, a low glow in the chimney, all night |

### Proposed additions to the bedtime story (not yet in `VILLAGE_STORY.md`)

- Part 2, as the village goes to bed: "At the toy shoppe, old Mr. Pennywhistle does a funny thing. He lets his
  stove go out. On the coldest night of the year! I wonder why."
- Part 8, first line: "Remember the cold stove? Here's why."

## Open questions for Colton

Suggested answers are what the draft already does.

1. **The toymaker.** Is "Mr. Pennywhistle", living alone in the back room, right? *Suggested: yes.*
2. **Zones.** Four zones: display window, shop floor, back workshop, chimney (about 7 pixels). Does the
   building have a back or left side window that a back room could show through? *Suggested: keep four; if
   there is no window for it, the workshop simply glows out the back.*
3. **Store hours.** 6:00 PM weeknights, 7:30 PM Friday and Saturday, 8:30 PM Christmas Eve, closed Christmas
   Day. *Suggested: keep.*
4. **The toys' minute at 8:00 PM.** A faint colored twinkle in the display window every night, as something
   for the kids to watch for. Or save every bit of color for Santa? *Suggested: keep it, dim.*
5. **Overnight.** One pixel in the display window stays on all night, all season (and is the fallback look).
   *Suggested: yes. The alternative is fully dark after the stove burns out.*
6. **Christmas Eve.** He closes for the church service (5:30 to 6:30 PM), reopens from 6:30 until 8:30, and
   the shop is fully dark by 10:30, before the hush at 10:40. *Suggested: keep.*
7. **The stove going out.** Add the two lines above to the bedtime story? *Suggested: yes.*

## Notes for the build

- "The brightest point of the show" needs the whole board at full brightness for those seconds. Scenes cannot
  change board brightness today, so the stand-in runs at the normal level; the visit build needs that
  (`master: 255` in `santa_visit`).
- Seven RGBW pixels at full color can ask for more than the placeholder 500 mA limit. Set it when the charger
  is chosen.
- The magic looks use the WLED effects Colorloop, Rainbow and Colortwinkles (names and ids checked against the
  16.0.1 source). How they read on three pixels behind ceramic is a bench-test question.
