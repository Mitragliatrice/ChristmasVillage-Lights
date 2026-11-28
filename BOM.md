# Bill of materials

## Per house

| Item | Qty | Notes |
|---|---|---|
| Seeed XIAO ESP32-C3 (plain, with antenna) | 1 | DigiKey 113991054 |
| SK6812 RGBW warm white strip, 5V, 60/m | 3 to 16 pixels | Cut from the shared reel |
| USB-A to USB-C cable | 1 | Length per layout, right-angle C end preferred |
| 26 AWG silicone wire (red / white / black, see STANDARDS.md) | short lengths | Board to strip, riser, turret pixels |
| 330 ohm resistor | 1 | Inline on data wire, after the shifter |
| SN74AHCT1G125DBVR on a SparkFun BOB-00717 adapter | 1 | Level shifter, standard on every house. Adapter has 6 pads, chip 5 pins: record the pad mapping in STANDARDS.md after the first build |
| Printed module | 1 set | Panel, L-foot or platform, brackets, wings, baffles as needed |

## Buy once (shared)

| Item | Link / search |
|---|---|
| DigiKey: Seeed XIAO ESP32C3 113991054 (x15, antenna included, no headers) | https://www.digikey.com/en/products/detail/seeed-technology-co-ltd/113991054/16652880 |
| BTF SK6812 RGBW strip, warm white, 5V, 60/m, 5 m | https://www.amazon.com/dp/B01N0MA729 (select warm white, 5V, 60/m) |
| 20-port USB charging station, 180W, 5V 3A/port | https://www.amazon.com/dp/B0G1C6YNV6 |
| USB-A to USB-C cables (mixed lengths) | https://www.amazon.com/s?k=right+angle+USB+A+to+USB-C+cable |
| 26 AWG silicone wire kit | https://www.amazon.com/s?k=26+AWG+silicone+wire+kit |
| Heat shrink assortment | https://www.amazon.com/s?k=heat+shrink+tubing+assortment |
| DigiKey: Stackpole CF14JT330R 330 ohm 1/4W (x25) | CF14JT330RCT-ND |
| DigiKey: TI SN74AHCT1G125DBVR level shifter (x20, cut tape; DBVR = SOT-23, not DCKR) | https://www.digikey.com/en/products/result?keywords=SN74AHCT1G125DBVR |
| DigiKey: SparkFun BOB-00717 SOT23 to DIP adapter (x15 to 20, 11.7 x 8.6 mm) | https://www.digikey.com/en/products/detail/sparkfun-electronics/BOB-00717/5318740 |
| Inline USB power meter | https://www.amazon.com/s?k=USB+power+meter+inline (current, voltage drop, charger tests) |
| 470 uF 10V capacitors | For larger houses (optional) |
| Kapton tape | U.FL strain relief, insulating the XIAO's underside pads |
| White PETG, black PETG (panel back + baffle cores), contrast color for labels | PETG because of attic storage |

Note: USB cables must be 3A rated (20 to 22 AWG power conductors). Buy the 26 AWG wire from one brand.
Strip: confirm IP30 (bare, no silicone coating), white PCB, warm white, then measure its width.

## Tree

| Item | Notes |
|---|---|
| XIAO ESP32-C3 + USB cable | From the 3-packs |
| 3-wire 5V addressable fairy wire (WS2812B-type, RGB) | https://www.amazon.com/s?k=WS2812B+addressable+LED+fairy+string+5V+3+wire (bare leads, not USB/remote) |

## Tools

Fine-tip soldering iron, flux, multimeter (check 5V/GND before plugging in), flush cutters.
