# Victorian build sheet

Byron Molds 1988 mold, painted 2017. House #1. Slug `victorian`, hostname `village-victorian`, tag `VIC`.

**Status (2026-11-28): panel layout set from the marked fit card.** Window positions on the panel come from
`photos/fit-card-marked.jpg` (card printed at 98.7%, readings scaled to real mm). Outside dimensions are still
tape-photo estimates. Next: an electronics-free PETG fit print once the shared lib exists.

![layout](layout.svg)

## Measurements (mm)

Source key: **photo** = read off the tape, about +/-3 mm. **persp** = read off a photo with perspective
error, could be off 5 to 10 mm. **TBD** = not visible in any photo yet.

| What | Value | Source | Photo |
|---|---|---|---|
| Bottom opening, inside width (L-R) | ~122 | photo, good enough (panel has 2 mm margin each side) | `photos/bottom-width.jpg` (5.3 to 17.45 cm) |
| Bottom opening, inside depth (F-B) | ~73 | photo, good enough | `photos/bottom-depth.jpg` (2.8 to 10.1 cm) |
| Rim width front / back / left / right | ~23 / 28 / 33 / 23 | photo | both bottom photos |
| Turret bump on the rim (left side) | ~20 more past the left rim | photo | `photos/bottom-width.jpg` |
| Base footprint, outer | ~175 W x 124 D (~195 W with turret bump) | photo | both bottom photos |
| Front facade width (main body) | ~164, turret adds ~14 on the left | persp | `photos/front-width.jpg` |
| Base slab top above table | ~10 | persp | `photos/front-height.jpg` |
| Turret spire top | ~171 | persp | `photos/front-height.jpg` |
| Chimney top | ~165 | persp | `photos/front-height.jpg` |
| Center gable peak / side gable peaks | ~153 / ~146 | persp | `photos/front-height.jpg` |
| Interior width / depth above the rim | **TBD** | | |
| Wall thickness | **TBD** | | |
| Cord notch in rim | none visible | photo | both bottom photos |
| Rim (lip) thickness at the opening edge | **3.90** | caliper | `photos/lip-caliper.jpg` |

**Orientation confirmed** by the inside photos (`photos/inside-up.jpg`, 2026-11-28): the "Byron Molds 1988"
rim edge is the front, "Jennie 2017" is the back, and the turret is the curved pocket at the back-left.

**Inside, from the photos:** one open cavity, no inner walls. A block hangs down from the front wall at the
center (the recessed center section behind the door and center gable), so the depth is shortest there.
The dark spot low on the back wall in the inside photo is **not a hole** (Colton, 2026-11-28).

**The opening is much narrower than the facade** (122 vs ~164). The green rim is 23 to 33 mm wide but only
**3.9 mm thick** at the opening edge, so it's a thin shelf with the hollow inside of the house above it. The
rooms are wider than the opening, but the module still has to drop through the opening as the house is
lowered over it, so in plan view everything (panel, arms, wings) must fit inside ~120 x 71. Side windows
that sit outside that footprint get pixels aimed sideways from the panel ends, not wings that stick out
past the opening. The fit card shows how much room there is.

## Windows by wall

Heights are from the table, window centers. x is from the main facade's left corner (front view).

**Front (all lit):**

| Window | Floor | x span | z span (center) | Notes |
|---|---|---|---|---|
| Plain arched window, far left | ground | 6 to 16 | 22 to 50 (36) | pierced grid |
| Bay window (3 panes: front + 2 angled) | ground | 20 to 46 | 22 to 49 (36) | projects forward ~10 |
| Plain arched window, right of bay | ground | 50 to 60 | 22 to 50 (36) | pierced grid |
| Front door + fanlight | ground | 72 to 90 | 18 to 59 | fanlight pierced (48 to 59); door looks solid |
| Dining room front, 3 arched white panels | ground | 96 to 160 | 16 to 53 | **solid decorative, no light** (Colton). See `photos/front-panels-circled.jpg` |
| Left gable window (with balcony) | upper | 23 to 41 | 69 to 91 (80) | pierced |
| Center gable window (small balcony) | upper | 72 to 89 | 80 to 102 (91) | ~11 higher than the side gables |
| Right gable window (with balcony) | upper | 115 to 133 | 69 to 91 (80) | pierced |

**Left side** (`photos/left-side.jpg`):

- **Turret** at the **back-left corner**, octagonal, roughly 50 mm across (persp). It runs from ~10% to
  ~60% of the house depth measured from the back, and sticks out ~15 to 20 mm past the left wall.
  Arched, pierced windows on 4 to 5 faces at each of two levels: lower ~z 15 to 55, upper ~z 70 to 100
  (persp; the front-view estimates were 38 to 61 and 74 to 100).
- **Six-pane window** on the left wall, ground floor, toward the front (~25 to 38% of the depth from the front).
  It lights the **family room**. z roughly 30 to 60 (persp).
- No upstairs window on the left wall (the roof comes down over it).

**Right side** (`photos/right-side.jpg`):

- At the front corner, the side face of the solid decorative panels: no light.
- **A side gable** centered about 55% of the way back from the front, with:
  - **Ground floor: a 3-pane bay window** (front pane + 2 angled), ~z 15 to 45 (persp). This is the
    **dining room's** only window set, and it's the one just visible past the front-right corner in the
    front photos.
  - **Upstairs: an arched window with a balcony**, the same style as the front gables, ~z 57 to 75 by this
    photo (persp). The front gables read 69 to 91, so assume they match until measured. Assigned to the
    **right bedroom** for now (see open question 4).

**Back** (`photos/back.jpg`): fully windowed, as detailed as the front.

- Two gables, each with an arched upstairs window and balcony (z ~70 to 90, persp).
- Ground floor: 4 six-pane windows and a back door with a transom (center), all at about the same height as
  the front ground windows (persp).
- Turret windows on both levels at the right end (the turret is at the house's back-left corner).
- Main back wall ~153 mm wide, ~181 with the turret (photo, tape along the base).

**Decided (Colton, 2026-11-28):** the back windows aren't lit individually, and light leaking out the back
is fine. Only bleed between the front rooms (across the baffles) matters.

**Gable peaks:** the dark triangles under each gable's top bracket look like painted brick, not openings.
Confirm.

## Room plan (Colton's layout, 2026-11-28)

Five rooms plus the turret. Ground floor: **family room** on the left, **dining / sunroom** on the right (it
wraps the right side of the house; its front is three solid decorative panels, so it shows only through
its right side windows).
Upstairs: one bedroom behind each gable.

| Room | Floor | Windows it lights | WLED segment |
|---|---|---|---|
| Family room | ground, left (shares light with dining, no baffle) | far-left window, bay, window right of bay, door fanlight, left-side six-pane (pixel 0 on the left wing) | `family` |
| Dining / sunroom | ground, right | right-side bay window (pixel 7 on the right wing) + room fill from pixels 5 and 6 | `dining` |
| Left bedroom | upper | left gable window | `bed_left` |
| Center bedroom | upper | center gable window | `bed_center` |
| Right bedroom | upper | right front gable window + right-side gable window (pixel 8 on the right wing) | `bed_right` |
| Turret | both levels | lower and upper turret windows (pixels on the left wing) | `turret` |

**Baffles: 2, both upstairs only** (Colton, 2026-11-28), at x 41.3 and x 74.6 (x from the card's left edge,
physical mm), standing on the floor shelf. They split the three bedrooms. **Downstairs has no baffle:** the
family and dining rooms share one lighting look. They stay two WLED segments (free), so a script can still
drive them apart, but they'll blend. The turret needs no baffle: it's its own pocket behind the passage.

Both baffles sit halfway between two pixels, so the baffle notch never lands on a pixel.

**Floor shelf at z 62** (Colton, 2026-11-28), ~55 mm deep (the panel now stands 10 mm forward). Assembly (chosen 2026-11-28):

- The shelf and both baffles are **flat prints** (white / black / white, like PLAN's baffles).
- The two baffles **stand on the shelf**: tabs on each baffle's bottom edge drop into slots in the shelf.
- The shelf-and-baffles unit then **slides down the panel from the top** as one piece. The baffles' half-dovetail
  tongues ride in the panel's vertical rails (as in PLAN), and the shelf comes to rest on two small ledges on
  the panel front at z 62. The half-dovetails stay (PLAN): they stop the cross pulling away from the panel. The
  rails end at the shelf and the shelf sits on its ledges, which stop it sliding down. No glue, and it all lifts out for storage.
- Every joint (both rails, both tongues, both shelf ledges) gets a reinforcing modifier (5 walls, 100% infill)
  and a root fillet on the rails, as in PLAN.
- The shelf's back edge has a notch where it passes the upper strip row and the riser.

**Gaps around the shelf and baffles.** The rigid shelf covers only about 116 x 55 mm of an inside that is
roughly 165 x 105 (estimate from the rim widths). With ~25 mm open at the front wall, the downstairs row
(z 34) can shine under the shelf edge onto the front wall up to about z 75, the bottom of the gable windows
(z 72 to 89). The parts are printed plain, with no foam channels (Colton, 2026-11-28). If the bleed shows on
the real house, glue 2 mm black craft foam to the shelf's front and side edges and the baffles' front and
top edges (~20 mm, trimmed to fit), and note it here.

## Pixel map (from the fit card, 17 pixels, plus the chimney pixel)

**Chimney pixel (Colton, 2026-11-30):** pixel 17, the last in the chain after the turret pixels, on a clip-on
shielded part aimed up the hollow chimney (being designed; position not set yet). WLED segment `chimney`.

![panel layout](layout.svg)

Window centers marked on the card (physical mm, x from the card's left edge, z from the table):

| Window | x span (center) | z span (center) |
|---|---|---|
| L gable | 10.5 to 26.6 (18.5) | 71.9 to 88.8 (80.4) |
| C gable | 49.6 to 67.6 (58.6) | 73.1 to 85.5 (79.3) |
| R gable | 92.4 to 110.4 (101.4) | 73.1 to 88.5 (80.8) |
| Bay | 10.1 to 30.5 (20.3) | 19.7 to 41.6 (30.6) |
| Door | 50.3 to 69.8 (60.1) | 30.3 to 50.2 (40.3) |

The three gable windows sit at the same height on the card (~80), so the earlier "center gable is 11 mm
higher" guess from the front photo was perspective. No raised arm needed.

**Panel shape: flat center + angled end wings** (Colton's idea, 2026-11-28). Seen from above, the panel is a
shallow tray: the flat center stands ~10 mm forward of the back lip, and at each end a short wing angles
back toward the back wall, so its face looks sideways and a little forward. The LED strip runs across the
flat center and **wraps around each corner onto the wing**, one continuous piece per floor:

- Wrapping a vertical corner bends the strip across its flat width, which is its easy direction (not a
  fold, so no cracked traces). The corners get a ~4 mm radius to start (a house parameter: test it on a strip scrap when the strip
  arrives, and open it up to ~6 mm if the strip resists).
- Strip pitch is 16.7 mm, so the wing pixel lands ~8 mm past the corner. Each wing is ~15 mm long, angled
  ~45 degrees back, and stays inside the opening.
- No separate side walls, so nothing casts a shadow across the side windows, and the side pixels need no
  extra solder joints.

**Strip:** row 1 is one 8-pixel piece (left wing + 6 on the flat + right wing), row 2 is one 7-pixel piece
(right wing + 6 on the flat; it stops at the left corner because there's no upstairs window on the left
side). Flat pixels at x 16.3 to 99.6 (16.7 mm pitch), row 1 at z 34, row 2 at z 80. (The grid sits 2 mm left of
the card marks, 2026-11-28, so both corner bends land about 6 mm from the nearest pixel and each wing pixel
sits ~4 mm in from the wing's end. The gable windows are then ~2 mm off-center, inside the fit play.) The left
wing is only as tall as row 1 (top at ~40.5), since row 2 doesn't use it. Board pocket at the
lower left of the back face. Row 1 runs left to right, the 3-wire riser goes up behind the right wing,
row 2 runs right to left, and the two **turret post** pixels end the chain.

| Pixel # (0-based) | x | Location | WLED segment |
|---|---|---|---|
| 0 | left wing | row 1, faces the left-side six-pane window | `family` |
| 1 | 16.3 | row 1, on the bay | `family` |
| 2 | 33.0 | row 1, between bay and door | `family` |
| 3, 4 | 49.6, 66.3 | row 1, either side of the door center | `family` |
| 5, 6 | 83.0, 99.6 | row 1, behind the solid front panels (room fill) | `dining` |
| 7 | right wing | row 1, faces the right-side bay window | `dining` |
| 8 | right wing | row 2, faces the right-side gable window | `bed_right` |
| 9 | 99.6 | row 2, on the R gable | `bed_right` |
| 10 | 83.0 | row 2 | `bed_right` |
| 11, 12 | 66.3, 49.6 | row 2, either side of the C gable center | `bed_center` |
| 13 | 33.0 | row 2 | `bed_left` |
| 14 | 16.3 | row 2, on the L gable | `bed_left` |
| 15 | turret post | single pixel, z ~47, lower windows | `turret` |
| 16 | turret post | single pixel, z ~85, upper windows | `turret` |

**Turret post:** PLAN's approach, single cut pixels in the lib's single-pixel holder on a post. The post
stands at the back-left corner, behind the left wing, and reaches the turret passage in the left inside
wall (pencil test, Colton 2026-11-28, `photos/turret-pencil-test.jpg`). One pixel per window level. Exact
height and reach get settled on the first fit print.
Each turret pixel sits in a **hood** aimed into the turret passage, so "only the turret lamp is lit" doesn't
also glow the family room and the left bedroom. **The hood must stay inside the opening footprint** (nothing
past x -2.75): a rigid 15 mm tube pointing left would stick out ~12 mm and the house couldn't be lowered over
it. So the pixel is set back in a pocket whose walls are the hood, as deep as fits (aim for 6 mm or more),
not a tube that projects outward.

**Back face routing** (see the third drawing in `layout.svg`; all recesses, since the panel prints
back-face down):

- **XIAO pocket** at the lower left (seen from the front), with **USB-C pointing sideways toward the middle
  of the panel**, not down (changed 2026-11-28: at this height a plug pointing down hits the platform). The
  plug lies flat along the back face in the ~10 mm gap behind the panel (a plug is ~7 mm thick), so a
  straight or a right-angle plug both work. The cable then drops to the platform's channel, with a
  strain-relief clip on the back face where it turns.
- **Shifter slot** (~13 x 10 mm) right next to it, toward the left wing.
- **Three grooves** (`+`, `D`, `-`, STANDARDS.md order) from the XIAO through the shifter to a chamfered
  pass-through behind pixel 0 on the left wing. The D groove widens after the shifter to hold the 330 ohm
  resistor. The leads are only a few cm long, as PLAN wants.
- **Riser:** three grooves up the back of the right wing, from row 1's end to row 2's start.
- **Turret wires:** three grooves from row 2's end (left corner) over to the turret post.
- **Antenna:** the patch sits in its own recess on the back face, in the middle between the two rows
  (the panel is only 98 tall now), facing the back wall, with
  its own U.FL cable channel up from the XIAO, away from the data grooves (left) and the riser (right).
  (PLAN changed 2026-11-28: was a tab off the side edge, which won't fit through the opening.)
- **Label** "Victorian" debossed along the top edge, above row 2's grooves (the PLAN standard: ~0.6 mm deep, 5 to 6 mm letters, painted white in the slicer). Loose parts (baffles, shelf) get the short tag `VIC`.

**Panel stands upright, no lean** (Colton, 2026-11-28). The back wall leans into the house going up, so
the panel doesn't hug it. It stands vertical, ~10 mm forward of the back lip (wings angle back to the lip), as tall as it needs to be.
**Height (Colton's ruler, 2026-11-28):** the ceiling is about **100 mm** above the table just above the back
lip, and about 110 to 115 mm at 50 mm forward of it. At the panel (10 mm forward) that is ~102, so the
**panel is 98 mm tall**. This replaces the earlier 113.5 from the upright card test (the card must have leaned
forward into the taller part). Row 2 at z 80 only needs the panel to reach ~90. The card had a little play
left and right, so ~116 mm wide fits. The upstairs baffles follow the ceiling slope (about 97 at the panel,
rising to ~109 at 50 mm forward).

**Base: a full platform** (Colton, 2026-11-28), not an L-foot. A thin white plate runs forward from the
panel's foot and fills most of the opening (~116 x 67). It keeps the panel from tipping, bounces light, and
its edges carry small bumpers that center the module in the opening. A channel on its underside leads the
USB cable out toward the back.

**Card position:** the x values assume the card sat centered in the opening (about 2.75 mm clear each side).
If it sat hard against one side, everything shifts by that much.

17 pixels x 80 mA = ~1.4 A worst case, so ABL 1000 mA (matches `village.yaml`).

## Open questions

1. **USB exit.** There's no notch, hole or gap in the rim (Colton, 2026-11-28). On carpet the cable can
   just run under the rim. On a hard surface it needs a fix, for example a thin printed riser frame or
   feet under the rim with a cable slot (loose, nothing attached to the ceramic). Undecided, revisit before
   setup on a hard surface.
2. ~~**Antenna flag vs. width.**~~ Solved: the antenna moved to the back face (2026-11-28), in its own recess,
   so nothing sticks out past the panel's edges.
3. **Dining room:** answered. The front panels are solid, and the light goes out through the right-side bay
   window only (photos 2026-11-28). Caliper pass still needs its exact heights and how far back it sits.
4. **Right-side gable window:** is it part of the right front bedroom, or a separate room? Assumed part of
   the right bedroom (you said three upstairs bedrooms).
5. ~~**Floor shelf?**~~ Decided: shelf at z 62 (see Room plan).
6. **Interior obstructions:** the bottom-depth photo shows a block near the top edge of the opening and
   raised shapes at the far end. Need to know what and how far they stick into the module's space.

## To check on a lit cardboard mockup or the first fit print

From the plan review (2026-11-28). Not decided yet, just things to look at:

1. **Hot spots:** the pixels face the windows directly. If they show as bright dots, aim them at a white
   surface or add a diffuser.
2. **Gaps past the shelf and baffles:** does light bleed between floors or bedrooms? If so, glue on foam (see Room plan).
3. **Locating the module:** the house is lowered on blind with ~3 mm of play each way. Small bumpers on the
   foot against the rim's inner edge would center it.
4. **Strip hold-down:** the channels should grip the strip (adhesive fails in attic heat), with a clip at
   each wing end. Check with a real scrap that both corner bends land between LEDs.
5. **Antenna lead length:** measure it before fixing the recess position (XIAO lower left, patch in the middle).
6. **Dim scenes:** nightlight levels have few brightness steps. One pixel at a moderate level looks smoother
   than a whole room at minimum.

## Wiring

- Data pin: D10 -> shifter -> 330 ohm -> strip DIN (STANDARDS.md)
- Lead wire lengths (board to strip): TBD
- Riser wire lengths: TBD (~46 mm between rows plus slack)
- Turret pixel wire lengths: TBD
- Joint count: ~12 for two rows + 12 for two turret pixels + ~5 for the shifter

## WLED

- WLED version / lib version: TBD (pinned in `village.yaml`)
- LED type SK6812 RGBW, color order GRB (verify on the first strip)
- Current limit (ABL): 1000 mA
- Segments / presets: see `wled/` once built

## Photos and notes

- `photos/front-width.jpg`, `photos/front-height.jpg`, `photos/bottom-width.jpg`, `photos/bottom-depth.jpg`
  (downscaled copies of the 2026-11-28 tape photos), plus `photos/front-panels-circled.jpg`.
- `photos/left-side.jpg`, `photos/right-side.jpg` (2026-11-28).
- `photos/back.jpg` (2026-11-28).
- `photos/inside-up.jpg`, `photos/inside-up-tape.jpg` (2026-11-28).
- Fit test: `fit-card.pdf` (see MEASURE.md, easy path).
