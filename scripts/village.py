"""Load village.yaml, merge per-house defaults, and resolve each house to a reachable address.

Address resolution order for a house:
  1. the hosts override file (default: hosts.local.yaml at the repo root, gitignored), `slug: ip`
  2. the house's `hostname` from village.yaml, as `<hostname>.local` (mDNS)
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VILLAGE = REPO_ROOT / "village.yaml"
DEFAULT_HOSTS = REPO_ROOT / "hosts.local.yaml"

SEGMENT_LIMIT = 32  # WLED max segments on ESP32
DEFAULT_SEASON = {"start": "11-25", "end": "01-06", "timezone": "US-MST", "weekend_nights": ["fri", "sat"],
                  "city": None, "latitude": None, "longitude": None, "catch_up_minutes": "auto",
                  "santa": {"date": "12-24", "at": "24:00", "duration": 20, "flash": 1.5}}


class VillageError(ValueError):
    pass


@dataclass
class Segment:
    name: str
    start: int
    stop: int  # exclusive, like WLED

    @property
    def length(self) -> int:
        return self.stop - self.start


@dataclass
class House:
    slug: str
    hostname: str
    pixel_count: int | None
    led_type: str
    data_gpio: int
    color_order: str
    auto_white: str
    led_ma: int
    abl_ma: int
    default_bri: int
    segments: list[Segment]
    placeholder: bool = False
    status: str = "planned"
    show: dict = field(default_factory=dict)
    address: str = ""  # filled in by resolve_addresses

    @property
    def folder(self) -> Path:
        return REPO_ROOT / "houses" / self.slug

    def segment_index(self, name: str) -> int:
        for i, seg in enumerate(self.segments):
            if seg.name == name:
                return i
        raise VillageError(f"{self.slug}: no segment named {name!r}")


@dataclass
class Village:
    wled_version: str | None
    wled_release: str | None
    firmware_file: str | None
    houses: list[House]
    season: dict = field(default_factory=dict)

    def get(self, slug: str) -> House:
        for h in self.houses:
            if h.slug == slug:
                return h
        known = ", ".join(h.slug for h in self.houses)
        raise VillageError(f"unknown house {slug!r} (known: {known})")

    def select(self, slugs: list[str] | None) -> list[House]:
        """No slugs (or 'all') means every house."""
        if not slugs or slugs == ["all"]:
            return list(self.houses)
        return [self.get(s) for s in slugs]


def _validate(house: House) -> None:
    where = f"house {house.slug!r}"
    if house.hostname != f"village-{house.slug}":
        raise VillageError(f"{where}: hostname must be village-{house.slug}, got {house.hostname!r}")
    if house.pixel_count is None:
        if house.segments:
            raise VillageError(f"{where}: has segments but pixel_count is null")
        return
    if len(house.segments) > SEGMENT_LIMIT:
        raise VillageError(f"{where}: {len(house.segments)} segments exceeds WLED's {SEGMENT_LIMIT}")
    names = set()
    last_stop = 0
    for seg in house.segments:
        if seg.name in names:
            raise VillageError(f"{where}: duplicate segment name {seg.name!r}")
        names.add(seg.name)
        if not (0 <= seg.start < seg.stop <= house.pixel_count):
            raise VillageError(
                f"{where}: segment {seg.name!r} [{seg.start}, {seg.stop}) must satisfy "
                f"0 <= start < stop <= pixel_count ({house.pixel_count}); stop is exclusive"
            )
        if seg.start < last_stop:
            raise VillageError(f"{where}: segment {seg.name!r} overlaps or is out of room order")
        last_stop = seg.stop


def load_village(path: Path | str = DEFAULT_VILLAGE) -> Village:
    data = yaml.safe_load(Path(path).read_text()) or {}
    wled = data.get("wled") or {}
    defaults = data.get("defaults") or {}

    houses = []
    for raw in data.get("houses") or []:
        merged = {**defaults, **raw}
        slug = merged["slug"]
        house = House(
            slug=slug,
            hostname=merged.get("hostname") or f"village-{slug}",
            pixel_count=merged.get("pixel_count"),
            led_type=merged.get("led_type", "sk6812-rgbw"),
            data_gpio=int(merged.get("data_gpio", 10)),
            color_order=str(merged.get("color_order", "GRB")).upper(),
            auto_white=str(merged.get("auto_white", "none")).lower(),
            led_ma=int(merged.get("led_ma", 80)),
            abl_ma=int(merged.get("abl_ma", 1000)),
            default_bri=int(merged.get("default_bri", 90)),
            segments=[
                Segment(name=str(s["name"]), start=int(s["start"]), stop=int(s["stop"]))
                for s in merged.get("segments") or []
            ],
            placeholder=bool(merged.get("placeholder", False)),
            status=merged.get("status", "planned"),
            show=merged.get("show") or {},
        )
        _validate(house)
        houses.append(house)

    slugs = [h.slug for h in houses]
    dupes = {s for s in slugs if slugs.count(s) > 1}
    if dupes:
        raise VillageError(f"duplicate house slugs: {sorted(dupes)}")

    # village.local.yaml: one copy's own time zone and location, kept out of git.
    season_raw = dict(data.get("season") or {})
    local = Path(path).with_name("village.local.yaml")
    if local.exists():
        local_data = yaml.safe_load(local.read_text()) or {}
        unknown = set(local_data) - {"season"}
        if unknown or not isinstance(local_data.get("season", {}), dict):
            raise VillageError(f"{local}: only a `season:` block is allowed here (found {sorted(unknown)})")
        local_season = local_data.get("season") or {}
        season_raw = {**season_raw, **local_season,
                      "santa": {**(season_raw.get("santa") or {}), **(local_season.get("santa") or {})}}

    return Village(
        wled_version=wled.get("version"),
        wled_release=wled.get("release"),
        firmware_file=wled.get("firmware_file"),
        houses=houses,
        season={**DEFAULT_SEASON, **season_raw,
                "santa": {**DEFAULT_SEASON["santa"], **(season_raw.get("santa") or {})}},
    )


def load_hosts(path: Path | str | None) -> dict[str, str]:
    """Optional slug -> IP/host overrides. Missing default file is fine; a missing explicit file is not."""
    if path is None:
        path = DEFAULT_HOSTS
        if not path.exists():
            return {}
    path = Path(path)
    if not path.exists():
        raise VillageError(f"hosts file not found: {path}")
    data = yaml.safe_load(path.read_text()) or {}
    if not isinstance(data, dict):
        raise VillageError(f"{path}: expected a mapping of slug: ip")
    return {str(k): str(v) for k, v in data.items()}


def resolve_addresses(houses: list[House], hosts: dict[str, str]) -> list[House]:
    for h in houses:
        h.address = hosts.get(h.slug) or f"{h.hostname}.local"
    return houses


def add_common_args(parser: argparse.ArgumentParser, houses_help: str = "house slugs (default: all)") -> None:
    parser.add_argument("houses", nargs="*", help=houses_help)
    parser.add_argument("--village", default=str(DEFAULT_VILLAGE), help="path to village.yaml")
    parser.add_argument(
        "--hosts",
        default=None,
        help="slug -> IP override file (default: hosts.local.yaml at the repo root, if present)",
    )
    parser.add_argument("--dry-run", action="store_true", help="print what would be sent; touch no hardware")
    parser.add_argument("--timeout", type=float, default=5.0, help="HTTP timeout in seconds")


def houses_from_args(args: argparse.Namespace, log=print) -> tuple[Village, list[House]]:
    """Houses named on the command line, or every house.

    With no names and no --dry-run, houses still at `status: planned` (no board built yet) are left out,
    so a village-wide run doesn't fail on houses that don't exist. Name a house to include it anyway.
    """
    village = load_village(args.village)
    houses = village.select(args.houses)
    if not args.houses and not getattr(args, "dry_run", False):
        planned = [h.slug for h in houses if h.status == "planned"]
        if planned:
            log(f"(not built yet, skipped: {', '.join(planned)}. Name a house to include it.)")
        houses = [h for h in houses if h.status != "planned"]
    return village, resolve_addresses(houses, load_hosts(args.hosts))
