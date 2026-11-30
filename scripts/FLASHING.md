# Flashing WLED on a XIAO ESP32-C3

Every house (and the tree) runs the same WLED version, pinned in `village.yaml`:

```yaml
wled:
  version: "16.0.1"
  release: ESP32-C3
  firmware_file: WLED_16.0.1_ESP32-C3.bin
```

Flash a board once over USB. After that, settings come from `provision.py` and updates from `ota.py`,
both over WiFi.

## What you need

- The XIAO ESP32-C3 with its **U.FL antenna already connected** (connect it once, strain-relief it, leave
  it; the connector is only good for a few mating cycles). Running WiFi without the antenna gives a weak,
  flaky signal.
- A USB-C **data** cable (some charge-only cables have no data lines).
- Desktop **Chrome or Edge** (the web installer uses Web Serial; Firefox and Safari don't have it).
- The WiFi name and password for the network the village will live on.

## 1. Flash with install.wled.me

1. Open <https://install.wled.me> in Chrome or Edge.
2. Pick the version that matches `wled.version` in `village.yaml` (16.0.1). If the installer's newest
   version is different, still pick 16.0.1 if it's listed; if it isn't, flash what's offered and
   `ota.py` will bring the board to the pinned version in step 4.
3. Pick the plain build (not Ethernet, not audio-reactive), then **Install** and choose the board's serial
   port.
   - No port shows up? Hold the XIAO's **B** (BOOT) button, plug in the USB cable, then let go. That forces
     the ESP32-C3 into its bootloader. Click Install again.
   - First flash of a new board: tick **Erase device** if the installer offers it.
4. When the installer finishes it offers to set WiFi (Improv). Enter the SSID and password there.
   - Skipped it? The board starts its own access point: join **WLED-AP** (password `wled1234`), open
     <http://4.3.2.1>, and set WiFi under Config → WiFi Setup.
5. Note the board's IP address (the installer shows it, or check your router).

## 2. Check the board

Open `http://<ip>` and go to **Info**:

- Version must be **16.0.1** (or whatever `village.yaml` pins).
- Build should say **ESP32-C3**.
- Signal strength: look again once it's inside the house (STANDARDS.md pre-install test, step 4).

Give the board a **DHCP reservation** on the router. mDNS (`village-<slug>.local`) can be flaky, so the
scripts accept an IP override file. Create `hosts.local.yaml` at the repo root (it is gitignored):

```yaml
victorian: 192.168.1.50
tree: 192.168.1.51
```

## 3. Push the house's settings

```bash
pip install -r scripts/requirements.txt
python scripts/provision.py victorian --dry-run --allow-placeholder   # see exactly what will be sent
python scripts/provision.py victorian --address 192.168.1.50          # first time, by IP
```

This sets the device name (`victorian`), mDNS hostname (`village-victorian`), LED output on GPIO10
(XIAO D10), SK6812 RGBW, color order GRB, pixel count, 80 mA per pixel, the ABL current limit, and the
room segments, saved as preset 1 and loaded at boot. It reads everything back and lists any setting the
device didn't take. Houses still marked `placeholder: true` in `village.yaml` need `--allow-placeholder`.

Then light all pixels white and confirm colors: if white looks pink or green, or red shows as green, the
strip's color order isn't GRB. Fix `color_order` for that house in `village.yaml`, re-run provision, and
note the batch in BUILD.md.

## 4. Back up, update later

```bash
python scripts/backup.py victorian        # cfg.json + presets.json -> houses/victorian/wled/
python scripts/ota.py --dry-run           # what would update
python scripts/ota.py                     # every house to the pinned version, one at a time
```

For OTA, download the release binary from the WLED GitHub releases page (the file named in
`wled.firmware_file`) into `scripts/firmware/` (gitignored), or pass `--firmware path/to/file.bin`.
`ota.py` skips houses already on the pinned version, refuses a binary whose build doesn't match the
device, and stops at the first failure.

## Changing the pinned version

1. Update `wled.version` and `wled.firmware_file` in `village.yaml`.
2. Back up every house (`backup.py`).
3. OTA one house, check it for a day, then `ota.py` the rest.
4. Re-run `backup.py` and commit the new backups with the village.yaml change.

## Things to verify on the first board (bench test)

These are written into the scripts from WLED's source as best known; confirm them on 16.0.1 and fix the
scripts or this guide if any are wrong:

- [ ] `provision.py` reports no read-back problems (that confirms the cfg.json key names: `hw.led.ins`,
      `ledma`, `maxpwr`, `rgbwm`, `id.mdns`).
- [ ] After reboot the board answers at `village-victorian.local` (mDNS name set from `id.mdns`) and the
      router shows hostname `village-victorian`.
- [ ] Color order GRB is right for the strip batch.
- [ ] WiFi password is **not** in `GET /json/cfg` or `/cfg.json` (it should live only in `wsec.json`).
- [ ] OTA endpoint is still `POST /update` (multipart field `update`). If OTA is refused, check
      Config → Security & Updates: OTA lock off, and any "same network only" restriction.
- [ ] Segments survive a power cycle (boot preset 1).
- [ ] `season.py victorian` reports no read-back problems, and Config → Time & Macros shows the timers with
      their date ranges and weekdays (a weekend timer has only Fri and Sat checked). These were checked against
      the v16.0.1 source (`POST /upload`, `timers.ins` keys, 64 timers, wrapping date ranges, `dow` bit 0 =
      Monday, NTP zone 6 = US Mountain, Candle = effect 88, Fire Flicker = 45), so this confirms the real board.
- [ ] Config → Time & Macros shows today's sunset within a couple of minutes of what `season.py --dry-run`
      prints, and the sunset timers are listed as sunset (not as a clock time).
- [ ] **Two timers in one minute:** on a special date (or with the clock set to Dec 25, 6 PM) the special
      night's preset is the one that ends up playing. The season relies on WLED applying the last matching
      timer in its list (read from `ntp.cpp checkTimers` in v16.0.1, never seen on a board).
- [ ] Pull the power mid-evening: the house comes back in its idle look and rejoins the story at the next
      hour.
- [ ] The Victorian's presets.json is about 40 KB with 150+ presets. Check scenes still change promptly
      late in the file (the last presets are the slowest to load).
- [ ] Set the board's clock a minute before a scene (or edit a timer to fire in 2 minutes) and watch the playlist
      step through scenes.
