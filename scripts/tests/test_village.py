import pytest

import village as vlib

MINIMAL = """
wled: {version: "16.0.1", release: ESP32-C3}
defaults: {led_ma: 80, abl_ma: 1000}
houses:
  - slug: shop
    hostname: village-shop
    pixel_count: 6
    segments:
      - {name: a, start: 0, stop: 3}
      - {name: b, start: 3, stop: 6}
"""


def test_repo_village_yaml_loads_and_is_pinned():
    v = vlib.load_village()
    assert v.wled_version == "16.0.1"
    assert v.wled_release == "ESP32-C3"
    vic = v.get("victorian")
    assert vic.data_gpio == 10 and vic.color_order == "GRB" and vic.led_ma == 80
    assert vic.placeholder  # until it is measured
    assert v.get("tree").led_type == "ws2812b-rgb"


def test_defaults_merge_and_house_override(village_file):
    v = vlib.load_village(village_file(MINIMAL))
    h = v.get("shop")
    assert (h.led_ma, h.abl_ma, h.data_gpio, h.auto_white) == (80, 1000, 10, "none")
    assert [s.length for s in h.segments] == [3, 3]


@pytest.mark.parametrize("bad, msg", [
    ("{name: b, start: 3, stop: 7}", "stop is exclusive"),
    ("{name: b, start: 4, stop: 4}", "start < stop"),
])
def test_segment_bounds(village_file, bad, msg):
    text = MINIMAL.replace("{name: b, start: 3, stop: 6}", bad)
    with pytest.raises(vlib.VillageError, match=msg):
        vlib.load_village(village_file(text))


def test_overlapping_segments_rejected(village_file):
    text = MINIMAL.replace("{name: b, start: 3, stop: 6}", "{name: b, start: 2, stop: 6}")
    with pytest.raises(vlib.VillageError, match="overlaps"):
        vlib.load_village(village_file(text))


def test_hostname_must_follow_slug(village_file):
    with pytest.raises(vlib.VillageError, match="village-shop"):
        vlib.load_village(village_file(MINIMAL.replace("village-shop", "shop")))


def test_hosts_override(tmp_path, village_file):
    v = vlib.load_village(village_file(MINIMAL))
    hosts = tmp_path / "hosts.yaml"
    hosts.write_text("shop: 192.168.1.77\n")
    [h] = vlib.resolve_addresses(v.select(None), vlib.load_hosts(hosts))
    assert h.address == "192.168.1.77"
    [h] = vlib.resolve_addresses(v.select(["shop"]), {})
    assert h.address == "village-shop.local"


def test_unknown_house(village_file):
    v = vlib.load_village(village_file(MINIMAL))
    with pytest.raises(vlib.VillageError, match="unknown house"):
        v.select(["nope"])


def _args(houses, dry_run=False):
    import argparse
    return argparse.Namespace(houses=houses, village=str(vlib.DEFAULT_VILLAGE), hosts=None, dry_run=dry_run)


def test_village_wide_run_skips_houses_not_built_yet():
    said = []
    _, houses = vlib.houses_from_args(_args([]), log=said.append)
    assert houses == [] and "victorian" in said[0]      # everything is still `planned`
    _, houses = vlib.houses_from_args(_args(["victorian"]), log=said.append)
    assert [h.slug for h in houses] == ["victorian"]    # naming a house includes it
    _, houses = vlib.houses_from_args(_args([], dry_run=True), log=said.append)
    assert len(houses) == 11                            # dry runs still see the whole village


def test_village_local_yaml_overrides_the_season_for_one_copy(tmp_path):
    (tmp_path / "village.yaml").write_text(vlib.DEFAULT_VILLAGE.read_text())
    (tmp_path / "village.local.yaml").write_text("season: {timezone: US-CST, latitude: 41.9, longitude: -87.6}\n")
    s = vlib.load_village(tmp_path / "village.yaml").season
    assert (s["timezone"], s["latitude"], s["longitude"]) == ("US-CST", 41.9, -87.6)
    assert s["start"] == "11-25" and s["santa"]["date"] == "12-24"     # the rest still comes from village.yaml
    (tmp_path / "village.local.yaml").write_text("houses: []\n")
    with pytest.raises(vlib.VillageError, match="season"):
        vlib.load_village(tmp_path / "village.yaml")
