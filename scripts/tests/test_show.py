import show
import village as vlib
import wled


def _houses():
    return vlib.resolve_addresses(vlib.load_village().select(None), {})


def test_bedtime_order_ranks_and_stay_lit():
    tl = show.bedtime(_houses(), step=10, transition=2)
    order = []
    for e in tl.sorted():
        if e.slug not in order:
            order.append(e.slug)
    assert order == ["bank", "bakery", "victorian"]        # by bedtime_rank
    assert not any(e.slug in ("church", "tree") for e in tl.events)   # stay_lit


def test_bedtime_room_by_room_in_configured_order():
    vic = [e for e in show.bedtime(_houses(), step=10, transition=2).sorted() if e.slug == "victorian"]
    labels = [e.label for e in vic]
    assert labels == ["bed_left off", "bed_right off", "hall_up off", "turret_high off", "turret_low off",
                      "sunroom off", "entry off", "parlor off", "house off (all rooms dark)"]
    times = [e.t for e in vic]
    assert times == sorted(times) and times[1] - times[0] == 10
    assert vic[0].payload == {"tt": 20, "seg": [{"id": 5, "on": False}]}


def test_bedtime_default_is_reverse_room_order():
    bakery = [e.label for e in show.bedtime(_houses()).sorted() if e.slug == "bakery"]
    assert bakery[:2] == ["upstairs off", "shop off"]


def test_morning_bakery_first():
    first = show.morning(_houses()).sorted()[0]
    assert first.slug == "bakery"


def test_santa_sweeps_left_to_right_and_restores():
    tl = show.santa(_houses(), duration=10, flash=0.5)
    flashes = [e for e in tl.sorted() if e.label == "sleigh flash"]
    assert [e.slug for e in flashes] == ["bakery", "victorian", "tree", "church", "bank"]
    assert flashes[0].t == 1.0
    for f in flashes:
        assert any(e.slug == f.slug and e.payload == show.RESTORE and e.t == f.t + 0.5 for e in tl.events)
    assert all(e.payload == show.CAPTURE for e in tl.sorted()[:5])


def test_player_live_flash_then_restore_exact_state():
    houses = _houses()
    fakes = {h.slug: wled.FakeWLED() for h in houses}
    for f in fakes.values():
        f.state["bri"] = 42
        f.state["seg"][0]["col"] = [[1, 2, 3, 4], [0, 0, 0, 0], [0, 0, 0, 0]]
    clients = {s: wled.WLEDClient(s, f) for s, f in fakes.items()}
    sleeps = []
    player = show.Player(clients, sleep=sleeps.append, clock=lambda: 0.0, log=lambda m: None)
    assert player.play(show.santa(houses)) == 0
    for f in fakes.values():
        assert f.state["bri"] == 42
        assert f.state["seg"][0]["col"][0] == [1, 2, 3, 4]
        flashed = [p for m, path, p in f.log if m == "POST" and isinstance(p, dict) and p.get("bri") == 255]
        assert flashed, "house never flashed"
    assert sleeps  # live mode paces itself


def test_player_skips_unreachable_house():
    houses = _houses()
    fakes = {h.slug: wled.FakeWLED() for h in houses}
    fakes["bakery"].online = False
    clients = {s: wled.WLEDClient(s, f) for s, f in fakes.items()}
    logs = []
    player = show.Player(clients, sleep=lambda s: None, clock=lambda: 0.0, log=logs.append)
    assert player.play(show.bedtime(houses)) == 1
    assert player.unreachable == {"bakery"}
    assert fakes["victorian"].state["on"] is False   # the rest of the village still went to bed
    assert sum("FAILED" in line for line in logs) == 1


def test_dry_run_cli_sends_nothing_and_does_not_wait(capsys, monkeypatch):
    monkeypatch.setattr(show.time, "sleep", lambda s: (_ for _ in ()).throw(AssertionError("slept")))
    for name in ("bedtime", "santa", "morning", "evening"):
        assert show.main([name, "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "DRY RUN" in out and "POST /json/state" in out
