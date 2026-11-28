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
    assert labels == ["bed_left off", "bed_center off", "bed_right off", "turret off", "dining off",
                      "family off", "house off (all rooms dark)"]
    times = [e.t for e in vic]
    assert times == sorted(times) and times[1] - times[0] == 10
    assert vic[0].payload == {"tt": 20, "seg": [{"id": 4, "on": False}]}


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


# -- stories ---------------------------------------------------------------------------------------

import pytest  # noqa: E402

import story as storylib  # noqa: E402


def _vic():
    return vlib.load_village().get("victorian")


def test_victorian_story_loads_and_matches_segments():
    st = storylib.load_story(_vic())
    assert st is not None and len(st.scenes) >= 5
    seg_names = {s.name for s in _vic().segments}
    for sc in st.scenes:
        assert set(sc.rooms) <= seg_names
    assert [sc.minutes for sc in st.scenes] == sorted(sc.minutes for sc in st.scenes)


def test_template_story_is_valid_for_a_house(tmp_path):
    text = (vlib.REPO_ROOT / "houses/_template/story.yaml").read_text().replace("<slug>", "victorian")
    p = tmp_path / "story.yaml"
    p.write_text(text)
    st = storylib.load_story(_vic(), p)
    assert set(st.scenes[0].rooms) == {s.name for s in _vic().segments}   # "all" expands


def _story(tmp_path, body):
    p = tmp_path / "story.yaml"
    p.write_text("house: victorian\nscenes:\n" + body)
    return storylib.load_story(_vic(), p)


def test_bare_off_and_overrides(tmp_path):
    st = _story(tmp_path, '  - at: "17:00"\n    rooms: {family: off, dining: {look: candle, bri: 50}}\n')
    assert st.scenes[0].rooms["family"]["on"] is False
    assert st.scenes[0].rooms["dining"]["bri"] == 50


@pytest.mark.parametrize("body, msg", [
    ('  - at: "17:00"\n    rooms: {attic: warm}\n', "no segment 'attic'"),
    ('  - at: "17:00"\n    rooms: {family: disco}\n', "unknown look"),
    ('  - at: "18:00"\n    rooms: {family: warm}\n  - at: "17:00"\n    rooms: {family: off}\n', "earlier"),
    ('  - at: "5pm"\n    rooms: {family: warm}\n', "HH:MM"),
])
def test_story_errors(tmp_path, body, msg):
    with pytest.raises(storylib.StoryError, match=msg):
        _story(tmp_path, body)


def test_first_scene_darkens_unmentioned_rooms():
    vic = _vic()
    st = storylib.load_story(vic)
    first = storylib.scene_payload(vic, st.scenes[0], first=True)
    ids_on = [s["id"] for s in first["seg"] if s.get("on")]
    ids_off = [s["id"] for s in first["seg"] if s.get("on") is False]
    assert ids_on == [vic.segment_index("turret")]
    assert len(ids_on) + len(ids_off) == len(vic.segments)


def test_story_show_compressed_timing():
    houses = vlib.resolve_addresses([_vic()], {})
    tl = show.story_show(houses, hour=60, log=lambda m: None)
    st = storylib.load_story(_vic())
    times = [e.t for e in tl.sorted()]
    assert times[0] == 0
    assert times[1] == (st.scenes[1].minutes - st.scenes[0].minutes)   # 60 s per hour = 1 s per minute


def test_story_show_wall_clock_catches_up():
    houses = vlib.resolve_addresses([_vic()], {})
    tl = show.story_show(houses, clock="wall", now_minutes=21 * 60, date="nightly", log=lambda m: None)
    past = [e for e in tl.sorted() if e.t == 0]
    assert len(past) == 7                     # 4:30 PM .. 8:30 PM all applied at once, in order
    assert [e.seq for e in past] == sorted(e.seq for e in past)
    nxt = [e for e in tl.sorted() if e.t > 0][0]
    assert nxt.t == 15 * 60 and "9:15 PM" in nxt.label


def test_story_plays_on_fake_device_with_effect_names_resolved():
    houses = vlib.resolve_addresses([_vic()], {})
    fake = wled.FakeWLED(pixel_count=17)
    effects = ["Solid"] + [f"fx{i}" for i in range(1, 200)]
    effects[88] = "Candle"
    effects[45] = "Fire Flicker"

    def transport(method, url, body, headers, timeout):
        if url.endswith("/json/eff"):
            import json
            return 200, json.dumps(effects).encode()
        return fake(method, url, body, headers, timeout)

    player = show.Player({"victorian": wled.WLEDClient("x", transport)}, sleep=lambda s: None,
                         clock=lambda: 0.0, log=lambda m: None)
    assert player.play(show.story_show(houses, log=lambda m: None)) == 0
    fxs = {s.get("fx") for _, p, body in fake.log if p == "/json/state" and isinstance(body, dict)
           for s in body.get("seg", [])}
    assert not any(isinstance(f, str) for f in fxs)
    assert 45 in fxs
