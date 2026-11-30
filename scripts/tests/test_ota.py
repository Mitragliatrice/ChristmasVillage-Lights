import pytest

import ota
import village as vlib
import wled

FW = b"\x01" * 4096
NAME = "WLED_16.0.1_ESP32-C3.bin"


def _house(slug="victorian"):
    return vlib.resolve_addresses([vlib.load_village().get(slug)], {})[0]


def _update(fake, **kw):
    return ota.update_house(_house(), wled.WLEDClient("x", fake), FW, NAME, "16.0.1", "ESP32-C3",
                            sleep=lambda s: None, log=lambda m: None, **kw)


def test_updates_old_house():
    fake = wled.FakeWLED(version="0.15.3")
    assert _update(fake) == "updated"
    assert fake.version == "16.0.1"
    assert any(p == "/update" for _, p, _ in fake.log)


def test_skips_current_house_unless_forced():
    fake = wled.FakeWLED(version="16.0.1")
    assert _update(fake) == "skipped"
    assert not any(p == "/update" for _, p, _ in fake.log)
    assert _update(fake, force=True) == "updated"


def test_refuses_wrong_build():
    with pytest.raises(wled.WLEDError, match="ESP32-C3"):
        _update(wled.FakeWLED(version="0.15.3", release="ESP32"))


def test_device_rejecting_upload_fails():
    fake = wled.FakeWLED(version="0.15.3")
    fake.reject_ota = True
    with pytest.raises(wled.WLEDError, match="HTTP 500"):
        _update(fake)


def test_firmware_name_checks():
    assert ota.check_firmware_name(NAME, "16.0.1", "ESP32-C3") == []
    assert len(ota.check_firmware_name("WLED_0.15.3_ESP32.bin", "16.0.1", "ESP32-C3")) == 2


def test_multipart_body_shape():
    fake = wled.FakeWLED(version="0.15.3")
    seen = {}

    def spy(method, url, body, headers, timeout):
        if url.endswith("/update"):
            seen["ct"] = headers["Content-Type"]
            seen["body"] = body
        return fake(method, url, body, headers, timeout)

    ota.update_house(_house(), wled.WLEDClient("x", spy), FW, NAME, "16.0.1", "ESP32-C3",
                     sleep=lambda s: None, log=lambda m: None)
    assert seen["ct"].startswith("multipart/form-data; boundary=")
    assert b'name="update"; filename="WLED_16.0.1_ESP32-C3.bin"' in seen["body"]
    assert FW in seen["body"]


def test_cli_dry_run(capsys):
    assert ota.main(["--dry-run"]) == 0
    assert "updated 11" in capsys.readouterr().out
