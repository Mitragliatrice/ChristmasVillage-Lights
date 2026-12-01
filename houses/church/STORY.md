# The church: story

**Draft, 2026-11-30, merged as a starting point (Colton, 2026-11-30). The "Questions for Colton" at the
bottom are not answered yet: until they are, everything they cover is a marked placeholder.** Colton is
building the lights one building at a time. When he gets to the church he will bring better photos,
measurements and the lighting specs, and the zones, pixel counts and this story get finalized then. `story.yaml` is
the same story as timed scenes, and `python scripts/season.py church` loads the whole season onto the board
(preview any night with `python scripts/show.py story church --dry-run --date 12-24`). The pixel count and
zones are proposed from a photo, not measured. Brightness and colors are guesses until the bench test.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One story repeats on weeknights (Sunday to
Thursday), another on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's
Eve have their own. The schedule uses 56 of the board's 64 timers and still rejoins the story every hour
after a reboot.

## What it looks like

Tan brick church with a brown snow-covered roof. On the front: an arched door with a stained glass window on
each side, and a round stained glass window in the gable above. Behind the gable a tall, three-level bell
tower rises to a steeple, with one open arch on each level. The school is next to it, and the carolers stand
on the snow in front. No chimney.

## Who is here

- **Mr. Finch, the sexton.** The oldest man in the village. He climbs the tower every evening at sunset,
  rings the bell and lights the lantern in the belfry, so anyone still out on the road can find the village.
  He is the first one in and the last one out, and he keeps one candle burning in the church all night.
- **The Reverend and his wife.** He writes his sermon in the empty church in the early evening. She leads the
  choir.
- **The choir, who are also the village carolers** (the figures in front of the church). They practice here
  on weeknights and go caroling round the village on Friday and Saturday.
- **Everybody, on Christmas Eve.** Even the farmer. The schoolchildren give their Christmas pageant here,
  led by their teacher, Miss Bell.

## Zones

The church is one open room inside (PLAN.md), so these are four aiming zones on one board, not baffled
rooms. The stained glass is painted in color, so the pixels stay warm white and the glass makes the color.

| Zone (WLED segment) | Pixels (placeholder) | What it is | Notes for lighting |
|---|---|---|---|
| `nave` | 0-2 | The two stained glass windows by the door, plus any side windows | The main glow. The vigil candle is one pixel here (pixel 0), and it is what the church shows when no story is playing. |
| `rose` | 3 | The round stained glass window in the gable | An accent for when the church is full. It shares the room with the nave, so it will pick up some nave light anyway. |
| `tower` | 4-5 | The two lower tower arches | The stairs. Lit only while Mr. Finch is climbing. |
| `belfry` | 6 | The top tower arch | The bell and the lantern. Lit at sunset every night; the church's part in the hush and the finale. |

**No chimney light:** the church has no chimney. The steeple is hollow (Colton, 2026-11-30), so the tower
and belfry lights can shine up through it.

## Weeknights (Sunday to Thursday)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Mr. Finch climbs the tower, rings the evening bell and lights the lantern | Tower stairs and belfry, warm lamp; the vigil candle |
| 5:30 PM | Finch is back down, the doors are open | Stairs dark, windows dim |
| 6:30 PM | The Reverend works on his sermon | Windows candle flicker, low |
| 7:00 PM | Choir practice | Windows and the round window warm and full |
| 8:15 PM | The choir goes home | Both dim |
| 8:45 PM | Finch sweeps up and snuffs the candles | Low candle flicker, round window dark |
| 9:15 PM | Doors locked | Only the vigil candle (one pixel) |
| 10:00 PM | The lantern is turned low | Belfry low |
| 11:30 PM | The lantern burns out | Belfry dark; the vigil candle stays all night |

## Weekend nights (Friday and Saturday)

Caroling night. The carolers meet at the church, sing their way round the village and come back for cocoa.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Evening bell, the lantern is lit | Tower stairs and belfry; the vigil candle |
| 5:30 PM | Finch is back down, the doors are open | Stairs dark, windows dim |
| 6:30 PM | The carolers gather and warm up | Windows and round window warm |
| 7:15 PM | The carolers set off round the village | Both dim: the church waits for them |
| 8:45 PM | They come back for cocoa | Both bright |
| 9:45 PM | One last carol by candlelight | Candle flicker |
| 10:30 PM | Everyone home, Finch tidies up | Windows dim, round window dark |
| 11:00 PM | Doors locked | Only the vigil candle; belfry low |
| 12:30 AM | The lantern burns out | Belfry dark; the vigil candle stays |

## Christmas Eve

The one night the whole village is in this building. The service is early so the children can get to bed.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset (about 5:05 PM) | The bell calls the whole village to church | Tower, belfry, windows and round window all lit |
| 5:30 PM | The service begins with the children's Christmas pageant, led by Miss Bell the schoolteacher. Every pew is full | Windows and round window at their brightest all season |
| 6:15 PM | The last carol, by candlelight | Slow fade to full candle flicker |
| 6:30 PM | The doors open and everyone walks home through the snow | Warm and steady |
| 7:00 PM | The church is empty | Dim |
| 7:45 PM | Finch snuffs the candles | Low candle, round window dark |
| 8:30 PM | Doors locked | Only the vigil candle; belfry lantern |
| 10:30 PM | Finch carries the vigil flame up the tower, so it can be seen from the sky | Windows dark, a low light on the stairs |
| 10:40 PM | **The hush** | Only the belfry, low. Nothing else until Santa. |
| 12:00 AM | **Santa's visit** (village-wide, see below) | The church is not a stop; the belfry stays low |
| 12:04:35 AM | The bell rings, just once, very soft | Belfry swells to full |
| 12:05:05 AM | Goodnight | Belfry settles, windows and round window dim: the soft Christmas glow, all night |

The last two scenes are the church's part of the finale, on the village's midnight timetable in
`VILLAGE_STORY.md`: "He was here" at 12:04:35 AM and the goodnight glow at 12:05:05 AM. The bell scene is
marked `santa: true`, so it runs at full brightness and the church no longer gets the old flash sweep.

## Christmas Day

| Story time | Scene | What the windows show |
|---|---|---|
| 7:00 AM | Finch rings in Christmas morning | Tower and belfry full; last night's glow still in the windows |
| 7:10 AM | Finch comes down for breakfast | Stairs dark, belfry moderate |
| 9:30 AM | Christmas morning service | Windows and round window bright |
| 10:45 AM | Service over, daylight | Everything fades out |
| 4:45 PM | Dusk, the lantern is lit | Belfry lantern, windows dim |
| 6:00 PM | A quiet evening, people stop in to light a candle | Low candle flicker |
| 8:00 PM | Doors locked | Only the vigil candle |
| 10:00 PM | The lantern is turned low | Belfry low |
| 11:00 PM | The lantern burns out | Belfry dark |

## New Year's Eve (Dec 31)

A watch night service, and the bell rings in the New Year.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Evening bell, the lantern is lit | Tower stairs and belfry; the vigil candle |
| 5:30 PM | Finch is back down, the doors are open | Windows dim |
| 10:30 PM | The doors open for the watch night service | Windows and round window warm |
| 11:00 PM | Watch night, by candlelight | Full candle flicker |
| 11:55 PM | Finch climbs to the bell | Stairs lit, belfry full |
| 12:00 AM | **The bell rings in the New Year**, and the school bell next door answers | Everything blazes for two minutes, the same minute as the Victorian and the school |
| 12:02 AM | The last hymn | Windows warm, belfry lamp |
| 12:30 AM | Everyone walks home | Windows dim |
| 1:00 AM | Doors locked | Only the vigil candle; belfry low |
| 1:30 AM | The lantern burns out | Belfry dark |

## Ties to the rest of the village

- **The Victorian.** The belfry lantern and the Whitlocks' turret lamp are both lit at sunset, two lights
  answering each other across the village. The belfry goes out before the turret every night (11:30 PM
  against midnight, 12:30 AM against 1:30 AM), so the turret is still the last lamp out. The vigil candle is
  a one-pixel nightlight, like the children's.
- **The service time sets every house's Christmas Eve.** Proposed: bell at sunset, service 5:30 to 6:30 PM,
  everyone walking home at 6:30. Houses should be dim from sunset to 6:30 and warm up after. The Victorian's
  draft has a feast at 6:00 and carols at 7:00, so its feast would move to about 6:45.
- **Christmas morning.** The Victorian goes to daylight at 9:30 AM, which is when the Christmas service
  starts: the family has left for church.
- **The school** (its draft story, PR #15). The village children, led by Miss Bell, give their Christmas
  pageant here at the start of the Christmas Eve service (5:30 PM). On New Year's Eve the school bell rings
  at midnight along with the church bell.
- **The carolers** pass every house between 7:15 and 8:45 PM on Fridays and Saturdays, if a house wants to
  react.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Not a stop. It opens and closes the story.

**What the lights do:** Opening: stained glass glowing and the bell tower lit while the houses are dim. Hush: only the bell tower, low. Finale: the bell tower brightens.

**What the bedtime story says about it:**

- On Christmas Eve nearly everybody is at the church, "squeezed into the pews, singing the last carol". Even the farmer came.
- Then the doors open and everyone walks home through the snow.
- During the hush the bell tower is one of only three lights left in the village (with the Victorian's turret lamp and the town tree).
- When Santa leaves, the church bell rings "just once, very soft".

**Other things the village story already says about this building:**

- Every other building's Christmas Eve depends on this one: houses are dim during the service and warm up after it.

**How this story builds on it:**

- The "last carol" is sung by candlelight (6:15 PM), then the doors open (6:30 PM).
- The light in the bell tower during the hush is the church's vigil flame. Mr. Finch carries it up the tower
  on Christmas Eve so it can be seen from the sky, the same way the eldest Whitlock leaves a lamp in the
  turret.
- Nobody rings the bell at the end. Mr. Finch is asleep. It rings by itself, once.

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## Ideas, not decided

- A bell on the hour is an idea for the later village voice sound module.
- With one pixel per tower level, the lantern could visibly climb the tower (bottom, middle, top) at sunset.
  That needs three one-pixel tower segments instead of two.

## Questions for Colton

Not answered yet (as of 2026-11-30). Each has a suggested answer, which is what the draft above already does
as a placeholder. Questions 1 to 4 are settled by the photos and measurements when the church is built.

1. **Zones.** Four zones, 7 pixels: door-level stained glass (3), round gable window (1), lower tower arches
   (2), top arch (1). Suggested: yes, and confirm when the church is measured.
2. **Side and back windows.** The photo only shows the front. Are there stained glass windows down the
   sides? Suggested: if so they join the `nave` zone, with a pixel or two more.
3. **The tower.** Is it hollow all the way up, open to the main room, with all three arches open? Suggested:
   one pixel per arch if so. If only the lower part is reachable, the belfry light aims up from below.
4. **Chimney.** I see none on the church, so no chimney light. Right?
5. **The people.** Mr. Finch the sexton, the Reverend and his wife (no names yet), and the choir being the
   caroler figures. Keep, rename or change?
6. **The vigil candle.** One pixel in the church stays lit all night, every night, and is the fallback look.
   Suggested: yes. The other choice is a fully dark church after the lantern goes out.
7. **Christmas Eve service time.** Bell at sunset, service 5:30 to 6:30 PM. Suggested: yes. Every other
   building's Christmas Eve keys off this, so it is the one to settle first.
8. **The bell at the end.** It rings by itself while Mr. Finch sleeps. Suggested: yes; it could instead be
   Finch, who then becomes a second grown-up who knows (the stationmaster is "the only one still awake").
9. **Weekends as caroling night.** Suggested: yes.
10. **Lantern out time.** 11:30 PM weeknights and 12:30 AM weekends, so the Victorian's turret stays the
    last lamp out. Suggested: yes.
