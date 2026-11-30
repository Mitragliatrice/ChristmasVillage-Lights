# The train station: story

**Draft, 2026-11-30. Waiting on Colton's answers to the numbered questions at the bottom.** `story.yaml` is the
same story as timed scenes, and `python scripts/season.py train-station` loads the whole December season onto
the board (preview any night with `python scripts/show.py story train-station --dry-run --date 12-24`).
The station is not measured yet, so the rooms and pixel counts are proposals, and brightness and colors are
guesses until the first-house bench test.

The season runs from Nov 25 to Jan 6 (`village.yaml` `season:`). One timetable repeats on weeknights (Sunday to
Thursday), a busier one on weekend nights (Friday and Saturday), and Christmas Eve, Christmas Day and New Year's
Eve have their own. The compiled season uses 56 of the board's 64 timers, with hourly catch-up.

## What it looks like

Cream station with a red base, green trim, a shingled roof and a dormer. On the front: a door at the left, a bay
window in the middle, two windows to the right. A separate ceramic steam train (engine, tender and cars) sits on
the track in front, and a conductor figure in a blue uniform stands beside it checking his pocket watch.

## Who works here

- **The stationmaster.** He runs the station alone: sells the tickets, works the telegraph, keeps the stove going
  and meets every train with his lantern. He lives in the room under the dormer. He is the last grown-up in the
  village to go to bed every night, because there is always one more train. (Name: question 1.)
- **The conductor** (the figure by the train). He rides in with every train, checks his watch, calls "all
  aboard" and rides out again. He is why the trains are on time.

## The idea: the station runs on its timetable

Every other building follows a family's evening. The station follows the trains. Every train is the same four
beats, so after a night or two you can read it from across the room:

1. **Signal green.** The dormer lamp turns green: a train is due in five minutes.
2. **Train in.** Every window goes bright and the lantern flares: the stationmaster is out on the platform.
3. **Train out.** About eight minutes later the signal goes out and the windows settle.
4. **Quiet.** Stove glow and the ticket office lamp until the next one.

The lantern by the door is lit at sunset and is never put out. It is the village's all-night light on ordinary
nights, and the same lantern Santa finds on Christmas Eve.

## Rooms (proposed, not measured)

Six pixels in four zones. Segment names are the WLED segments in `village.yaml`.

| Room (segment) | Pixels | What it is | Notes for lighting |
|---|---|---|---|
| `waiting` | 0-1 | Waiting room with the stove | The two right-hand front windows. Warm when open, a stove flicker in the quiet hours. |
| `ticket` | 2-3 | Ticket office and telegraph desk | The bay window, the most visible spot. The stationmaster's lamp. |
| `lantern` | 4 | The stationmaster's lantern | One pixel at the door (and the small window left of it). Amber, steady. On all night; also what the station shows when no story is playing. |
| `signal` | 5 | The dormer | His room upstairs, and the signal lamp he keeps in its window: green when a train is due, warm when he goes up to bed. |

The station has no chimney light in this draft (question 4).

## Weeknights (Sunday to Thursday)

Three trains: the 5:40, the 7:10 and the 9:30 night mail.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | The stationmaster lights the lantern | Lantern only, amber |
| 5:20 PM | Ticket window opens, stove lit | Ticket office lamp, waiting room warm |
| 5:35 PM | Signal green: the 5:40 is due | Dormer green |
| 5:40 PM | **The 5:40 pulls in** | Everything bright, lantern flares |
| 5:48 PM | The 5:40 pulls out | Signal out, waiting room dims |
| 7:05 PM | Signal green: the 7:10 is due | Dormer green, waiting room warms |
| 7:10 PM | **The 7:10 pulls in** | Everything bright |
| 7:18 PM | The 7:10 pulls out, the quiet hours | Stove flicker in the waiting room, ticket lamp |
| 9:25 PM | Signal green: the night mail is due | Dormer green |
| 9:30 PM | **The night mail pulls in** | Everything bright |
| 9:38 PM | Last train gone, he does the ledger | Waiting room dark, ticket lamp low |
| 10:15 PM | He locks the ticket office and goes up | Ticket dark, dormer warm |
| 10:45 PM | Stationmaster asleep | Dormer dark. The lantern stays on, low, all night |

## Weekend nights (Friday and Saturday)

Same three trains, a fuller 5:40, and a fourth: the 11:15 bringing people back from an evening in the city.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Lantern lit | Lantern, amber |
| 5:20 PM | Ticket window opens | Ticket lamp, waiting room fully warm |
| 5:35 / 5:40 / 5:52 PM | **The 5:40**, full of weekend visitors, a longer stop | Green, bright, settle |
| 7:05 / 7:10 / 7:18 PM | **The 7:10** | Green, bright, settle |
| 9:25 / 9:30 PM | **The night mail** | Green, bright |
| 9:38 PM | A few people wait by the stove for the late train | Stove flicker, ticket lamp low |
| 11:10 / 11:15 PM | **The 11:15 from the city** | Green, bright |
| 11:23 PM | Last train gone, he banks the stove | Waiting room dark, ticket lamp low |
| 11:45 PM | He locks up and goes up | Dormer warm |
| 12:15 AM | Stationmaster asleep | Lantern only, low |

## Christmas Eve

The Christmas Eve special brings everyone's family home before church. Then the village goes to the service and
the stationmaster doesn't: the last train of the night is held up by snow on the pass, and somebody has to be
there when it comes. That is why he is the only grown-up still awake when Santa arrives.

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Lantern lit, signal already green | Lantern, green dormer, station open and warm |
| 5:15 PM | **The Christmas Eve special pulls in**, just in time for church | Everything bright |
| 5:23 PM | The special pulls out, the village walks to church | Signal out, waiting room dim |
| 5:30 PM | The service (5:30 to 6:30). Everyone is at church but him | Ticket lamp only, low |
| 7:05 / 7:10 / 7:18 PM | The 7:10, nearly empty | Green, a smaller brightening, settle to stove glow |
| 9:30 PM | No night mail. The telegraph says: snow on the pass. He waits | Ticket candle, stove very low |
| 10:35 PM | **The hush** (it begins at 10:40). He turns the lantern down and waits in the dark | Station completely dark |
| 12:00 AM | Santa passes (the old village sweep, until the visit is built) | |
| 12:05 AM | **Santa's last stop.** He tips his cap and leaves the lantern on | Lantern only, brighter than any other night |
| 12:40 AM | The late train comes in at last, quietly | Dormer green, low; waiting room dim. Nothing bright |
| 12:50 AM | The late train is gone | A soft glow in the waiting room and the lantern, until morning |

## Christmas Day

Only two trains: the station rests.

| Story time | Scene | What the windows show |
|---|---|---|
| 7:00 AM | The stationmaster is up, stove lit | Dormer lamp, stove flicker, lantern |
| 9:30 AM | Daylight, no trains this morning | Lantern only, low |
| 4:05 / 4:10 / 4:18 PM | **The afternoon train**, with the cottage grandchildren on it | Green, bright, then dark again |
| 4:45 PM | Dusk, Christmas dinner upstairs | Dormer candle, lantern |
| 6:50 PM | He comes down and opens up for the evening train | Ticket lamp, waiting room warm |
| 7:05 / 7:10 / 7:20 PM | **The 7:10 takes the visitors home**, goodbyes on the platform | Green, bright, settle |
| 8:00 PM | He goes up early | Dormer warm |
| 9:00 PM | Stationmaster asleep | Lantern only, low |

## New Year's Eve (Dec 31)

| Story time | Scene | What the windows show |
|---|---|---|
| Sunset | Lantern lit | Lantern |
| 5:20 PM | Ticket window opens | Ticket lamp, waiting room warm |
| 5:35 / 5:40 / 5:50 PM | The 5:40 with party guests | Green, bright, settle |
| 9:25 / 9:30 / 9:38 PM | The night mail | Green, bright, then the waiting room stays open and warm |
| 11:50 PM | Signal green: the Midnight Special is due | Dormer green |
| 11:55 PM | The Midnight Special pulls in and waits | Everything bright |
| 12:00 AM | **Happy New Year!** The engineer blows the whistle | Every window blazes for two minutes, with the rest of the village |
| 12:02 AM | Back to the platform | Bright, signal green |
| 12:10 AM | The Midnight Special pulls out | Signal out, waiting room dim |
| 12:40 AM | He locks up and goes up | Dormer warm |
| 1:10 AM | Stationmaster asleep | Lantern only, low |

## Ties to the rest of the village

- The Victorian's turret lamp goes out at midnight (1:30 AM on weekends). The station lantern is the one light
  that stays on in the village all night, every ordinary night.
- The 5:40 arrives ten minutes after the Whitlocks get home at 5:30: the village's "everyone home" hour.
- On Christmas Eve the special arrives at 5:15 PM, before the church service (5:30 to 6:30 PM), and the station
  stays low during it. It is fully dark from 10:35 PM, five minutes before the hush begins at 10:40.
- The cottage's grandchildren come up from the Christmas afternoon train (in at 4:10 PM, at the cottage 4:30).
- Ben Marlowe from the blue house, a bookkeeper, rides the 5:40 home on weeknights. The blue house has him
  at his door at 5:40 PM, the minute the train pulls in; one of the two could move a few minutes.
- The 9:30 night mail is what the general store's post office sorts the next morning.
- The station never uses red and gold (that means Santa is inside) and never goes colorful (only the toy shoppe
  does). Its one color is the green signal.
- New Year's midnight fires at the same minute as every other building.

## Santa's visit (agreed, keep these)

From the village story in [`VILLAGE_STORY.md`](../../VILLAGE_STORY.md) and the bedtime story Colton tells the
kids. This building's own story must not contradict these, and should build on them.

**Its part:** Stop 9 of 9. The last stop.

**What the lights do:** A single lantern glow that stays on. (The `lantern` pixel; everything else stays dark.)

**What the bedtime story says about it:**

- The stationmaster is the only grown-up in the village who is still awake.
- He sees Santa every single year and has never told anyone. He just tips his cap and leaves his lantern on.

**What this story adds (proposed, not in the village story yet, question 3):**

- He is awake because the last train is late, held up by snow on the pass. It comes in after Santa has gone,
  under the lantern he left on.

If this building's story changes any of this, change its part in `VILLAGE_STORY.md` and the bedtime story too.

## Open questions for Colton

Each has a suggested answer; "yes to all" works.

1. **The stationmaster's name?** Suggested: Mr. Elias Pike. (The conductor figure stays just "the conductor".)
2. **Zones.** Four zones on six pixels: waiting room (2), ticket office bay (2), lantern at the door (1), dormer
   (1). Suggested: yes, and adjust counts when the station is measured. Does the dormer have open windows a
   pixel can shine through?
3. **Christmas Eve's late train.** Suggested: keep it as written (the train is still out during the hush, he
   waits in the dark, Santa comes, the train arrives quietly at 12:40 AM), and add one line to part 10 of the
   bedtime story: "He's waiting for the last train. It's late tonight, because of the snow." The other choice:
   the late train comes in at 10:15 PM, before the hush, and nothing happens after Santa.
4. **Chimney.** I can't see a chimney in the photo (the top of the roof is cut off). Suggested: no chimney
   light here; the lantern does that job. If the station does have a hollow chimney, I'll add one pixel:
   a low stove glow all month, bright only in Santa's visit.
5. **Green signal lamp in the dormer.** It is the only non-warm color on an ordinary night anywhere in the
   village so far. Suggested: keep it, it is what makes the station read as a station. The other choice: a warm
   lamp that just brightens.
6. **Train times.** 5:40, 7:10 and 9:30 PM on weeknights, plus 11:15 PM on Fridays and Saturdays, each stop about
   eight minutes. Suggested: keep. Say if you want trains at times the kids are watching (for example one
   right at their bedtime).
7. **Lantern all night.** Suggested: yes, low, every night, and as the look when no story is playing.
8. **A light for the train itself?** A pixel behind or under the ceramic engine (a headlamp glow when a train
   is "in") would need a wire run outside the station. Suggested: not now; revisit when the station is built.
