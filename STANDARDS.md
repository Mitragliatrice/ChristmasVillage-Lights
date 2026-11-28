# Standards

Conventions every house follows, so builds and family copies are interchangeable.

## Pins and wires

| Signal | XIAO pad | Wire color | Groove label |
|---|---|---|---|
| 5V | 5V | Red | `+` |
| Data | D10 (GPIO10) -> shifter A, shifter Y -> 330 ohm -> strip DIN | White | `D` |
| GND | GND | Black | `-` |

- 26 AWG silicone wire, one brand for everything (groove dimensions depend on it).
- SN74AHCT1G125 level shifter on every house, in the shifter pocket beside the XIAO. 330 ohm resistor right after its output.
- Grooves run in `+ D -` order to match the strip pads.

## Pixels and WLED

- Pixel indexes are **0-based**.
- Pixel path runs in **room order**; each room is one contiguous WLED segment.
- Segment `stop` is exclusive, like WLED (`{start: 0, stop: 3}` = pixels 0, 1, 2). Segments are saved as boot preset 1.
- LED type SK6812 RGBW, color order GRB (verify per strip batch), auto-white None.
- LED current per pixel: 80 mA. ABL: ~1000 mA big houses, lower for small ones.
- Device name = house slug. Hostname = `village-<slug>`.
- WLED version: pinned in `village.yaml` (16.0.1). Flash per `scripts/FLASHING.md`, then `scripts/provision.py <slug>`.

## Printing

- Units: mm. Lib version tag recorded per house.
- Panel: one piece, printed back face down. Bottom ~1.5 mm black, rest white. Nothing protrudes from the
  back face (recesses only).
- Baffles: printed flat, white / black / white (0.8 mm each), half-dovetail tongue sliding into panel rails.
- Record slicer project (3MF), filament and color-change layer per house.

## Bench test (once, before designing the panel)

1. Flash WLED on one XIAO from install.wled.me (Chrome, USB-C cable).
2. Solder 16 pixels of strip to it per the pin table, shifter and resistor inline, with leads as long as the longest planned.
3. Power through the USB meter on the longest USB cable you plan to use.
4. WLED LED settings: GPIO 10, 16 LEDs, SK6812 RGBW, color order GRB, ABL 1500 mA.
5. Run full white, then fast effects (e.g. Rainbow at max speed, Twinkle) for 30 minutes.
6. Pass: no random flashes, no wrong colors, last pixel behaves like the first.
   Fail: check joints and the shifter wiring first (OE must be tied to GND).

The bench test is just the first real house strip built early: no separate rig needed. Parts: the XIAO,
strip, wire, resistor, USB cable and charger from BOM.md, plus a multimeter. The inline USB power meter is
optional but shows real current draw.

## Pre-install test (every house)

1. Continuity check every joint; confirm 5V/GND are not shorted and polarity is right.
2. Power from the bench, all pixels full white, read current on the USB meter (should match the pixel count estimate).
3. 30-minute soak at full white; nothing warm to the touch, no flicker.
4. Install in the house, check WiFi signal (RSSI) in WLED from where the village sits.
5. Back up cfg/presets (`python scripts/backup.py <slug>`), fill in BUILD.md, commit.
