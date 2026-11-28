"""Small WLED JSON API client, config builder, and an in-memory WLED simulator.

The client talks to a device through a *transport* (a callable), so the same code runs against:
  - real hardware (UrllibTransport, stdlib only), or
  - FakeWLED, an in-memory device used by --dry-run and by the unit tests.

WLED endpoints used (confirm on the pinned version, see scripts/FLASHING.md):
  GET  /json/info              version, release name, arch, MAC, LED count
  GET  /json/state             live state (on/bri/segments)
  POST /json/state             change state; {"rb": true} reboots; {"psave": N} saves a preset
  GET  /json/cfg               full config (same content as cfg.json)
  POST /json/cfg               partial config; WLED merges it and writes cfg.json
  GET  /presets.json           presets file
  POST /update                 OTA firmware upload (multipart, field "update")
"""

from __future__ import annotations

import copy
import datetime
import json
import time
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from typing import Callable, Protocol

# WLED bus type codes (wled00/const.h)
LED_TYPES = {
    "ws2812b-rgb": 22,  # TYPE_WS2812_RGB
    "sk6812-rgbw": 30,  # TYPE_SK6812_RGBW
}
RGBW_TYPES = {"sk6812-rgbw"}

# WLED color order codes (COL_ORDER_*)
COLOR_ORDERS = {"GRB": 0, "RGB": 1, "BRG": 2, "RBG": 3, "BGR": 4, "GBR": 5}

# WLED auto-white modes (RGBW_MODE_*)
AUTO_WHITE = {"none": 0, "brighter": 1, "accurate": 2, "dual": 3, "legacy": 4}

BOOT_PRESET_ID = 1
BOOT_PRESET_NAME = "village-default"
WARM_WHITE = [0, 0, 0, 255]  # RGBW: white channel only (the strip's ~3000K chip)


class WLEDError(RuntimeError):
    pass


class Transport(Protocol):
    def __call__(
        self, method: str, url: str, body: bytes | None, headers: dict[str, str], timeout: float
    ) -> tuple[int, bytes]: ...


class UrllibTransport:
    """Real HTTP using only the standard library."""

    def __call__(self, method, url, body, headers, timeout):
        req = urllib.request.Request(url, data=body, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()
        except (urllib.error.URLError, OSError) as e:
            raise WLEDError(f"{method} {url}: {e}") from e


@dataclass
class WLEDClient:
    address: str
    transport: Transport | None = None
    timeout: float = 5.0

    def __post_init__(self):
        if self.transport is None:
            self.transport = UrllibTransport()

    @property
    def base(self) -> str:
        return f"http://{self.address}"

    # -- raw --------------------------------------------------------------------------------------
    def _request(self, method: str, path: str, body: bytes | None = None, headers=None, timeout=None):
        status, data = self.transport(method, self.base + path, body, headers or {}, timeout or self.timeout)
        if status >= 400:
            raise WLEDError(f"{method} {path} on {self.address}: HTTP {status} {data[:200]!r}")
        return data

    def get_json(self, path: str) -> dict:
        data = self._request("GET", path)
        try:
            return json.loads(data or b"{}")
        except json.JSONDecodeError as e:
            raise WLEDError(f"GET {path} on {self.address}: not JSON") from e

    def post_json(self, path: str, payload: dict) -> dict:
        data = self._request(
            "POST", path, json.dumps(payload).encode(), {"Content-Type": "application/json"}
        )
        try:
            return json.loads(data or b"{}")
        except json.JSONDecodeError:
            return {}

    # -- API --------------------------------------------------------------------------------------
    def info(self) -> dict:
        return self.get_json("/json/info")

    def state(self) -> dict:
        return self.get_json("/json/state")

    def set_state(self, payload: dict) -> dict:
        return self.post_json("/json/state", payload)

    def cfg(self) -> dict:
        return self.get_json("/json/cfg")

    def set_cfg(self, patch: dict) -> dict:
        return self.post_json("/json/cfg", patch)

    def presets(self) -> dict:
        return self.get_json("/presets.json")

    def reboot(self) -> None:
        try:
            self.set_state({"rb": True})
        except WLEDError:
            pass  # the device may drop the connection while rebooting

    def wait_online(self, timeout: float = 60.0, poll: float = 2.0, sleep=time.sleep) -> dict:
        """Poll /json/info until it answers. Returns info."""
        deadline = time.monotonic() + timeout
        last: Exception | None = None
        while True:
            try:
                return self.info()
            except WLEDError as e:
                last = e
            if time.monotonic() >= deadline:
                raise WLEDError(f"{self.address} did not come back within {timeout:.0f}s: {last}")
            sleep(poll)

    def _multipart(self, path: str, field: str, filename: str, data: bytes, timeout: float) -> bytes:
        boundary = uuid.uuid4().hex
        body = (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="{field}"; filename="{filename}"\r\n'
            "Content-Type: application/octet-stream\r\n\r\n"
        ).encode() + data + f"\r\n--{boundary}--\r\n".encode()
        return self._request(
            "POST", path, body, {"Content-Type": f"multipart/form-data; boundary={boundary}"}, timeout=timeout
        )

    def upload_firmware(self, firmware: bytes, filename: str, timeout: float = 120.0) -> bytes:
        return self._multipart("/update", "update", filename, firmware, timeout)

    def upload_file(self, filename: str, data: bytes, timeout: float = 30.0) -> bytes:
        """Write a file to the board's filesystem (WLED's /upload, as used by its file editor)."""
        return self._multipart("/upload", "data", filename, data, timeout)


# -- config building --------------------------------------------------------------------------------

def build_cfg_patch(house) -> dict:
    """Partial cfg.json for a house. POST it to /json/cfg; WLED merges it with the rest.

    Key names follow WLED's cfg.json (wled00/cfg.cpp), checked against the v16.0.1 source. provision.py reads the config back afterwards
    and reports any key the device did not take, which is how a renamed key on a new version shows up.
    """
    if house.led_type not in LED_TYPES:
        raise WLEDError(f"{house.slug}: unknown led_type {house.led_type!r} (known: {sorted(LED_TYPES)})")
    if house.color_order not in COLOR_ORDERS:
        raise WLEDError(f"{house.slug}: unknown color_order {house.color_order!r}")
    if house.auto_white not in AUTO_WHITE:
        raise WLEDError(f"{house.slug}: unknown auto_white {house.auto_white!r}")
    if not house.pixel_count:
        raise WLEDError(f"{house.slug}: pixel_count is not set in village.yaml")

    rgbwm = AUTO_WHITE[house.auto_white]
    return {
        "id": {"name": house.slug, "mdns": house.hostname},
        "hw": {
            "led": {
                "total": house.pixel_count,
                "maxpwr": house.abl_ma,  # ABL total current limit, mA (0 disables)
                "rgbwm": rgbwm,  # global auto-white override (16.0.1: 255 = use per-output setting)
                "ins": [
                    {
                        "start": 0,
                        "len": house.pixel_count,
                        "pin": [house.data_gpio],
                        "order": COLOR_ORDERS[house.color_order],
                        "rev": False,
                        "skip": 0,
                        "type": LED_TYPES[house.led_type],
                        "ref": False,
                        "rgbwm": rgbwm,
                        "ledma": house.led_ma,  # mA per pixel at full white (per output since 0.15)
                        "maxpwr": house.abl_ma,
                    }
                ],
            }
        },
        # Boot into the preset that holds this house's segments.
        "def": {"ps": BOOT_PRESET_ID, "on": True, "bri": house.default_bri},
    }


def segment_color(house) -> list[int]:
    return WARM_WHITE if house.led_type in RGBW_TYPES else [255, 160, 60]


def build_segments_state(house, existing_ids=()) -> dict:
    """State payload that lays out the house's segments and deletes any extra ones on the device."""
    segs = [
        {
            "id": i,
            "start": s.start,
            "stop": s.stop,
            "n": s.name,
            "on": True,
            "bri": 255,
            "fx": 0,
            "col": [segment_color(house), [0, 0, 0, 0], [0, 0, 0, 0]],
        }
        for i, s in enumerate(house.segments)
    ]
    if not segs:  # one big room with no segments listed: one segment over every pixel
        segs = [{"id": 0, "start": 0, "stop": house.pixel_count, "n": house.slug, "on": True,
                 "bri": 255, "fx": 0, "col": [segment_color(house), [0, 0, 0, 0], [0, 0, 0, 0]]}]
    for i in sorted(set(existing_ids) - {s["id"] for s in segs}):
        segs.append({"id": i, "stop": 0})  # stop 0 deletes a segment
    return {"on": True, "bri": house.default_bri, "mainseg": 0, "seg": segs}


def diff_subset(expected, actual, path: str = "") -> list[str]:
    """Every leaf in `expected` that is missing or different in `actual`."""
    out = []
    if isinstance(expected, dict):
        if not isinstance(actual, dict):
            return [f"{path or '/'}: expected object, got {actual!r}"]
        for k, v in expected.items():
            out += diff_subset(v, actual.get(k, _MISSING), f"{path}.{k}" if path else k)
    elif isinstance(expected, list):
        if not isinstance(actual, list) or len(actual) < len(expected):
            return [f"{path}: expected {expected!r}, got {actual!r}"]
        for i, v in enumerate(expected):
            out += diff_subset(v, actual[i], f"{path}[{i}]")
    elif actual is _MISSING:
        out.append(f"{path}: missing (expected {expected!r})")
    elif isinstance(expected, float) and isinstance(actual, (int, float)) and abs(actual - expected) < 1e-3:
        pass  # the board stores 32-bit floats: 39.7 reads back as 39.70000076
    elif actual != expected:
        out.append(f"{path}: expected {expected!r}, got {actual!r}")
    return out


_MISSING = object()


def deep_merge(base: dict, patch: dict) -> dict:
    """WLED-style merge: objects merge, everything else (lists included) replaces."""
    for k, v in patch.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            deep_merge(base[k], v)
        else:
            base[k] = copy.deepcopy(v)
    return base


# -- simulator ----------------------------------------------------------------------------------------

class FakeWLED:
    """In-memory stand-in for one WLED device, usable as a transport.

    It models only what these scripts touch. `log` records every request for tests and dry runs.
    """

    def __init__(self, name="WLED", mdns="wled-abc123", version="16.0.1", release="ESP32-C3",
                 pixel_count=30, ssid="HomeWiFi", online=True):
        self.version = version
        self.release = release
        self.online = online
        self.reject_ota = False
        self.log: list[tuple[str, str, object]] = []
        self.cfg = {
            "rev": [1, 0],
            "vid": 2605030,
            "id": {"mdns": mdns, "name": name, "inv": "Light"},
            "nw": {"ins": [{"ssid": ssid, "pskl": 12, "ip": [192, 168, 1, 50],
                            "gw": [192, 168, 1, 1], "sn": [255, 255, 255, 0]}]},
            "ap": {"ssid": "WLED-AP", "pskl": 8, "chan": 1, "hide": 0, "behav": 0, "ip": [4, 3, 2, 1]},
            "hw": {"led": {"total": pixel_count, "maxpwr": 850, "ledma": 55, "ld": True, "rgbwm": 255,
                           "ins": [{"start": 0, "len": pixel_count, "pin": [2], "order": 0, "rev": False,
                                    "skip": 0, "type": 22, "ref": False, "rgbwm": 0}]}},
            "if": {"mqtt": {"en": False, "broker": "mqtt.local", "port": 1883, "user": "colton",
                            "pskl": 0, "cid": "WLED-abc"},
                   "hue": {"en": False, "ip": [192, 168, 1, 20]},
                   "ntp": {"en": False, "host": "0.wled.pool.ntp.org"}},
            "ota": {"lock": False, "lock-wifi": False, "pskl": 7, "aota": True},
            "def": {"ps": 0, "on": True, "bri": 128},
        }
        self.state = {"on": True, "bri": 128, "transition": 7, "ps": -1, "mainseg": 0,
                      "seg": [{"id": 0, "start": 0, "stop": pixel_count, "n": "", "on": True, "bri": 255,
                               "fx": 0, "col": [[255, 160, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]}]}
        self.presets = {"0": {}}
        self.files: dict[str, str] = {}
        self.clock = datetime.datetime(2026, 12, 1, 15, 0, 0)  # what the board thinks the time is

    # transport interface
    def __call__(self, method, url, body, headers, timeout):
        path = "/" + url.split("://", 1)[-1].split("/", 1)[-1]
        if not self.online:
            raise WLEDError(f"{method} {url}: connection refused (simulated offline)")
        payload = None
        if body and headers.get("Content-Type") == "application/json":
            payload = json.loads(body)
        self.log.append((method, path, payload if payload is not None else (len(body) if body else None)))

        if method == "GET":
            if path == "/json/info":
                return 200, json.dumps(self._info()).encode()
            if path == "/json/state":
                return 200, json.dumps(self.state).encode()
            if path in ("/json/cfg", "/cfg.json"):
                return 200, json.dumps(self.cfg).encode()
            if path == "/presets.json":
                return 200, json.dumps(self.presets).encode()
            if path == "/json/eff":
                names = [f"FX {i}" for i in range(120)]
                names[0], names[45], names[88] = "Solid", "Fire Flicker", "Candle"
                return 200, json.dumps(names).encode()
            if path == "/wsec.json":
                return 401, b'{"error":1}'
        elif method == "POST":
            if path == "/json/cfg":
                deep_merge(self.cfg, payload)
                return 200, b'{"success":true}'
            if path == "/json/state":
                self._apply_state(payload)
                return 200, b'{"success":true}'
            if path == "/upload":
                text = body.decode("latin-1")
                fname = text.split('filename="', 1)[1].split('"', 1)[0]
                content = text.split("\r\n\r\n", 1)[1].rsplit("\r\n--", 1)[0]
                self.files[fname] = content
                if fname == "/presets.json":
                    self.presets = json.loads(content)
                return 200, b"File Uploaded!"
            if path == "/update":
                if self.reject_ota:
                    return 500, b"Update failed!"
                text = body.decode("latin-1")
                fname = text.split('filename="', 1)[1].split('"', 1)[0]
                parts = fname.split("_")  # WLED_<ver>_<release>.bin
                if len(parts) >= 3:
                    self.version = parts[1]
                return 200, b"Update successful! Rebooting..."
        return 404, b"Not Found"

    def _info(self):
        led = self.cfg["hw"]["led"]
        t = self.clock
        return {"time": f"{t.year}-{t.month}-{t.day}, {t:%H:%M:%S}", "ver": self.version, "vid": 2605030, "release": self.release, "arch": "esp32-c3",
                "name": self.cfg["id"]["name"], "mac": "a0b1c2d3e4f5", "ip": "192.168.1.50",
                "leds": {"count": led["total"], "pwr": 0, "maxpwr": led["maxpwr"], "rgbw": True},
                "wifi": {"rssi": -58, "signal": 84}}

    def _apply_state(self, p):
        if p.get("rb"):
            return
        for k in ("on", "bri", "transition", "mainseg", "tt"):
            if k in p and k != "tt":
                self.state[k] = p[k]
        for seg in p.get("seg", []):
            sid = seg.get("id", 0)
            segs = self.state["seg"]
            if seg.get("stop") == 0 and "start" not in seg:
                self.state["seg"] = [s for s in segs if s["id"] != sid]
                continue
            existing = next((s for s in segs if s["id"] == sid), None)
            if existing is None:
                existing = {"id": sid}
                segs.append(existing)
                segs.sort(key=lambda s: s["id"])
            existing.update({k: copy.deepcopy(v) for k, v in seg.items()})
        if "psave" in p:
            preset = {"n": p.get("n", f"Preset {p['psave']}"), "on": self.state["on"]}
            if p.get("ib", True):
                preset["bri"] = self.state["bri"]
            preset["seg"] = copy.deepcopy(self.state["seg"])
            self.presets[str(p["psave"])] = preset


class DryRunTransport:
    """Wraps FakeWLED and prints every write, so --dry-run shows exactly what would be sent."""

    def __init__(self, label: str, fake: FakeWLED | None = None, printer: Callable[[str], None] = print,
                 show_reads: bool = False):
        self.label = label
        self.fake = fake or FakeWLED()
        self.printer = printer
        self.show_reads = show_reads

    def __call__(self, method, url, body, headers, timeout):
        path = "/" + url.split("://", 1)[-1].split("/", 1)[-1]
        if method != "GET" or self.show_reads:
            if body and headers.get("Content-Type") == "application/json":
                shown = json.dumps(json.loads(body), separators=(",", ":"))
            elif body:
                shown = f"<{len(body)} bytes>"
            else:
                shown = ""
            self.printer(f"  [dry-run] {self.label}: {method} {path} {shown}".rstrip())
        return self.fake(method, url, body, headers, timeout)


def fake_for_house(house) -> FakeWLED:
    """A simulated, freshly flashed device for a house (dry runs start from WLED defaults)."""
    return FakeWLED(mdns=f"wled-{house.slug[:6]}", pixel_count=30)
