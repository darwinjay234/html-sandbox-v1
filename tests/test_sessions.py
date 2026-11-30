from datetime import date

from signals.sessions import active_blackout, day_windows, is_trading_day, load_blackouts
from tests.conftest import et


def test_thanksgiving_is_closed(cfg):
    assert not is_trading_day(date(2026, 11, 26), cfg)
    assert day_windows(date(2026, 11, 26), cfg) == {}


def test_weekend_is_closed(cfg):
    assert day_windows(date(2026, 11, 28), cfg) == {}


def test_early_close_windows(cfg):
    windows = day_windows(date(2026, 11, 27), cfg)
    spy, gold = windows["SPY"], windows["GC=F"]
    day = "2026-11-27"
    assert (spy.open, spy.close) == (et(day, "09:30"), et(day, "13:00"))
    assert (spy.entry_start, spy.entry_end, spy.flatten_at) == (et(day, "09:45"), et(day, "12:30"), et(day, "12:50"))
    assert spy.vwap_anchor == spy.open
    assert (gold.open, gold.close) == (et(day, "08:20"), et(day, "13:00"))
    assert (gold.entry_start, gold.entry_end, gold.flatten_at) == (et(day, "08:35"), et(day, "12:30"), et(day, "12:50"))


def test_regular_day_windows(cfg):
    windows = day_windows(date(2026, 11, 30), cfg)
    day = "2026-11-30"
    assert (windows["SPY"].open, windows["SPY"].close) == (et(day, "09:30"), et(day, "16:00"))
    gold = windows["GC=F"]
    assert (gold.open, gold.close, gold.entry_end, gold.flatten_at) == (
        et(day, "08:20"), et(day, "13:30"), et(day, "13:00"), et(day, "13:20"))
    assert gold.vwap_anchor == et(day, "08:20")


def test_dst_open_in_utc(cfg):
    # 2026-11-02 is after DST ended (EST, UTC-5); 2027-03-15 is after DST started (EDT, UTC-4).
    nov = day_windows(date(2026, 11, 2), cfg)["SPY"].open
    mar = day_windows(date(2027, 3, 15), cfg)["SPY"].open
    assert nov % 86400 == (14 * 60 + 30) * 60
    assert mar % 86400 == (13 * 60 + 30) * 60


def test_blackouts_parse_in_eastern_time(tmp_path):
    path = tmp_path / "blackouts.yaml"
    path.write_text('blackouts:\n'
                    '  - {name: "US CPI", at_et: "2026-12-10 08:30", before_min: 15, after_min: 45}\n'
                    '  - {name: "FOMC", date_et: "2026-12-09", all_day: true}\n', encoding="utf-8")
    blackouts = load_blackouts(path)
    assert active_blackout(blackouts, et("2026-12-10", "08:20")) == "US CPI"
    assert active_blackout(blackouts, et("2026-12-10", "09:20")) is None
    assert active_blackout(blackouts, et("2026-12-09", "15:00")) == "FOMC"
    assert active_blackout(blackouts, et("2026-12-10", "00:00")) is None


def test_missing_or_malformed_blackouts_block_nothing(tmp_path):
    assert load_blackouts(tmp_path / "missing.yaml") == []
    bad = tmp_path / "bad.yaml"
    bad.write_text("blackouts:\n  - {at_et: '2026-12-10 08:30'}\n", encoding="utf-8")
    assert load_blackouts(bad) == []


def test_shipped_blackout_file_is_empty(cfg):
    assert load_blackouts(cfg["schedule"]["event_blackouts_file"]) == []
