"""House storylines: load houses/<slug>/story.yaml and turn its scenes into a show timeline.

Each house has a STORY.md (the story in words, written with Colton) and a story.yaml (the same story as
timed scenes). show.py plays story.yaml, so the lights follow the story.

story.yaml shape (see houses/_template/story.yaml):

    house: victorian
    scenes:
      - at: "17:45"          # story clock, HH:MM. After midnight keep counting: "24:30" = 12:30 AM
        name: supper
        fade: 6              # seconds, optional (default 4)
        rooms:               # segment name (or "all") -> look name, or {look: ..., bri: ..., color: ...}
          dining: candle
          family: {look: warm, bri: 120}

Rooms a scene doesn't mention keep whatever they were doing.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

import village as vlib

# Named looks. `fx` is a WLED effect *name*; show.py turns it into the device's effect id
# (GET /json/eff) and falls back to FX_FALLBACK_IDS in dry runs.
LOOKS: dict[str, dict] = {
    "off": {"on": False},
    "warm": {"on": True, "bri": 255, "col": [0, 0, 0, 255], "fx": "Solid"},
    "dim": {"on": True, "bri": 90, "col": [0, 0, 0, 255], "fx": "Solid"},
    "nightlight": {"on": True, "bri": 18, "col": [0, 0, 0, 255], "fx": "Solid"},
    "lamp": {"on": True, "bri": 200, "col": [60, 20, 0, 255], "fx": "Solid"},
    "candle": {"on": True, "bri": 220, "col": [255, 90, 0, 120], "fx": "Candle", "sx": 96, "ix": 224},
    "fireplace": {"on": True, "bri": 230, "col": [255, 60, 0, 60], "fx": "Fire Flicker", "sx": 110, "ix": 160},
    "moonlight": {"on": True, "bri": 30, "col": [20, 40, 120, 0], "fx": "Solid"},
    "bright": {"on": True, "bri": 255, "col": [255, 200, 140, 255], "fx": "Solid"},
}
# WLED effect ids as of 0.14/0.15. Only used when the device's effect list can't be read (dry runs).
FX_FALLBACK_IDS = {"Solid": 0, "Fire Flicker": 45, "Candle": 88}

DEFAULT_FADE = 4.0


class StoryError(ValueError):
    pass


@dataclass
class Scene:
    at: str
    minutes: int  # story clock, minutes after midnight (may exceed 24 h)
    name: str
    fade: float
    rooms: dict[str, dict] = field(default_factory=dict)  # segment name -> resolved look


@dataclass
class Story:
    slug: str
    scenes: list[Scene]
    path: Path | None = None


def parse_clock(text) -> int:
    try:
        hh, mm = str(text).split(":")
        h, m = int(hh), int(mm)
    except ValueError:
        raise StoryError(f"bad time {text!r}, expected HH:MM") from None
    if not (0 <= h < 30 and 0 <= m < 60):
        raise StoryError(f"bad time {text!r} (hours 0-29, use 24:30 for 12:30 AM)")
    return h * 60 + m


def format_clock(minutes: float) -> str:
    m = int(round(minutes))
    h = (m // 60) % 24
    suffix = "AM" if h < 12 else "PM"
    return f"{(h % 12) or 12}:{m % 60:02d} {suffix}"


def resolve_look(spec, where: str) -> dict:
    if spec is False:  # YAML reads a bare `off` as false
        spec = "off"
    if isinstance(spec, str):
        spec = {"look": spec}
    if not isinstance(spec, dict) or "look" not in spec:
        raise StoryError(f"{where}: expected a look name or {{look: ..., bri: ...}}, got {spec!r}")
    name = spec["look"]
    if name not in LOOKS:
        raise StoryError(f"{where}: unknown look {name!r} (known: {', '.join(LOOKS)})")
    look = dict(LOOKS[name])
    for key in ("bri", "sx", "ix"):
        if key in spec:
            look[key] = int(spec[key])
    if "color" in spec:
        look["col"] = [int(c) for c in spec["color"]]
    if "effect" in spec:
        look["fx"] = str(spec["effect"])
    look["_look"] = name
    return look


def load_story(house: vlib.House, path: Path | None = None) -> Story | None:
    """None if the house has no story.yaml yet."""
    path = Path(path) if path else house.folder / "story.yaml"
    if not path.exists():
        return None
    data = yaml.safe_load(path.read_text()) or {}
    if data.get("house", house.slug) != house.slug:
        raise StoryError(f"{path}: says house {data.get('house')!r}, expected {house.slug!r}")
    seg_names = [s.name for s in house.segments] or [house.slug]
    scenes, last = [], -1
    for n, raw in enumerate(data.get("scenes") or []):
        name = raw.get("name") or f"scene {n + 1}"
        where = f"{house.slug} story, scene {name!r}"
        minutes = parse_clock(raw.get("at"))
        if minutes < last:
            raise StoryError(f"{where}: at {raw.get('at')} is earlier than the scene before it")
        last = minutes
        rooms: dict[str, dict] = {}
        for room, spec in (raw.get("rooms") or {}).items():
            look = resolve_look(spec, f"{where}, room {room!r}")
            targets = seg_names if room == "all" else [room]
            for t in targets:
                if t not in seg_names:
                    raise StoryError(f"{where}: no segment {t!r} in village.yaml (have {', '.join(seg_names)})")
                rooms[t] = look
        scenes.append(Scene(str(raw.get("at")), minutes, name, float(raw.get("fade", DEFAULT_FADE)), rooms))
    if not scenes:
        raise StoryError(f"{path}: no scenes")
    return Story(house.slug, scenes, path)


def scene_payload(house: vlib.House, scene: Scene, first: bool = False) -> dict:
    """POST /json/state body for one scene. `fx` stays a name until the player resolves it.

    The first scene also turns off every room it doesn't mention, so the story starts from a dark house.
    """
    seg_names = [s.name for s in house.segments] or [house.slug]
    segs = [{"id": i, "on": False} for i, n in enumerate(seg_names) if first and n not in scene.rooms]
    for room, look in scene.rooms.items():
        seg = {"id": seg_names.index(room)}
        seg.update({k: v for k, v in look.items() if not k.startswith("_")})
        if "col" in seg:
            seg["col"] = [seg["col"]]
        segs.append(seg)
    segs.sort(key=lambda s: s["id"])
    payload = {"tt": max(0, round(scene.fade * 10)), "seg": segs}
    if any(look.get("on") for look in scene.rooms.values()):
        payload["on"] = True  # master on if any room lights up
    return payload


def describe(scene: Scene) -> str:
    parts = [f"{room}={look['_look']}" for room, look in scene.rooms.items()]
    return f"{scene.name} ({', '.join(parts)})" if parts else scene.name
