import pytest

import provision
import village as vlib
import wled


def _house(slug="victorian"):
    return vlib.resolve_addresses([vlib.load_village().get(slug)], {"victorian": "10.0.0.5"})[0]


def _run(house, fake, **kw):
    client = wled.WLEDClient(house.address, fake)
    return provision.provision(house, client, "16.0.1", sleep=lambda s: None, log=lambda m: None, **kw)


def test_cfg_patch_matches_standards():
    patch = wled.build_cfg_patch(_house())
    led = patch["hw"]["led"]
    bus = led["ins"][0]
    assert patch["id"] == {"name": "victorian", "mdns": "village-victorian"}
    assert bus["pin"] == [10]
    assert bus["type"] == 30          # SK6812 RGBW
    assert bus["order"] == 0          # GRB
    assert bus["rgbwm"] == 0 and led["rgbwm"] == 0   # auto-white None
    assert bus["ledma"] == 80 and led["maxpwr"] == 1000 == bus["maxpwr"]
    assert led["total"] == bus["len"] == 18
    assert patch["def"]["ps"] == wled.BOOT_PRESET_ID


def test_tree_is_rgb():
    bus = wled.build_cfg_patch(_house("tree"))["hw"]["led"]["ins"][0]
    assert bus["type"] == 22


def test_provision_end_to_end_on_fake_device():
    house = _house()
    fake = wled.FakeWLED(pixel_count=30)
    fake.state["seg"] += [{"id": 9, "start": 20, "stop": 30, "n": "stale"}]
    problems = _run(house, fake)
    assert problems == []
    assert fake.cfg["id"]["name"] == "victorian"
    assert fake.cfg["hw"]["led"]["ins"][0]["pin"] == [10]
    assert [(s["n"], s["start"], s["stop"]) for s in fake.state["seg"]] == [
        ("family", 0, 5), ("dining", 5, 8), ("bed_right", 8, 11), ("bed_center", 11, 13),
        ("bed_left", 13, 15), ("turret", 15, 17), ("chimney", 17, 18)]
    assert fake.presets["1"]["n"] == "village-default"
    assert ("POST", "/json/state", {"rb": True}) in fake.log
    # reboot happens after config and before segments
    paths = [(m, p) for m, p, _ in fake.log if m == "POST"]
    assert paths.index(("POST", "/json/cfg")) < [i for i, x in enumerate(fake.log) if x[2] == {"rb": True}][0]


def test_version_mismatch_stops_unless_forced():
    house = _house()
    with pytest.raises(wled.WLEDError, match="pins 16.0.1"):
        _run(house, wled.FakeWLED(version="0.15.3"))
    assert _run(house, wled.FakeWLED(version="0.15.3"), force_version=True) == []


def test_readback_reports_keys_the_device_ignored():
    house = _house()
    class Forgetful(wled.FakeWLED):
        def __call__(self, method, url, body, headers, timeout):
            status, data = super().__call__(method, url, body, headers, timeout)
            self.cfg["hw"]["led"]["ins"][0].pop("ledma", None)   # pretend a new version renamed the key
            return status, data

    problems = _run(house, Forgetful())
    assert any("hw.led.ins[0].ledma" in p for p in problems)


def test_mdns_rename_switches_address():
    house = _house()
    house.address = "wled-abc123.local"
    fake = wled.FakeWLED()
    client = wled.WLEDClient(house.address, fake)
    provision.provision(house, client, "16.0.1", sleep=lambda s: None, log=lambda m: None)
    assert client.address == "village-victorian.local"


def test_cli_refuses_placeholder_and_dry_run_succeeds(capsys):
    assert provision.main(["victorian", "--dry-run"]) == 1
    assert "placeholder" in capsys.readouterr().out
    assert provision.main(["victorian", "--dry-run", "--allow-placeholder"]) == 0
    out = capsys.readouterr().out
    assert "POST /json/cfg" in out and "victorian: OK" in out
