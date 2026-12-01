# The farm: story

**It is a farm house, not a barn** (Colton, 2026-11-30). Silas Tuttle lives in it, and on Christmas Eve Santa
goes down its chimney (Colton chose this on 2026-11-30). The first draft told it as a barn; that was a
misreading of the photo.

`story.yaml` is the same story as timed scenes, and `python scripts/season.py farm` loads the whole season onto
the board (preview any night with `python scripts/show.py story farm --dry-run --date 12-24`). When the story
changes, change both. Zones, pixel counts, brightness and colors are guesses until the farm house is measured.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), another on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's Eve
have their own.

## What it looks like

Red farm house with a white door, a snowy shingle roof, a square hollow chimney on the roof ridge, and an
attached silo with a brown cap and a louvered window near the top. Two small windows on the front, one each
side of the door. Farm animal figures stand in the yard: a rooster, a hen with chicks, two ducks and a pig.
Photo: `photos/front.jpg`. (This description is from one front photo and has already been wrong twice; check
it against the real building.)

## The idea: the farm keeps farm hours

Most of the village stays up in the evening and sleeps in. Two places don't: the cottage, where Nell Birdwell
bakes the village's bread, and the farm. **Nell is the earliest to bed and the earliest to rise** (dark at 9:00
PM, kitchen lit at 5:00 AM). The farm is always a step behind her: Silas's lamp goes out at 9:15 PM, and when
he gets up at 5:15 AM her kitchen window is already lit. At 5:55 the milk and the bread go down to the general
store together. Before dawn, those two are the only lights in the village.

The farm house is lit by one man who is hardly ever in it. His barn is out back, out of sight, and that is
where he is most of the time. So the kitchen window tells you where Silas is: bright when he is in, a low lamp
left burning when he is out with the animals. What only the farm has is light that isn't a person's: the red
glow of the lamp that keeps a box of chicks warm, and moonlight in the silo where the owl lives.

## Who lives or works here

- **Farmer Silas Tuttle.** Lives here alone. He is in the kitchen for supper and a last cup by the stove, and
  out in the barn the rest of the time. He never leaves his cows (except once a year, for the Christmas Eve
  service). On Christmas Eve he leaves hay in the yard for the reindeer. He says he is too old for presents.
- **Buttercup and Clover**, the cows, and **Duke**, the horse who pulls the village sleigh. They live in the
  barn out back, which we never see.
- **The General**, the rooster, who takes his job very seriously, and **Henrietta**, the hen, who is the only
  one he listens to. Her late chicks spend the winter in a box in Silas's mudroom, under a warm red lamp,
  behind the right window.
- **The ducks** and **Hamlet** the pig, out in the yard by day and in the barn at night.
- **The owl** in the top of the silo. Nobody has named the owl. The owl would not like it.

## Rooms

Proposed from the photo, not measured. Six pixels. Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | Whose / what it is | Notes for lighting |
|---|---|---|---|
| `kitchen` (left front window) | 0-1 | Silas's kitchen: the table, the stove, his chair | The main light of the house. Warm white when he is in, a lower amber lamp when he has left it burning and gone out to the barn. Red and gold when Santa is inside. |
| `mudroom` (right front window) | 2-3 | The box of chicks under their warm lamp, by the boots and the milk pails | Red-orange, never white. Overnight it is one pixel, low: the farm's nightlight, and what the house shows when no story is playing. Needs a baffle from `kitchen` (the door sits between the two windows) so the two windows can differ. |
| `silo` (silo window) | 4 | The owl | One pixel up the silo. Dim blue moonlight in the evening. Only works if the silo window lets light through. |
| `chimney` (the chimney) | 5 | The kitchen stove, glowing up the chimney | One pixel shining up the chimney, shielded from below, last in the chain. It follows the village chimney rule: low or moderate all month, really bright only while Santa is at the farm. The chimney is hollow (Colton, 2026-11-30). |

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Silas lights the kitchen lamp and goes out to the barn | Kitchen, low amber lamp |
| 5:30 PM | In from milking with the pail; he turns up the chicks' lamp | Kitchen warm, the chicks' lamp comes on red-orange |
| 6:15 PM | The stove is stoked for supper | Chimney glows, low |
| 6:45 PM | Supper done; out to bed the animals down | Chimney dark, kitchen dim, chicks' lamp down to a nightlight |
| 7:30 PM | The moon is up, the owl wakes | Silo window, faint blue |
| 9:00 PM | In from last rounds (a pat for each cow); one cup by the stove | Kitchen lamp |
| 9:15 PM | Lamp out, a quarter hour after the cottage | Kitchen dark. Only the chicks' lamp and the silo |
| 10:00 PM | The owl flies out to hunt | Silo dark. Only the chicks' lamp, all night |
| 5:15 AM | Silas is up. Nell's kitchen window is already lit | Kitchen lamp, chicks' lamp brighter |
| 5:25 AM | Stove lit, then out to the barn for the morning milking | Kitchen warm, chimney low |
| 5:55 AM | Milk cans carried down to the general store, alongside Nell's bread | Back to just the chicks' lamp |

## Weekend nights (Friday and Saturday)

Sleigh rides. The farmer hitches Duke to the village sleigh and takes people around the village, so the house is
busy early, quiet while they are out, and awake again when they come home.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The lamp is lit; chores start early tonight | Kitchen lamp |
| 5:15 PM | In from a quick milking | Kitchen warm, chicks' lamp |
| 6:00 PM | Sleigh bells and blankets come down from the pegs by the door | Kitchen bright, chimney low |
| 6:30 PM | The sleigh is out giving rides | Kitchen dim, chimney dark, chicks' nightlight |
| 7:30 PM | The owl wakes | Silo faint blue |
| 9:30 PM | The sleigh comes home; Duke gets a rubdown and Silas comes in to warm his hands | Kitchen warm |
| 10:45 PM | In from last rounds | Kitchen lamp |
| 11:00 PM | Lamp out, after the cottage (10:45) | Kitchen dark |
| 11:30 PM | The owl flies out | Silo dark |
| 5:30 AM | Stove lit; the morning milking is a little late. The cows don't know it's the weekend | Kitchen warm, chicks' lamp |
| 5:55 AM | Out to the barn until daylight | Just the chicks' lamp |

## Christmas Eve

Fits the village's Christmas Eve in `VILLAGE_STORY.md`: the church service, everyone home, early bedtime, the
hush, then Santa. The service runs 5:30 to 6:30 PM (proposed in the church's story, PR #9); the church bell
calls everyone at sunset.

| Story time | Scene | What the windows show |
|---|---|---|
| 4:15 PM | In from early chores, so he can go to church | Kitchen warm, chicks' lamp |
| 4:45 PM | The stove is stoked; he puts on his good coat | Kitchen bright, chimney low |
| 5:15 PM | The bell has rung. Silas leaves for church, the one night he leaves his cows | One low lamp in the kitchen window, the rest dim |
| 6:45 PM | Home from church; the stove is stoked | Kitchen warm, chimney low |
| 7:10 PM | Hay set out in the yard for the reindeer; last rounds | Kitchen lamp |
| 7:30 PM | Out in the barn he sits a while with the cows, as he does every Christmas Eve | Kitchen lamp left low |
| 9:10 PM | Lamp out, just after the cottage ("There goes the cottage") | Only the chicks' nightlight |
| 11:00 PM | The hush. The chicks are asleep in a heap and their lamp is shaded | The farm house is completely dark |
| 12:00:00 AM | **Santa lands at the farm first** | The 35 seconds under "Santa's visit" below |
| 12:00:31 AM | Gone. Embers in the stove | Chimney dark, kitchen a low warm flicker |
| 12:05:05 AM | Goodnight, with the rest of the village | A soft Christmas glow that stays all night: kitchen low, chicks' lamp, a faint light in the chimney |

## Christmas Day

Cows need milking on Christmas too. This is the one morning the farm house is lit before Nell's kitchen (she sleeps
in until 6:30 and makes cinnamon rolls).

| Story time | Scene | What the windows show |
|---|---|---|
| 5:30 AM | Christmas morning. The hay in the yard is gone | Kitchen lamp, chicks' lamp |
| 5:45 AM | Stove lit, and there is something on the kitchen table | Kitchen bright, chimney low |
| 7:00 AM | Out to the barn: milking, and an apple for everybody | Kitchen dim |
| 7:45 AM | Daylight | Everything fades out |
| 4:00 PM | In from early chores, so he can go to Christmas dinner | Kitchen warm, chicks' lamp |
| 4:45 PM | Off to Christmas dinner at the Calloways', upstairs over the general store | One low lamp left in the window |
| 7:30 PM | The owl wakes | Silo faint blue |
| 9:30 PM | Home, full of pie; last rounds | Kitchen lamp |
| 9:45 PM | Lamp out | Kitchen dark |
| 10:00 PM | The owl flies out | Only the chicks' lamp |
| 5:15 AM | Back to work: morning milking as usual | As a weeknight morning |

## New Year's Eve (Dec 31)

The farmer says he'll stay up this year. He doesn't.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset to 6:45 PM | Evening chores as on a weeknight | As a weeknight |
| 7:30 PM | The owl wakes | Silo faint blue |
| 8:30 PM | In from last rounds. He sits down by the stove to wait for midnight | Kitchen lamp |
| 9:15 PM | He falls asleep in his chair; the lamp burns low | Kitchen lamp, very low |
| 11:55 PM | Out in the barn the General crows and wakes him just in time | Kitchen lamp up, chicks' lamp up |
| 12:00 AM | **Happy New Year!** He rings the dinner bell on the porch | Kitchen, mudroom and silo blaze for two minutes, with the rest of the village. The chimney stays low (it is only bright on Christmas Eve) |
| 12:02 AM | Settling down after the noise | Kitchen warm, silo back to moonlight |
| 12:20 AM | Lamp out, very late for a farmer | Kitchen dark |
| 12:45 AM | The owl flies out | Only the chicks' lamp |
| 5:30 AM | Stove lit; the morning milking is a little late and very sleepy | Kitchen warm, until 5:55 |

## Ties to the rest of the village

- The Victorian's turret lamp is the first light at dusk; Silas's kitchen lamp is lit at the same sunset. The
  cottage is the first house dark and the first one up; the farm house follows it by a quarter hour both times, and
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

**What the lights do:** The chimney blazes gold, then the kitchen glows red and gold: Santa is inside.

**What the bedtime story says about it:**

- Santa always lands at the farm first: there is plenty of room for the reindeer, and Farmer Tuttle leaves hay
  out in the yard for them.
- He goes down the chimney into Farmer Tuttle's kitchen and leaves something on the kitchen table. Farmer
  Tuttle says he is too old for presents. He is not.
- Out in the yard the animals wake up. The rooster wanted to crow, but the hen told him to hush.
- Back up the chimney. The reindeer get their snack and Santa gets going. The owl in the silo saw it all.

**Other things the village story already says about this building:**

- Earlier that evening the farmer is at the church service, "and he never leaves his cows".

**The stop as scripted** (`story.yaml`, `santa: true` scenes, 12:00:00 to 12:00:35 AM, the farm's slot in the
village timetable). Silas lives here, so Santa goes inside (Colton, 2026-11-30).

| About | Lights | In the story |
|---|---|---|
| 0 s | House dark, then the chimney comes up bright gold | "Santa always lands at the farm first." He is on the roof |
| 7 s | Kitchen window turns Santa red; chimney eases back | "See the chimney? Down he goes, into Farmer Tuttle's kitchen." |
| 14 s | Kitchen turns gold; the mudroom window jumps bright red-orange (the chicks wake in their box) | "The rooster wanted to crow..." |
| 17 s | The mudroom drops straight back down | "...but Henrietta the hen told him to hush." |
| 26 s | Kitchen dark; the chimney flares white | "Back up the chimney." |
| 31 s | Chimney dark, kitchen a low warm flicker (embers in the stove) | The sleigh is on its way to the cottage |

**What this story adds that the bedtime story could use:** the hay is gone on Christmas morning, and Silas
finds what Santa left on the kitchen table at 5:45 AM, before he goes out to milk. What Santa leaves him is
not decided.

## Decisions (Colton, 2026-11-30)

Colton said he was happy with the first draft and its suggested answers; item 0 came later the same day and
the rest is carried over, retold for a farm house.

0. **It is a farm house, Silas lives in it, and Santa goes down the chimney** (Colton, 2026-11-30, after the
   first draft told it as a barn). The barn and the animals are out back, out of sight.
1. **Nell Birdwell at the cottage is the earliest to bed and the earliest to rise**, not the farm. The farm
   house follows her by a quarter hour: dark at 9:15 PM on weeknights, Silas up at 5:15 AM. Christmas
   morning is the one exception (farm 5:30 AM, Nell 6:30).
2. **Two front windows lit separately**: a warm room on the left (now Silas's kitchen), the chicks' red lamp on
   the right (now a box in the mudroom), a baffle between. Colton agreed to the two windows when it was told
   as a barn; what the rooms are is my retelling and still his to change.
3. **The building has a real chimney, and it carries the chimney light** (Colton, 2026-11-30: "It has a chimney";
   what earlier drafts called a cupola is that chimney, and the silo's top is the cap of the attached silo).
   Low all month, bright only when Santa is there.
4. **The names**: Farmer Silas Tuttle, Buttercup and Clover, Duke the horse, the General, Henrietta, Hamlet the
   pig, and an owl nobody has named.
5. **A light every morning before milking**, 5:15 to 5:55 AM.
6. **Weekend sleigh rides** with the village sleigh and horse.
7. **Overnight, and when no story is playing**: the one-pixel red chicks' lamp.
8. **Christmas Eve around the 5:30 to 6:30 PM church service**: chores from 4:15 PM, Silas gone 5:15 to
   6:45, lamp out at 9:10, after the cottage.

## Still to check on the real farm house

Colton is building the lights one building at a time (2026-11-30). When he gets to the farm he will bring
better photos, measurements and the lighting specs, and the zones, pixel counts, brightness and colors here get
finalized then. Until then they are proposals from one front photo. The story assumes yes and no to these:

1. **Does the silo window let light through** (open slots, or thin enough to glow)? If it is solid, that zone
   is dropped and its scenes go to the kitchen. (The chimney is hollow, so its light works.)
2. **Does anything else light up** that the photo doesn't show: windows on the sides or back, an upstairs?
3. **Are the two front windows really one each side of the door**, and is there anything about the building
   that says what its rooms are?

## Timer budget

`season.py farm --dry-run`: 147 of 250 presets, **64 of 64 timers**, catch-up every 90 minutes. The nights are
long (sunset to almost 6 AM), which is what uses the timers; the compiler widened catch-up from 60 to 90
minutes to fit. It is full: one more special date would push catch-up to every 2 hours.
