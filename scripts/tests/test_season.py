import datetime as dt
import json

import pytest

import season
import show
import story as storylib
import village as vlib
import wled


def _vic():
    return vlib.resolve_addresses([vlib.load_village().get("victorian")], {"victorian": "10.0.0.5"})[0]


def _season(**kw):
    s = dict(vlib.load_village().season)
    s.update(kw)
    return s


def _compiled(**kw):
    house = _vic()
    return season.compile_house(house, storylib.load_story(house), _season(**kw))


def test_story_has_nightly_and_christmas_nights():
    st = storylib.load_story(_vic())
    assert st.night_for(None) is st.nightly
    assert st.night_for("12-10") is st.nightly
    assert st.night_for("12-24").name == "Christmas Eve"
    assert st.night_for("12-25").name == "Christmas Day"


def test_season_dates_wrap_new_year():
    dates = season.season_dates("12-30", "01-02")
    assert [season.mmdd(d) for d in dates] == ["12-30", "12-31", "01-01", "01-02"]


def test_timer_ranges_wrap_new_year_when_nothing_splits_them(tmp_path):
    house = _vic()
    st = storylib.load_story(house)
    st.dates = {}
    st.weekend = None
    c = season.compile_house(house, st, _season(santa={}), year=2026)
    assert [((t["start"]["mon"], t["start"]["day"]), (t["end"]["mon"], t["end"]["day"])) for t in c.timers] \
        == [((11, 25), (1, 6))]


def test_calendar_uses_date_nights_and_nightly_elsewhere():
    c = _compiled()
    by_date = {season.mmdd(d): n.key for d, n in c.calendar}
    assert by_date["11-25"] == by_date["12-23"] == by_date["01-06"] == "nightly"
    assert by_date["12-24"] == "12-24" and by_date["12-25"] == "12-25"
    assert len(c.calendar) == 43


def test_timers_cover_season_with_right_playlists():
    c = _compiled()
    ranges = [((t["start"]["mon"], t["start"]["day"]), (t["end"]["mon"], t["end"]["day"]), t["macro"], t["dow"])
              for t in c.timers]
    wk, we = c.playlists["nightly"], c.playlists["weekend"]
    assert ranges == [
        ((11, 25), (12, 23), wk, 0b1001111), ((11, 25), (12, 23), we, 0b0110000),
        ((12, 24), (12, 24), c.playlists["12-24"], 127),
        ((12, 25), (12, 25), c.playlists["12-25"], 127),
        ((12, 26), (12, 30), wk, 0b1001111), ((12, 26), (12, 30), we, 0b0110000),
        ((12, 31), (12, 31), c.playlists["12-31"], 127),
        ((1, 1), (1, 6), wk, 0b1001111), ((1, 1), (1, 6), we, 0b0110000),
    ]
    assert (c.timers[0]["hour"], c.timers[0]["min"]) == (16, 30)
    assert (c.timers[3]["hour"], c.timers[3]["min"]) == (6, 0)
    assert all(t["en"] == 1 for t in c.timers)


def test_weekend_story_on_fridays_and_saturdays():
    house = _vic()
    c = season.compile_house(house, storylib.load_story(house), _season(), year=2026)
    by_date = {d: n.key for d, n in c.calendar}
    assert by_date[dt.date(2026, 12, 4)] == "weekend"    # Friday
    assert by_date[dt.date(2026, 12, 5)] == "weekend"    # Saturday
    assert by_date[dt.date(2026, 12, 6)] == "nightly"    # Sunday
    assert by_date[dt.date(2026, 12, 24)] == "12-24"     # Thursday, but Christmas Eve wins


def test_no_weekend_story_means_one_timer_per_run(tmp_path):
    house = _vic()
    p = tmp_path / "story.yaml"
    p.write_text('house: victorian\nnightly:\n  - {at: "17:00", rooms: {all: warm}}\n'
                 '  - {at: "23:00", rooms: {all: off}}\n')
    c = season.compile_house(house, storylib.load_story(house, p), _season(), year=2026)
    assert [t["dow"] for t in c.timers] == [127] * 3   # Nov 25-Dec 23, Dec 24 (Santa), Dec 25-Jan 6


def test_playlist_timing_matches_story():
    c = _compiled()
    st = storylib.load_story(_vic())
    pl = c.presets[str(c.playlists["nightly"])]["playlist"]
    assert sum(pl["dur"]) == (st.nightly.end - st.nightly.start) * 600   # tenths of a second
    assert max(pl["dur"]) <= season.MAX_DUR_TENTHS                        # 2 h gap was split
    assert pl["repeat"] == 1
    end = c.presets[str(pl["end"])]
    assert end["seg"] == [{"id": _vic().segment_index("turret"), "on": False}]


def test_santa_flash_only_on_christmas_eve_and_offset_by_position():
    c = _compiled()
    eve = c.presets[str(c.playlists["12-24"])]["playlist"]
    names = [c.presets[str(p)].get("n", "") for p in eve["ps"]]
    assert any("santa flash" in n for n in names)
    nightly = c.presets[str(c.playlists["nightly"])]["playlist"]
    assert not any("santa" in c.presets[str(p)].get("n", "") for p in nightly["ps"])
    # flash starts at midnight + x*duration seconds after the 4:30 PM start
    i = names.index("12-24 santa flash")
    start = sum(eve["dur"][:i])
    assert start == (24 * 60 - 16 * 60 - 30) * 600 + round(0.30 * 20 * 10)
    assert eve["dur"][i] == 15  # 1.5 s flash


def test_santa_night_without_its_own_story_gets_a_copy_of_nightly():
    house = _vic()
    s = _season(end="12-31", santa={"date": "12-19", "at": "24:00", "duration": 20, "flash": 1.5})
    st = storylib.load_story(house)
    st.dates = {}
    c = season.compile_house(house, st, s, year=2026)
    assert "12-19" in c.playlists
    by_date = {season.mmdd(d): n for d, n in c.calendar}
    assert by_date["12-19"].key == "12-19"
    assert by_date["12-19"].name == "weekend nights + Santa"     # Dec 19 2026 is a Saturday
    assert by_date["12-18"].key == "weekend"


def test_effect_names_become_board_ids():
    house = _vic()
    c = season.compile_house(house, storylib.load_story(house), _season(),
                             {"Solid": 0, "Candle": 102, "Fire Flicker": 7})
    fxs = {s.get("fx") for p in c.presets.values() for s in p.get("seg", []) if "fx" in s}
    assert 102 in fxs and 7 in fxs and not any(isinstance(f, str) for f in fxs)


def test_overlapping_nights_rejected(tmp_path):
    house = _vic()
    p = tmp_path / "story.yaml"
    p.write_text('house: victorian\nnightly:\n  - {at: "17:00", rooms: {all: warm}}\n'
                 '  - {at: "23:00", rooms: {all: off}}\n'
                 'dates:\n  "12-24":\n    scenes:\n      - {at: "17:00", rooms: {all: warm}}\n'
                 '      - {at: "31:00", rooms: {all: off}}\n')
    with pytest.raises(storylib.StoryError):   # 31:00 is not a valid clock
        storylib.load_story(house, p)
    p.write_text(p.read_text().replace('"31:00"', '"29:30"'))   # Christmas Eve runs to 5:30 AM
    st = storylib.load_story(house, p)
    st.dates["12-25"] = storylib.Night("12-25", "early", storylib._parse_scenes(
        house, [{"at": "05:00", "rooms": {"all": "warm"}}], "12-25"))
    with pytest.raises(season.SeasonError, match="past the next night's start"):
        season.compile_house(house, st, _season())


def test_too_many_timers_rejected(tmp_path, monkeypatch):
    monkeypatch.setattr(season, "MAX_TIMERS", 8)
    house = _vic()
    st = storylib.load_story(house)
    for day in range(1, 8):  # 7 scattered special nights
        st.dates[f"12-{day * 2:02d}"] = storylib.Night(f"12-{day * 2:02d}", "x", st.nightly.scenes)
    with pytest.raises(season.SeasonError, match="timers"):
        season.compile_house(house, st, _season())


def test_timer_cfg_replaces_timers_and_sets_timezone():
    c = _compiled()
    cfg = season.timer_cfg(c, "US-MST")
    assert cfg["timers"]["ins"] == c.timers
    assert cfg["if"]["ntp"] == {"en": True, "tz": 6}
    with pytest.raises(season.SeasonError):
        season.timer_cfg(_compiled(), "Mars")


def _provisioned(house):
    fake = wled.FakeWLED(pixel_count=house.pixel_count)
    wled.WLEDClient("x", fake).set_state(wled.build_segments_state(house))
    return fake


def _push(house, fake, **kw):
    st, s = storylib.load_story(house), _season()
    return season.push(house, wled.WLEDClient("x", fake), lambda fx: season.compile_house(house, st, s, fx),
                       s, "16.0.1", sleep=lambda x: None, log=lambda m: None, **kw)


def test_push_refuses_board_whose_segments_dont_match():
    house = _vic()
    fake = wled.FakeWLED(pixel_count=17)  # flashed but never provisioned: one segment 0-17
    with pytest.raises(wled.WLEDError, match="provision.py victorian"):
        _push(house, fake)
    assert "/presets.json" not in fake.files


def test_push_reports_a_board_with_no_clock_or_the_wrong_time():
    house = _vic()
    fake = _provisioned(house)
    fake.clock = dt.datetime(1970, 1, 1, 0, 0, 30)
    assert any("no clock" in p for p in _push(house, fake, now=lambda: dt.datetime(2026, 12, 1, 15, 0)))
    fake = _provisioned(house)  # two hours off: wrong time zone
    problems = _push(house, fake, now=lambda: fake.clock + dt.timedelta(hours=2))
    assert any("season.timezone" in p for p in problems)


def test_parse_board_time():
    assert season.parse_board_time("2026-12-1, 16:30:05") == dt.datetime(2026, 12, 1, 16, 30, 5)
    assert season.parse_board_time("2026-12-1, 04:30:05 PM") == dt.datetime(2026, 12, 1, 16, 30, 5)
    assert season.parse_board_time("2026-12-1, 12:05:00 AM") == dt.datetime(2026, 12, 1, 0, 5, 0)
    assert season.parse_board_time("") is None


def test_every_night_starts_on_at_normal_brightness_and_never_turns_master_off():
    house = _vic()
    compiled = _compiled()
    scenes = [p for p in compiled.presets.values() if "seg" in p]
    assert scenes
    assert not [p for p in scenes if p.get("on") is False or p.get("bri") == 0]
    first = storylib.scene_payload(house, storylib.load_story(house).nightly.scenes[0], first=True)
    assert first["on"] is True and first["bri"] == house.default_bri


def test_santa_restore_keeps_master_on_at_normal_brightness():
    house = _vic()
    back = storylib.full_payload(house, {})  # every room dark, like after lights-out
    assert back["on"] is True and back["bri"] == house.default_bri


def test_rgb_only_strip_gets_warm_rgb_instead_of_the_white_channel():
    tree = vlib.load_village().get("tree")
    sc = storylib.Scene("", 0, "", 1.0, {"tree": dict(storylib.LOOKS["warm"])})
    col = storylib.scene_payload(tree, sc)["seg"][0]["col"][0]
    assert len(col) == 3 and max(col) > 0
    vic = storylib.scene_payload(_vic(), storylib.Scene("", 0, "", 1.0, {"family": dict(storylib.LOOKS["warm"])}))
    assert len(vic["seg"][0]["col"][0]) == 4


def test_push_to_fake_board():
    house = _vic()
    fake = _provisioned(house)
    st = storylib.load_story(house)
    s = _season()
    problems = season.push(house, wled.WLEDClient("x", fake), lambda fx: season.compile_house(house, st, s, fx),
                           s, "16.0.1", sleep=lambda x: None, log=lambda m: None, now=lambda: fake.clock)
    assert problems == []
    assert "/presets.json" in fake.files
    assert fake.cfg["timers"]["ins"][0]["macro"] > 0
    assert fake.cfg["if"]["ntp"]["tz"] == 6
    assert json.loads(fake.files["/presets.json"])["1"]["n"] == wled.BOOT_PRESET_NAME


def test_cli_dry_run(capsys, tmp_path):
    assert season.main(["victorian", "--dry-run", "--out", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "Christmas Eve" in out and "Santa passes" in out
    assert json.loads((tmp_path / "presets.json").read_text())
    assert json.loads((tmp_path / "timers.json").read_text())["timers"]["ins"]


def test_show_preview_christmas_eve_includes_santa():
    houses = [_vic()]
    tl = show.story_show(houses, date="12-24", season=_season(), log=lambda m: None)
    labels = [e.label for e in tl.sorted()]
    assert any("Santa passes" in l for l in labels)
    assert any("back to the story" in l for l in labels)
    tl = show.story_show(houses, date="12-10", season=_season(), log=lambda m: None)
    assert not any("Santa" in e.label for e in tl.events)


def test_wall_clock_after_midnight_uses_previous_nights_story():
    houses = [_vic()]
    # 12:30 AM: still the previous night; with date given explicitly, Christmas Eve's 12:15 scene is past
    tl = show.story_show(houses, clock="wall", now_minutes=30, date="12-24", season=_season(), log=lambda m: None)
    future = [e for e in tl.sorted() if e.t > 0]
    assert future and "1:00 AM" in future[0].label


def test_show_preview_weekend():
    houses = [_vic()]
    tl = show.story_show(houses, date="weekend", season=_season(), log=lambda m: None)
    assert any("neighbors" in e.label for e in tl.events)
    tl = show.story_show(houses, date="nightly", season=_season(), log=lambda m: None)
    assert not any("neighbors" in e.label for e in tl.events)
