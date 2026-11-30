import math
from datetime import date

import pytest

from signals.regime import Regime
from signals.sessions import day_windows
from signals.strategy import bias, compute_features, decide, long_score
from tests.conftest import et, fixture_bars

DAY = "2026-11-25"


def passing_features(**overrides) -> dict:
    """A bar that earns all 10 points and passes every gate."""
    features = {
        "bar_ts": et(DAY, "11:00"), "decision_ts": et(DAY, "11:05"), "close": 101.0,
        "regime_on": True, "sma200": 90.0, "pct_vs_sma": 12.2, "regime_close": 101.0,
        "ema9": 100.5, "ema21": 100.0, "vwap": 100.2, "rsi": 60.0, "macd_hist": 0.2, "macd_hist_prev": 0.1,
        "atr": 0.2, "rvol": 1.5, "h1_close": 101.0, "h1_ema20": 100.0, "fresh_trigger": True, "data_jump": False,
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
