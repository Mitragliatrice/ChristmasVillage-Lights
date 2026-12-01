# The farm: story

> **Correction from Colton, 2026-11-30: this building is a farm house, not a barn.** The story below was
> written from one photo as if it were a barn (cows in stalls, the farmer living out of sight, Santa never
> going inside). It has not been rewritten yet; Colton has been asked how he wants the farm house told.
> Until then, read "barn" below as a mistake to fix, not a decision.

**Agreed with Colton 2026-11-30** (see "Decisions"). `story.yaml` is the same story as timed scenes, and
`python scripts/season.py farm` loads the whole season onto the board (preview any night with
`python scripts/show.py story farm --dry-run --date 12-24`). When the story changes, change both. Zones, pixel
counts, brightness and colors are guesses until the barn is measured.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), another on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's Eve
have their own.

## What it looks like

Red barn with white double doors, a snowy shingle roof, a square chimney on the roof ridge, and an attached silo with a brown
cap and a louvered window near the top. (Colton, 2026-11-30: the thing on the roof is a chimney, and it is hollow. Earlier drafts called it a cupola.) Two small windows on the front, one each side of the doors. Farm animal
figures stand outside: a rooster, a hen with chicks, two ducks and a pig. Photo: `photos/front.jpg`.

## The idea: the farm keeps farm hours

Most of the village stays up in the evening and sleeps in. Two places don't: the cottage, where Nell Birdwell
bakes the village's bread, and the farm. **Nell is the earliest to bed and the earliest to rise** (dark at 9:00
PM, kitchen lit at 5:00 AM). The farm is always a step behind her: the lantern goes out at 9:15 PM, and when the
farmer crosses the yard at 5:15 AM her kitchen window is already lit. At 5:55 the milk and the bread go down to
the general store together. Before dawn, those two are the only lights in the village.

What only the farm has is light that isn't a person's: the red glow of the lamp that keeps the
chicks warm, and moonlight in the silo where the owl lives.

## Who lives or works here

- **Farmer Silas Tuttle.** Lives in a farmhouse just out of sight behind the pines, so all we ever see of him
  is his lantern crossing the yard. He never leaves his cows (except once a year, for the Christmas Eve
  service). On Christmas Eve he leaves hay by the barn doors for the reindeer.
- **Buttercup and Clover**, the cows, and **Duke**, the horse who pulls the village sleigh. They live in the
  stalls behind the left window.
- **The General**, the rooster, who takes his job very seriously, and **Henrietta**, the hen, who is the only
  one he listens to. Her chicks sleep under a warm red lamp in the corner behind the right window.
- **The ducks** and **Hamlet** the pig, who are shut in with the hens at night.
- **The owl** in the top of the silo. Nobody has named the owl. The owl would not like it.

## Rooms

Proposed from the photo, not measured. Six pixels. Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `stalls` (left front window) | 0-1 | The cows and the horse; where the farmer hangs his lantern | The main light of the barn. Warm white when he is working, a lower amber "lantern" when he is just passing through. |
| `coop` (right front window) | 2-3 | The hens' corner and the chicks' warm lamp | Red-orange, never white. Overnight it is one pixel, low: the farm's nightlight, and what the barn shows when no story is playing. Needs a baffle from `stalls` (the doors sit between the two windows) so the two windows can differ. |
| `silo` (silo window) | 4 | The owl | One pixel up the silo. Dim blue moonlight in the evening. Only works if the silo window lets light through. |
| `chimney` (the chimney) | 5 | The hayloft lantern, glowing up the chimney | One pixel shining up the chimney, shielded from below, last in the chain. It follows the village chimney rule: low or moderate all month, really bright only while Santa is at the farm. The chimney is hollow (Colton, 2026-11-30). |

The white double doors are painted shut, so nothing shows there.

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The farmer crosses the yard with his lantern | Stalls, low amber lantern |
| 5:30 PM | Evening milking; the hens are shut in | Stalls warm, the chicks' lamp comes on red-orange |
| 6:15 PM | Up the ladder to fork down hay | Chimney glows, low |
| 6:45 PM | Chores done, the farmer goes in to supper | Chimney dark, stalls dim, chicks' lamp down to a nightlight |
| 7:30 PM | The moon is up, the owl wakes | Silo window, faint blue |
| 9:00 PM | Last rounds, a pat for each cow | Stalls lantern |
| 9:15 PM | Lantern out, a quarter hour after the cottage | Stalls dark. Only the chicks' lamp and the silo |
| 10:00 PM | The owl flies out to hunt | Silo dark. Only the chicks' lamp, all night |
| 5:15 AM | The farmer crosses the yard. Nell's kitchen window is already lit | Stalls lantern, chicks' lamp brighter |
| 5:25 AM | Morning milking | Stalls warm, chimney low |
| 5:55 AM | Milk cans carried down to the general store, alongside Nell's bread | Back to just the chicks' lamp |

## Weekend nights (Friday and Saturday)

Sleigh rides. The farmer hitches Duke to the village sleigh and takes people around the village, so the barn is
busy early, quiet while they are out, and awake again when they come home.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Chores start early tonight | Stalls lantern |
| 5:15 PM | A quick milking; hens shut in | Stalls warm, chicks' lamp |
| 6:00 PM | Harnessing Duke; bells and blankets come down from the loft | Stalls bright, chimney low |
| 6:30 PM | The sleigh is out giving rides | Stalls dim, chimney dark, chicks' nightlight |
| 7:30 PM | The owl wakes | Silo faint blue |
| 9:30 PM | The sleigh comes home, Duke gets a rubdown | Stalls warm |
| 10:45 PM | Last rounds | Stalls lantern |
| 11:00 PM | Lantern out, after the cottage (10:45) | Stalls dark |
| 11:30 PM | The owl flies out | Silo dark |
| 5:30 AM | Morning milking, a little late. The cows don't know it's the weekend | Stalls warm, chicks' lamp |
| 5:55 AM | In to breakfast | Just the chicks' lamp |

## Christmas Eve

Fits the village's Christmas Eve in `VILLAGE_STORY.md`: the church service, everyone home, early bedtime, the
hush, then Santa. The service runs 5:30 to 6:30 PM (proposed in the church's story, PR #9); the church bell
calls everyone at sunset.

| Story time | Scene | What the windows show |
|---|---|---|
| 4:15 PM | Chores start before dusk, so he can go to church | Stalls warm, chicks' lamp |
| 4:45 PM | Fresh straw and extra oats for everybody | Stalls bright, chimney low |
| 5:15 PM | The bell has rung. The farmer leaves for church, the one night he leaves his cows | One low lantern in the stalls, the rest dim |
| 6:45 PM | Home from church; he forks down hay for the reindeer | Stalls warm, chimney low |
| 7:10 PM | Hay set out by the barn doors; last rounds | Stalls lantern |
| 7:30 PM | He sits a while with the cows, as he does every Christmas Eve | Stalls lantern, low |
| 9:10 PM | Lantern out, just after the cottage ("There goes the cottage") | Only the chicks' nightlight |
| 11:00 PM | The hush. Henrietta tucks the chicks under her wing | The barn is completely dark |
| 12:00:00 AM | **Santa lands at the farm first** | The 35 seconds under "Santa's visit" below |
| 12:00:31 AM | Gone. The animals settle | Chimney dark, stalls a low warm flicker |
| 12:05:05 AM | Goodnight, with the rest of the village | A soft Christmas glow that stays all night: stalls low, chicks' lamp, a faint light in the chimney |

## Christmas Day

Cows need milking on Christmas too. This is the one morning the barn is lit before Nell's kitchen (she sleeps
in until 6:30 and makes cinnamon rolls).

| Story time | Scene | What the windows show |
|---|---|---|
| 5:30 AM | Christmas morning chores. The hay by the doors is gone | Stalls lantern, chicks' lamp |
| 5:45 AM | Milking, and an apple for everybody | Stalls bright, chimney low |
| 7:00 AM | The farmer goes in to his own Christmas | Stalls dim |
| 7:45 AM | Daylight | Everything fades out |
| 4:00 PM | Early chores, so he can go to Christmas dinner | Stalls warm, chicks' lamp |
| 4:45 PM | Off to Christmas dinner at the Calloways', upstairs over the general store | One low lantern for the cows |
| 7:30 PM | The owl wakes | Silo faint blue |
| 9:30 PM | Home, full of pie; last rounds | Stalls lantern |
| 9:45 PM | Lantern out | Stalls dark |
| 10:00 PM | The owl flies out | Only the chicks' lamp |
| 5:15 AM | Back to work: morning milking as usual | As a weeknight morning |

## New Year's Eve (Dec 31)

The farmer says he'll stay up this year. He doesn't.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset to 6:45 PM | Evening chores as on a weeknight | As a weeknight |
| 7:30 PM | The owl wakes | Silo faint blue |
| 8:30 PM | Last rounds. He sits down on a hay bale to wait for midnight | Stalls lantern |
| 9:15 PM | He falls asleep; the lantern burns low | Stalls lantern, very low |
| 11:55 PM | The General wakes him just in time | Stalls lantern up, chicks' lamp up |
| 12:00 AM | **Happy New Year!** He rings the dinner bell | Stalls, coop and silo blaze for two minutes, with the rest of the village. The chimney stays low (it is only bright on Christmas Eve) |
| 12:02 AM | Settling the animals after the noise | Stalls warm, silo back to moonlight |
| 12:20 AM | Lantern out, very late for a farmer | Stalls dark |
| 12:45 AM | The owl flies out | Only the chicks' lamp |
| 5:30 AM | Morning milking, a little late and very sleepy | Stalls warm, until 5:55 |

## Ties to the rest of the village

- The Victorian's turret lamp is the first light at dusk; the barn lantern is lit at the same sunset. The
  cottage is the first house dark and the first one up; the barn follows it by a quarter hour both times, and
  the milk goes to the general store with Nell's bread at 5:55 AM.
- The farmer and Duke pull the village sleigh (the sleigh and horse figure) on weekend nights, the same nights
  the Whitlocks have the neighbors over.
- On Christmas Day Silas has dinner at the Calloways', upstairs over the general store (Colton, 2026-11-30).
  Hattie and Amos host the village's single folks while the Whitlocks host the families. He leaves at 4:45 PM,
  after early chores, and is home at 9:30.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 1 of 9. Santa always lands here first.

**What the lights do:** The barn glows warm, as if the animals have woken up.

**What the bedtime story says about it:**

- Santa always lands at the farm first: there is plenty of room for the reindeer, and the farmer leaves hay out for them.
- The glow in the barn is the animals waking up. The rooster wanted to crow, but the hen told him to hush.
- The reindeer get their snack and Santa gets going.

**Other things the village story already says about this building:**

- Earlier that evening the farmer is at the church service, "and he never leaves his cows".

**The stop as scripted** (`story.yaml`, `santa: true` scenes, 12:00:00 to 12:00:35 AM, the farm's slot in the
village timetable). Santa lands on the roof and never goes inside, so there is no red and gold in the barn:
only the animals.

| About | Lights | In the story |
|---|---|---|
| 0 s | Barn dark, then the chimney comes up bright gold | "Santa always lands at the farm first." He is on the roof |
| 7 s | Stalls come up in a warm flicker; chimney eases back | "See the barn? That's the animals waking up." |
| 14 s | The coop jumps bright red-orange | "The rooster wanted to crow..." |
| 17 s | The coop drops straight back down | "...but the hen told him to hush." |
| 26 s | The chimney flares white | "The reindeer get their snack, and Santa gets going." |
| 31 s | Chimney dark, stalls a low warm flicker | The sleigh is on its way to the cottage |

**What this story adds that the bedtime story could use:** the farmer is Silas Tuttle; the rooster is the
General and the hen is Henrietta; the hay is by the barn doors, and it is gone on Christmas morning.

## Decisions (Colton, 2026-11-30)

Colton said he is happy with the draft and its suggested answers.

1. **Nell Birdwell at the cottage is the earliest to bed and the earliest to rise**, not the farm. The barn
   follows her by a quarter hour: dark at 9:15 PM on weeknights, the farmer in the yard at 5:15 AM. Christmas
   morning is the one exception (barn 5:30 AM, Nell 6:30).
2. **Two front windows lit separately**: cows on the left, the chicks' red lamp on the right, a baffle between.
3. **The building has a real chimney, and it carries the chimney light** (Colton, 2026-11-30: "It has a chimney";
   what earlier drafts called a cupola is that chimney, and the silo's top is the cap of the attached silo).
   Low all month, bright only when Santa is there.
4. **The names**: Farmer Silas Tuttle, Buttercup and Clover, Duke the horse, the General, Henrietta, Hamlet the
   pig, and an owl nobody has named.
5. **A milking light every morning**, 5:15 to 5:55 AM.
6. **Weekend sleigh rides** with the village sleigh and horse.
7. **Overnight, and when no story is playing**: the one-pixel red chicks' lamp.
8. **Christmas Eve around the 5:30 to 6:30 PM church service**: chores from 4:15 PM, the farmer gone 5:15 to
   6:45, lantern out at 9:10, after the cottage.

## Still to check on the real barn

Colton is building the lights one building at a time (2026-11-30). When he gets to the farm he will bring
better photos, measurements and the lighting specs, and the zones, pixel counts, brightness and colors here get
finalized then. Until then they are proposals from one front photo. The story assumes yes and no to these:

1. **Does the silo window let light through** (open slots, or thin enough to glow)? If it is solid, that zone
   is dropped and its scenes go to the stalls. (The chimney is hollow, so its light works.)
2. **Does anything else light up** that the photo doesn't show: windows on the sides or back, an open hayloft
   door?

## Timer budget

`season.py farm --dry-run`: 147 of 250 presets, **64 of 64 timers**, catch-up every 90 minutes. The nights are
long (sunset to almost 6 AM), which is what uses the timers; the compiler widened catch-up from 60 to 90
minutes to fit. It is full: one more special date would push catch-up to every 2 hours.
