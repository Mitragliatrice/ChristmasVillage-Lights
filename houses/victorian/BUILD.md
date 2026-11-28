# Victorian build sheet

Byron Molds 1988 mold, painted 2017. House #1. Slug `victorian`, hostname `village-victorian`, tag `VIC`.

**Status: draft spec from 4 tape-measure photos (2026-11-28).** Numbers below are estimates until the
fit-card test and two quick measurements in [MEASURE.md](MEASURE.md) is done. Nothing gets modeled before that.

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
| Family room | ground, left | far-left window, bay, window right of bay, door fanlight, left-side six-pane (left wing) | `family` |
| Dining / sunroom | ground, right | right-side bay window only, via the right wing | `dining` |
| Left bedroom | upper | left gable window | `bed_left` |
| Center bedroom | upper | center gable window (raised pixel arm, +11 mm) | `bed_center` |
| Right bedroom | upper | right front gable window + right-side gable window (right wing) | `bed_right` |
| Turret | both levels | lower and upper turret windows (back-left corner) | `turret` |

**Baffles: 3** (`rooms = 5`), the most PLAN allows per house:

- Two **upstairs-only** baffles at the gable boundaries, from the floor line (z ~60) up.
- One **ground-only** baffle between the door and the dining panels, from the base up to z ~60.

The floors still share light, because PLAN has no horizontal floor divider. The family room will glow a
little in the bedroom windows above it, and the reverse. That's accepted for round one (PLAN: some bleed is OK).
If it looks bad, the fix would be a printed floor shelf at z ~60 for the baffles to stand on. That would be a
new lib part, so it's Colton's call.

**Fallback: ground floor as one room** (family + dining together). It saves the ground baffle (2 baffles,
`rooms = 4`) but the two ground rooms can no longer look different. Either way the WLED segments can stay
split. A baffle only stops light bleeding between rooms, so `family` and `dining` can still be scripted
separately without one. They just blur together.

## Pixel map (draft, 16 pixels)

Board pocket at the lower left of the back face. Row 1 runs left to right, 3-wire riser on the right,
row 2 runs right to left, then the two turret pixels chain off the left end of row 2 (nearest the turret).
Row heights: row 1 z ~36, row 2 z ~82. Pixel pitch is 16.7 mm, so 7 pixels span ~100 mm.

| Pixel # (0-based) | Location | WLED segment |
|---|---|---|
| 0 | row 1 left end, on the left wing, aimed at the left-side six-pane window | `family` |
| 1 to 3 | row 1, left of the ground baffle (bay, plain windows, fanlight) | `family` |
| 4 to 5 | row 1, behind the solid front panels: dim fill or off | `dining` |
| 6 | row 1 right end, on the right wing, aimed at the right-side bay window | `dining` |
| 7 | row 2 right end, on the right wing, aimed at the right-side gable window | `bed_right` |
| 8 to 9 | row 2, right front gable | `bed_right` |
| 10 to 11 | row 2, center (pixel 10 lifted to z ~91 for the higher center window) | `bed_center` |
| 12 to 13 | row 2, left | `bed_left` |
| 14 to 15 | turret, lower then upper window level | `turret` |

**Wings.** Wings stay inside the opening footprint: they reach forward from the panel ends (not outward)
and aim their pixels sideways at the side windows. Both side window sets sit forward of the back wall:
the left wing to the six-pane window near the front, and the right wing about halfway forward to the side
bay and gable windows. The right wing serves both floors, so it carries the end of row 1 and the start of
row 2, next to the riser. The left wing runs along the left wall past the **turret passage** (the hole in the
left inside wall), so it has to stay low or leave that hole clear for the turret pixel wires.

The drawing assumes the opening sits ~28 mm in from the facade's left corner and a ~118 mm panel. With that,
the far-left plain window and most of the bay are left of the panel, so the family room probably needs a
**left wing** too (if the room is wider than the opening above the rim). Exact pixel-to-window assignment
waits for the caliper pass: a pixel can't sit where a baffle slot is, and the window x positions above are on
the facade, not yet mapped onto the opening.

16 pixels x 80 mA = ~1.3 A worst case, so ABL 1000 mA (matches `village.yaml`).

The `village.yaml` entry is not changed in this PR (another branch is working on that file). Once both land,
the segments above go into it.

## Open questions

1. **USB exit.** There's no notch, hole or gap in the rim (Colton, 2026-11-28). On carpet the cable can
   just run under the rim. On a hard surface it needs a fix, for example a thin printed riser frame or
   feet under the rim with a cable slot (loose, nothing attached to the ceramic). Undecided, revisit before
   setup on a hard surface.
2. **Antenna flag vs. width.** The flag is in-plane on the panel's side edge, so panel + flag must still pass
   through the 122 mm opening (or the panel is narrower). Board and data are on the left, so the flag goes
   right, which is also where the riser runs. Set its height once the panel width is known.
3. **Dining room:** answered. The front panels are solid, and the light goes out through the right-side bay
   window only (photos 2026-11-28). Caliper pass still needs its exact heights and how far back it sits.
4. **Right-side gable window:** is it part of the right front bedroom, or a separate room? Assumed part of
   the right bedroom (you said three upstairs bedrooms).
5. **Floor shelf?** Only if bleed between floors looks bad on the first test (see Room plan).
6. **Interior obstructions:** the bottom-depth photo shows a block near the top edge of the opening and
   raised shapes at the far end. Need to know what and how far they stick into the module's space.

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
