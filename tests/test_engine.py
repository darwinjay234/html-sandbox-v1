"""Engine over a recorded SPY day (2026-11-25) with a fake source and clock: no network, deterministic."""

import copy
import json
import shutil

import pandas as pd
import pytest

from signals import dashboard
from signals.engine import Engine
from signals.sources import FallbackSource
from signals.store import SIGNAL_COLUMNS, Store, new_symbol_state
from tests.conftest import (BASE_CFG, FIXTURES, FakeBackup, FakeClock, FakeNews, FakeNotifier, FakeSource, FakeVenue,
                            et, fixture_bars, rising_daily)

DAY = "2026-11-25"
SPY_BARS = fixture_bars("spy_7d.json")
GOLDEN_SIGNAL_COLUMNS = SIGNAL_COLUMNS[:23]          # the v1 columns, before accounts existed


def mirrored(bars: pd.DataFrame, pivot: float = 1400.0) -> pd.DataFrame:
    """Price-mirrored bars (p -> pivot - p): every long setup of the fixture becomes a short setup."""
    out = bars.copy()
    out["open"], out["close"] = pivot - bars["open"], pivot - bars["close"]
    out["high"], out["low"] = pivot - bars["low"], pivot - bars["high"]
    return out


def careful(state: dict, symbol: str = "SPY") -> dict:
    return state["accounts"]["careful"][symbol]


def spy_only(cfg: dict, accounts=("careful", "active")) -> dict:
    """SPY only, with the given accounts (Careful + Active by default, as before Coins.ph traded SPY)."""
    cfg["instruments"] = {"SPY": cfg["instruments"]["SPY"]}
    cfg["accounts"] = {name: cfg["accounts"][name] for name in accounts}
    return cfg


@pytest.fixture
def spy_cfg(cfg):
    return spy_only(cfg)


@pytest.fixture(scope="module")
def full_run(tmp_path_factory):
    """One uninterrupted fixture day, shared by the comparison tests."""
    cfg = spy_only(copy.deepcopy(BASE_CFG))
    data_dir = tmp_path_factory.mktemp("full")
    return data_dir, full_day(cfg, data_dir)


@pytest.fixture(scope="module")
def mirror_run(tmp_path_factory):
    """The fixture day mirrored in price, so the Active account shorts it."""
    cfg = spy_only(copy.deepcopy(BASE_CFG))
    data_dir = tmp_path_factory.mktemp("mirror")
    return data_dir, full_day(cfg, data_dir, mirrored(SPY_BARS))


def make_engine(cfg, data_dir, clock, bars=SPY_BARS, day=DAY, news=None):
    source = FakeSource({"SPY": bars}, {"SPY": rising_daily(day)}, clock)
    notifier = FakeNotifier()
    engine = Engine(cfg, source, Store(data_dir), notifier, clock=clock, checkpoint=lambda *args: None, news=news)
    return engine, source, notifier


def run_minutes(engine, clock, until: int) -> None:
    while clock.t + 60 <= until:
        clock.t += 60
        engine.on_minute(clock.t)


def full_day(cfg, data_dir, bars=SPY_BARS, news=None) -> FakeNotifier:
    clock = FakeClock(et(DAY, "09:20") + 3)
    engine, _, notifier = make_engine(cfg, data_dir, clock, bars=bars, news=news)
    engine.warm_up()
    run_minutes(engine, clock, et(DAY, "16:10"))
    engine.finish()
    return notifier


def read(path) -> str:
    return path.read_text(encoding="utf-8")


def test_fixture_day_is_deterministic(spy_cfg, tmp_path, full_run):
    a, first = full_run
    full_day(spy_cfg, tmp_path / "b")
    for name in ("trades.csv", "signals/2026-11.csv"):
        assert read(a / "logs" / name) == read(tmp_path / "b" / "logs" / name)
    frame = pd.read_csv(a / "logs" / "trades.csv")
    assert len(frame) >= 1 and frame["entry_fill"].gt(0).all()
    signals = pd.read_csv(a / "logs" / "signals" / "2026-11.csv")
    assert len(signals) == 2 * 78                          # every 5m bar 09:30 .. 15:55, one row per account
    assert signals.groupby("decision_ts")["account"].apply(lambda names: sorted(names) == ["active", "careful"]).all()
    assert set(signals["action"]) <= {"BUY", "SELL", "SHORT", "COVER", "HOLD"}
    assert sum(("BUY (paper)" in text) or ("SHORT (paper)" in text) for text in first.alerts) == len(frame)
    assert not any("HOLD" in text for text in first.alerts)
    assert (a / "reports" / "latest.md").exists()
    assert (a / "bars" / "1m" / "SPY" / f"{DAY}.csv").exists()


def test_split_day_handoff_matches_uninterrupted_run(spy_cfg, tmp_path, full_run):
    clock = FakeClock(et(DAY, "09:20") + 3)
    first, _, _ = make_engine(spy_cfg, tmp_path / "split", clock)
    first.warm_up()
    run_minutes(first, clock, et(DAY, "12:30") + 3)
    first.finish()                                         # job hit its runtime limit
    clock.t += 60
    second, _, _ = make_engine(spy_cfg, tmp_path / "split", clock)
    second.warm_up()                                       # the hot-spare job picks up the state
    run_minutes(second, clock, et(DAY, "16:10"))
    second.finish()
    for name in ("trades.csv", "signals/2026-11.csv"):
        assert read(tmp_path / "split" / "logs" / name) == read(full_run[0] / "logs" / name)


def test_crash_with_open_position_replays_missed_stop(spy_cfg, tmp_path):
    clock = FakeClock(et(DAY, "09:20") + 3)
    engine, _, _ = make_engine(spy_cfg, tmp_path, clock)
    engine.warm_up()
    run_minutes(engine, clock, et(DAY, "12:12") + 3)
    pos = careful(engine.state)["position"]
    assert pos is not None, "fixture day should hold a position at 12:12 ET"
    del engine                                             # crash: no finish()

    crash_bar = et(DAY, "12:15")
    bars = SPY_BARS.copy()
    hit = bars["ts"] == crash_bar
    bars.loc[hit, "low"] = pos["stop"] - 1.0              # a missed bar that pierces the stop
    clock.t = et(DAY, "12:40") + 3
    restarted, _, notifier = make_engine(spy_cfg, tmp_path, clock, bars=bars)
    restarted.warm_up()
    trades = pd.read_csv(tmp_path / "logs" / "trades.csv")
    assert len(trades) == 2 and set(trades["exit_reason"]) == {"STOP"}   # both accounts were long
    trade = trades[trades["account"] == "careful"].iloc[0]
    assert trade["exit_reason"] == "STOP"
    assert trade["exit_ts"] == "2026-11-25T17:15:00Z"
    raw = min(pos["stop"], float(bars.loc[hit, "open"].iloc[0]))
    assert trade["exit_fill"] == pytest.approx(raw * (1 - 2e-4 - 1e-4 / 2))
    assert careful(restarted.state)["position"] is None
    assert any("SELL (paper) SPY" in text for text in notifier.alerts)


def test_position_from_prior_day_is_closed_on_that_days_bars(spy_cfg, tmp_path):
    clock = FakeClock(et(DAY, "09:20") + 3)
    engine, _, _ = make_engine(spy_cfg, tmp_path, clock)
    engine.warm_up()
    run_minutes(engine, clock, et(DAY, "12:12") + 3)
    assert careful(engine.state)["position"] is not None
    del engine                                             # job died, nothing ran for the rest of the day

    clock.t = et("2026-11-27", "09:25") + 3
    nextday, _, _ = make_engine(spy_cfg, tmp_path, clock, day="2026-11-27")
    nextday.warm_up()
    trades = pd.read_csv(tmp_path / "logs" / "trades.csv")
    assert len(trades) == 2 and set(trades["account"]) == {"careful", "active"}
    assert trades["exit_ts"].str.startswith(DAY).all()      # replayed on 11-25 bars, not today's open
    for name in ("careful", "active"):
        state = nextday.state["accounts"][name]["SPY"]
        assert state["position"] is None and state["entries_today"] == 0 and state["losses_today"] == 0
        assert state["day"] == "2026-11-27"


def test_fetch_failure_marks_stale_and_alerts_once_per_30_min(spy_cfg, tmp_path):
    clock = FakeClock(et(DAY, "10:00") + 3)
    engine, source, notifier = make_engine(spy_cfg, tmp_path, clock)
    engine.warm_up()
    source.fail.add("SPY")
    run_minutes(engine, clock, et(DAY, "10:40") + 3)
    stale = [text for text in notifier.alerts if text.startswith("**STALE SPY")]
    assert engine.stale["SPY"] and len(stale) == 2         # 10:01 and 10:31
    source.fail.clear()
    run_minutes(engine, clock, et(DAY, "10:42") + 3)
    assert not engine.stale["SPY"]
    assert engine.state["cursors"]["SPY"]["last_decision"] == et(DAY, "10:35")


def test_reprocessing_is_idempotent(spy_cfg, tmp_path):
    clock = FakeClock(et(DAY, "11:00") + 3)
    engine, _, _ = make_engine(spy_cfg, tmp_path, clock)
    engine.warm_up()
    before = read(tmp_path / "logs" / "signals" / "2026-11.csv")
    engine.process_new_bars("SPY")
    engine.on_minute(clock.t)                              # same minute again: same bars
    assert read(tmp_path / "logs" / "signals" / "2026-11.csv") == before


def strict_json(path):
    def bad(token):
        raise ValueError(f"non-standard JSON token {token}")
    return json.loads(read(path), parse_constant=bad)


def test_checkpoint_writes_dashboard(full_run):
    data_dir = full_run[0]
    manifest = strict_json(data_dir / "dashboard" / "manifest.json")
    assert manifest["symbols"]["SPY"]["dates"] == [DAY]
    bundle = strict_json(data_dir / "dashboard" / "days" / "SPY" / f"{DAY}.json")
    trades = pd.read_csv(data_dir / "logs" / "trades.csv")
    assert [t["trade_id"] for t in bundle["trades"]] == trades["trade_id"].tolist()
    assert len(bundle["indicators"]["t"]) == 78 and bundle["levels"]["sessions"] == [DAY]


def test_dashboard_failure_does_not_block_checkpoint(spy_cfg, tmp_path, monkeypatch):
    def boom(*args, **kwargs):
        raise RuntimeError("dashboard bug")
    monkeypatch.setattr(dashboard, "write_dashboard", boom)
    calls = []
    clock = FakeClock(et(DAY, "10:00") + 3)
    engine, _, _ = make_engine(spy_cfg, tmp_path, clock)
    engine.checkpoint = lambda *args: calls.append(args)
    engine.warm_up()
    engine._checkpoint("test")
    assert calls == [(str(tmp_path), "test")]


# ----- Careful golden output and the second (Active) account ----------------------------------------------
def careful_rows(data_dir):
    trades = pd.read_csv(data_dir / "logs" / "trades.csv")
    signals = pd.read_csv(data_dir / "logs" / "signals" / "2026-11.csv", dtype=str, keep_default_na=False)
    return (trades[trades["account"] == "careful"].reset_index(drop=True),
            signals[signals["account"] == "careful"][GOLDEN_SIGNAL_COLUMNS].reset_index(drop=True))


def assert_same_trades(actual: pd.DataFrame, expected: pd.DataFrame) -> None:
    """Same rows and columns; floats equal to 1e-12 (cash_back is now notional + gross - fee: last-digit noise)."""
    actual = actual[expected.columns]
    assert actual.shape == expected.shape
    for column in expected.columns:
        if pd.api.types.is_float_dtype(expected[column]):
            assert actual[column].to_numpy() == pytest.approx(expected[column].to_numpy(), rel=1e-12), column
        else:
            assert actual[column].tolist() == expected[column].tolist(), column


def test_careful_output_matches_golden_run(full_run):
    """The golden files were written by the single-account engine before the Active account existed."""
    trades, signals = careful_rows(full_run[0])
    assert_same_trades(trades, pd.read_csv(FIXTURES / "careful_golden_trades.csv"))
    golden = pd.read_csv(FIXTURES / "careful_golden_signals.csv", dtype=str, keep_default_na=False)
    assert signals.equals(golden)


def test_active_cannot_change_careful(spy_cfg, tmp_path, full_run):
    alone = copy.deepcopy(spy_cfg)
    alone["accounts"] = {"careful": alone["accounts"]["careful"]}
    full_day(alone, tmp_path)
    trades, signals = careful_rows(tmp_path)
    both_trades, both_signals = careful_rows(full_run[0])
    assert trades.equals(both_trades) and signals.equals(both_signals)


def test_active_shorts_the_mirrored_day(mirror_run):
    data_dir, notifier = mirror_run
    trades = pd.read_csv(data_dir / "logs" / "trades.csv")
    active = trades[trades["account"] == "active"]
    assert (active["side"] == "SHORT").any()
    assert active["trade_id"].str.startswith("SPY-20261125-A").all() and trades["trade_id"].is_unique
    exits = active["exit_ts"].map(lambda text: pd.Timestamp(text).timestamp())
    assert ((exits <= et(DAY, "15:50")) | active["exit_reason"].isin(["EOD", "EOD_LATE"])).all()
    assert any(text.startswith("**[ACTIVE] SHORT (paper) SPY**") for text in notifier.alerts)
    assert any(text.startswith("**[ACTIVE] COVER (paper) SPY**") for text in notifier.alerts)
    signals = pd.read_csv(data_dir / "logs" / "signals" / "2026-11.csv")
    shorts = signals[(signals["account"] == "active") & (signals["action"] == "SHORT")]
    assert len(shorts) == (active["side"] == "SHORT").sum()


def test_mirrored_split_day_matches(spy_cfg, tmp_path, mirror_run):
    bars = mirrored(SPY_BARS)
    clock = FakeClock(et(DAY, "09:20") + 3)
    first, _, _ = make_engine(spy_cfg, tmp_path, clock, bars=bars)
    first.warm_up()
    run_minutes(first, clock, et(DAY, "12:15") + 3)
    assert first.state["accounts"]["active"]["SPY"]["position"]["side"] == "SHORT"   # short at the handoff
    first.finish()
    clock.t += 60
    second, _, _ = make_engine(spy_cfg, tmp_path, clock, bars=bars)
    second.warm_up()
    run_minutes(second, clock, et(DAY, "16:10"))
    second.finish()
    for name in ("trades.csv", "signals/2026-11.csv"):
        assert read(tmp_path / "logs" / name) == read(mirror_run[0] / "logs" / name)


def test_v1_state_migrates_on_warm_up(spy_cfg, tmp_path):
    (tmp_path / "state").mkdir(parents=True)
    shutil.copy(FIXTURES / "state_v1.json", tmp_path / "state" / "state.json")    # real data-branch state
    clock = FakeClock(et(DAY, "10:00") + 3)
    engine, _, _ = make_engine(spy_cfg, tmp_path, clock)
    engine.warm_up()
    saved = json.loads(read(tmp_path / "state" / "state.json"))
    assert saved["version"] == 2 and "symbols" not in saved
    assert saved["cursors"]["SPY"]["last_ts"] == 1796072340
    assert set(saved["accounts"]) == {"careful", "active"}
    assert saved["accounts"]["careful"]["SPY"]["day"] == DAY and saved["accounts"]["active"]["SPY"]["cash_php"] == 500


# ----- news blackout ------------------------------------------------------------------------------------
NEWS_ROWS = [{"title": "Test release", "country": "USD", "date": f"{DAY}T13:30:00-05:00", "impact": "High"}]


def test_news_window_exits_careful_and_leaves_active_alone(spy_cfg, tmp_path, full_run):
    notifier = full_day(spy_cfg, tmp_path, news=FakeNews(NEWS_ROWS))          # window 13:15-14:00 ET
    trades, _ = careful_rows(tmp_path)
    golden = pd.read_csv(FIXTURES / "careful_golden_trades.csv")
    assert_same_trades(trades.iloc[:1], golden.iloc[:1])                      # trade #1 ends before the window
    assert trades["trade_id"].tolist() == golden["trade_id"].tolist()
    second = trades.iloc[1]
    assert (second["exit_reason"], second["exit_ts"]) == ("NEWS", "2026-11-25T18:15:00Z")
    assert (tmp_path / "news" / "ff_2026-11-22.json").exists()
    assert any("\nNews today (feed): 13:15-14:00 Test release | rule on: Careful" in text for text in notifier.logs)

    def active(data_dir):
        trades = pd.read_csv(data_dir / "logs" / "trades.csv")
        signals = pd.read_csv(data_dir / "logs" / "signals" / "2026-11.csv", dtype=str, keep_default_na=False)
        return (trades[trades["account"] == "active"].reset_index(drop=True),
                signals[signals["account"] == "active"].reset_index(drop=True))
    news_trades, news_signals = active(tmp_path)
    base_trades, base_signals = active(full_run[0])
    assert news_trades.equals(base_trades) and news_signals.equals(base_signals)


# ----- Coins.ph account (XAU: live spot gold, priced from a fake Coins.ph book) -------------------------
GC_BARS = fixture_bars("gc_7d.json")
XAU_BARS = GC_BARS.assign(open=GC_BARS["open"] - 26, high=GC_BARS["high"] - 26, low=GC_BARS["low"] - 26,
                          close=GC_BARS["close"] - 26, volume=0.0)      # spot: below the futures, no volume


class FakeTwelve(FakeSource):
    """Twelve Data stand-in for XAU: live spot bars about a minute old."""

    name = "twelvedata"


def gold_day(data_dir, accounts=None, venue_fails=None):
    """The gold fixture day 08:10-13:50 ET, GC=F + XAU; venue_fails None = no venue, else a FakeVenue."""
    cfg = copy.deepcopy(BASE_CFG)
    cfg["instruments"] = {symbol: cfg["instruments"][symbol] for symbol in ("GC=F", "XAU")}
    if accounts is not None:
        cfg["accounts"] = {name: cfg["accounts"][name] for name in accounts}
    clock = FakeClock(et(DAY, "08:10") + 3)
    source = FakeSource({"GC=F": GC_BARS}, {"GC=F": rising_daily(DAY)}, clock, lag_s=600)
    xau = FakeTwelve({"XAU/USD": XAU_BARS}, {"XAU/USD": rising_daily(DAY)}, clock, lag_s=60)
    venue = None if venue_fails is None else FakeVenue(XAU_BARS, clock)
    if venue is not None:
        venue.fail = venue_fails
    notifier = FakeNotifier()
    engine = Engine(cfg, source, Store(data_dir), notifier, clock=clock, checkpoint=lambda *args: None, venue=venue,
                    sources={"XAU": xau})
    engine.warm_up()
    run_minutes(engine, clock, et(DAY, "13:50"))
    engine.finish()
    return notifier, venue


@pytest.fixture(scope="module")
def gold_runs(tmp_path_factory):
    """Same gold day three ways: without Coins.ph and Bybit, with a working Coins.ph venue and with a failing one."""
    runs = {}
    for key, accounts, fails in (("none", ["careful", "active"], None), ("live", None, False), ("down", None, True)):
        data_dir = tmp_path_factory.mktemp(f"gold_{key}")
        runs[key] = (data_dir, *gold_day(data_dir, accounts, fails))
    return runs


def coins_trades(data_dir) -> pd.DataFrame:
    trades = pd.read_csv(data_dir / "logs" / "trades.csv")
    return trades[trades["account"] == "coins"]


def test_coins_trades_at_live_venue_prices(gold_runs):
    data_dir, notifier, venue = gold_runs["live"]
    coins = coins_trades(data_dir)
    assert len(coins) >= 1 and coins["trade_id"].str.match(r"^XAU-20261125-C\d+$").all()
    assert (coins["side"] == "LONG").all() and (coins["venue_src"] == "live/live").all()
    assert coins["net_pnl_php"].to_numpy() == pytest.approx((coins["gross_pnl_php"] - coins["fees_php"]).to_numpy())
    legs = coins["venue_qty"] * (coins["venue_entry_php"] + coins["venue_exit_php"])
    assert coins["fees_php"].to_numpy() == pytest.approx((0.0015 * legs).to_numpy(), rel=1e-3)
    assert coins["gross_pnl_php"].to_numpy() == pytest.approx(
        (coins["venue_qty"] * (coins["venue_exit_php"] - coins["venue_entry_php"])).to_numpy())
    quotes = pd.read_csv(data_dir / "logs" / "quotes" / "XAUTPHP" / f"{DAY}.csv")
    assert list(quotes.columns) == ["ts", "bid", "ask", "fx_rate"] and len(quotes) == venue.calls
    assert quotes["ts"].diff().dropna().eq(60).all()                       # one quote per polling minute
    assert any(text.startswith("**[COINS.PH] BUY (paper) XAU**") and "Coins.ph XAUT/PHP: buy" in text
               for text in notifier.alerts)
    assert any("Coins.ph XAUT/PHP: sell at PHP" in text for text in notifier.alerts)
    signals = pd.read_csv(data_dir / "logs" / "signals" / "2026-11.csv")
    order = signals.groupby(["decision_ts", "symbol"])["account"].apply(list)
    assert order.map(lambda names: names in (["careful", "active"], ["coins", "bybit"])).all()
    assert set(signals.loc[signals["account"] == "coins", "symbol"]) == {"XAU"}
    assert set(signals.loc[signals["symbol"] == "XAU", "source"]) == {"twelvedata"}


def test_coins_cannot_change_careful_or_active(gold_runs):
    def rows(data_dir):
        trades = pd.read_csv(data_dir / "logs" / "trades.csv")
        signals = pd.read_csv(data_dir / "logs" / "signals" / "2026-11.csv", dtype=str, keep_default_na=False)
        keep = ["careful", "active"]
        return (trades[trades["account"].isin(keep)].drop(columns=["venue_entry_php", "venue_exit_php", "venue_qty",
                                                                    "venue_src"]).reset_index(drop=True),
                signals[signals["account"].isin(keep)].reset_index(drop=True))
    base_trades, base_signals = rows(gold_runs["none"][0])
    assert len(base_trades) >= 1
    for key in ("live", "down"):
        trades, signals = rows(gold_runs[key][0])
        assert trades.equals(base_trades) and signals.equals(base_signals), key


def test_coins_venue_outage_uses_model_prices(gold_runs):
    data_dir, _, venue = gold_runs["down"]
    coins = coins_trades(data_dir)
    assert venue.calls > 0 and len(coins) >= 1 and (coins["venue_src"] == "model/model").all()
    assert not (data_dir / "logs" / "quotes").exists()
    assert (data_dir / "reports" / "latest.md").exists()


def test_bybit_trades_xau_with_model_fills_and_bybit_fee(gold_runs):
    data_dir, notifier, _ = gold_runs["live"]
    trades = pd.read_csv(data_dir / "logs" / "trades.csv")
    bybit = trades[trades["account"] == "bybit"].reset_index(drop=True)
    assert len(bybit) >= 1 and bybit["trade_id"].str.match(r"^XAU-20261125-B\d+$").all()
    assert (bybit["side"] == "SHORT").any() and bybit["venue_src"].isna().all()
    legs = bybit["qty"] * (bybit["entry_fill"] + bybit["exit_fill"]) * bybit["fx_rate"]
    assert bybit["fees_php"].to_numpy() == pytest.approx((0.00055 * legs).to_numpy())
    assert (bybit["risk_per_unit"] / bybit["entry_fill"] >= 0.0040 - 1e-12).all()
    assert any(text.startswith("**[BYBIT] ") for text in notifier.alerts)
    down = pd.read_csv(gold_runs["down"][0] / "logs" / "trades.csv")
    assert down[down["account"] == "bybit"].reset_index(drop=True).equals(bybit)


# ----- Twelve Data backup during a Yahoo outage ------------------------------------------------------------
def test_backup_bridges_a_yahoo_outage(spy_cfg, tmp_path, full_run):
    clock = FakeClock(et(DAY, "09:20") + 3)
    yahoo = FakeSource({"SPY": SPY_BARS}, {"SPY": rising_daily(DAY)}, clock)
    shifted = SPY_BARS.copy()
    shifted[["open", "high", "low", "close"]] += 0.25
    source = FallbackSource(yahoo, FakeBackup({"SPY": shifted}, {}, clock), {"SPY": "SPY"}, 10, 2.0)
    notifier = FakeNotifier()
    engine = Engine(spy_cfg, source, Store(tmp_path), notifier, clock=clock, checkpoint=lambda *args: None)
    engine.warm_up()
    run_minutes(engine, clock, et(DAY, "11:00") + 3)
    yahoo.fail.add("SPY")
    run_minutes(engine, clock, et(DAY, "11:30") + 3)
    yahoo.fail.clear()
    run_minutes(engine, clock, et(DAY, "16:10"))
    engine.finish()

    assert not any(text.startswith("**STALE") for text in notifier.alerts)
    assert sum(text.startswith("**BACKUP SPY**") for text in notifier.alerts) == 1
    assert sum("SPY: back on Yahoo" in text for text in notifier.logs) == 1
    signals = pd.read_csv(tmp_path / "logs" / "signals" / "2026-11.csv")
    base = pd.read_csv(full_run[0] / "logs" / "signals" / "2026-11.csv")
    decided = signals["decision_ts"].map(lambda text: pd.Timestamp(text).timestamp())
    outage = (decided > et(DAY, "11:00")) & (decided <= et(DAY, "11:31"))
    assert outage.any() and (signals.loc[outage, "source"] == "twelvedata").all()
    assert (signals.loc[~outage, "source"] == "yahoo").all()
    for column in ("decision_ts", "account", "action", "score", "score_long", "score_short"):
        assert signals[column].tolist() == base[column].tolist(), column
    assert signals["close"].to_numpy() == pytest.approx(base["close"].to_numpy(), rel=1e-9)
    trades = pd.read_csv(tmp_path / "logs" / "trades.csv")
    base_trades = pd.read_csv(full_run[0] / "logs" / "trades.csv")
    assert trades["trade_id"].tolist() == base_trades["trade_id"].tolist()
    assert trades["net_pnl_php"].to_numpy() == pytest.approx(base_trades["net_pnl_php"].to_numpy(), rel=1e-9)
    archived = pd.read_csv(tmp_path / "bars" / "1m" / "SPY" / f"{DAY}.csv")
    window = SPY_BARS.loc[SPY_BARS["ts"].isin(archived["ts"])].reset_index(drop=True)
    assert archived["close"].tolist() == window["close"].tolist()        # Yahoo bars replaced the backup ones


# ----- Coins.ph on SPY: simulated fills (no SPY market on Coins.ph) ---------------------------------------
def test_coins_spy_fills_are_simulated_with_the_coins_fee(tmp_path, full_run):
    cfg = spy_only(copy.deepcopy(BASE_CFG), accounts=("careful", "active", "coins"))
    clock = FakeClock(et(DAY, "09:20") + 3)
    source = FakeSource({"SPY": SPY_BARS}, {"SPY": rising_daily(DAY)}, clock)
    venue, notifier = FakeVenue(SPY_BARS, clock), FakeNotifier()
    engine = Engine(cfg, source, Store(tmp_path), notifier, clock=clock, checkpoint=lambda *args: None, venue=venue)
    engine.warm_up()
    run_minutes(engine, clock, et(DAY, "16:10"))
    engine.finish()
    trades = pd.read_csv(tmp_path / "logs" / "trades.csv")
    coins = trades[trades["account"] == "coins"]
    assert len(coins) >= 1 and coins["trade_id"].str.match(r"^SPY-20261125-C\d+$").all()
    assert (coins["side"] == "LONG").all() and coins["venue_src"].isna().all()
    legs = coins["qty"] * (coins["entry_fill"] + coins["exit_fill"]) * coins["fx_rate"]
    assert coins["fees_php"].to_numpy() == pytest.approx((0.0015 * legs).to_numpy())
    assert venue.calls == 0 and not (tmp_path / "logs" / "quotes").exists()
    assert any(text.startswith("**[COINS.PH] BUY (paper) SPY**")
               and "Simulated Coins.ph fill: no SPY market on Coins.ph (SPY spread model + fee 0.15%/side)" in text
               for text in notifier.alerts)
    base = pd.read_csv(full_run[0] / "logs" / "trades.csv")
    assert trades[trades["account"] != "coins"].reset_index(drop=True).equals(base)   # Careful / Active unchanged


def test_unmanaged_open_position_alerts(spy_cfg, tmp_path):
    ledger = new_symbol_state(500.0)
    ledger["position"] = {"trade_id": "GC=F-20261202-C1"}          # e.g. Coins.ph GC=F before it moved to XAU
    Store(tmp_path).save_state({"version": 2, "cursors": {}, "accounts": {"coins": {"GC=F": ledger}}})
    clock = FakeClock(et(DAY, "10:00") + 3)
    engine, _, notifier = make_engine(spy_cfg, tmp_path, clock)
    engine.warm_up()
    alerts = [text for text in notifier.alerts if "not managed by this config" in text]
    assert len(alerts) == 1 and alerts[0].startswith("**ERROR**") and "coins GC=F" in alerts[0]
