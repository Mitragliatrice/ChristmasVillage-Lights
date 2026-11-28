#!/usr/bin/env python3
"""Back up each house's WLED cfg.json and presets.json into houses/<slug>/wled/, credentials stripped.

WiFi passwords live in wsec.json on the device, which this script never downloads. cfg.json still holds
the network name, static IP, gateway, mDNS name and location (for sunset), plus logins for MQTT/Hue and the like, so those are
blanked before writing. Restoring a backup on a family copy means setting their WiFi in the WLED UI and
running provision.py, which puts the mDNS name back.

Usage:
  python scripts/backup.py victorian
  python scripts/backup.py              # every house
  python scripts/backup.py --dry-run    # simulated device, prints what would be written
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import village as vlib
import wled

# Keys whose values are always blanked, wherever they appear (lower-case match).
SENSITIVE_KEYS = {"psk", "pass", "password", "pwd", "token", "key", "apikey", "api_key", "secret",
                  "user", "username"}
# Exact paths blanked in cfg.json (dotted; [] = every list item).
STRIP_PATHS = {
    "nw.ins[].ssid": "",
    "nw.ins[].ip": [0, 0, 0, 0],
    "nw.ins[].gw": [0, 0, 0, 0],
    "nw.ins[].sn": [255, 255, 255, 0],
    "nw.ins[].bssid": "",
    "eth.ip": [0, 0, 0, 0],
    "id.mdns": "",
    "if.ntp.lt": 0,   # latitude / longitude: where the village is
    "if.ntp.ln": 0,
    "if.mqtt.broker": "",
    "if.mqtt.user": "",
    "if.mqtt.cid": "",
    "if.hue.ip": [0, 0, 0, 0],
}
STRIPPED_MARKER = "_stripped"


def _strip_path(node, parts, value):
    if not parts or node is None:
        return
    head, rest = parts[0], parts[1:]
    if head.endswith("[]"):
        items = node.get(head[:-2]) if isinstance(node, dict) else None
        if isinstance(items, list):
            for item in items:
                if rest:
                    _strip_path(item, rest, value)
        return
    if not isinstance(node, dict) or head not in node:
        return
    if rest:
        _strip_path(node[head], rest, value)
    else:
        node[head] = copy.deepcopy(value)


def _strip_keys(node):
    if isinstance(node, dict):
        for k in list(node):
            if k.lower() in SENSITIVE_KEYS and isinstance(node[k], (str, int, float)):
                node[k] = ""
            else:
                _strip_keys(node[k])
    elif isinstance(node, list):
        for item in node:
            _strip_keys(item)


def strip_cfg(cfg: dict) -> dict:
    out = copy.deepcopy(cfg)
    for path, value in STRIP_PATHS.items():
        _strip_path(out, path.split("."), value)
    _strip_keys(out)
    out[STRIPPED_MARKER] = ("WiFi SSID, IPs, mDNS name, location and logins removed by scripts/backup.py; "
                            "set WiFi in WLED, then run provision.py and season.py after restoring")
    return out


def find_leaks(cfg: dict, secrets: list[str]) -> list[str]:
    """Any known secret string still present anywhere in the stripped config."""
    text = json.dumps(cfg)
    return [s for s in secrets if s and s in text]


def backup(house, client: wled.WLEDClient, out_dir: Path, *, write=True, log=print) -> dict[str, Path]:
    cfg = client.cfg()
    secrets = [i.get("ssid", "") for i in cfg.get("nw", {}).get("ins", []) if isinstance(i, dict)]
    clean = strip_cfg(cfg)
    leaks = find_leaks(clean, secrets)
    if leaks:
        raise wled.WLEDError(f"{house.slug}: refusing to write, SSID still present after stripping")
    presets = client.presets()
    info = client.info()

    files = {
        "cfg.json": clean,
        "presets.json": presets,
    }
    written = {}
    for name, data in files.items():
        path = out_dir / name
        if write:
            out_dir.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
        written[name] = path
    log(f"{house.slug}: WLED {info.get('ver')} -> {out_dir} "
        f"({len(presets) - (1 if '0' in presets else 0)} presets)" + ("" if write else " [dry run, not written]"))
    return written


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    vlib.add_common_args(p)
    p.add_argument("--out", help="write to this folder instead of houses/<slug>/wled/ (one house only)")
    args = p.parse_args(argv)
    _, houses = vlib.houses_from_args(args)
    if args.out and len(houses) != 1:
        p.error("--out works with exactly one house")

    failed = 0
    for house in houses:
        out_dir = Path(args.out) if args.out else house.folder / "wled"
        if args.dry_run:
            client = wled.WLEDClient(house.address, wled.DryRunTransport(house.slug, wled.fake_for_house(house)))
        else:
            client = wled.WLEDClient(house.address, timeout=args.timeout)
        try:
            backup(house, client, out_dir, write=not args.dry_run)
        except wled.WLEDError as e:
            print(f"{house.slug}: FAILED: {e}")
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
