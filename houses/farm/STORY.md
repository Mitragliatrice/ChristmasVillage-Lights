# The farm: story

**Draft 2026-11-30, waiting on Colton.** Everything here except "Santa's visit (agreed, keep these)" is a
proposal: see "Questions for Colton" at the bottom. `story.yaml` is the same story as timed scenes, and
`python scripts/season.py farm` loads the whole season onto the board (preview any night with
`python scripts/show.py story farm --dry-run --date 12-24`). When the story changes, change both. Zones, pixel
counts, brightness and colors are guesses until the barn is measured.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), another on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's Eve
have their own.

## What it looks like

Red barn with white double doors, a snowy shingle roof, a cupola with a louvered vent, and a silo with a brown
cap and a louvered window near the top. Two small windows on the front, one each side of the doors. Farm animal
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
| `loft` (cupola) | 4 | The hayloft lantern | One pixel shining up into the cupola, shielded from below. The barn has no chimney, so the cupola takes that job: low or moderate all month, really bright only while Santa is at the farm. Only works if the cupola louvers let light through. |
| `silo` (silo window) | 5 | The owl | One pixel up the silo. Dim blue moonlight in the evening. Only works if the silo window lets light through. |

The white double doors are painted shut, so nothing shows there.

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The farmer crosses the yard with his lantern | Stalls, low amber lantern |
| 5:30 PM | Evening milking; the hens are shut in | Stalls warm, the chicks' lamp comes on red-orange |
| 6:15 PM | Up the ladder to fork down hay | Cupola glows, low |
| 6:45 PM | Chores done, the farmer goes in to supper | Cupola dark, stalls dim, chicks' lamp down to a nightlight |
| 7:30 PM | The moon is up, the owl wakes | Silo window, faint blue |
| 9:00 PM | Last rounds, a pat for each cow | Stalls lantern |
| 9:15 PM | Lantern out, a quarter hour after the cottage | Stalls dark. Only the chicks' lamp and the silo |
| 10:00 PM | The owl flies out to hunt | Silo dark. Only the chicks' lamp, all night |
| 5:15 AM | The farmer crosses the yard. Nell's kitchen window is already lit | Stalls lantern, chicks' lamp brighter |
| 5:25 AM | Morning milking | Stalls warm, cupola low |
| 5:55 AM | Milk cans carried down to the general store, alongside Nell's bread | Back to just the chicks' lamp |

## Weekend nights (Friday and Saturday)

Sleigh rides. The farmer hitches Duke to the village sleigh and takes people around the village, so the barn is
busy early, quiet while they are out, and awake again when they come home.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Chores start early tonight | Stalls lantern |
| 5:15 PM | A quick milking; hens shut in | Stalls warm, chicks' lamp |
| 6:00 PM | Harnessing Duke; bells and blankets come down from the loft | Stalls bright, cupola low |
| 6:30 PM | The sleigh is out giving rides | Stalls dim, cupola dark, chicks' nightlight |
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
| 4:45 PM | Fresh straw and extra oats for everybody | Stalls bright, cupola low |
| 5:15 PM | The bell has rung. The farmer leaves for church, the one night he leaves his cows | One low lantern in the stalls, the rest dim |
| 6:45 PM | Home from church; he forks down hay for the reindeer | Stalls warm, cupola low |
| 7:10 PM | Hay set out by the barn doors; last rounds | Stalls lantern |
| 7:30 PM | He sits a while with the cows, as he does every Christmas Eve | Stalls lantern, low |
| 9:10 PM | Lantern out, just after the cottage ("There goes the cottage") | Only the chicks' nightlight |
| 11:00 PM | The hush. Henrietta tucks the chicks under her wing | The barn is completely dark |
| 12:00 AM | **Santa lands at the farm first** | For now, the village flash. See "Santa's visit" for what it becomes |
| 12:02 AM | The animals are awake. The General wants to crow; Henrietta tells him to hush | Stalls flicker warm, chicks' lamp up |
| 12:15 AM | The reindeer have eaten; the barn settles | A soft Christmas glow that stays all night: stalls low, chicks' lamp, a faint light in the cupola |

## Christmas Day

Cows need milking on Christmas too. This is the one morning the barn is lit before Nell's kitchen (she sleeps
in until 6:30 and makes cinnamon rolls).

| Story time | Scene | What the windows show |
|---|---|---|
| 5:30 AM | Christmas morning chores. The hay by the doors is gone | Stalls lantern, chicks' lamp |
| 5:45 AM | Milking, and an apple for everybody | Stalls bright, cupola low |
| 7:00 AM | The farmer goes in to his own Christmas | Stalls dim |
| 7:45 AM | Daylight | Everything fades out |
| 4:00 PM | Early chores, so he can go to Christmas dinner | Stalls warm, chicks' lamp |
| 4:45 PM | Off to dinner in the village | One low lantern for the cows |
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
| 12:00 AM | **Happy New Year!** He rings the dinner bell | Stalls, coop and silo blaze for two minutes, with the rest of the village. The cupola stays low (it is only bright on Christmas Eve) |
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
- On Christmas Day the farmer goes to dinner in the village, late, after chores. Whose table he sits at is
  open (the Whitlocks' dinner is at 5 PM).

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

**Proposed detail for when the visit is built (not agreed yet):** from the dark of the hush, the cupola comes
up first and bright (Santa is on the roof; the barn has no chimney, so the cupola is its "he's here" light).
The stalls come up in a warm flicker (the cows), then the coop jumps up red-orange and is quickly pulled back
down (the General is told to hush). The cupola flares once as the sleigh leaves, then the barn settles to its
Christmas glow. No red and gold inside: Santa doesn't go into the barn, he only feeds the reindeer.

**What this story adds that the bedtime story could use:** the farmer is Silas Tuttle; the rooster is the
General and the hen is Henrietta; the hay is by the barn doors, and it is gone on Christmas morning.

## Questions for Colton

Each has the answer the draft assumes. A "yes" to all of them means nothing changes.

1. **Do the cupola louvers and the silo window let light through** (open slots, or thin enough to glow)?
   Assumed yes for both. If either is solid, that zone is dropped and its scenes go to the stalls.
2. **Is there anything else that lights up** that the photo doesn't show: windows on the sides or back, an
   open hayloft door? Assumed no: two front windows, the cupola and the silo.
3. **Two separate front windows** (cows on the left, the chicks' red lamp on the right, a baffle between), or
   one barn light? Assumed two.
4. **No chimney on the barn, so the cupola stands in for the chimney light:** low all month, bright only when
   Santa is there. Assumed yes.
5. **The names:** Farmer Silas Tuttle, Buttercup and Clover, Duke the horse, the General, Henrietta, Hamlet the
   pig, and an owl nobody has named. Keep, change or cut.
6. **The 5:15 AM milking light every morning**, a quarter hour after Nell's kitchen. It is a light on in the
   room before dawn. Assumed yes. The alternative is Christmas morning only.
7. **Weekend sleigh rides** with the village sleigh and horse. Assumed yes. The alternative is the same story
   every night.
8. **Barn dark at 9:15 PM on weeknights, just after the cottage**, with only the one-pixel red chicks' lamp left all night (also the
   look when the board is lost or just powered up). Assumed yes.
9. **Christmas Eve around the 5:30 to 6:30 PM church service** (the time proposed in the church's story): chores
   from 4:15 PM, the farmer gone 5:15 to 6:45, lantern out at 9:10, after the cottage. Assumed yes.

## Timer budget

`season.py farm --dry-run`: 143 of 250 presets, **64 of 64 timers**, catch-up every 90 minutes. The nights are
long (sunset to almost 6 AM), which is what uses the timers; the compiler widened catch-up from 60 to 90
minutes to fit. It is full: one more special date would push catch-up to every 2 hours.
