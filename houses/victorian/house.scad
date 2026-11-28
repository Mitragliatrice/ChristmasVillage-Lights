// Victorian: Byron Molds 1988 mold, painted 2017 ("Jennie 2017" on the rim).
// House #1. All units mm. This file only sets parameters and calls lib/ modules.
//
// STATUS: DRAFT from tape-measure photos (2026-11-28). Every number tagged
//   [photo]   = read off a tape in a photo, good to about +/-3 mm
//   [persp]   = read off a photo with perspective error, could be off 5 to 10 mm
//   [plan]    = a design choice, not a measurement
// Nothing here is modeled until the caliper pass in MEASURE.md replaces the
// [photo]/[persp] values. See BUILD.md for the room plan and pixel map.
//
// Coordinates (same as the photos): x = left to right looking at the FRONT
// of the house, y = back to front, z = up from the table.

// lib_version = "lib-v1";   // not tagged yet

house_name    = "Victorian";  // debossed on the back face
house_tag     = "VIC";        // short tag for loose parts (baffles, arms)
fit_clear     = 1.0;          // [plan] clearance to the ceramic

// ---- Ceramic measurements -------------------------------------------------
opening_w     = 122;  // [photo] bottom opening, inside width (L-R)   tape: 5.3 to 17.45 cm
opening_d     = 73;   // [photo] bottom opening, inside depth (F-B)   tape: 2.8 to 10.1 cm
interior_w    = 0;    // UNKNOWN: inside width just above the rim and at z = 80. Caliper.
interior_d    = 0;    // UNKNOWN: inside depth at the bay, door and white front panels. Caliper.
cord_notch    = false;  // [photo] no notch visible in the rim; confirm
usb_exit_side = "back"; // [plan] tentative, see BUILD.md open question 1

// Rim (flat green underside of the base) width on each side, from the bottom photos.
// Which edge is the front is a guess (turret bump assumed on the left). Confirm.
lip_t         = 3.9;  // [caliper] thickness of the green rim at the opening edge (photos/lip-caliper.jpg).
                      // Assumed = lip height: the inside opens out right above it. Confirm.
rim_front     = 23;   // [photo]
rim_back      = 28;   // [photo]
rim_left      = 33;   // [photo] main body; the turret bump adds ~20 more
rim_right     = 23;   // [photo]
footprint_w   = 175;  // [photo] base outer width without the turret bump (~195 with it)
footprint_d   = 124;  // [photo] base outer depth at mid-width

// ---- Window targets (z from the table, x from the main facade's left corner) ----
// Front facade is ~164 mm wide [persp]; the turret sticks out ~14 mm past its left corner.
// x values are on the facade, NOT yet on the opening. Mapping needs rim_left + wall thickness.
win_ground_z  = 36;   // [persp] center of ground-floor windows (span ~22 to 50)
win_upper_z   = 80;   // [persp] center of left/right gable windows (span ~69 to 91)
win_center_z  = 91;   // [persp] center gable window sits ~11 mm higher (span ~80 to 102)
turret_low_z  = 48;   // [persp] turret lower windows, probably reads high
turret_up_z   = 85;   // [persp] turret upper windows, probably reads high
turret_d      = 50;   // [persp] octagonal turret, back-left corner
turret_y      = 35;   // [persp] turret center, forward of the back wall's outside face (~10..60% of depth)

// Side windows (y = distance forward of the back wall's outside face, from the side photos)
left_win      = [75, 45];  // [persp] [y, z] six-pane window, left wall, family room
right_bay     = [50, 30];  // [persp] [y, z] 3-pane bay under the right-side gable, dining room
right_gable   = [50, 80];  // [persp] [y, z] right-side gable window, right bedroom (z assumed = front gables)

// ---- Fit card (photos/fit-card-marked.jpg), physical mm, x from the card's left edge ----
card_w        = 116.5;  // [card] fits with a little play L/R; top corners near the sloped ceiling
back_lean_deg = 0;      // [plan] panel stands upright, not hugging the leaning back wall (Colton, 2026-11-28)
panel_y_off   = 10;     // [plan] flat center ~10 mm forward of the back lip; wings angle back to the lip
ceiling_z     = [[0, 100], [50, 112]];  // [ruler] [y forward of the back lip, ceiling height], Colton 2026-11-28
                        // (~100 just above the lip, 110 to 115 at ~50 forward). At the panel (y 10): ~102.
panel_h_max   = 98;     // [plan] ~4 mm under the ceiling at y 10. Was 113.5 from the card test, which the
                        // ruler reading overrides (the card must have leaned forward). Row 2 only needs ~90.
pixel_x       = [18.3, 35.0, 51.6, 68.3, 85.0, 101.6];  // [card] 16.7 mm pitch, both rows
baffle_x      = [43.3, 76.6];   // [card] both upstairs only (z >= 62), standing on the floor shelf

// ---- Panel ------------------------------------------------------------------
panel_t       = 3.0;
rooms         = 5;              // [plan] family, dining | bed_left, bed_center, bed_right (+ turret pixels)
                                // 2 upstairs baffles at baffle_x; downstairs is one open space
floor_rows_z  = [34, 80];       // [card] row 1 between bay and door centers, row 2 on the gable windows
floor_shelf_z = 62;             // [plan] horizontal floor shelf (Colton, 2026-11-28); upstairs baffle sits on it
floor_shelf_d = 55;             // [plan] flat print, the 2 upstairs baffles stand on it, rests on ledges at z 62
side_wings    = [true, true];   // [plan] angled end wings (~14 mm, ~45 deg back); strip wraps the corner onto them
                                // Both depend on the room being wider than the opening (MEASURE.md #4)
soft_lip_len  = 20;             // [plan] 2 mm black foam lips, cut long and trimmed on the first fit
shelf_lips    = ["front", "left", "right"];   // [plan] shelf edges with an edge bead + foam slot
baffle_lips   = ["front", "top"];             // [plan] same, on both upstairs baffles
turret_hood   = [12, 15];       // [plan] [inside diameter, length] hood on each turret pixel
base          = "platform";     // [plan] full platform filling most of the opening, not an L-foot (Colton, 2026-11-28)
base_size     = [116, 67];      // [plan] [w, d] platform, 3 mm clear of the opening; thickness is the lib default
extras        = [];             // turret pixels: positions wait for the turret caliper pass
                                // [[x, y, 48], [x, y, 85]]

// ---- Electronics -----------------------------------------------------------
shifter_slot  = true;
antenna_side  = "back";   // [plan] patch on the back face, middle, between the rows (PLAN changed 2026-11-28)
antenna_z     = 45;       // [plan] bottom of the patch recess, between the two rows (the panel is now 98 tall,
                          // so "upper middle" no longer fits); patch size TBD (measure)

// include <../../lib/village.scad>
// village_module(...);   // lib not written yet
