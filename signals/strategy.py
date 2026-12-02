"""Features, 0-10 side scores and the entry/exit decision for one closed 5m bar (pure functions).

Actions: BUY / SELL open and close a LONG, SHORT / COVER open and close a SHORT, else HOLD. Account-only
strategy settings (sides, regime_gate, ...) are read with .get and default to the Careful rules.
"""

from __future__ import annotations

from math import isfinite

import pandas as pd

from signals.bars import resample
from signals.config import STRATEGY_EXTRAS
from signals.indicators import atr_wilder, ema, macd, rsi_wilder, rvol_tod, session_vwap
from signals.paper import SIDES, direction, side_of
from signals.regime import Regime
from signals.sessions import Window

NAN = float("nan")
ENTRY_ACTION = {"LONG": "BUY", "SHORT": "SHORT"}
EXIT_ACTION = {"LONG": "SELL", "SHORT": "COVER"}


def _extra(strat: dict, key: str):
    return strat.get(key, STRATEGY_EXTRAS[key])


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

    # Fresh trigger: EMA or VWAP cross-up (cross-down for shorts) within the last k bars, inside today's session.
    k = int(strat["fresh_lookback_bars"])
    tail = five.tail(k + 1)
    anchor = window.vwap_anchor
    vwaps = [session_vwap(hist, anchor, int(t) + 300) if t >= anchor else NAN for t in tail["ts"]]
    in_session = [bool(t >= anchor) for t in tail["ts"]]
    closes = tail["close"].tolist()
    fast_tail, slow_tail = ema_fast.tail(k + 1).tolist(), ema_slow.tail(k + 1).tolist()
    fresh = _crossed_up(fast_tail, slow_tail, in_session) or _crossed_up(closes, vwaps, in_session)
    fresh_down = _crossed_up(slow_tail, fast_tail, in_session) or _crossed_up(vwaps, closes, in_session)

    # Opening range: high/low of the window's first N minutes, known only once that period is over.
    or_end = window.open + ind["opening_range_min"] * 60
    opening = hist.loc[(hist["ts"] >= window.open) & (hist["ts"] < or_end)]
    or_ready = decision_ts >= or_end and not opening.empty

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
        "fresh_trigger": fresh, "fresh_trigger_down": fresh_down, "data_jump": data_jump,
        "or_high": float(opening["high"].max()) if or_ready else NAN,
        "or_low": float(opening["low"].min()) if or_ready else NAN,
    }


def side_score(features: dict, strat: dict, side: str) -> tuple[int, dict]:
    """Score 0-10 for LONG or SHORT (SHORT mirrors every check) and the points each item earned; NaN earns 0."""
    f, d = features, direction(side)
    lo, hi = strat["rsi_zone"]
    rsi = f["rsi"] if side == "LONG" else 100 - f["rsi"]
    checks = {
        "ema_trend": d * (f["ema9"] - f["ema21"]) > 0,
        "above_vwap": d * (f["close"] - f["vwap"]) > 0,
        "macd_hist_pos": d * f["macd_hist"] > 0,
        "macd_hist_rising": d * (f["macd_hist"] - f["macd_hist_prev"]) > 0,
        "rsi_zone": lo <= rsi <= hi,
        "fresh_trigger": bool(f["fresh_trigger"] if side == "LONG" else f["fresh_trigger_down"]),
        "rvol": f["rvol"] >= strat["rvol_min"],
        "h1_trend": d * (f["h1_close"] - f["h1_ema20"]) > 0,
    }
    parts = {name: (int(strat["weights"][name]) if passed else 0) for name, passed in checks.items()}
    return sum(parts.values()), parts


def long_score(features: dict, strat: dict) -> tuple[int, dict]:
    return side_score(features, strat, "LONG")


def bias(score: int, regime_on: bool, strat: dict) -> str:
    """Long-only bias (Careful): the daily regime must be ON to be BULLISH."""
    if score <= strat["sell_score"] or not regime_on:
        return "BEARISH"
    return "BULLISH" if score >= strat["bullish_score"] else "NEUTRAL"


def symmetric_bias(long_s: int, short_s: int, strat: dict) -> str:
    """Two-sided bias: the side with the higher score, if that score reaches bullish_score."""
    if long_s >= strat["bullish_score"] and long_s > short_s:
        return "BULLISH"
    if short_s >= strat["bullish_score"] and short_s > long_s:
        return "BEARISH"
    return "NEUTRAL"


def entry_threshold(strat: dict, since_entry_start_s: float, entries_today: int) -> int:
    """Minimum entry score: the last schedule tier reached (first entry of the day only), else buy_score."""
    schedule = _extra(strat, "entry_score_schedule")
    if not schedule or entries_today > 0:
        return strat["buy_score"]
    reached = [score for minutes, score in schedule if since_entry_start_s >= minutes * 60]
    return reached[-1] if reached else strat["buy_score"]


def lowest_entry_score(strat: dict) -> int:
    """Lowest score that can ever open a trade with this strategy."""
    schedule = _extra(strat, "entry_score_schedule") or []
    return min([strat["buy_score"], *[score for _, score in schedule]])


def time_stop_due(pos: dict, features: dict, strat: dict) -> bool:
    """Held >= time_stop_min, never reached breakeven and not in profit at this close."""
    minutes = _extra(strat, "time_stop_min")
    if minutes is None or pos.get("breakeven"):
        return False
    held = features["decision_ts"] - pos["entry_ts"]
    return held >= minutes * 60 and direction(side_of(pos)) * (features["close"] - pos["entry_fill"]) <= 0


def entry_gates(features: dict, parts: dict, ctx: dict, strat: dict, side: str = "LONG") -> dict:
    """Every entry gate for one side -> passed? (names are what gets logged when they fail)."""
    f, window = features, ctx["window"]
    end = f["decision_ts"]
    atr_bps = f["atr"] / f["close"] * 1e4 if f["close"] else NAN
    lo, hi = strat["atr_bps_range"]
    gates = {}
    if _extra(strat, "regime_gate"):
        gates["regime_on"] = bool(f["regime_on"])
    gates["core"] = parts["ema_trend"] > 0 and parts["above_vwap"] > 0
    if _extra(strat, "range_break_gate"):
        # NaN (opening range not complete yet) fails both comparisons.
        gates["range_break"] = f["close"] > f["or_high"] if side == "LONG" else f["close"] < f["or_low"]
    gates["in_entry_window"] = window.entry_start <= end <= window.entry_end
    gates["fresh"] = ctx["now"] - end <= ctx["max_data_lag_min"] * 60
    gates["not_blackout"] = ctx["blackout"] is None
    if _extra(strat, "news_blackout"):
        gates["not_news"] = ctx.get("news") is None
    gates["no_pending"] = not ctx["pending"]
    gates["entries_today"] = ctx["entries_today"] < strat["max_entries_per_day"]
    if _extra(strat, "max_losses_per_day") is not None:
        gates["losses_today"] = ctx.get("losses_today", 0) < strat["max_losses_per_day"]
    gates["cooldown_over"] = ctx["cooldown_until"] is None or end >= ctx["cooldown_until"]
    rsi_cap = strat["rsi_max_entry"]
    gates["rsi_max"] = f["rsi"] < rsi_cap if side == "LONG" else f["rsi"] > 100 - rsi_cap
    gates["atr_sane"] = isfinite(atr_bps) and lo <= atr_bps <= hi
    gates["no_data_jump"] = not f["data_jump"]
    gates["fx_available"] = ctx["fx"] is not None
    gates["insufficient_cash"] = ctx["cash_php"] > ctx["min_fee_php"]
    return gates


def decide(features: dict, ctx: dict, strat: dict) -> dict:
    """Action for one bar. ctx: in_position, position, pending, entries_today, losses_today, cooldown_until,
    blackout, news (name of the news window covering this bar, else None), now, window, max_data_lag_min, cash_php,
    min_fee_php, fx.

    In a position: exit at the flatten time (EOD), inside a news window if the account has news_blackout on
    (NEWS), on a weak score for the held side (SIGNAL) or by the time stop (TIME). Flat: each allowed side whose
    gates all pass and whose score reaches the threshold is a candidate; the highest score wins (tie: first listed
    side). Otherwise HOLD with the best side's failures.
    """
    sides = _extra(strat, "sides")
    scores = {side: side_score(features, strat, side) for side in SIDES}
    long_s, short_s = scores["LONG"][0], scores["SHORT"][0]
    end, window = features["decision_ts"], ctx["window"]
    threshold = entry_threshold(strat, end - window.entry_start, ctx["entries_today"])
    two_sided = "SHORT" in sides  # two-sided or ungated accounts: bias from the scores alone, not the regime
    out = {"failed_gates": [], "action": "HOLD", "reason": "", "threshold": threshold,
           "scores": {"LONG": long_s, "SHORT": short_s},
           "bias": (symmetric_bias(long_s, short_s, strat) if two_sided or not _extra(strat, "regime_gate")
                    else bias(long_s, features["regime_on"], strat))}

    if ctx["in_position"]:
        pos = ctx.get("position") or {}
        held = side_of(pos)
        score, parts = scores[held]
        out.update(side=held, score=score, parts=parts)
        if end >= window.flatten_at:
            out.update(action=EXIT_ACTION[held], reason="EOD")
        elif _extra(strat, "news_blackout") and ctx.get("news"):
            out.update(action=EXIT_ACTION[held], reason="NEWS")
        elif score <= strat["sell_score"]:
            out.update(action=EXIT_ACTION[held], reason="SIGNAL")
        elif pos and time_stop_due(pos, features, strat):
            out.update(action=EXIT_ACTION[held], reason="TIME")
        return out

    candidates = []
    for side in sides:
        score, parts = scores[side]
        failed = [name for name, passed in entry_gates(features, parts, ctx, strat, side).items() if not passed]
        if score < threshold:
            failed.insert(0, "score")
        candidates.append({"side": side, "score": score, "parts": parts, "failed": failed})
    passing = [c for c in candidates if not c["failed"]]
    best = max(passing or candidates, key=lambda c: c["score"])  # max keeps the first of equal scores
    out.update(side=best["side"], score=best["score"], parts=best["parts"], failed_gates=best["failed"])
    if not best["failed"]:
        out["action"] = ENTRY_ACTION[best["side"]]
    return out
