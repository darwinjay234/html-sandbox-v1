import math
from datetime import date

import pytest

from signals.config import resolve_accounts
from signals.regime import Regime
from signals.sessions import day_windows
from signals.strategy import (bias, compute_features, decide, entry_gates, entry_threshold, long_score,
                              lowest_entry_score, side_score, symmetric_bias, time_stop_due)
from tests.conftest import et, fixture_bars

DAY = "2026-11-25"


def passing_features(**overrides) -> dict:
    """A bar that earns all 10 points and passes every gate."""
    features = {
        "bar_ts": et(DAY, "11:00"), "decision_ts": et(DAY, "11:05"), "close": 101.0,
        "regime_on": True, "sma200": 90.0, "pct_vs_sma": 12.2, "regime_close": 101.0,
        "ema9": 100.5, "ema21": 100.0, "vwap": 100.2, "rsi": 60.0, "macd_hist": 0.2, "macd_hist_prev": 0.1,
        "atr": 0.2, "rvol": 1.5, "h1_close": 101.0, "h1_ema20": 100.0, "fresh_trigger": True, "data_jump": False,
        "fresh_trigger_down": False, "or_high": 100.8, "or_low": 99.0,
    }
    features.update(overrides)
    return features


@pytest.fixture
def ctx(cfg):
    window = day_windows(date.fromisoformat(DAY), cfg)["SPY"]
    return {"in_position": False, "pending": False, "entries_today": 0, "cooldown_until": None, "blackout": None,
            "now": et(DAY, "11:05") + 3, "window": window, "max_data_lag_min": 3, "cash_php": 500.0,
            "min_fee_php": 25.0, "fx": 58.0}


def test_score_parts(cfg):
    score, parts = long_score(passing_features(), cfg["strategy"])
    assert score == 10
    assert parts == {"ema_trend": 2, "above_vwap": 2, "macd_hist_pos": 1, "macd_hist_rising": 1, "rsi_zone": 1,
                     "fresh_trigger": 1, "rvol": 1, "h1_trend": 1}
    score, parts = long_score(passing_features(rvol=float("nan"), rsi=71.0, ema9=99.0), cfg["strategy"])
    assert score == 6 and parts["rvol"] == parts["rsi_zone"] == parts["ema_trend"] == 0


def test_all_gates_pass_buys(cfg, ctx):
    out = decide(passing_features(), ctx, cfg["strategy"])
    assert out["action"] == "BUY" and out["failed_gates"] == [] and out["bias"] == "BULLISH"


@pytest.mark.parametrize("gate, features, context", [
    ("regime_on", {"regime_on": False}, {}),
    ("core", {"vwap": 102.0}, {}),
    ("in_entry_window", {"bar_ts": et(DAY, "09:35"), "decision_ts": et(DAY, "09:40")}, {"now": et(DAY, "09:40")}),
    ("in_entry_window", {"bar_ts": et(DAY, "15:30"), "decision_ts": et(DAY, "15:35")}, {"now": et(DAY, "15:35")}),
    ("fresh", {}, {"now": et(DAY, "11:05") + 181}),
    ("not_blackout", {}, {"blackout": "US CPI"}),
    ("no_pending", {}, {"pending": True}),
    ("entries_today", {}, {"entries_today": 2}),
    ("cooldown_over", {}, {"cooldown_until": et(DAY, "11:10")}),
    ("rsi_max", {"rsi": 76.0}, {}),
    ("atr_sane", {"atr": 0.01}, {}),
    ("atr_sane", {"atr": 1.0}, {}),
    ("no_data_jump", {"data_jump": True}, {}),
    ("fx_available", {}, {"fx": None}),
    ("insufficient_cash", {}, {"cash_php": 25.0}),
])
def test_each_gate_blocks_buy(cfg, ctx, gate, features, context):
    out = decide(passing_features(**features), {**ctx, **context}, cfg["strategy"])
    assert out["action"] == "HOLD"
    assert gate in out["failed_gates"]


def test_score_seven_buys_six_holds(cfg, ctx):
    seven = passing_features(fresh_trigger=False, rvol=1.0, h1_close=99.0)
    assert decide(seven, ctx, cfg["strategy"])["score"] == 7
    assert decide(seven, ctx, cfg["strategy"])["action"] == "BUY"
    six = dict(seven, rsi=72.0)
    out = decide(six, ctx, cfg["strategy"])
    assert out["score"] == 6 and out["action"] == "HOLD" and out["failed_gates"] == ["score"]


def test_sell_on_weak_score_and_at_flatten(cfg, ctx):
    long_ctx = {**ctx, "in_position": True}
    weak = passing_features(ema9=99.0, vwap=102.0, macd_hist=-0.1, macd_hist_prev=-0.2, rsi=40.0, fresh_trigger=False)
    out = decide(weak, long_ctx, cfg["strategy"])
    assert out["score"] == 3 and out["action"] == "SELL" and out["reason"] == "SIGNAL"
    assert decide(passing_features(), long_ctx, cfg["strategy"])["action"] == "HOLD"
    eod = passing_features(bar_ts=et(DAY, "15:45"), decision_ts=et(DAY, "15:50"))
    out = decide(eod, long_ctx, cfg["strategy"])
    assert out["action"] == "SELL" and out["reason"] == "EOD"


def test_bias(cfg):
    strat = cfg["strategy"]
    assert bias(6, True, strat) == "BULLISH"
    assert bias(5, True, strat) == "NEUTRAL"
    assert bias(3, True, strat) == "BEARISH"
    assert bias(9, False, strat) == "BEARISH"


def test_compute_features_on_fixture_uses_only_past_bars(cfg):
    bars = fixture_bars("spy_7d.json")
    window = day_windows(date.fromisoformat(DAY), cfg)["SPY"]
    regime = Regime(True, 700.0, 600.0, 16.7)
    decision = et(DAY, "12:10")
    features = compute_features(bars, decision, window, cfg["instruments"]["SPY"], cfg, regime)
    assert features["bar_ts"] == et(DAY, "12:05")
    for key in ("close", "ema9", "ema21", "vwap", "rsi", "macd_hist", "atr", "rvol", "h1_close", "h1_ema20"):
        assert math.isfinite(features[key]), key
    future = bars.copy()
    future.loc[future["ts"] >= decision, ["open", "high", "low", "close"]] = 1.0
    assert compute_features(future, decision, window, cfg["instruments"]["SPY"], cfg, regime) == features
    assert compute_features(bars, et("2026-11-26", "12:10"), window, cfg["instruments"]["SPY"], cfg, regime) is None


# ----- two-sided (Active) rules ------------------------------------------------------------------------
def bearish_features(**overrides) -> dict:
    """passing_features mirrored around 100: earns all 10 SHORT points and passes every SHORT gate."""
    features = passing_features(close=99.0, ema9=99.5, ema21=100.0, vwap=99.8, rsi=40.0, macd_hist=-0.2,
                                macd_hist_prev=-0.1, h1_close=99.0, h1_ema20=100.0, fresh_trigger=False,
                                fresh_trigger_down=True, or_high=101.0, or_low=99.2)
    features.update(overrides)
    return features


@pytest.fixture
def active(cfg):
    return resolve_accounts(cfg)["active"]["strategy"]


def test_side_score_long_matches_long_score_and_short_mirrors(cfg):
    strat = cfg["strategy"]
    for features in (passing_features(), bearish_features(), passing_features(rsi=71.0, ema9=99.0)):
        assert side_score(features, strat, "LONG") == long_score(features, strat)
    score, parts = side_score(bearish_features(), strat, "SHORT")
    assert score == 10 and parts == dict.fromkeys(parts, 1) | {"ema_trend": 2, "above_vwap": 2}
    assert side_score(bearish_features(), strat, "LONG")[0] == 1          # only rvol
    nan = float("nan")
    blank = bearish_features(ema9=nan, vwap=nan, macd_hist=nan, rsi=nan, rvol=nan, h1_close=nan,
                             fresh_trigger_down=False)
    assert side_score(blank, strat, "SHORT")[0] == 0


def test_symmetric_bias(cfg):
    strat = cfg["strategy"]
    assert symmetric_bias(6, 2, strat) == "BULLISH"
    assert symmetric_bias(2, 7, strat) == "BEARISH"
    assert symmetric_bias(6, 6, strat) == "NEUTRAL"
    assert symmetric_bias(5, 3, strat) == "NEUTRAL"


def test_entry_threshold_schedule(cfg, active):
    assert entry_threshold(active, 0, 0) == 7
    assert entry_threshold(active, 119 * 60, 0) == 7
    assert entry_threshold(active, 120 * 60, 0) == 6
    assert entry_threshold(active, 200 * 60, 1) == 7                       # schedule is for the first entry only
    assert entry_threshold(cfg["strategy"], 200 * 60, 0) == 7
    assert lowest_entry_score(active) == 6 and lowest_entry_score(cfg["strategy"]) == 7


def test_active_has_no_regime_gate_and_shorts(cfg, ctx, active):
    out = decide(bearish_features(regime_on=False), ctx, active)
    assert out["action"] == "SHORT" and out["side"] == "SHORT" and out["failed_gates"] == []
    assert out["scores"] == {"LONG": 1, "SHORT": 10} and out["bias"] == "BEARISH" and out["threshold"] == 7
    assert decide(passing_features(regime_on=False), ctx, active)["action"] == "BUY"
    careful = decide(bearish_features(), ctx, cfg["strategy"])
    assert careful["action"] == "HOLD" and careful["side"] == "LONG"


def test_range_break_gate(cfg, ctx, active):
    nan = float("nan")
    out = decide(passing_features(or_high=nan, or_low=nan), ctx, active)    # opening range not complete
    assert out["action"] == "HOLD" and out["failed_gates"] == ["range_break"]
    assert "range_break" in decide(bearish_features(or_low=98.0), ctx, active)["failed_gates"]
    parts = long_score(passing_features(), cfg["strategy"])[1]
    careful_gates = entry_gates(passing_features(or_high=nan), parts, ctx, cfg["strategy"])
    assert "range_break" not in careful_gates and "losses_today" not in careful_gates and "regime_on" in careful_gates


def test_short_rsi_max_is_mirrored(ctx, active):
    assert "rsi_max" in decide(bearish_features(rsi=24.0), ctx, active)["failed_gates"]
    assert decide(bearish_features(rsi=26.0), ctx, active)["action"] == "SHORT"


def test_hold_logs_best_side_failures(ctx, active):
    out = decide(passing_features(rvol=1.0, fresh_trigger=False, h1_close=99.0, rsi=72.0), ctx, active)
    assert out["side"] == "LONG" and out["score"] == 6 and out["failed_gates"] == ["score"]


def test_losses_today_gate(cfg, ctx, active):
    assert "losses_today" in decide(passing_features(), {**ctx, "losses_today": 1}, active)["failed_gates"]
    assert decide(passing_features(), {**ctx, "losses_today": 1}, cfg["strategy"])["action"] == "BUY"


def short_ctx(ctx, **pos):
    position = {"side": "SHORT", "entry_ts": et(DAY, "10:00"), "entry_fill": 98.5, "breakeven": False, **pos}
    return {**ctx, "in_position": True, "position": position}


def test_cover_on_eod_signal_and_time(ctx, active):
    eod = bearish_features(bar_ts=et(DAY, "15:45"), decision_ts=et(DAY, "15:50"))
    assert (decide(eod, short_ctx(ctx), active)["action"], decide(eod, short_ctx(ctx), active)["reason"]) == \
        ("COVER", "EOD")
    out = decide(passing_features(), short_ctx(ctx), active)              # SHORT score 1 <= sell_score
    assert out["action"] == "COVER" and out["reason"] == "SIGNAL" and out["side"] == "SHORT"
    out = decide(bearish_features(), short_ctx(ctx), active)               # held 65 min, close 99 above entry
    assert out["action"] == "COVER" and out["reason"] == "TIME"
    assert decide(bearish_features(close=98.0), short_ctx(ctx), active)["action"] == "HOLD"   # in profit
    assert decide(bearish_features(), short_ctx(ctx, breakeven=True), active)["action"] == "HOLD"
    assert decide(bearish_features(), short_ctx(ctx, entry_ts=et(DAY, "10:10")), active)["action"] == "HOLD"


def test_time_stop_long_and_off_for_careful(cfg, active):
    pos = {"side": "LONG", "entry_ts": et(DAY, "10:00"), "entry_fill": 101.5, "breakeven": False}
    assert time_stop_due(pos, passing_features(), active)
    assert not time_stop_due(pos, passing_features(close=102.0), active)
    assert not time_stop_due(pos, passing_features(), cfg["strategy"])


def test_compute_features_down_trigger_and_opening_range(cfg):
    bars = fixture_bars("spy_7d.json")
    window = day_windows(date.fromisoformat(DAY), cfg)["SPY"]
    regime = Regime(True, 700.0, 600.0, 16.7)
    inst = cfg["instruments"]["SPY"]
    early = compute_features(bars, et(DAY, "09:55"), window, inst, cfg, regime)
    assert math.isnan(early["or_high"]) and math.isnan(early["or_low"])
    ready = compute_features(bars, et(DAY, "10:00"), window, inst, cfg, regime)
    opening = bars[(bars["ts"] >= et(DAY, "09:30")) & (bars["ts"] < et(DAY, "10:00"))]
    assert ready["or_high"] == opening["high"].max() and ready["or_low"] == opening["low"].min()
    downs = [compute_features(bars, et(DAY, "09:30") + 300 * i, window, inst, cfg, regime)["fresh_trigger_down"]
             for i in range(2, 30)]
    assert any(downs) and not all(downs)


def test_one_sided_ungated_bias_ignores_regime(cfg, ctx):
    coins = resolve_accounts(cfg)["coins"]["strategy"]
    seven = passing_features(fresh_trigger=False, rvol=1.0, h1_close=99.0, regime_on=False)
    out = decide(seven, ctx, coins)
    assert out["scores"]["LONG"] == 7 and out["bias"] == "BULLISH"
    assert decide(seven, ctx, cfg["strategy"])["bias"] == "BEARISH"         # Careful: regime OFF is bearish


# ----- news blackout (per-account switch) ---------------------------------------------------------------
def test_news_blocks_entries_only_with_the_switch_on(cfg, ctx, active):
    news_ctx = {**ctx, "news": "Non-Farm Employment Change"}
    careful = {**cfg["strategy"], "news_blackout": True}
    out = decide(passing_features(), news_ctx, careful)
    assert out["action"] == "HOLD" and out["failed_gates"] == ["not_news"]
    assert decide(passing_features(), ctx, careful)["action"] == "BUY"
    assert decide(passing_features(), news_ctx, cfg["strategy"])["action"] == "BUY"      # switch off
    assert decide(passing_features(), news_ctx, active)["action"] == "BUY"
    parts = long_score(passing_features(), careful)[1]
    gates = list(entry_gates(passing_features(), parts, ctx, careful))
    assert gates.index("not_news") == gates.index("not_blackout") + 1


def test_news_exits_long_and_short(cfg, ctx, active):
    news = "FOMC statement"
    careful = {**cfg["strategy"], "news_blackout": True}
    out = decide(passing_features(), {**ctx, "in_position": True, "news": news}, careful)
    assert (out["action"], out["reason"]) == ("SELL", "NEWS")
    two_sided = {**active, "news_blackout": True}
    out = decide(bearish_features(close=98.0), {**short_ctx(ctx), "news": news}, two_sided)
    assert (out["action"], out["reason"]) == ("COVER", "NEWS")
    eod = passing_features(bar_ts=et(DAY, "15:45"), decision_ts=et(DAY, "15:50"))
    assert decide(eod, {**ctx, "in_position": True, "news": news}, careful)["reason"] == "EOD"   # EOD first
    off = decide(bearish_features(close=98.0), {**short_ctx(ctx), "news": news}, active)
    assert off["action"] == "HOLD"
