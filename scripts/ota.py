#!/usr/bin/env python3
"""Update every house to the WLED version pinned in village.yaml, over WiFi (OTA).

Download the release binary for the XIAO ESP32-C3 first (see scripts/FLASHING.md) and either pass it
with --firmware or drop it in scripts/firmware/ (gitignored) under the name in village.yaml
(wled.firmware_file).

Per house, one at a time:
  1. GET /json/info; skip if already on the pinned version (unless --force)
  2. refuse if the device's build (info.release, e.g. ESP32-C3) doesn't match the binary
  3. POST /update with the binary, wait for the reboot, confirm the new version
The run stops at the first failure so a bad binary can't take down the whole village (--keep-going
to override). Back up first: python scripts/backup.py

Usage:
  python scripts/ota.py --dry-run
  python scripts/ota.py                                   # every house
  python scripts/ota.py victorian --firmware ~/Downloads/WLED_16.0.1_ESP32-C3.bin
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import village as vlib
import wled

FIRMWARE_DIR = Path(__file__).resolve().parent / "firmware"


def check_firmware_name(filename: str, version: str | None, release: str | None) -> list[str]:
    problems = []
    if version and version not in filename:
        problems.append(f"firmware {filename!r} doesn't mention pinned version {version}")
    if release and release.lower() not in filename.lower():
        problems.append(f"firmware {filename!r} doesn't mention build {release}")
    if not filename.endswith(".bin"):
        problems.append(f"firmware {filename!r} is not a .bin")
    return problems


def update_house(house, client: wled.WLEDClient, firmware: bytes, filename: str, version: str,
                 release: str | None, *, force=False, sleep=time.sleep, log=print) -> str:
    """Returns 'skipped' or 'updated'. Raises WLEDError on failure."""
    info = client.info()
    current = info.get("ver")
    dev_release = info.get("release")
    if current == version and not force:
        log(f"{house.slug}: already on {version}, skipped")
        return "skipped"
    if release and dev_release and dev_release != release:
        raise wled.WLEDError(f"{house.slug}: device build is {dev_release}, firmware is for {release}")
    log(f"{house.slug}: {current} -> {version} ({len(firmware) // 1024} KiB)")
    client.upload_firmware(firmware, filename)
    sleep(8)  # flash write + reboot
    info = client.wait_online(timeout=90, sleep=sleep)
    if info.get("ver") != version:
        raise wled.WLEDError(f"{house.slug}: rebooted but reports {info.get('ver')}, expected {version}")
    log(f"{house.slug}: now on {version}")
    return "updated"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    vlib.add_common_args(p)
    p.add_argument("--firmware", help="path to the WLED .bin (default: scripts/firmware/<wled.firmware_file>)")
    p.add_argument("--force", action="store_true", help="reflash houses already on the pinned version")
    p.add_argument("--keep-going", action="store_true", help="continue to other houses after a failure")
    args = p.parse_args(argv)

    village, houses = vlib.houses_from_args(args)
    version, release = village.wled_version, village.wled_release
    if not version:
        p.error("village.yaml has no wled.version pinned")

    fw_path = Path(args.firmware).expanduser() if args.firmware else FIRMWARE_DIR / (village.firmware_file or "")
    filename = fw_path.name
    for prob in check_firmware_name(filename, version, release):
        print("warning: " + prob)
    if fw_path.is_file():
        firmware = fw_path.read_bytes()
    elif args.dry_run:
        print(f"(dry run: {fw_path} not found, using a stand-in binary)")
        firmware = b"\0" * 1024
    else:
        print(f"firmware not found: {fw_path}")
        return 2

    counts = {"updated": 0, "skipped": 0, "failed": 0}
    for house in houses:
        if args.dry_run:
            fake = wled.fake_for_house(house)
            fake.version = "0.15.3"  # pretend the house is one version behind
            client = wled.WLEDClient(house.address, wled.DryRunTransport(house.slug, fake))
            sleep = lambda s: None  # noqa: E731
        else:
            client = wled.WLEDClient(house.address, timeout=args.timeout)
            sleep = time.sleep
        try:
            counts[update_house(house, client, firmware, filename, version, release,
                                force=args.force, sleep=sleep)] += 1
        except wled.WLEDError as e:
            counts["failed"] += 1
            print(f"{house.slug}: FAILED: {e}")
            if not args.keep_going:
                print("stopping (use --keep-going to continue with the other houses)")
                break
    print(f"updated {counts['updated']}, already current {counts['skipped']}, failed {counts['failed']}"
          + (" (dry run, simulated devices)" if args.dry_run else ""))
    return 1 if counts["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
