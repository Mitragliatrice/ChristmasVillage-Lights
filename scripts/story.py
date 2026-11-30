"""House storylines: load houses/<slug>/story.yaml and turn its scenes into a show timeline.

Each house has a STORY.md (the story in words, written with Colton) and a story.yaml (the same story as
timed scenes). show.py plays story.yaml, so the lights follow the story.

story.yaml shape (see houses/_template/story.yaml):

    house: victorian
    nightly:                 # every night of the season, unless `weekend` or `dates` replaces that night
      - at: "17:45"          # story clock, HH:MM. After midnight keep counting: "24:30" = 12:30 AM
        name: supper
        fade: 6              # seconds, optional (default 4)
        santa: true          # optional: Santa is at this house in this scene (see CHIMNEY below)
        rooms:               # segment name (or "all") -> look name, or {look: ..., bri: ..., color: ...}
          dining: candle
          family: {look: warm, bri: 120}
    weekend:                 # optional: Friday and Saturday nights (village.yaml season.weekend_nights)
      - at: ...
    dates:
      "12-24":               # MM-DD: this night's scenes replace the nightly/weekend ones
        name: Christmas Eve
        scenes: [...]
      "12-26..01-06":        # a run of dates sharing one story (may wrap past New Year). A single date
        name: Christmas break    # inside the run (12-31) keeps its own night.
        scenes: [...]

Rooms a scene doesn't mention keep whatever they were doing. A night belongs to the date it starts on.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

import village as vlib
import wled as wledlib

# Named looks. `fx` is a WLED effect *name*; show.py turns it into the device's effect id
# (GET /json/eff) and falls back to FX_FALLBACK_IDS in dry runs.
LOOKS: dict[str, dict] = {
    "off": {"on": False},
    "warm": {"on": True, "bri": 255, "col": [0, 0, 0, 255], "fx": "Solid"},
    "dim": {"on": True, "bri": 90, "col": [0, 0, 0, 255], "fx": "Solid"},
    # One pixel at a moderate level, not the whole room at minimum: very dim levels step visibly on these LEDs.
    "nightlight": {"on": True, "bri": 80, "col": [0, 0, 0, 255], "fx": "Solid", "_pixels": 1},
    "lamp": {"on": True, "bri": 200, "col": [60, 20, 0, 255], "fx": "Solid"},
    "candle": {"on": True, "bri": 220, "col": [255, 90, 0, 120], "fx": "Candle", "sx": 96, "ix": 224},
    "fireplace": {"on": True, "bri": 230, "col": [255, 60, 0, 60], "fx": "Fire Flicker", "sx": 110, "ix": 160},
    "moonlight": {"on": True, "bri": 30, "col": [20, 40, 120, 0], "fx": "Solid"},
    "bright": {"on": True, "bri": 255, "col": [255, 200, 140, 255], "fx": "Solid"},
    # Santa is inside: light spills from his bag (VILLAGE_STORY.md). Fade from one to the other.
    "santa_red": {"on": True, "bri": 255, "col": [255, 20, 0, 0], "fx": "Solid"},
    "santa_gold": {"on": True, "bri": 255, "col": [255, 150, 0, 90], "fx": "Solid"},
}
# WLED effect ids (wled00/FX.h, same in v16.0.1). Only used when the board's effect list can't be read.
FX_FALLBACK_IDS = {"Solid": 0, "Colorloop": 8, "Rainbow": 9, "Fire Flicker": 45, "Colortwinkles": 74, "Candle": 88}

DEFAULT_FADE = 4.0
# Chimney lights: a segment whose name starts with "chimney" is one pixel shining up a hollow chimney, not a
# room. The village rule (VILLAGE_STORY.md): low or moderate all month, really bright only while Santa is at
# the house. So outside a scene marked `santa: true` a chimney may not be brighter than CHIMNEY_MAX_BRI, and
# `all` never lights one (`all: off` does put it out).
CHIMNEY_PREFIX = "chimney"
CHIMNEY_MAX_BRI = 120
# Stories run at the house's default_bri (about a third of full). `santa: true` scenes raise the board's
# master brightness to this, so Santa's moments really are the brightest of the season. Rooms those scenes
# don't mention are turned down by the same factor and stay looking as they were; the first scene after
# Santa puts the master back.
SANTA_MASTER_BRI = 255
# Where an `at: sunset` scene sits on the story clock for previews and for ordering. On the board the
# scene is started by a WLED sunset timer, at the real sunset for the board's location.
SUNSET_NOMINAL = 16 * 60 + 30
SUNSET_MAX_OFFSET = 120  # WLED clamps sunset timer offsets to +/-120 minutes


class StoryError(ValueError):
    pass


@dataclass
class Scene:
    at: str
    minutes: int  # story clock, minutes after midnight (may exceed 24 h)
    name: str
    fade: float
    rooms: dict[str, dict] = field(default_factory=dict)  # segment name -> resolved look
    sunset: int | None = None  # `at: sunset` scenes: minutes after (+) or before (-) sunset
    santa: bool = False  # Santa is at this house: chimney lights may go bright, and the old flash sweep is dropped


@dataclass
class Night:
    key: str  # "nightly" or "MM-DD"
    name: str
    scenes: list[Scene]

    @property
    def start(self) -> int:
        return self.scenes[0].minutes

    @property
    def end(self) -> int:
        return self.scenes[-1].minutes

    @property
    def has_santa(self) -> bool:
        """The night scripts Santa's visit to this house itself, so the generic flash sweep is not added."""
        return any(sc.santa for sc in self.scenes)


@dataclass
class Story:
    slug: str
    nightly: Night
    dates: dict[str, Night] = field(default_factory=dict)
    path: Path | None = None
    weekend: Night | None = None
    idle: dict[str, dict] | None = None  # rooms lit when no story is playing (story.yaml `idle:`)
    # Runs of dates that share one story (story.yaml dates key "MM-DD..MM-DD"): (first, last, night).
    ranges: list[tuple[str, str, Night]] = field(default_factory=list)

    @property
    def scenes(self) -> list[Scene]:
        return self.nightly.scenes

    def range_for(self, mmdd: str | None) -> Night | None:
        """The run of dates this date falls in, if any. A run may wrap past New Year (12-26..01-06)."""
        for first, last, night in self.ranges:
            if mmdd and ((first <= mmdd <= last) if first <= last else (mmdd >= first or mmdd <= last)):
                return night
        return None

    def night_for(self, mmdd: str | None, weekend: bool = False) -> Night:
        """A date's own night, else the run of dates it falls in, else the weekend or nightly story."""
        if mmdd and mmdd in self.dates:
            return self.dates[mmdd]
        if self.range_for(mmdd):
            return self.range_for(mmdd)
        if weekend and self.weekend:
            return self.weekend
        return self.nightly

    def regular_nights(self) -> list[Night]:
        return [self.nightly] + ([self.weekend] if self.weekend else [])

    def nights(self) -> list[Night]:
        return self.regular_nights() + [n for _, _, n in self.ranges] + [self.dates[k] for k in sorted(self.dates)]


def parse_mmdd(text) -> str:
    try:
        mm, dd = str(text).split("-")
        m, d = int(mm), int(dd)
    except ValueError:
        raise StoryError(f"bad date {text!r}, expected MM-DD (e.g. 12-24)") from None
    if not (1 <= m <= 12 and 1 <= d <= 31):
        raise StoryError(f"bad date {text!r}")
    return f"{m:02d}-{d:02d}"


def parse_clock(text) -> int | float:
    """Story minutes for "HH:MM", or "HH:MM:SS" where a scene needs seconds (Santa's visit)."""
    try:
        parts = [int(x) for x in str(text).split(":")]
        h, m, sec = parts if len(parts) == 3 else (*parts, 0)
    except ValueError:
        raise StoryError(f"bad time {text!r}, expected HH:MM or HH:MM:SS") from None
    if not (0 <= h < 30 and 0 <= m < 60 and 0 <= sec < 60):
        raise StoryError(f"bad time {text!r} (hours 0-29, use 24:30 for 12:30 AM)")
    return h * 60 + m + sec / 60 if sec else h * 60 + m


def parse_at(text) -> tuple[int, int | None]:
    """A scene's `at`: "HH:MM", or "sunset", "sunset+10", "sunset-15". Returns (story minutes, sunset offset)."""
    t = str(text).strip().lower().replace(" ", "")
    if not t.startswith("sunset"):
        return parse_clock(text), None
    try:
        offset = int(t[6:] or 0)
    except ValueError:
        raise StoryError(f"bad time {text!r}, expected sunset, sunset+10 or sunset-15 (minutes)") from None
    if abs(offset) > SUNSET_MAX_OFFSET:
        raise StoryError(f"bad time {text!r}: WLED allows at most {SUNSET_MAX_OFFSET} minutes either side of sunset")
    return SUNSET_NOMINAL + offset, offset


def format_clock(minutes: float) -> str:
    total = int(round(minutes * 60))
    m, sec = divmod(total, 60)
    h = (m // 60) % 24
    suffix = "AM" if h < 12 else "PM"
    return f"{(h % 12) or 12}:{m % 60:02d}{f':{sec:02d}' if sec else ''} {suffix}"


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


def is_chimney(name: str) -> bool:
    return name.startswith(CHIMNEY_PREFIX)


def _parse_scenes(house: vlib.House, raw_scenes, label: str) -> list[Scene]:
    seg_names = [s.name for s in house.segments] or [house.slug]
    scenes, last = [], -1
    for n, raw in enumerate(raw_scenes or []):
        name = raw.get("name") or f"scene {n + 1}"
        where = f"{house.slug} story, {label}, scene {name!r}"
        minutes, sunset = parse_at(raw.get("at"))
        if sunset is not None and n:
            raise StoryError(f"{where}: only a night's first scene can be `at: sunset`")
        if minutes < last:
            raise StoryError(f"{where}: at {raw.get('at')} is earlier than the scene before it")
        if n < 2 and minutes != int(minutes):
            raise StoryError(f"{where}: a night's first two scenes must be on a whole minute (timers start them)")
        last = minutes
        santa = bool(raw.get("santa", False))
        rooms: dict[str, dict] = {}
        for room, spec in (raw.get("rooms") or {}).items():
            look = resolve_look(spec, f"{where}, room {room!r}")
            if room == "all":  # every room; chimney lights only when it is `all: off`
                targets = [t for t in seg_names if not is_chimney(t) or not look.get("on")]
            else:
                targets = [room]
            for t in targets:
                if t not in seg_names:
                    raise StoryError(f"{where}: no segment {t!r} in village.yaml (have {', '.join(seg_names)})")
                if is_chimney(t) and look.get("on") and not santa and look.get("bri", 255) > CHIMNEY_MAX_BRI:
                    raise StoryError(f"{where}: chimney light {t!r} at bri {look.get('bri', 255)}. A chimney stays "
                                     f"at {CHIMNEY_MAX_BRI} or lower except in a scene marked `santa: true`")
                rooms[t] = look
        scenes.append(Scene(str(raw.get("at")), minutes, name, float(raw.get("fade", DEFAULT_FADE)), rooms, sunset,
                            santa))
    if not scenes:
        raise StoryError(f"{house.slug} story, {label}: no scenes")
    if scenes[0].minutes >= 24 * 60:
        raise StoryError(f"{house.slug} story, {label}: the first scene must start before 24:00")
    return scenes


def load_story(house: vlib.House, path: Path | None = None) -> Story | None:
    """None if the house has no story.yaml yet."""
    path = Path(path) if path else house.folder / "story.yaml"
    if not path.exists():
        return None
    data = yaml.safe_load(path.read_text()) or {}
    if data.get("house", house.slug) != house.slug:
        raise StoryError(f"{path}: says house {data.get('house')!r}, expected {house.slug!r}")
    nightly_raw = data.get("nightly", data.get("scenes"))
    nightly = Night("nightly", "weeknights" if data.get("weekend") else "every night",
                    _parse_scenes(house, nightly_raw, "nightly"))
    weekend = None
    if data.get("weekend"):
        weekend = Night("weekend", "weekend nights", _parse_scenes(house, data["weekend"], "weekend"))
    dates, ranges = {}, []
    for key, raw in (data.get("dates") or {}).items():
        if isinstance(raw, list):
            raw = {"scenes": raw}
        if ".." in str(key):  # a run of dates sharing one story, e.g. "12-26..01-06"
            first, last = (parse_mmdd(part) for part in str(key).split("..", 1))
            label = f"{first}..{last}"
            if any(r[2].key == label for r in ranges):
                raise StoryError(f"{path}: the dates {label} are listed twice")
            for other in ranges:
                probe = Story(house.slug, nightly, ranges=[other])
                if probe.range_for(first) or probe.range_for(last) or \
                        Story(house.slug, nightly, ranges=[(first, last, other[2])]).range_for(other[0]):
                    raise StoryError(f"{path}: the dates {label} overlap {other[2].key}. Runs of dates may not "
                                     "overlap (a single date inside a run is fine, and wins on its night)")
            ranges.append((first, last, Night(label, str(raw.get("name") or label),
                                              _parse_scenes(house, raw.get("scenes"), label))))
            continue
        mmdd = parse_mmdd(key)
        dates[mmdd] = Night(mmdd, str(raw.get("name") or mmdd), _parse_scenes(house, raw.get("scenes"), mmdd))
    idle = None
    if data.get("idle"):
        idle = _parse_scenes(house, [{"at": "00:00", "name": "idle", "rooms": data["idle"]}], "idle")[0].rooms
    return Story(house.slug, nightly, dates, path, weekend, idle, ranges)


def idle_rooms(house: vlib.House, story: Story) -> dict[str, dict]:
    """What the house shows when no story is playing: after a reboot, in the daytime, outside the season.

    story.yaml `idle:` if given. Otherwise how a weeknight ends (the overnight look), so a reboot in the
    small hours changes nothing. If that is a completely dark house, a one-pixel nightlight in the first room,
    so a board that just powered up still shows it is alive.
    """
    seg_names = [s.name for s in house.segments] or [house.slug]
    dark = {n: dict(LOOKS["off"], _look="off") for n in seg_names}
    if story.idle is not None:
        return {**dark, **story.idle}
    rooms = room_states(house, story.nightly.scenes, story.nightly.end)
    if any(look.get("on") for look in rooms.values()):
        return rooms
    return {**dark, seg_names[0]: dict(LOOKS["nightlight"], _look="nightlight")}


def room_states(house: vlib.House, scenes: list[Scene], minutes: float) -> dict[str, dict]:
    """Every room's look after all scenes up to `minutes` (rooms start off)."""
    seg_names = [s.name for s in house.segments] or [house.slug]
    state = {n: dict(LOOKS["off"], _look="off") for n in seg_names}
    for sc in scenes:
        if sc.minutes > minutes:
            break
        state.update(sc.rooms)
    return state


def full_payload(house: vlib.House, rooms: dict[str, dict], fade: float = 1.0, master: int | None = None) -> dict:
    """Payload that sets every room explicitly and puts master brightness back (used after Santa).

    Master stays ON even when every room is dark: WLED pauses a running playlist while the light is off
    (playlist.cpp: `if (bri == 0) return`), which would freeze the rest of the night's story.
    """
    sc = Scene("", 0, "", fade, rooms)
    return dict(scene_payload(house, sc), on=True, bri=house.default_bri if master is None else master)


def _turned_down(house: vlib.House, look: dict) -> dict:
    """The same look as seen at default_bri, for while the master is at SANTA_MASTER_BRI."""
    if not look.get("on"):
        return look
    return dict(look, bri=max(1, round(look.get("bri", 255) * house.default_bri / SANTA_MASTER_BRI)))


def board_states(house: vlib.House, scenes: list[Scene], minutes: float = float("inf")) -> tuple[dict[str, dict], int]:
    """What the board holds after all scenes up to `minutes`: every room's segment look, and master brightness.

    Outside Santa's scenes that is room_states() at default_bri. During a run of `santa: true` scenes the
    master is SANTA_MASTER_BRI: rooms those scenes set are as written, every other room is turned down to match.
    """
    state = room_states(house, scenes, minutes)
    past = [sc for sc in scenes if sc.minutes <= minutes]
    if not past or not past[-1].santa:
        return state, house.default_bri
    by_santa: set[str] = set()
    for sc in reversed(past):
        if not sc.santa:
            break
        by_santa.update(sc.rooms)
    return {r: look if r in by_santa else _turned_down(house, look) for r, look in state.items()}, SANTA_MASTER_BRI


def night_scene_payload(house: vlib.House, scenes: list[Scene], n: int) -> dict:
    """scene_payload() for scene n of a night, with the master brightness changes around Santa's scenes."""
    sc = scenes[n]
    was_santa = n > 0 and scenes[n - 1].santa
    if sc.santa == was_santa:
        return scene_payload(house, sc, first=(n == 0))
    # Entering or leaving Santa's scenes: also re-level every lit room the scene doesn't mention.
    rooms, master = board_states(house, scenes[:n + 1])
    others = {r: look for r, look in rooms.items() if look.get("on") and r not in sc.rooms}
    both = Scene(sc.at, sc.minutes, sc.name, sc.fade, {**others, **{r: rooms[r] for r in sc.rooms}})
    return dict(scene_payload(house, both, first=(n == 0)), on=True, bri=master)


RGB_WARM = (255, 160, 60)  # what the warm-white chip is approximated by on RGB-only strips (the tree)


def _color_for(house: vlib.House, col: list[int]) -> list[int]:
    """Looks are written as [r, g, b, w]. RGB-only strips have no white chip, so fold W into warm RGB."""
    col = (list(col) + [0, 0, 0, 0])[:4]
    if house.led_type in wledlib.RGBW_TYPES:
        return col
    w = col[3]
    return [min(255, col[i] + w * RGB_WARM[i] // 255) for i in range(3)]


def scene_payload(house: vlib.House, scene: Scene, first: bool = False) -> dict:
    """POST /json/state body for one scene. `fx` stays a name until the player resolves it.

    The first scene of a night also turns off every room it doesn't mention and resets master brightness,
    so each night starts from a known state whatever happened the night before. Master is never turned
    off here: rooms go dark by segment, because WLED pauses playlists while the light is off.
    """
    seg_names = [s.name for s in house.segments] or [house.slug]
    seg_lens = [s.stop - s.start for s in house.segments] or [house.pixel_count]
    segs = [{"id": i, "on": False} for i, n in enumerate(seg_names) if first and n not in scene.rooms]
    for room, look in scene.rooms.items():
        seg = {"id": seg_names.index(room)}
        seg.update({k: v for k, v in look.items() if not k.startswith("_")})
        if seg.get("on"):
            # A look with `_pixels: n` lights only the room's first n pixels (WLED segment spacing: groups
            # of n lit pixels with the rest of the room as the gap). Every other look lights the whole room.
            n = min(int(look.get("_pixels") or 0), seg_lens[seg["id"]])
            seg["grp"], seg["spc"] = (n, seg_lens[seg["id"]] - n) if n else (1, 0)
        if "col" in seg:
            # secondary color black: Candle blends between secondary and primary
            seg["col"] = [_color_for(house, seg["col"]), [0, 0, 0, 0]]
        if "fx" in seg:
            seg["pal"] = 0  # default palette, so effects use the look's color
        segs.append(seg)
    segs.sort(key=lambda s: s["id"])
    payload = {"tt": max(0, round(scene.fade * 10)), "seg": segs}
    if first:
        payload["on"] = True
        payload["bri"] = house.default_bri
    elif any(look.get("on") for look in scene.rooms.values()):
        payload["on"] = True  # master on if any room lights up
    return payload


SANTA_LOOK = {"on": True, "bri": 255, "col": [255, 255, 255, 255], "fx": "Solid", "_look": "santa"}


def santa_payload(house: vlib.House) -> dict:
    seg_names = [s.name for s in house.segments] or [house.slug]
    return dict(scene_payload(house, Scene("", 0, "santa", 0, {n: SANTA_LOOK for n in seg_names})), bri=255)


def describe(scene: Scene) -> str:
    parts = [f"{room}={look['_look']}" for room, look in scene.rooms.items()]
    return f"{scene.name} ({', '.join(parts)})" if parts else scene.name


WEEKDAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def weekday_mask(days) -> int:
    """WLED timer `dow` bits: bit 0 = Monday ... bit 6 = Sunday (verify on the pinned version)."""
    mask = 0
    for d in days:
        d = str(d).lower()[:3]
        if d not in WEEKDAYS:
            raise StoryError(f"unknown weekday {d!r} (use mon, tue, ... sun)")
        mask |= 1 << WEEKDAYS.index(d)
    return mask
