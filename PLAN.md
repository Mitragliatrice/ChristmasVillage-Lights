# Plan and design decisions

Decided in the planning conversation on 2026-11-27. Each item says what we chose and why.

## The village

- 9 ceramic houses today, one new house every year. Plus a tree in the main court with a small light hole.
- Houses are hollow ceramic with an open bottom (e.g. the Victorian: Byron Molds 1988 mold, painted 2017).
- Some houses have multiple rooms/floors (Victorian); some are one big room (bank, church).
- Houses poured from the same mold can still differ slightly (firing shrinkage), so every house file has a
  **fit clearance** parameter.
- Nothing is glued or permanently attached to the ceramics. The module sits inside / under the house.

## Controller: one board per house

- **Seeed XIAO ESP32-C3** in every house (and one for the tree), running **WLED**.
- Why: fully modular. Each house is self-contained, only a USB-C power cable comes out, no data wiring between
  houses, and adding a house each year is just another board.
- Chosen over the C3 Super Mini because the XIAO has an **external U.FL antenna** (Super Mini's onboard antenna
  is hit or miss). Ceramic itself barely blocks WiFi; nearby wires and metal do.
- Buy the **plain** version (no pre-soldered headers). Wires solder directly to pads; headers add height and
  push-on connectors loosen during yearly storage.
- U.FL connectors are only rated for a few mating cycles: connect once, strain-relief the cable, leave it.
- Data pin: **D10 (GPIO10)**, on the same edge as 5V and GND so all three wires leave one side of the board.
  Avoid D8/D9 (GPIO8/9 are boot strapping pins). Verify against Seeed's pinout diagram before soldering.
- **3.3V data into 5V SK6812 is technically out of spec** (they want ~3.5V). It usually works on 1 to 2 inch
  leads. **Bench-test before designing the panel:** one XIAO, a 16-pixel strip, short fat USB cable, cold
  room, full white. **Decision: a level shifter is standard on every house** (see "Level shifter" below),
  so the bench test is just the first-house test.
  Either way the panel gets an **optional shifter slot** beside the XIAO pocket. If a shifter is fitted,
  the resistor goes after it.
- If WiFi is weak anywhere: aim the antenna out the open bottom / away from wiring first, then add a cheap
  access point near the village.

## LEDs

- **SK6812 RGBW, warm white (~3000K), 5V, 60 LEDs/m** (BTF-LIGHTING). Same type in every house.
  - RGBW because RGB-mixed "warm white" looks pink/green. Warm white chip gives the cozy incandescent look;
    brighter/crisper white is still possible by mixing RGB on top (e.g. the bank).
  - 60/m, not 120/144/m: we cut into short runs, so density doesn't add brightness. 60/m has bigger pads,
    room to cut, and a pixel is never more than ~8 mm from where we want it.
- **Turrets, gables, steeples:** single pixels cut from the same strip, wired with silicone wire
  (chained off the end of the house's run). Same LED, same white, same data line. Decided against the
  PMD Way pre-wired RGBW string (cost) and RGB fairy wire (RGB can't share a data line with RGBW).
- **Tree:** RGB fairy wire (3-wire, 5V, WS2812B-type) on its own XIAO. Colton also has WS2812B (RGB) on hand.
  Never mix RGB and RGBW on one data line; if ever needed, use a second WLED output pin.
- Brightness: plenty. Expect houses to run at 20 to 50%.

## Wiring: fewest solder joints

- **One continuous strip run per floor**, routed past every window group in room order. Unused pixels between
  windows are turned off in WLED (or used as dim fill).
- **Riser between floors is 3 wires, not folded strip.** Folds risk hairline cracks, and a wire riser lets each
  floor's pixel row sit at exactly the right height (strip pixels are on a fixed ~16.7 mm grid).
- The **330 ohm data resistor** is soldered inline as part of the data wire (no extra joints).
- Typical joint count: ~6 for a one-floor building, ~12 for two floors, +6 per turret/gable pixel.
- Plan the path in **room order** so each room is a contiguous pixel range (clean WLED segments).
- Start of the strip sits right next to the board pocket so the lead wires are an inch or two long.

## The printed module

- **Back wall panel, not a center post.** The panel stands just inside the back wall of the house.
  - **Front face (lit side):** printed white to bounce light forward. Strip channels, pixel arms/brackets,
    side "wings" that wrap row ends forward toward side windows, slide-in baffles.
  - **Back face (dark side):** XIAO pocket, antenna patch recess, wire routing, USB-C exit, house name label.
- Backs of houses are the dark side. Back windows are not lit individually. **Light leaking out the back is
  fine** (decided 2026-11-28 on the Victorian, whose back is fully windowed); only bleed between rooms on the
  front matters.
- **Base:** an **L-foot** keeps the panel standing by default. **A house can choose a full platform instead**
  (Colton, 2026-11-28, on the Victorian): a thin plate running forward from the panel's foot that fills most
  of the bottom opening. It keeps the tall panel from tipping, gives the module a white floor to bounce
  light, carries locating bumpers that center the module in the opening, and has a channel for the USB
  cable. It still has to pass through the opening. Changed from "not a full base plate".
- **Floor shelf (optional, per house):** a horizontal shelf sticking straight out of the panel front at the
  floor line, printed as part of the panel (grows straight up from the bed, no supports). Upper-floor baffles
  sit on it, the riser passes through a notch at one end. It must fit through the opening like everything
  else, so it won't seal against the front wall; it blocks most floor-to-floor bleed, not all. Added
  2026-11-28 for the Victorian (bedtime room by room needs a dark upstairs while downstairs is lit).
- **Baffles are optional** per house (`rooms` parameter). One-room buildings get none and use 2 to 3 pixels
  spread wide as a single segment.
- **One row of pixels per floor** by default. Tall windows (church, bank) may need 2 rows or a diffuser: test.
- **Diffusion:** keep pixels 10 to 20 mm back from windows, or add thin white PLA / vellum behind windows.
- **Wire channels for each individual wire** (not a bundled 3-wire channel):
  - 3 parallel grooves sized for one 26 AWG silicone wire each, with snap-in lips.
  - Groove labels `+`, `D`, `-` debossed next to each groove.
  - A small crossover where needed so wires reach the strip pads (`+`, `D`, `-`) in order without twisting.
  - Data groove widens to hold the inline resistor body.
  - Same treatment up the riser and to turret pixels.
  - Chamfered pass-through holes front to back, gentle bends only, strain-relief clamp at the USB-C exit.
  - Antenna cable gets its own channel, on the opposite side from the data wire.
- **Antenna:** the patch sticks to the **back face** of the panel, in its own shallow recess, upper middle (or mid-height on a short panel),
  away from the data wire and the riser, facing the house's back wall (ceramic barely blocks WiFi). Changed
  2026-11-28 from an in-plane tab off the side edge: on the Victorian a tab won't fit through the bottom
  opening, and with the panel standing ~10 mm off the back wall there's room behind it. Make the recess
  size parametric (measure the actual patch).
- **Single-pixel holder** in lib: a clip that grips one cut pixel by its edges with a stub to mount on a
  post or turret tube.
  - **Optional hood** (Colton, 2026-11-28): a short tube around the pixel (~12 mm inside, ~15 mm long, length
    per house; it must stay inside the bottom opening's footprint, so on a tight house it is a recessed pocket), so a turret or steeple pixel lights only its own pocket and doesn't spill into the room it
    stands in. Printed as part of the holder, open end first on the bed.
- **House name label** debossed ~0.6 mm on the back face, letters 5 to 6 mm tall, printed in a second color.
  Separate parts (arms, baffles) get a short tag like `VIC`. Note: a layer color change only works with the
  label face flat on the bed, and recolors that whole layer, not just the letters. Multi-material painting
  in the slicer avoids that if the printer supports it.
- **Print orientation (decided): panel prints in one piece, back face down.**
  - Everything that sticks out goes on the **front** (foot, pixel arms, wings, strip channels, baffle rails),
    so it all grows straight up from the bed with no supports.
  - The **back face stays flat**: every back feature is a recess (XIAO pocket, shifter slot, wire grooves,
    USB strain-relief slot, name label). Pockets open at the bed and their roofs bridge (~20 mm is fine in
    PETG). Wire-groove snap lips sit at the first layer, so the groove test coupon prints the same way.
  - Each house = one panel print + 0 to 3 flat baffles. One-room houses (bank, church) are a single print.
- **Baffles slide in on a half-dovetail.**
  - Two rails on the panel front form a slot at each room boundary; the baffle's back edge has a matching
    tongue. One flank straight, one angled (~18 degrees): the baffle prints flat with its straight flank on
    the bed, and the panel's slot prints face-up, both support-free.
  - Slides in from the top; the slot is closed at the foot end as a stop. Assemble on the table, then lower
    the house over the module, so the assembled module never has to pass through the bottom opening.
  - The rails stop above and below the strip row, and each baffle has a notch over the strip and its channel.
  - Starting clearance ~0.25 mm per side (PETG); tune with a dovetail sample on the test coupon.
  - Why: no snap clips to fatigue over yearly storage, positive alignment, and the overlapping joint blocks
    light where a clip would leave a gap. Slot positions are fixed per house in its house file.
  - **Reinforce every joint** (Colton, 2026-11-28): the dovetail rails, the baffle tongues and the shelf ledges.
    - Slicer: lib exports a small **modifier STL** for each part that covers each joint plus ~3 mm around it,
      through the full thickness. In Bambu Studio it is loaded as a modifier with 5 walls, 100% infill and
      5 top/bottom layers; the rest of the part keeps normal settings. The saved `.3mf` project goes in
      `houses/<slug>/stl/` so the modifiers are reproduced exactly.
    - Geometry: the panel's rails grow straight up from the print bed, so pulling a baffle away from the panel
      loads them across layer lines (PETG's weak direction). Give each rail a ~1 mm fillet at its root and
      a root at least 3 mm wide, and keep the angled flank short. Baffle tongues and shelf ledges print in
      plane, which is the strong direction.
    - The test coupon's dovetail uses the same modifier, so the fit test is also a strength test.
- **Light bleed:** white PETG is translucent, so color is set by layer height (cheap on the H2C: a few
  layer color changes per part, no painting or modifiers).
  - **Baffles:** printed flat, white / black / white sandwich, 0.8 mm each (2.4 mm total). The black core
    blocks room-to-room bleed; the white faces bounce light out each room's windows. Fallback: solid black
    2 mm (slightly dimmer rooms).
  - **Panel:** printed back-face down. Bottom ~1.5 mm black (hides electronics; blocking light out the back
    is no longer required, see above),
    everything above white (front skin, channels, arms, wings grow upward without supports). This also sets
    the panel's print orientation. The label on the black back face is painted white in the slicer.
  - Some bleed (mostly around baffle edges where they meet the ceramic) is accepted for the first rounds.
    Revisit only if it looks bad on a real house.
  - **Soft foam edges are an optional hand fix, not a printed feature** (Colton, 2026-11-28). Rooms are wider
    and deeper than the bottom opening, so rigid baffles and shelves stop short of the ceramic walls. If that
    gap shows on a real house, glue a strip of 2 mm black craft foam to the baffle or shelf edge and trim it
    with scissors. No edge beads or slots are printed for it: they complicate the baffles and their
    dovetails for something that may not be needed. Record any foam added in the house's BUILD.md.
- **Material: PETG.** The village is stored in a hot attic and PLA parts deformed there last year.
- **Printer: Bambu Lab H2C** (multi-color), so labels are painted a second color in the slicer, not done
  with a whole-layer color change.
- **Wire groove starting dims** (26 AWG silicone is ~1.5 mm OD, varies by brand): 1.7 to 1.8 mm wide, 2.0 mm
  deep, 0.2 to 0.3 mm snap lips, walls at least 1.2 mm, ~3 mm pitch. **Print a test coupon first**
  (wire grooves + a short baffle dovetail, printed in the real orientation), and buy one wire brand for
  everything.
- **Check each real house before modeling:** is there a cord notch in the rim, or does the USB cable need to
  exit under the edge (a USB-C plug overmold is 25 to 30 mm long)? Measure the bottom opening vs the
  interior: the panel and wings must fit through the opening.
- Measure the actual strip width (10 vs 12 mm) before modeling strip channels.

## Power

- **20-port USB-A charging station, 180W, 5V 3A per port** (YiMoXiuYuan, ASIN B0G1C6YNV6). Room to grow.
- **USB-A to USB-C cables**, lengths per layout; right-angle USB-C end preferred so it lies flat.
- Worst case per pixel ~70 to 80 mA (full RGBW white). Biggest house (~16 pixels) peaks ~1.1 to 1.3 A.
- Set **WLED current limit (ABL) to ~1000 mA** for big houses, lower for small ones, with LED current set to
  ~80 mA per pixel. (A 2000 mA limit would never kick in, so it protects nothing.)
- The charger is 180W across 20 ports = ~1.8A average per port at 5V, not 3A on every port at once. Fine at
  real loads. It's an unknown brand left on unattended: **buy it first, check for a safety listing (UL/ETL),
  and run the overnight low-current test before ordering everything else.**
- Use **3A-rated USB cables** (20 to 22 AWG power conductors). Thin cables drop noticeable voltage at 1A+.
- **Verify the XIAO power path:** believed to be USB VBUS straight to the 5V pad (fine at ~1A). Check Seeed's
  schematic. If it isn't, tap 5V from a USB-C breakout ahead of the board.
- Optional on big houses: 100 to 470 uF capacitor at the strip input (brownout on off-to-full-white jumps).

## Software

- WLED on every board. Name everything by the house slug.
- Each house's rooms are WLED segments (contiguous pixel ranges).
- Village "story": each house tells its own storyline (below), plus a Santa flyover sweep across the village.
  The village-wide live shows (evening, bedtime room by room, morning with the bakery first) were retired
  2026-11-28 (Colton): the houses' own stories cover them. Bakery-first and church/bank-on-their-own-schedule
  now belong in those houses' stories.
- **Every house has a storyline (decided 2026-11-28).** Written with Colton as each house is built and saved
  in the house folder: `STORY.md` (the story in words) and `story.yaml` (the same story as timed scenes on a
  story clock, per room, using named looks like candle, fireplace, nightlight). `show.py story` plays every
  house's story on one shared clock, compressed or at real times of day (`--clock wall`, catching up on
  scenes already past). The house's WLED script is its story; change both files together.
- **The December season runs on each board (decided 2026-11-28, Colton).** The village goes up around Dec 1 and
  runs ~30+ days unattended. Each story.yaml has a `nightly` (weeknight) story, an optional `weekend` story
  (Friday and Saturday nights, `season.weekend_nights`), and date variants (Christmas Eve, Christmas Day). `scripts/season.py` compiles them into WLED presets (one per scene), a playlist per night, and WLED timers
  with date ranges that start the right playlist each evening; boards keep time over WiFi (NTP, time zone in
  `village.yaml` `season:`). Santa's sweep is compiled into every house's Christmas Eve playlist, offset by
  its `show.x`. Why on the boards: no computer has to stay on all month, and each house keeps its story through
  power blips (modular, like the rest of the design). Limits (checked in the WLED v16.0.1 source): 64 timers
  on ESP32-C3, date ranges may wrap past New Year, presets 1-250, 100 playlist entries. Weeknight/weekend uses
  weekday-masked timers (two per run of regular nights); the Victorian's whole season uses 9. **Sunset start (2026-11-28, Colton):** a night's first
  scene can be `at: sunset`, run by a WLED sunset timer from the board's latitude/longitude
  (`season.latitude/longitude`); all later scenes stay on the clock. **Catch-up (2026-11-28, Colton):** each
  night also gets a timer every hour (`season.catch_up_minutes: auto`, wider if 64 timers run short) that
  sets every room to where the story is and plays on, so a rebooted or fiddled-with board rejoins within the
  hour. Regular nights use season-long timers; special dates are listed after them and win on their date
  (WLED applies the last matching timer in a minute), which keeps the Victorian at 60 timers with hourly
  catch-up. **Runs of dates (2026-11-30, for the school's Christmas break):** a `dates` key like
  `"12-26..01-06"` gives a run of dates one story, compiled as one set of timers over the run (listed before
  single dates, so a single date inside the run still wins on its night). **Idle look (2026-11-28, Colton):** boot preset 1 is a dim nightlight (the story's `idle:`, else
  how a weeknight ends), not every room on. **Nightlight look (2026-11-29, Colton):** one pixel of the room at a
  moderate level (segment spacing), not the whole room at minimum, because very dim levels step visibly. **Other locations:** a copy of the village overrides time zone
  and location in a gitignored `village.local.yaml`.
  Stories never switch the board's master power off (WLED pauses playlists while it is off) and each night's
  first scene resets master brightness, so one odd night can't carry into the next. Turning a house off in the
  app pauses its story; choosing an effect or preset in the app stops it until the next catch-up timer.
- **Santa's Christmas Eve visit is a whole-village story (decided 2026-11-29, Colton; not built yet).** It
  replaces the flash sweep, which stays in `season.py` only until the visit is built. Shape: the church is the
  heart of the evening, the village goes to bed early and hushes, then Santa goes building to building (about
  a minute each) and the town tree is the finale. The toy shoppe is the showpiece: full color, pulsing,
  "magic is happening". It runs two ways (Colton, 2026-11-29): by itself at midnight on Dec 24, lights only
  (the real one), and on demand as a told story. The on-demand story is started from a phone and **advances
  on a tap**, part by part; each part plays Colton's recorded voice, music and sound effects from the phone
  (to a Bluetooth speaker behind the tree) while the village acts it out. The story page is meant to be
  served from a village board along with the village app, and the whole event should be contained on the
  boards so it works for other families. Voice: we write the script and Colton generates it with ElevenLabs
  (his trained voice), one clip per part. **Each building carries its own chapter (agreed 2026-11-29):** a
  board has 960 KB of file storage (WLED 16.0.1 `spiffs` partition) and serves files kept there, so each
  building's board holds its own part's clip, shared parts and a music loop sit on the tree or church board,
  and the page assembles the story from the buildings present; the phone plays the sound. Check on hardware:
  free space after presets and how fast a board serves a clip. **Second phase:** a separate "village voice"
  sound module (own amp and speaker, own firmware) that plays the same clips and month-long sounds without a
  phone; the XIAO ESP32-C3 has Bluetooth LE only, so it cannot play to a Bluetooth speaker. There is no 9 PM
  run. The village sits in clusters under the tree, not along a
  street, so the visit follows an ordered **route** of buildings, not the left-to-right `show.x`. The visit is
  defined once for the village as named beats with a default reaction for any building, and a building's
  story may override its part, so it works for any set of buildings. The **town tree** (ceramic, plastic
  bulbs lit by one light inside) is planned as its own building with a controller; it can only dim, brighten
  and shimmer as a whole. Colton also wants a **bedtime story** to read to the kids while the village acts it
  out (draft: "The Night Santa Came to the Village", one part per building, so parts can change as each
  building's story is written). The shared story, route, parts and script are in `VILLAGE_STORY.md`, and
  every building's STORY.md carries its own part in a "Santa's visit" section (folders for all eleven
  buildings exist as placeholders in `houses/` and `village.yaml`). Colton's village: three houses (Victorian, blue house, cottage), school,
  church, general store / post office, library, toy shoppe, train station, farm, town tree. The story gets
  fleshed out as each building's own story is written. **Chimney lights (Colton, 2026-11-30; the ceramic chimneys are hollow):** one pixel shining up each chimney, shielded
  from the rooms, as a shared lib part. The school has no chimney, so its open bell cupola gets the light (`chimney_bell`) under the same rule, and Santa comes down the bell rope (Colton, 2026-11-30). Same rule as the tree: low or moderate all month, really bright only
  during Santa's visit, so the bright moments mean something. **In the scripts (2026-11-30):** a chimney light is
  a WLED segment whose name starts with `chimney`, wired last in the chain. `story.py` refuses a chimney above
  120 of 255 outside a scene marked `santa: true`, and `all` never lights one. Until the shared visit is built,
  a building writes its own stop as `santa: true` scenes at the times in `VILLAGE_STORY.md` "The midnight
  timetable" (scene times may carry seconds, `24:01:15`); `season.py` drops the flash sweep for that building. `santa: true` scenes raise the board's master brightness
  from `default_bri` (90) to 255 and the next scene puts it back, so Santa's moments (the toy shoppe, the tree's
  finale) are the only time anything runs at full power; rooms a Santa scene doesn't mention are turned down by
  the same factor so they don't jump, and catch-up snapshots carry the same levels.
- Back up each house's WLED config/presets into its folder so copies can be restored. WiFi passwords are
  believed to live in `wsec.json` (never commit it); `cfg.json` still holds the SSID, static IP and mDNS name,
  so strip those before committing. Verify on the pinned version.
- **Pin one WLED version** for the whole village and record it in village.yaml. **Pinned: WLED 16.0.1**
  (ESP32-C3 build), chosen 2026-11-28 as the current stable release (newest tag; 17.0 is still in development
  on `main` with no beta yet). Confirm on the first-house bench test
  (checklist at the end of `scripts/FLASHING.md`).
- WLED LED setup: type SK6812 RGBW, color order GRB (verify on the first strip), auto-white mode None so
  scripts drive the white channel explicitly.
- mDNS hostnames can be flaky: scripts support an optional per-site IP override file; DHCP reservations
  recommended.
- OTA script that loops over village.yaml and updates each board (confirm the update endpoint on the pinned
  version).
- Pixel indexes are **0-based** everywhere (WLED's convention).
- Segment ranges in village.yaml use WLED's convention: `stop` is **exclusive** (`{start: 0, stop: 3}` = pixels
  0 to 2), so values copy straight into WLED.
- **Scripts (decided 2026-11-28):** `scripts/provision.py` pushes each house's config from village.yaml over
  `/json/cfg` and saves its segments as **boot preset 1**; `backup.py` uses `/json/cfg` + `/presets.json` and
  never downloads `wsec.json`; `show.py` (story preview, santa) builds a timeline first so
  `--dry-run` needs no hardware; `ota.py` updates one house at a time and stops at the first failure. Every
  script takes `--dry-run`. A house's left-to-right position for Santa (`x`) lives in a `show:` block in village.yaml. The IP override file is `hosts.local.yaml`
  (gitignored). Houses not yet measured are marked `placeholder: true` and provision.py refuses them
  without `--allow-placeholder`.
- **Lib versioning:** tag lib releases (`lib-v1`, ...). Each house records the lib tag, OpenSCAD version and
  slicer project (3MF with filament and color-change settings). Committed STLs are the frozen artifact, so a
  later lib change never breaks an old house.

## Reproducing for family

1. Print the house's STLs.
2. Follow its BUILD.md (pixel map, wire lengths, pins).
3. Flash WLED, restore that house's cfg/presets, set their WiFi.
4. Run the same scripts with their hostnames. Adjust fit clearance if their casting differs.

- **Later, not designed yet (Colton, 2026-11-28):** a family who is gifted a village should be able to set it
  up, manage all their buildings as one village, and add new buildings easily, without Python or YAML.
  Until that is designed, keep things compatible with it: per-copy settings in one place
  (`village.local.yaml`, `hosts.local.yaml`), each house self-contained in `houses/<slug>/`, boards that run
  with no computer, and scripts a future app could call.

## Level shifter (standard on every house)

- Part: **SN74AHCT1G125DBVR** (single gate, SOT-23-5) soldered onto a **SparkFun BOB-00717** SOT23 to DIP adapter (11.7 x 8.6 mm), both from DigiKey, so it can
  be hand-soldered and has proper pads. Fallback if unavailable: SN74AHCT125N (DIP-14), using one gate.
- Wiring (SOT-23-5 pinout, verify against the datasheet):
  - pin 1 OE  -> GND (always enabled)
  - pin 2 A   <- XIAO D10
  - pin 3 GND -> GND
  - pin 4 Y   -> 330 ohm resistor -> strip DIN
  - pin 5 VCC <- 5V
- It's powered from 5V, so its output swings to 5V and the strip reads it cleanly.
- Fits in the reserved **shifter slot** beside the XIAO pocket: ~13 x 10 mm pocket for the adapter board,
  in-line with the data groove, so the data wire runs XIAO -> shifter -> resistor -> strip.
- Adds ~5 solder joints per house (plus soldering the chip to its adapter).
- Why standard: out-of-spec 3.3V data can glitch later (new strip batch, different cable, temperature),
  and family copies will run on different chargers and cables. One identical build everywhere.
- The 330 ohm resistor stays, moved to right after the shifter output (damps ringing, protects the chip
  output and pixel 0).

## Decided after review

- PETG for all modules.
- Level shifter is standard on every house (changed from "only if the bench test fails").
- No polyfuse per house. Risk is low at 5V from a port with its own short protection; the pre-install
  test catches shorts. Revisit if the charger turns out to lack short-circuit protection.

## Next steps

0. Buy the charger first: check for a safety listing, run the overnight low-current test.
   Then the first-house bench test: one XIAO + level shifter + 330 ohm resistor + 16-pixel strip, on the
   real charger and a real 3A cable, full white, in a cold room. This proves the standard build (shifter
   wiring, power path, color order), not whether a shifter is needed.
1. Order parts (see BOM.md).
2. Measure the Victorian: inside width x depth of the bottom opening, height to upstairs windows, which walls
   have windows, rooms, turret window heights. Photos with a tape measure in frame.
   Photo pass done 2026-11-28: draft spec and room plan in `houses/victorian/`; caliper list in
   `houses/victorian/MEASURE.md` still to do before modeling.
3. Measure the tree hole diameter. Measure smallest and largest house openings to size the shared lib.
4. Build the shared OpenSCAD lib + the Victorian as house #1, print, test-fit.
5. Quick test now: power a short piece of strip with an SP110E (Colton already owns four) under the Victorian in a dark room to check
   brightness, color and light leaks.
