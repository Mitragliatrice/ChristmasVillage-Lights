import json

import backup
import village as vlib
import wled


def _house():
    return vlib.resolve_addresses([vlib.load_village().get("victorian")], {})[0]


def test_strip_removes_network_identity_and_logins():
    fake = wled.FakeWLED(ssid="MySecretNet")
    clean = backup.strip_cfg(fake.cfg)
    text = json.dumps(clean)
    assert "MySecretNet" not in text
    assert "192.168.1" not in text
    assert clean["nw"]["ins"][0]["ip"] == [0, 0, 0, 0]
    assert clean["id"]["mdns"] == ""
    assert clean["if"]["mqtt"]["user"] == ""
    assert clean["hw"] == fake.cfg["hw"]          # LED config survives untouched
    assert fake.cfg["nw"]["ins"][0]["ssid"] == "MySecretNet"  # original not mutated


def test_strip_blanks_nested_sensitive_keys():
    clean = backup.strip_cfg({"um": {"thing": {"password": "hunter2", "token": "abc", "n": 3}}})
    assert clean["um"]["thing"] == {"password": "", "token": "", "n": 3}


def test_backup_writes_both_files_and_never_touches_wsec(tmp_path):
    fake = wled.FakeWLED(ssid="MySecretNet")
    fake.presets = {"0": {}, "1": {"n": "village-default"}}
    written = backup.backup(_house(), wled.WLEDClient("x", fake), tmp_path, log=lambda m: None)
    assert set(written) == {"cfg.json", "presets.json"}
    assert "MySecretNet" not in (tmp_path / "cfg.json").read_text()
    assert json.loads((tmp_path / "presets.json").read_text())["1"]["n"] == "village-default"
    assert not any("wsec" in p for _, p, _ in fake.log)
    assert not (tmp_path / "wsec.json").exists()


def test_dry_run_writes_nothing(tmp_path, capsys):
    assert backup.main(["victorian", "--dry-run", "--out", str(tmp_path / "out")]) == 0
    assert not (tmp_path / "out").exists()
