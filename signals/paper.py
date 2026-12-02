"""Paper fills, PHP ledger math, stops/targets and trade records (pure functions on plain dicts).

LONG and SHORT share one formula set with d = +1 (LONG) or -1 (SHORT). A short reserves its full notional
from cash at entry and gets notional + P/L back at exit, so the ledger never goes negative.
"""

from __future__ import annotations

from dataclasses import dataclass, fields

SIDES = ("LONG", "SHORT")


@dataclass
class TradeRecord:
    trade_id: str
    symbol: str
    side: str
    entry_decision_ts: int
    entry_ts: int
    entry_fill: float
    qty: float
    fx_rate: float
    stop0: float
    tp: float | None
    risk_per_unit: float
    exit_ts: int
    exit_fill: float
    exit_reason: str
    gross_pnl_php: float
    fees_php: float
    net_pnl_php: float
    r_multiple: float
    net_r: float
    mfe_r: float
    mae_r: float
    minutes_held: float
    entry_score: int
    account: str = "careful"
    entry_threshold: int | None = None
    regime_on: bool | None = None
    venue_entry_php: float | None = None    # execution venue (Coins.ph) ask paid at entry, PHP per unit
    venue_exit_php: float | None = None     # venue bid received at exit
    venue_qty: float | None = None          # venue units held (XAUT)
    venue_src: str | None = None            # "<entry>/<exit>" price source: live or model


TRADE_COLUMNS = [field.name for field in fields(TradeRecord)]


def direction(side: str) -> int:
    """+1 for LONG, -1 for SHORT."""
    return {"LONG": 1, "SHORT": -1}[side]


def side_of(pos: dict) -> str:
    """Position side; positions saved before shorts existed are LONG."""
    return pos.get("side", "LONG")


def notional_of(pos: dict) -> float:
    """PHP reserved at entry (older positions: qty x entry fill x FX)."""
    return pos.get("notional_php", pos["qty"] * pos["entry_fill"] * pos["fx_rate"])


def fill_price(raw: float, side: str, slippage_bps: float, spread_bps: float) -> float:
    """Raw price plus slippage and half the spread against us."""
    cost = slippage_bps / 1e4 + spread_bps / 2e4
    return raw * (1 + cost) if side == "BUY" else raw * (1 - cost)


def fee_php(notional_php: float, paper: dict) -> float:
    return max(notional_php * paper["fee_rate"], paper["min_fee_php"])


def entry_notional(cash_php: float, paper: dict) -> float:
    """Notional N such that N + fee(N) = cash (fee = max(N*rate, min_fee)); <= 0 means no trade."""
    rate, min_fee = paper["fee_rate"], paper["min_fee_php"]
    notional = cash_php / (1 + rate)
    return notional if notional * rate >= min_fee else cash_php - min_fee


def open_position(side: str, cash_php: float, raw_open: float, fx: float, atr: float, ts: int, decision_ts: int, *,
                  symbol: str, trade_id: str, score: int, costs: dict, risk: dict, paper: dict, flatten_at: int,
                  window_close: int, account: str = "careful", threshold: int | None = None,
                  regime_on: bool | None = None) -> dict | None:
    """Position dict for an entry filled at the bar open, using all ledger cash; None if cash <= min fee."""
    if cash_php <= paper["min_fee_php"]:
        return None
    notional = entry_notional(cash_php, paper)
    if notional <= 0:
        return None
    d = direction(side)
    fill = fill_price(raw_open, "BUY" if d > 0 else "SELL", costs["slippage_bps"], costs["spread_bps"])
    risk_unit = max(risk["atr_mult"] * atr, risk["min_risk_bps"] / 1e4 * fill)
    tp_r = risk["take_profit_r"]
    return {
        "trade_id": trade_id, "symbol": symbol, "side": side, "account": account,
        "entry_decision_ts": decision_ts, "entry_ts": ts,
        "entry_fill": fill, "qty": notional / (fill * fx), "fx_rate": fx, "notional_php": notional,
        "entry_fee": cash_php - notional, "stop0": fill - d * risk_unit, "stop": fill - d * risk_unit,
        "tp": fill + d * tp_r * risk_unit if tp_r is not None else None, "risk_per_unit": risk_unit,
        "atr_entry": atr, "hh": fill, "ll": fill, "breakeven": False, "entry_score": score,
        "entry_threshold": threshold, "regime_on": regime_on, "flatten_at": flatten_at, "window_close": window_close,
    }


def open_long(*args, **kwargs) -> dict | None:
    """open_position for a LONG (kept for callers that only buy)."""
    return open_position("LONG", *args, **kwargs)


def intrabar_exit(pos: dict, bar: dict) -> tuple[float, str] | None:
    """(raw exit price, reason) if this 1m bar hits the stop (gap -> open) or target; stop wins ties."""
    if side_of(pos) == "SHORT":
        if bar["high"] >= pos["stop"]:
            return max(pos["stop"], bar["open"]), ("STOP" if pos["stop"] >= pos["stop0"] else "TRAIL")
        if pos["tp"] is not None and bar["low"] <= pos["tp"]:
            return pos["tp"], "TP"
        return None
    if bar["low"] <= pos["stop"]:
        return min(pos["stop"], bar["open"]), ("STOP" if pos["stop"] <= pos["stop0"] else "TRAIL")
    if pos["tp"] is not None and bar["high"] >= pos["tp"]:
        return pos["tp"], "TP"
    return None


def update_trailing(pos: dict, bar: dict, risk: dict) -> dict:
    """After a bar without exit: track extremes, move to breakeven, then trail from the best price (stop never loosens)."""
    pos = dict(pos, hh=max(pos["hh"], bar["high"]), ll=min(pos["ll"], bar["low"]))
    entry, move = pos["entry_fill"], risk["breakeven_r"] * pos["risk_per_unit"]
    trail = risk["trail_atr_mult"] * pos["atr_entry"]
    if side_of(pos) == "SHORT":
        if pos["ll"] <= entry - move:
            pos["breakeven"] = True
            pos["stop"] = min(pos["stop"], entry)
        if pos["breakeven"]:
            pos["stop"] = min(pos["stop"], pos["ll"] + trail)
        return pos
    if pos["hh"] >= entry + move:
        pos["breakeven"] = True
        pos["stop"] = max(pos["stop"], entry)
    if pos["breakeven"]:
        pos["stop"] = max(pos["stop"], pos["hh"] - trail)
    return pos


def close_position(pos: dict, raw_exit: float, exit_ts: int, reason: str, costs: dict,
                   paper: dict) -> tuple[TradeRecord, float]:
    """Trade record and the PHP cash returned to the ledger (reserved notional + gross P/L - exit fee)."""
    side = side_of(pos)
    d = direction(side)
    exit_fill = fill_price(raw_exit, "SELL" if d > 0 else "BUY", costs["slippage_bps"], costs["spread_bps"])
    qty, fx, entry, risk_unit = pos["qty"], pos["fx_rate"], pos["entry_fill"], pos["risk_per_unit"]
    exit_fee = fee_php(qty * exit_fill * fx, paper)
    gross = d * qty * (exit_fill - entry) * fx
    fees = pos["entry_fee"] + exit_fee
    net = gross - fees
    hh, ll = max(pos["hh"], raw_exit), min(pos["ll"], raw_exit)
    best, worst = (hh, ll) if d > 0 else (ll, hh)
    record = TradeRecord(
        trade_id=pos["trade_id"], symbol=pos["symbol"], side=side,
        entry_decision_ts=pos["entry_decision_ts"], entry_ts=pos["entry_ts"], entry_fill=entry, qty=qty,
        fx_rate=fx, stop0=pos["stop0"], tp=pos["tp"], risk_per_unit=risk_unit, exit_ts=exit_ts,
        exit_fill=exit_fill, exit_reason=reason, gross_pnl_php=gross, fees_php=fees, net_pnl_php=net,
        r_multiple=d * (exit_fill - entry) / risk_unit, net_r=net / (qty * risk_unit * fx),
        mfe_r=d * (best - entry) / risk_unit, mae_r=d * (worst - entry) / risk_unit,
        minutes_held=(exit_ts - pos["entry_ts"]) / 60, entry_score=pos["entry_score"],
        account=pos.get("account", "careful"), entry_threshold=pos.get("entry_threshold"),
        regime_on=pos.get("regime_on"),
    )
    return record, notional_of(pos) + gross - exit_fee


def unrealized_php(pos: dict, last: float) -> float:
    """Open P/L in PHP at price `last` (before exit costs)."""
    return direction(side_of(pos)) * pos["qty"] * (last - pos["entry_fill"]) * pos["fx_rate"]


def equity_php(cash_php: float, pos: dict | None, last: float) -> float:
    """Ledger value: cash, plus the reserved notional and open P/L while in a position."""
    return cash_php if pos is None else cash_php + notional_of(pos) + unrealized_php(pos, last)
