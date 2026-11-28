import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import wled  # noqa: E402


@pytest.fixture(autouse=True)
def no_real_network(monkeypatch):
    """Any test that reaches for real HTTP fails loudly."""
    def boom(self, method, url, *a, **k):
        raise AssertionError(f"real network call attempted: {method} {url}")
    monkeypatch.setattr(wled.UrllibTransport, "__call__", boom)


@pytest.fixture
def village_file(tmp_path):
    def make(text):
        p = tmp_path / "village.yaml"
        p.write_text(text)
        return p
    return make
