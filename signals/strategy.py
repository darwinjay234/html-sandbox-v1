"""Features, 0-10 long score and the BUY/SELL/HOLD decision for one closed 5m bar (pure functions)."""

from __future__ import annotations

from math import isfinite

import pandas as pd

from signals.bars import resample
from signals.indicators import atr_wilder, ema, macd, rsi_wilder, rvol_tod, session_vwap
from signals.regime import Regime
from signals.sessions import Window

NAN = float("nan")


def _last(series: pd.Series, back: int = 0) -> float:
    return float(series.iloc[-1 - back]) if len(series) > back else NAN


def _crossed_up(fast: list[float], slow: list[float], in_session: list[bool]) -> bool:
    """True if fast moved from <= slow to > slow on any bar after the first (that bar inside the session)."""
    return any(in_session[i] and fast[i] > slow[i] and fast[i - 1] <= slow[i - 1] for i in range(1, len(fast)))


def compute_features(bars_1m: pd.DataFrame, decision_ts: int, window: Window, inst: dict, cfg: dict,
                     regime: Regime) -> dict | None:
    """Indicators on the 5m bar ending at decision_ts, using only 1m bars with ts < decision_ts."""
    ind, strat = cfg["indicators"], cfg["strategy"]
    hist = bars_1m.loc[bars_1m["ts"] < decision_ts]
    five = resample(hist, 5)
    bar_ts = decision_ts - 300
    if five.empty or int(five["ts"].iloc[-1]) != bar_ts:
        return None
    close = five["close"]
    ema_fast, ema_slow = ema(close, ind["ema_fast"]), ema(close, ind["ema_slow"])
    hist_macd = macd(close, ind["macd_fast"], ind["macd_slow"], ind["macd_signal"])["hist"]
    atr = atr_wilder(five, ind["atr_period"], ind["atr_gap_reset_min"])

    # Fresh trigger: EMA or VWAP cross-up within the last k bars, crossing bar inside today's session.
    k = int(strat["fresh_lookback_bars"])
    tail = five.tail(k + 1)
    anchor = window.vwap_anchor
    vwaps = [session_vwap(hist, anchor, int(t) + 300) if t >= anchor else NAN for t in tail["ts"]]
    in_session = [bool(t >= anchor) for t in tail["ts"]]
    closes = tail["close"].tolist()
    fresh = (_crossed_up(ema_fast.tail(k + 1).tolist(), ema_slow.tail(k + 1).tolist(), in_session)
             or _crossed_up(closes, vwaps, in_session))

    hourly = resample(hist, 60, int(inst["h1_offset_min"]))
    hourly = hourly.loc[hourly["ts"] + 3600 <= decision_ts]
    h1_ema = ema(hourly["close"], ind["h1_ema"]) if not hourly.empty else pd.Series(dtype=float)

    # Data jump: a 1m close-to-close move above the threshold within the recent window (session gaps ignored).
    moves = hist["close"].pct_change().abs() * 100
    contiguous = hist["ts"].diff() <= ind["atr_gap_reset_min"] * 60
    recent = hist["ts"] >= decision_ts - strat["data_jump_window_min"] * 60
    data_jump = bool((moves[contiguous & recent] > strat["data_jump_pct"]).any())

    return {
        "bar_ts": bar_ts, "decision_ts": decision_ts, "close": _last(close),
        "regime_on": regime.on, "sma200": regime.sma, "pct_vs_sma": regime.pct, "regime_close": regime.close,
        "ema9": _last(ema_fast), "ema21": _last(ema_slow), "vwap": vwaps[-1],
        "rsi": _last(rsi_wilder(close, ind["rsi_period"])),
        "macd_hist": _last(hist_macd), "macd_hist_prev": _last(hist_macd, 1), "atr": _last(atr),
        "rvol": rvol_tod(five, bar_ts, ind["rvol_sessions"], ind["rvol_min_sessions"]),
        "h1_close": _last(hourly["close"]), "h1_ema20": _last(h1_ema),
        "fresh_trigger": fresh, "data_jump": data_jump,
    }


def long_score(features: dict, strat: dict) -> tuple[int, dict]:
    """Score 0-10 and the points each item earned (NaN inputs earn 0)."""
    f = features
    lo, hi = strat["rsi_zone"]
    checks = {
        "ema_trend": f["ema9"] > f["ema21"],
        "above_vwap": f["close"] > f["vwap"],
        "macd_hist_pos": f["macd_hist"] > 0,
        "macd_hist_rising": f["macd_hist"] > f["macd_hist_prev"],
        "rsi_zone": lo <= f["rsi"] <= hi,
        "fresh_trigger": bool(f["fresh_trigger"]),
        "rvol": f["rvol"] >= strat["rvol_min"],
        "h1_trend": f["h1_close"] > f["h1_ema20"],
    }
    parts = {name: (int(strat["weights"][name]) if passed else 0) for name, passed in checks.items()}
    return sum(parts.values()), parts


def bias(score: int, regime_on: bool, strat: dict) -> str:
    if score <= strat["sell_score"] or not regime_on:
        return "BEARISH"
    return "BULLISH" if score >= strat["bullish_score"] else "NEUTRAL"


def entry_gates(features: dict, parts: dict, ctx: dict, strat: dict) -> dict:
    """Every BUY gate -> passed? (names are what gets logged when they fail)."""
    f, window = features, ctx["window"]
    end = f["decision_ts"]
    atr_bps = f["atr"] / f["close"] * 1e4 if f["close"] else NAN
    lo, hi = strat["atr_bps_range"]
    return {
        "regime_on": bool(f["regime_on"]),
        "core": parts["ema_trend"] > 0 and parts["above_vwap"] > 0,
        "in_entry_window": window.entry_start <= end <= window.entry_end,
        "fresh": ctx["now"] - end <= ctx["max_data_lag_min"] * 60,
        "not_blackout": ctx["blackout"] is None,
        "no_pending": not ctx["pending"],
        "entries_today": ctx["entries_today"] < strat["max_entries_per_day"],
        "cooldown_over": ctx["cooldown_until"] is None or end >= ctx["cooldown_until"],
        "rsi_max": f["rsi"] < strat["rsi_max_entry"],
        "atr_sane": isfinite(atr_bps) and lo <= atr_bps <= hi,
        "no_data_jump": not f["data_jump"],
        "fx_available": ctx["fx"] is not None,
        "insufficient_cash": ctx["cash_php"] > ctx["min_fee_php"],
    }


def decide(features: dict, ctx: dict, strat: dict) -> dict:
    """BUY/SELL/HOLD for one bar. ctx: in_position, pending, entries_today, cooldown_until, blackout, now,
    window, max_data_lag_min, cash_php, min_fee_php, fx."""
    score, parts = long_score(features, strat)
    out = {"score": score, "parts": parts, "bias": bias(score, features["regime_on"], strat),
           "failed_gates": [], "action": "HOLD", "reason": ""}
    end = features["decision_ts"]
    if ctx["in_position"]:
        if end >= ctx["window"].flatten_at:
            out.update(action="SELL", reason="EOD")
        elif score <= strat["sell_score"]:
            out.update(action="SELL", reason="SIGNAL")
        return out
    failed = [name for name, passed in entry_gates(features, parts, ctx, strat).items() if not passed]
    if score < strat["buy_score"]:
        failed.insert(0, "score")
    out["failed_gates"] = failed
    if not failed:
        out["action"] = "BUY"
    return out
