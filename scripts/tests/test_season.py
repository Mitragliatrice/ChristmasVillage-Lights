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


def _story_without_own_santa(house, path=None):
    """The Victorian's story with its scripted Santa scenes unmarked, as a house with no visit of its own."""
    st = _real_load_story(house, path)
    for night in st.nights():
        for sc in night.scenes:
            sc.santa = False
    return st


_real_load_story = storylib.load_story


def test_story_has_nightly_and_christmas_nights():
    st = storylib.load_story(_vic())
    assert st.night_for(None) is st.nightly
    assert st.night_for("12-10") is st.nightly
    assert st.night_for("12-24").name == "Christmas Eve"
    assert st.night_for("12-25").name == "Christmas Day"


def test_season_dates_wrap_new_year():
    dates = season.season_dates("12-30", "01-02")
    assert [season.mmdd(d) for d in dates] == ["12-30", "12-31", "01-01", "01-02"]


def _fired(c, s, when: dt.datetime):
    """What WLED's checkTimers would apply in this minute: the last matching timer wins (ntp.cpp)."""
    lat, lon = season.location(s)
    sunset = season.sunset_minutes(when.date(), lat, lon, -7)
    now = when.hour * 60 + when.minute
    hit = None
    for t in c.timers:
        at = sunset + t["min"] if t["hour"] == season.TH_SUNSET else t["hour"] * 60 + t["min"]
        if at != now or not (t["dow"] >> when.weekday()) & 1:
            continue
        a, b, d = (t["start"]["mon"], t["start"]["day"]), (t["end"]["mon"], t["end"]["day"]), (when.month, when.day)
        if (a <= d <= b) if a <= b else (d >= a or d <= b):   # WLED date ranges wrap past New Year
            hit = t["macro"]
    return hit


def test_every_timer_all_season_starts_the_right_nights_story():
    """Walk the whole season minute by minute the way the board does and check who is playing."""
    house, s = _vic(), _season()
    c = season.compile_house(house, storylib.load_story(house), s, year=2026)
    night_of = dict(c.calendar)
    fired = 0
    for d, tonight in c.calendar[1:]:
        begins = tonight.start if tonight.scenes[0].sunset is None else 15 * 60
        for m in range(24 * 60):
            night = tonight if m >= begins else night_of[d - dt.timedelta(days=1)]
            pid = _fired(c, s, dt.datetime.combine(d, dt.time()) + dt.timedelta(minutes=m))
            if pid is None or pid == wled.BOOT_PRESET_ID:
                continue
            fired += 1
            name = c.presets[str(pid)]["n"]
            assert name.startswith(night.key + " "), f"{d} {m // 60}:{m % 60:02d}: {name!r} on a {night.key} night"
    assert fired > 300
    assert night_of[dt.date(2026, 12, 25)].key == "12-25"


def test_a_rebooted_board_rejoins_the_story_at_the_next_catch_up():
    house, s = _vic(), _season()
    c = season.compile_house(house, storylib.load_story(house), s, year=2026)
    assert c.catch_up == 60
    # Wednesday Dec 9, 9 PM: grandmother is reading (8:30), the children's nightlight is on (8:00)
    pl = c.presets[str(_fired(c, s, dt.datetime(2026, 12, 9, 21, 0)))]
    snapshot = c.presets[str(pl["playlist"]["ps"][0])]
    by_room = {house.segments[seg["id"]].name: seg for seg in snapshot["seg"]}
    assert by_room["bed_left"]["on"] and by_room["bed_center"]["bri"] == 80 and not by_room["dining"]["on"]
    assert (by_room["bed_center"]["grp"], by_room["bed_center"]["spc"]) == (1, 1)   # one pixel of the two
    assert (by_room["bed_left"]["grp"], by_room["bed_left"]["spc"]) == (1, 0)       # other looks fill the room
    assert snapshot["on"] is True and snapshot["bri"] == house.default_bri
    assert pl["playlist"]["dur"][0] == 15 * 600          # next scene is 9:15 PM
    assert sum(pl["playlist"]["dur"]) == 3 * 60 * 600    # and it plays on to the midnight end
    # after midnight the timer belongs to the next calendar day, and to the next weekday
    after = [t for t in c.timers if t["hour"] == 0 and t["dow"] != 127][0]
    # (weeknights end at midnight, so the only catch-ups after midnight are the weekend story's)
    assert after["start"] == {"mon": 11, "day": 26} and after["dow"] == 0b1100000   # Sat + Sun mornings


def test_catch_up_spacing_widens_until_the_timers_fit(monkeypatch):
    house = _vic()
    st = storylib.load_story(house)
    assert season.compile_house(house, st, _season(catch_up_minutes=0)).catch_up == 0
    assert season.compile_house(house, st, _season(catch_up_minutes=120)).catch_up == 120
    monkeypatch.setattr(season, "MAX_TIMERS", 40)
    c = season.compile_house(house, st, _season())
    assert c.catch_up > 60 and len(c.timers) <= 40
    with pytest.raises(season.SeasonError, match="timers"):
        season.compile_house(house, st, _season(catch_up_minutes=60))


def test_sunset_start_uses_a_wled_sunset_timer_and_needs_a_location():
    house = _vic()
    st = storylib.load_story(house)
    c = season.compile_house(house, st, _season())
    first = c.timers[0]
    assert (first["hour"], first["min"]) == (season.TH_SUNSET, 0)
    dusk = c.presets[str(first["macro"])]
    assert "playlist" not in dusk and dusk["on"] is True and dusk["bri"] == house.default_bri
    assert season.timer_cfg(c, _season())["if"]["ntp"] == {"en": True, "tz": 6, "lt": 40.3, "ln": -112.0}
    with pytest.raises(season.SeasonError, match="latitude"):
        season.compile_house(house, st, _season(latitude=None))
    # far enough west in the time zone and sunset lands after the 5:30 PM scene
    with pytest.raises(season.SeasonError, match="Move that scene later"):
        season.compile_house(house, st, _season(latitude=32.2, longitude=-114.5))


def test_sunset_times_match_almanac_values():
    # Denver: about 4:35 PM in early December, 4:41 PM on Christmas, 4:51 PM on Jan 6
    assert abs(season.sunset_minutes(dt.date(2026, 12, 8), 39.7, -105.0, -7) - (16 * 60 + 35)) <= 3
    assert abs(season.sunset_minutes(dt.date(2026, 12, 25), 39.7, -105.0, -7) - (16 * 60 + 41)) <= 3
    assert abs(season.sunset_minutes(dt.date(2027, 1, 6), 39.7, -105.0, -7) - (16 * 60 + 51)) <= 3


def test_sunset_scene_rules(tmp_path):
    assert storylib.parse_at("sunset") == (storylib.SUNSET_NOMINAL, 0)
    assert storylib.parse_at("sunset-15") == (storylib.SUNSET_NOMINAL - 15, -15)
    assert storylib.parse_at("17:45") == (17 * 60 + 45, None)
    with pytest.raises(storylib.StoryError):
        storylib.parse_at("sunset+500")
    p = tmp_path / "story.yaml"
    p.write_text('house: victorian\nnightly:\n  - {at: "17:00", rooms: {all: warm}}\n'
                 '  - {at: sunset, rooms: {all: off}}\n')
    with pytest.raises(storylib.StoryError, match="first scene"):
        storylib.load_story(_vic(), p)


def test_boot_preset_is_the_idle_look_not_every_room_on(tmp_path):
    house = _vic()
    boot = _compiled().presets[str(wled.BOOT_PRESET_ID)]
    lit = [seg["n"] for seg in boot["seg"] if seg["on"]]
    night = next(seg for seg in boot["seg"] if seg["on"])
    # story.yaml `idle:`: the children's nightlight, one pixel of the center gable's two
    assert lit == ["bed_center"] and (night["bri"], night["grp"], night["spc"]) == (80, 1, 1)
    assert [(seg["start"], seg["stop"]) for seg in boot["seg"]] == [(x.start, x.stop) for x in house.segments]
    assert boot["on"] is True
    p = tmp_path / "story.yaml"
    p.write_text('house: victorian\nidle: {turret: moonlight}\nnightly:\n  - {at: "17:00", rooms: {all: warm}}\n'
                 '  - {at: "23:00", rooms: {all: off}}\n')
    boot = season.compile_house(house, storylib.load_story(house, p), _season()).presets["1"]
    assert [seg["n"] for seg in boot["seg"] if seg["on"]] == ["turret"]


def test_calendar_uses_date_nights_and_nightly_elsewhere():
    c = _compiled()
    by_date = {season.mmdd(d): n.key for d, n in c.calendar}
    assert by_date["11-25"] == by_date["12-23"] == by_date["01-06"] == "nightly"
    assert by_date["12-24"] == "12-24" and by_date["12-25"] == "12-25"
    assert len(c.calendar) == 43
    assert all(t["en"] == 1 for t in c.timers)


def test_weekend_story_on_fridays_and_saturdays():
    house = _vic()
    c = season.compile_house(house, storylib.load_story(house), _season(), year=2026)
    by_date = {d: n.key for d, n in c.calendar}
    assert by_date[dt.date(2026, 12, 4)] == "weekend"    # Friday
    assert by_date[dt.date(2026, 12, 5)] == "weekend"    # Saturday
    assert by_date[dt.date(2026, 12, 6)] == "nightly"    # Sunday
    assert by_date[dt.date(2026, 12, 24)] == "12-24"     # Thursday, but Christmas Eve wins


def test_no_weekend_story_means_no_weekday_masks(tmp_path):
    house = _vic()
    p = tmp_path / "story.yaml"
    p.write_text('house: victorian\nnightly:\n  - {at: "17:00", rooms: {all: warm}}\n'
                 '  - {at: "23:00", rooms: {all: off}}\n')
    c = season.compile_house(house, storylib.load_story(house, p), _season(), year=2026)
    assert {t["dow"] for t in c.timers} == {127}
    whole = [t for t in c.timers if (t["start"], t["end"]) == ({"mon": 11, "day": 25}, {"mon": 1, "day": 6})]
    assert len(whole) == 6   # 5 PM start + catch-ups at 6, 7, 8, 9, 10 PM, one range wrapping New Year


def test_playlist_timing_matches_story():
    c = _compiled()
    st = storylib.load_story(_vic())
    pl = c.presets[str(c.playlists["nightly"])]["playlist"]
    assert sum(pl["dur"]) == (st.nightly.end - 17 * 60 - 30) * 600   # from the 5:30 PM scene, in tenths of a second
    assert max(pl["dur"]) <= season.MAX_DUR_TENTHS                        # 2 h gap was split
    assert pl["repeat"] == 1
    end = c.presets[str(pl["end"])]
    assert end["seg"] == [{"id": _vic().segment_index("turret"), "on": False}]


def test_santa_flash_only_on_christmas_eve_and_offset_by_position():
    house = _vic()
    c = season.compile_house(house, _story_without_own_santa(house), _season())
    eve = c.presets[str(c.playlists["12-24"])]["playlist"]
    names = [c.presets[str(p)].get("n", "") for p in eve["ps"]]
    assert any("santa flash" in n for n in names)
    nightly = c.presets[str(c.playlists["nightly"])]["playlist"]
    assert not any("santa" in c.presets[str(p)].get("n", "") for p in nightly["ps"])
    # flash starts at midnight + x*duration seconds; the playlist starts at the 5:15 PM scene
    i = names.index("12-24 santa flash")
    start = sum(eve["dur"][:i])
    assert start == (24 * 60 - 17 * 60 - 15) * 600 + round(0.30 * 20 * 10)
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
    cfg = season.timer_cfg(c, _season(latitude=None))
    assert cfg["timers"]["ins"] == c.timers
    assert cfg["if"]["ntp"] == {"en": True, "tz": 6}
    with pytest.raises(season.SeasonError):
        season.timer_cfg(c, _season(timezone="Mars"))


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
    assert "Christmas Eve" in out and "Santa's visit on 12-24 is scripted" in out
    assert json.loads((tmp_path / "presets.json").read_text())
    assert json.loads((tmp_path / "timers.json").read_text())["timers"]["ins"]


def test_show_preview_christmas_eve_includes_santa(monkeypatch):
    monkeypatch.setattr(storylib, "load_story", _story_without_own_santa)
    houses = [_vic()]
    tl = show.story_show(houses, date="12-24", season=_season(), log=lambda m: None)
    labels = [e.label for e in tl.sorted()]
    assert any("Santa passes" in l for l in labels)
    assert any("back to the story" in l for l in labels)
    tl = show.story_show(houses, date="12-10", season=_season(), log=lambda m: None)
    assert not any("Santa" in e.label for e in tl.events)


def test_wall_clock_after_midnight_uses_previous_nights_story():
    houses = [_vic()]
    # 12:30 AM: still the previous night; with date given explicitly, New Year's Eve's 12:02 scene is past
    tl = show.story_show(houses, clock="wall", now_minutes=30, date="12-31", season=_season(), log=lambda m: None)
    future = [e for e in tl.sorted() if e.t > 0]
    assert future and "1:00 AM" in future[0].label


def test_victorian_scripts_its_own_santa_visit_so_no_flash():
    c = _compiled()
    eve = c.presets[str(c.playlists["12-24"])]["playlist"]
    names = [c.presets[str(p)].get("n", "") for p in eve["ps"]]
    assert not any("santa flash" in n for n in names)
    # seconds on the story clock: the chimney flare comes 23 s after Santa is seen (12:01:15 -> 12:01:38)
    i, j = (next(k for k, n in enumerate(names) if w in n) for w in ("Santa sees", "up the chimney"))
    assert sum(eve["dur"][i:j]) == 230
    tl = show.story_show([_vic()], date="12-24", season=_season(), log=lambda m: None)
    assert not any("Santa passes" in e.label for e in tl.events)
    assert len(c.timers) <= season.MAX_TIMERS


def test_chimney_is_bright_only_while_santa_is_there():
    house = _vic()
    st = storylib.load_story(house)
    bright = [(n.key, sc.name) for n in st.nights() for sc in n.scenes
              if sc.rooms.get("chimney", {}).get("bri", 0) > storylib.CHIMNEY_MAX_BRI and sc.rooms["chimney"]["on"]]
    assert bright and all(key == "12-24" for key, _ in bright)
    # the hush: just before Santa, only the turret is lit, low, and the chimney is dark
    hush = storylib.room_states(house, st.dates["12-24"].scenes, 24 * 60)
    assert [r for r, look in hush.items() if look["on"]] == ["turret"] and hush["turret"]["bri"] <= 60
    # every night ends with the chimney out, except the all-night Christmas glow, where it is out too
    for night in st.nights():
        assert not storylib.room_states(house, night.scenes, night.end)["chimney"]["on"], night.key


def test_chimney_rules(tmp_path):
    def load(body):
        p = tmp_path / "story.yaml"
        p.write_text("house: victorian\nnightly:\n" + body)
        return storylib.load_story(_vic(), p)
    with pytest.raises(storylib.StoryError, match="chimney"):
        load('  - {at: "17:00", rooms: {chimney: bright}}\n')
    st = load('  - {at: "17:00", rooms: {chimney: {look: fireplace, bri: 90}}}\n'
              '  - {at: "18:00", rooms: {all: bright}}\n'
              '  - {at: "19:00:30", santa: true, rooms: {chimney: bright}}\n'
              '  - {at: "20:00", rooms: {all: off}}\n')
    assert "chimney" not in st.scenes[1].rooms          # `all` never lights a chimney
    assert st.scenes[2].minutes == 19 * 60 + 0.5 and st.scenes[2].santa
    assert st.scenes[3].rooms["chimney"]["on"] is False  # `all: off` does put it out
    assert storylib.format_clock(st.scenes[2].minutes) == "7:00:30 PM"
    with pytest.raises(storylib.StoryError, match="whole minute"):
        load('  - {at: "17:00:30", rooms: {family: warm}}\n')


def test_show_preview_weekend():
    houses = [_vic()]
    tl = show.story_show(houses, date="weekend", season=_season(), log=lambda m: None)
    assert any("neighbors" in e.label for e in tl.events)
    tl = show.story_show(houses, date="nightly", season=_season(), log=lambda m: None)
    assert not any("neighbors" in e.label for e in tl.events)


def test_santa_scenes_raise_master_brightness_and_the_next_scene_restores_it(tmp_path):
    house = _vic()
    p = tmp_path / "story.yaml"
    p.write_text('house: victorian\nnightly:\n'
                 '  - {at: "17:00", rooms: {turret: {look: lamp, bri: 255}, family: warm}}\n'
                 '  - {at: "18:00", rooms: {family: off}}\n'
                 '  - {at: "18:00:30", santa: true, rooms: {chimney: bright}}\n'
                 '  - {at: "18:00:40", santa: true, rooms: {family: santa_red}}\n'
                 '  - {at: "18:00:50", rooms: {chimney: off, family: off}}\n')
    st = storylib.load_story(house, p)
    sc = st.scenes
    pay = [storylib.night_scene_payload(house, sc, n) for n in range(len(sc))]
    seg = lambda n: {s["id"]: s for s in pay[n]["seg"]}
    turret, chimney = house.segment_index("turret"), house.segment_index("chimney")
    assert pay[0]["bri"] == house.default_bri and "bri" not in pay[1]
    # entering: master to full, the lit turret turned down so it looks the same (255 * 90 / 255)
    assert pay[2]["bri"] == storylib.SANTA_MASTER_BRI
    assert seg(2)[turret]["bri"] == house.default_bri and seg(2)[chimney]["bri"] == 255
    assert "bri" not in pay[3] and turret not in seg(3)
    # leaving: master back, turret back to its story level
    assert pay[4]["bri"] == house.default_bri and seg(4)[turret]["bri"] == 255
    # a catch-up snapshot taken mid-visit holds the same levels
    rooms, master = storylib.board_states(house, sc, 18 * 60 + 0.75)
    assert master == 255 and rooms["turret"]["bri"] == house.default_bri and rooms["family"]["bri"] == 255
    assert storylib.board_states(house, sc, 18 * 60 + 5)[1] == house.default_bri
    c = season.compile_house(house, st, _season())
    assert len(c.timers) <= season.MAX_TIMERS


def _school():
    return vlib.resolve_addresses([vlib.load_village().get("school")], {"school": "10.0.0.6"})[0]


def test_a_run_of_dates_shares_one_story_and_a_date_inside_it_keeps_its_own():
    """The school's Christmas break is one story for 12-26..01-06, with New Year's Eve inside it. Walk the
    season minute by minute the way the board does and check which night every timer starts."""
    house, s = _school(), _season()
    st = storylib.load_story(house)
    assert st.range_for("12-28").name == st.range_for("01-03").name == "Christmas break"
    assert st.range_for("12-25") is None and st.range_for("01-07") is None
    assert st.night_for("12-31").key == "12-31"
    c = season.compile_house(house, st, s, year=2026)
    night_of = dict(c.calendar)
    assert night_of[dt.date(2026, 12, 27)].key == night_of[dt.date(2027, 1, 6)].key == "12-26..01-06"
    assert night_of[dt.date(2026, 12, 31)].key == "12-31"
    # the run is one set of timers over its first to last date, not one set per date
    run = [t for t in c.timers if (t["start"], t["end"]) == ({"mon": 12, "day": 26}, {"mon": 1, "day": 6})]
    assert run and len(c.timers) <= season.MAX_TIMERS and c.catch_up == 60
    fired = 0
    for d, tonight in c.calendar[1:]:
        begins = tonight.start if tonight.scenes[0].sunset is None else 15 * 60
        for m in range(24 * 60):
            night = tonight if m >= begins else night_of[d - dt.timedelta(days=1)]
            pid = _fired(c, s, dt.datetime.combine(d, dt.time()) + dt.timedelta(minutes=m))
            if pid is None or pid == wled.BOOT_PRESET_ID:
                continue
            fired += 1
            preset = c.presets[str(pid)]
            if "playlist" not in preset and " as of " in preset["n"]:
                # A bare snapshot (nothing left to play) is shared by every night that looks the same at that
                # moment, under whichever night's name made it first. Check the rooms, not the name.
                at = m if m >= begins else m + 24 * 60
                want = storylib.full_payload(house, storylib.room_states(house, night.scenes, at))
                want = season._resolve_fx(want, dict(storylib.FX_FALLBACK_IDS))
                assert preset["seg"] == want["seg"], f"{d} {m // 60}:{m % 60:02d}: wrong rooms for {night.key}"
                continue
            assert preset["n"].startswith(night.key + " "), \
                f"{d} {m // 60}:{m % 60:02d}: {preset['n']!r} on a {night.key} night"
    assert fired > 200
    rows = [r[2] for r in c.rows]
    assert rows.count("Christmas break") == 2   # Dec 26-30 and Jan 1-6, either side of New Year's Eve


def test_runs_of_dates_may_not_overlap(tmp_path):
    house = _school()
    scene = [{"at": "18:00", "rooms": {"desk": "lamp"}}]
    p = tmp_path / "story.yaml"
    p.write_text(json.dumps({"house": "school", "nightly": scene,
                             "dates": {"12-26..01-06": scene, "01-02..01-04": scene}}))
    with pytest.raises(storylib.StoryError, match="overlap"):
        storylib.load_story(house, p)
