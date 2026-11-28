# Victorian build sheet

Byron Molds 1988 mold, painted 2017. House #1. Slug `victorian`, hostname `village-victorian`, tag `VIC`.

**Status: draft spec from 4 tape-measure photos (2026-11-28).** Numbers below are estimates until the
caliper pass in [MEASURE.md](MEASURE.md) is done. Nothing gets modeled before that.

![layout](layout.svg)

## Measurements (mm)

Source key: **photo** = read off the tape, about +/-3 mm. **persp** = read off a photo with perspective
error, could be off 5 to 10 mm. **TBD** = not visible in any photo yet.

| What | Value | Source | Photo |
|---|---|---|---|
| Bottom opening, inside width (L-R) | ~122 | photo | `photos/bottom-width.jpg` (5.3 to 17.45 cm) |
| Bottom opening, inside depth (F-B) | ~73 | photo | `photos/bottom-depth.jpg` (2.8 to 10.1 cm) |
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

**Orientation of the bottom photos is a guess.** I read them as the house tipped onto its back (front edge
up, left stays left). That puts the rim bump and the dark hole in the left inside wall on the turret side,
which fits. Confirm when measuring.

**The opening is much narrower than the facade** (122 vs ~164). The green rim is 23 to 33 mm wide, far more
than a ceramic wall, so the base is probably a thick flange and the room above it is wider than the hole.
That decides how wide the panel can be and whether wings are needed to reach the outer windows, so it is
the first caliper measurement.

## Windows by wall

Heights are from the table, window centers. x is from the main facade's left corner (front view).

**Front (all lit):**

| Window | Floor | x span | z span (center) | Notes |
|---|---|---|---|---|
| Plain arched window, far left | ground | 6 to 16 | 22 to 50 (36) | pierced grid |
| Bay window (3 panes: front + 2 angled) | ground | 20 to 46 | 22 to 49 (36) | projects forward ~10 |
| Plain arched window, right of bay | ground | 50 to 60 | 22 to 50 (36) | pierced grid |
| Front door + fanlight | ground | 72 to 90 | 18 to 59 | fanlight pierced (48 to 59); door looks solid |
| Sunroom, 3 arched panels | ground | 96 to 160 | 16 to 53 (35) | panels look solid white: pierced or thin? |
| Left gable window (with balcony) | upper | 23 to 41 | 69 to 91 (80) | pierced |
| Center gable window (small balcony) | upper | 72 to 89 | 80 to 102 (91) | ~11 higher than the side gables |
| Right gable window (with balcony) | upper | 115 to 133 | 69 to 91 (80) | pierced |

**Left side:** the turret. Two levels of tall arched windows, lower ~38 to 61 and upper ~74 to 100
(both persp, probably read high because the turret sits further back).

**Right side:** at least one window on the sunroom's side wall (ground floor), maybe one upstairs. **TBD**.

**Back:** no photo yet. **TBD**. (Per PLAN, back windows may stay dark or leak a little.)

**Gable peaks:** the dark triangles under each gable's top bracket look like painted brick, not openings.
Confirm.

## Room plan (draft)

Three columns, each a ground-floor room under an upstairs room, split by **2 baffles** (`rooms = 3`).
The gables line up with the ground-floor rooms, so one vertical baffle per boundary works for both floors.

| Column | Ground floor | Upstairs |
|---|---|---|
| Left | **Parlor**: bay window + the two plain windows beside it | **Left bedroom**: left gable window |
| Center | **Entry**: door fanlight | **Upper hall**: center gable window (raised pixel arm, +11 mm) |
| Right | **Sunroom**: 3 panels + right side window (right wing) | **Right bedroom**: right gable window |
| Turret (left, toward back) | **Turret low**: single pixel | **Turret high**: single pixel |

Upstairs and downstairs in the same column will bleed into each other (no floor baffle in PLAN). Accepted for
round one; separate WLED segments still let them run independently.

## Pixel map (draft, 16 pixels)

Board pocket at the lower left of the back face. Row 1 runs left to right, 3-wire riser on the right,
row 2 runs right to left, then the two turret pixels chain off the left end of row 2 (nearest the turret).
Row heights: row 1 z ~36, row 2 z ~82. Pixel pitch is 16.7 mm, so 7 pixels span ~100 mm.

| Pixel # (0-based) | Location | WLED segment |
|---|---|---|
| 0 to 1 | row 1, left | `parlor` |
| 2 to 3 | row 1, center | `entry` |
| 4 to 6 | row 1, right | `sunroom` |
| 7 to 9 | row 2, right | `bed_right` |
| 10 to 11 | row 2, center (pixel 10 lifted to z ~91 for the higher center window) | `hall_up` |
| 12 to 13 | row 2, left | `bed_left` |
| 14 | turret, lower window level | `turret_low` |
| 15 | turret, upper window level | `turret_high` |

The drawing assumes the opening sits ~28 mm in from the facade's left corner and a ~118 mm panel. With that,
the far-left plain window and most of the bay are left of the panel, so the parlor probably needs a **left
wing** too (if the room is wider than the opening above the rim). Exact pixel-to-window assignment waits for the caliper pass: a pixel can't sit where a baffle slot is, and
the window x positions above are on the facade, not yet mapped onto the opening.

16 pixels x 80 mA = ~1.3 A worst case, so ABL 1000 mA (matches `village.yaml`).

The `village.yaml` entry is not changed in this PR (another branch is working on that file). Once both land,
the segments above go into it.

## Open questions

1. **USB exit.** No cord notch is visible, and the rim sits flat on the table. A cable under the rim would
   rock the house. Options: a thin printed riser frame under the rim with a cable slot (loose, nothing
   attached to the ceramic), or a flat USB cable under the back edge. Needs Colton's call after checking
   the rim for any low spot.
2. **Antenna flag vs. width.** The flag is in-plane on the panel's side edge, so panel + flag must still pass
   through the 122 mm opening (or the panel is narrower). Board and data are on the left, so the flag goes
   right, which is also where the riser runs. Set its height once the panel width is known.
3. **Sunroom panels:** pierced, thin enough to glow, or solid? Decides whether the sunroom gets 3 pixels or 1.
4. **Interior obstructions:** the bottom-depth photo shows a block near the top edge of the opening and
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
  (downscaled copies of the 2026-11-28 tape photos).
- Still needed: right side, left side (turret), back, and one straight down into the opening with a ruler.
