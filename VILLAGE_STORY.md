# The village story: the night Santa comes

The one story every building shares. Each building has its own `houses/<slug>/STORY.md`; this file is what they
have to agree with. Decisions are Colton's (2026-11-29) and the reasoning is in `PLAN.md`.

**Mostly not built yet.** `scripts/season.py` still compiles the old flash sweep (`village.yaml`
`season.santa`) for any building whose Christmas Eve has no scenes marked `santa: true`. The Victorian is the
first building with its visit written as scenes (2026-11-30).

## The village

Eleven buildings, set in clusters on snow under the real Christmas tree (not along one street).

| Slug | Building | Part in Santa's visit |
|---|---|---|
| `farm` | Red barn with a silo | Stop 1: Santa lands here first |
| `cottage` | Cream cottage, green door, two chimneys | Stop 2 |
| `victorian` | Brick Victorian with a turret (the Whitlocks) | Stop 3: the lamp in the turret, the children peek |
| `blue-house` | Blue and white house | Stop 4: quick |
| `toy-shoppe` | Toy shoppe with a big red chimney | Stop 5: the showpiece, full color magic |
| `school` | Red one-room schoolhouse (Miss Bell's) | Stop 6: quick, down the bell rope (it has no chimney) |
| `library` | Maroon library with white columns | Stop 7: quick |
| `general-store` | General store and post office | Stop 8: quick, red and green |
| `train-station` | Train station (with the ceramic train) | Stop 9: the last stop |
| `church` | Tan brick church with a bell tower | Opens and closes the story; not a stop |
| `tree` | Ceramic town tree | The finale; not a stop |

Also on the table, with no lights of their own: a sleigh with a horse, a small covered bridge, carolers,
families, children building snowmen.

The route is an ordered list, and Colton may reorder it to match how the village sits under the tree.

## How it runs

- **Midnight on Dec 24, by itself, lights only.** This is the real visit. No narration.
- **On demand, as a told story.** Started from a phone, it advances **on a tap**, part by part. Each part
  starts that part's lights on every building and plays Colton's voice (generated with ElevenLabs from his
  trained voice), music and sound effects from the phone to a Bluetooth speaker behind the tree.
- There is no 9 PM run.
- **Contained on the boards.** Each building's board holds its own chapter's audio clip; shared parts and a
  music loop sit on the tree or church board; the page assembles the story from the buildings that are
  present, so it works for a family with any set of buildings.
- **Later:** a "village voice" sound module that plays the same clips, and sounds all month, with no phone.

## Things every building's story must respect

- On Christmas Eve nearly everybody is at the **church** first. Houses are dim during the service and warm up
  when people walk home. Even the farmer goes.
- **Christmas Eve service time (proposed 2026-11-30 in `houses/church/STORY.md`, not yet confirmed by Colton):**
  the church bell calls everyone at sunset (about 5:05 PM), the service runs **5:30 to 6:30 PM**, and everyone
  walks home at 6:30. Houses are dim from sunset to 6:30 PM and warm up after. The church locks at 8:30 PM and
  shows its hush look (belfry only, low) from 10:40 PM, so no building should be brighter than a nightlight
  after that. On Christmas Day the morning service is 9:30 to 10:45 AM.
- The **toy shoppe** and the **general store** stay open late for last-minute shoppers, then close.
- Bedtime is early. The houses go dark one at a time (the cottage, then the blue house) until only
  nightlights are left.
- **The hush:** just before Santa, the only lights in the village are the Victorian's turret lamp, the church
  bell tower and the town tree, all low. No building may be brighter than that.
- **Red and gold glow** in a house means Santa is inside: light spills from his bag each time he opens it.
- Only the **toy shoppe** goes bright and colorful during the visit.
- The **town tree** shines at full brightness only after Santa has come. It must never reach full on any
  other night.
- After the finale every building settles into a soft Christmas glow that stays all night.
- **Chimney lights (Colton, 2026-11-30; he checked, the chimneys are hollow):** every building with a chimney
  gets a light shining up it (cottage has two; Victorian, blue house, toy shoppe and general store one each). They follow the same rule as the tree: low or
  moderate all month (a faint fire glow when a fire is lit), and really bright only during Santa's visit, to
  draw the eye to where he is. A chimney lights as he arrives and flares as he leaves. At the cottage the wrong
  chimney lights first; at the toy shoppe color pours out of the big red chimney. The school has no chimney: its bell cupola gets the
  light and follows the same rule (Santa comes down the bell rope).

## The parts

Twelve parts, about 8 minutes told aloud. Times are estimates until the script is read out loud.

| # | Part | Buildings | What the lights do | About (s) |
|---|---|---|---|---|
| 1 | Christmas Eve | church, all | Church windows glow, bell tower lit, houses dim | 45 |
| 2 | Everyone goes home | all | Church dims, houses warm up, then go dark one by one to nightlights | 50 |
| 3 | The hush | victorian, church, tree | Only the turret lamp, the bell tower and the tree, all low | 25 |
| 4 | The farm | farm | Barn glows warm | 35 |
| 5 | The cottage | cottage | Glow up high, front room red and gold, fade | 40 |
| 6 | The big brick house | victorian | Turret lamp brightens, fireplace room red and gold, fade, then the children's window flicks on and off | 50 |
| 7 | The blue house | blue-house | Quick glow | 20 |
| 8 | The toy shoppe | toy-shoppe | Full color, pulsing and sparkling, the brightest point of the show, then a soft glow | 60 |
<<<<<<< HEAD
| 9 | School, library, general store | school, library, general-store | Three quick glows in a row; red and green twinkle at the store | 40 |
=======
| 9 | School, library, general store | school, library, general-store | Three quick glows in a row; the school's bell cupola lights (Santa comes down the bell rope); red and green twinkle at the store | 40 |
>>>>>>> origin/main
| 10 | The train station | train-station | One lantern glow that stays on (the late train comes in quietly afterward, at 12:40 AM) | 30 |
| 11 | He was here | church, tree | Bell tower brightens, the tree swells to full and shimmers | 30 |
| 12 | Goodnight | all | Every building in a soft Christmas glow | 25 |

## The midnight timetable

For the run at midnight on Dec 24, each part starts this long after 12:00:00 AM (the part lengths above, added
up). A building's `story.yaml` puts its own Santa scenes at these times, marked `santa: true`, until the visit
is driven from one shared route. If the route or a part's length changes, the buildings after it shift.

| Part | Starts | Ends |
|---|---|---|
| 4 The farm | 12:00:00 | 12:00:35 |
| 5 The cottage | 12:00:35 | 12:01:15 |
| 6 The big brick house (Victorian) | 12:01:15 | 12:02:05 |
| 7 The blue house | 12:02:05 | 12:02:25 |
| 8 The toy shoppe | 12:02:25 | 12:03:25 |
| 9 School, library, general store | 12:03:25 | 12:04:05 |
| 10 The train station | 12:04:05 | 12:04:35 |
| 11 He was here | 12:04:35 | 12:05:05 |
| 12 Goodnight | 12:05:05 | stays all night |

Parts 1 to 3 are the evening itself: the church service is 5:30 to 6:30 PM (the church's story), and the
hush starts at 10:40 PM in every building (the Victorian drops to its low turret lamp then).

## The bedtime story (draft 1, 2026-11-29)

Colton edits the working copy here: <https://claude.ai/artifact/EN6tQ5PE5KP7mowCjEEoqX>. This is a copy of
draft 1 so the repo holds the script the audio clips are made from; refresh it when the working copy changes.
It is one part per building on purpose: a part gets rewritten when that building's own story is written.

**1. Christmas Eve.** You know the little village under our tree? Tonight I'm going to tell you what happens
there on Christmas Eve, after everybody goes to sleep. But you have to watch closely, because the village is
going to show you.

It's Christmas Eve, and nearly everybody is at the church. Look at those colored windows. They're all inside,
squeezed into the pews, singing the last carol. Even the farmer came, and he never leaves his cows.

**2. Everyone goes home.** Then the doors open and everybody walks home through the snow. Fires get lit.
Stockings get hung. In the big brick house the Whitlock kids hang theirs so close to the fireplace that
Grandmother has to move them back.

Bedtime comes early on Christmas Eve. One by one, the lights go out. There goes the cottage. There goes the
blue house. But the oldest Whitlock left a lamp in the tower window. Just a little one. So Santa would know
the way.

At the toy shoppe, old Mr. Gimble does a funny thing. He lets his stove go out. On the coldest night of the
year! I wonder why.

**3. The hush.** Now the whole village is asleep. Shh. Listen to how quiet it is.

And then, far away, so quiet you might miss it... sleigh bells.

**4. The farm.** Santa always lands at the farm first. I bet you didn't know that. There's plenty of room for
reindeer, and the farmer leaves hay out for them.

See the barn? That's the animals waking up. The rooster wanted to crow, but the hen told him to hush. The
reindeer get their snack, and Santa gets going.

**5. The cottage.** First house: the little cottage with the green door. It has two chimneys, so Santa has to
remember which one. He picked wrong once. He doesn't like to talk about it.

Watch. There he is. See the room glow? That's the magic from his bag. Every time he opens it, a little light
spills out.

And he's gone.

**6. The big brick house.** Next, the Whitlocks' house. Santa sees the lamp in the tower and he smiles, because
somebody was thinking of him.

Down the chimney. He fills every stocking, and Grandmother's too. Up the chimney.

Now watch the middle window upstairs. Wait for it.

See that? The kids heard something. They're peeking!

Nope. Missed him. Back to bed, quick, before Mom and Dad find out.

**7. The blue house.** The blue house. In and out. Santa's getting fast now. He left something by the door
there too, but I'm not telling you what.

**8. The toy shoppe.** Now. This is the part I wanted you to see. Remember the cold stove? Here's why.

Santa doesn't leave presents at the toy shoppe. That's where he stops for help. Here's a secret: Mr. Gimble,
the toymaker in our village, is one of Santa's oldest friends. Every Christmas Eve, Santa lands on the roof by the big red
chimney, and the two of them get to work.

Watch. Watch!

Every color there is. That's what it looks like when real Christmas magic is working. Wheels going on trains.
Bows tying themselves. Paint drying in one second flat.

Santa's bag was half empty when he went in. Look how bright it's getting. And now it's full again. Enough for
every kid in the world.

**9. School, library, general store.** Then quick as anything. The school has no chimney, so Santa slides
down the bell rope. Careful. Careful! He almost rang it. New chalk for Miss Bell.

The library: one new book. The librarian leaves a space on the shelf, just one book wide. She says it's for
dusting. There is always exactly one new book on Christmas morning, and nobody knows who put it there.

And the general store, which is also the post office. That's where the village kids mailed their letters.
Santa checks that he didn't miss any. Nope. Got them all.

**10. The train station.** Last stop, the train station. The stationmaster is the only grown-up in the village
who is still awake. He's waiting for the last train. It's late tonight, because of the snow. He sees Santa every single year, and he has never told anyone. He just tips his cap and
leaves his lantern on.

**11. He was here.** Then Santa climbs back in the sleigh, and up they go. The church bell rings, just once,
very soft.

And the town tree... there it goes. That's how the village knows he came. The tree only shines like that one
night a year. Nobody turns it up. Not even Walt, and he's the one who looks after it. It just knows.

**12. Goodnight.** Now he's off to the next town. And do you know whose town is on his list? Ours.

But he only comes when kids are asleep. So. Eyes closed.

Goodnight, village. Goodnight, you.

## Open

- The details invented for draft 1 (the toymaker as Santa's old friend, the stationmaster who never tells, the
  one new library book, Santa landing at the farm first, the wrong chimney) are Colton's to keep, change or cut.
- The church service time, and how each house's Christmas Eve evening fits around it. Proposed in
  `houses/church/STORY.md` (2026-11-30, not yet confirmed by Colton): bell at sunset, service 5:30 to 6:30 PM,
  everyone walking home at 6:30; the church locks at 8:30 and its hush look (belfry only, low) starts at 10:40 PM.
- What Santa left by the blue house's door is decided (Colton, 2026-11-30): a red sled for baby June. The
  bedtime story keeps it a secret. See `houses/blue-house/STORY.md`.
- Check on hardware: free file space on a board after presets, and how fast a board serves an audio clip.
