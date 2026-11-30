// The general store and post office. Not measured yet: every value below is still the template default.
// All units mm. This file only sets parameters and calls lib/ modules.
// Record the lib tag this house was built against: lib_version = "lib-v1";

house_name    = "The general store and post office";  // debossed on the back face
house_tag     = "GEN";       // short tag for loose parts
fit_clear     = 1.0;         // clearance to the ceramic

// Ceramic measurements
opening_w     = 0;           // inside width of the bottom opening
opening_d     = 0;           // inside depth of the bottom opening
interior_w    = 0;           // widest inside width above the opening
interior_d    = 0;
cord_notch    = false;       // does the rim have a cord notch?
usb_exit_side = "back";      // back | left | right

// Panel
panel_t       = 3.0;         // thick enough to stop light bleed
rooms         = 1;           // count; 1 = no baffles (names live in village.yaml segments)
floor_rows_z  = [];          // height of each pixel row (window centers)
side_wings    = [false, false]; // [left, right] wrap row ends toward side windows
extras        = [];          // single-pixel holders: [[x, y, z], ...]

// Electronics
shifter_slot  = true;        // optional SN74AHCT1G125 slot beside the XIAO pocket
antenna_side  = "left";      // keep opposite the data wire
antenna_z     = 0;           // flag height

// include <../../lib/village.scad>
// village_module(...);      // lib not written yet
