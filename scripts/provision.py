#!/usr/bin/env python3
"""Push a house's WLED setup from village.yaml over the JSON API.

What it sets: device name (slug), mDNS hostname (village-<slug>), LED output (GPIO, type, color order,
pixel count), auto-white mode, LED mA per pixel, ABL current limit, segments (saved as boot preset 1).

Steps per house:
  1. GET /json/info and check the WLED version matches the pin in village.yaml
  2. POST /json/cfg with the config patch, then reboot (LED hardware changes need it)
  3. lay out segments in /json/state, delete extras, save them as preset 1 (the boot preset)
  4. read config, state and presets back and report anything the device didn't take

Usage:
  python scripts/provision.py victorian                    # one house
  python scripts/provision.py victorian --dry-run          # show the requests, touch nothing
  python scripts/provision.py victorian --address 192.168.1.50   # first time, before mDNS works
  python scripts/provision.py --all --allow-placeholder --dry-run
"""

from __future__ import annotations

import argparse
import sys
import time

import village as vlib
import wled


def provision(house, client: wled.WLEDClient, pinned_version: str | None, *, force_version=False,
              sleep=time.sleep, log=print) -> list[str]:
    """Provision one house. Returns a list of problems found on read-back (empty = all good)."""
    info = client.info()
    ver = info.get("ver")
    log(f"{house.slug}: WLED {ver} ({info.get('release', '?')}) at {client.address}")
    if pinned_version and ver != pinned_version:
        msg = f"{house.slug}: device runs WLED {ver}, village.yaml pins {pinned_version}"
        if not force_version:
            raise wled.WLEDError(msg + " (flash or OTA first, or pass --force-version)")
        log("  warning: " + msg)

    patch = wled.build_cfg_patch(house)
    log(f"  config: {house.pixel_count} px on GPIO{house.data_gpio}, {house.led_type} "
        f"{house.color_order}, {house.led_ma} mA/px, ABL {house.abl_ma} mA, name {house.slug}, "
        f"mDNS {house.hostname}")
    client.set_cfg(patch)

    log("  rebooting to apply LED hardware settings")
    client.reboot()
    sleep(3)
    new_mdns = f"{house.hostname}.local"
    if client.address.endswith(".local") and client.address != new_mdns:
        log(f"  mDNS name changed, reconnecting as {new_mdns}")
        client.address = new_mdns
    client.wait_online(timeout=60, sleep=sleep)

    existing = [s.get("id", n) for n, s in enumerate(client.state().get("seg", []))]
    seg_state = wled.build_segments_state(house, existing)
    names = ", ".join(f"{s['n']}[{s['start']},{s['stop']})" for s in seg_state["seg"] if "n" in s)
    log(f"  segments: {names}")
    client.set_state(seg_state)
    client.set_state({"psave": wled.BOOT_PRESET_ID, "n": wled.BOOT_PRESET_NAME, "ib": True, "sb": True})

    problems = []
    cfg = client.cfg()
    problems += [f"cfg {p}" for p in wled.diff_subset(patch, cfg)]
    state = client.state()
    got = [(s.get("n"), s.get("start"), s.get("stop")) for s in state.get("seg", [])]
    want = [(s["n"], s["start"], s["stop"]) for s in seg_state["seg"] if "n" in s]
    if got != want:
        problems.append(f"segments: expected {want}, got {got}")
    if str(wled.BOOT_PRESET_ID) not in client.presets():
        problems.append(f"preset {wled.BOOT_PRESET_ID} was not saved")
    return problems


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    vlib.add_common_args(p)
    p.add_argument("--all", action="store_true", help="provision every house in village.yaml")
    p.add_argument("--address", help="IP/host to use instead of village.yaml (one house only)")
    p.add_argument("--allow-placeholder", action="store_true", help="allow houses marked placeholder")
    p.add_argument("--force-version", action="store_true", help="continue if WLED version != pin")
    args = p.parse_args(argv)

    if not args.houses and not args.all:
        p.error("name a house (e.g. victorian) or pass --all")
    village, houses = vlib.houses_from_args(args)
    if args.address:
        if len(houses) != 1:
            p.error("--address works with exactly one house")
        houses[0].address = args.address

    failed = 0
    for house in houses:
        if house.placeholder and not args.allow_placeholder:
            print(f"{house.slug}: skipped, marked placeholder in village.yaml (--allow-placeholder)")
            failed += 1
            continue
        if args.dry_run:
            transport = wled.DryRunTransport(house.slug, wled.fake_for_house(house))
            client = wled.WLEDClient(house.address, transport)
            sleep = lambda s: None  # noqa: E731
        else:
            client = wled.WLEDClient(house.address, timeout=args.timeout)
            sleep = time.sleep
        try:
            problems = provision(house, client, village.wled_version, force_version=args.force_version,
                                 sleep=sleep)
        except (wled.WLEDError, vlib.VillageError) as e:
            print(f"{house.slug}: FAILED: {e}")
            failed += 1
            continue
        if problems:
            failed += 1
            print(f"{house.slug}: device did not take every setting:")
            for prob in problems:
                print(f"    {prob}")
        else:
            print(f"{house.slug}: OK" + (" (dry run, simulated device)" if args.dry_run else
                                         f". If its story is loaded, re-run: python scripts/season.py {house.slug}"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
