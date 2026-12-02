"""Execution venue prices: Coins.ph's public XAUT/PHP order book, and the PHP ledger math for venue-priced trades.

Decisions, stops and targets stay on the Yahoo bars; a venue account only prices its fills from the venue's
book when the engine fills (buy at the ask, sell at the bid). Without a fresh quote a fill is "model": the
venue mid moved by the bar price change since a reference, +- half a fallback spread.
"""

from __future__ import annotations

import dataclasses

import numpy as np
import pandas as pd
import requests

from signals.paper import fee_php, notional_of
from signals.sources import FetchError

BASE_URL = "https://api.pro.coins.ph"
BOOK_PATH = "/openapi/quote/v1/ticker/bookTicker"
TIMEOUT_S = 5
QUOTE_MAX_AGE_S = 120


class CoinsPh:
    """Coins.ph public book ticker (no key; 120 requests/min per IP, 429 rate limit, 418 ban, 403 WAF)."""

    name, label = "coins_ph", "Coins.ph"

    def __init__(self, data_cfg: dict, session=None) -> None:
        self.headers = {"User-Agent": data_cfg["user_agent"]}
        self.session = session or requests.Session()
        self.last_status: int | None = None

    def book(self, symbol: str) -> tuple[float, float]:
        """(bid, ask) in PHP for one unit; raises FetchError."""
        try:
            response = self.session.get(BASE_URL + BOOK_PATH, params={"symbol": symbol}, headers=self.headers,
                                        timeout=TIMEOUT_S)
        except requests.RequestException as exc:
            raise FetchError(f"Coins.ph {symbol}: {exc}") from exc
        self.last_status = response.status_code
        if response.status_code != 200:
            raise FetchError(f"Coins.ph {symbol}: HTTP {response.status_code}")
        try:
            data = response.json()
            bid, ask = float(data["bidPrice"]), float(data["askPrice"])
        except (ValueError, KeyError, TypeError) as exc:
            raise FetchError(f"Coins.ph {symbol}: unexpected response ({exc})") from exc
        if not 0 < bid < ask:
            raise FetchError(f"Coins.ph {symbol}: bad book bid {bid} ask {ask}")
        return bid, ask


def get_venue(accounts: dict, data_cfg: dict) -> CoinsPh | None:
    """A Coins.ph client if any resolved account executes there, else None."""
    if any((acc["execution"] or {}).get("venue") == "coins_ph" for acc in accounts.values()):
        return CoinsPh(data_cfg)
    return None


def venue_fill(side: str, raw: float, quote: dict | None, ref: tuple[float, float] | None,
               fallback_spread_bps: float) -> dict:
    """{price, mid, spread_bps, src}; live (ref None): BUY at the ask, SELL at the bid of quote.

    Model (ref = (venue mid, bar price) at a reference time): mid = ref mid x raw / ref bar price, then half the
    fallback spread against us.
    """
    if ref is None:
        bid, ask = quote["bid"], quote["ask"]
        mid = (bid + ask) / 2
        return {"price": ask if side == "BUY" else bid, "mid": mid, "spread_bps": (ask - bid) / mid * 1e4,
                "src": "live"}
    mid = ref[0] * raw / ref[1]
    half = fallback_spread_bps / 2e4
    return {"price": mid * (1 + half) if side == "BUY" else mid * (1 - half), "mid": mid,
            "spread_bps": float(fallback_spread_bps), "src": "model"}


def venue_close(record, pos: dict, fill: dict, paper: dict):
    """Re-price a closed trade record in venue PHP; returns (record, cash back to the ledger)."""
    v = pos["venue"]
    gross = v["qty"] * (fill["price"] - v["entry_php"])
    exit_fee = fee_php(v["qty"] * fill["price"], paper)
    fees = pos["entry_fee"] + exit_fee
    risk_php = notional_of(pos) * pos["risk_per_unit"] / pos["entry_fill"]
    record = dataclasses.replace(record, gross_pnl_php=gross, fees_php=fees, net_pnl_php=gross - fees,
                                 r_multiple=gross / risk_php, net_r=(gross - fees) / risk_php,
                                 venue_entry_php=v["entry_php"], venue_exit_php=fill["price"], venue_qty=v["qty"],
                                 venue_src=f"{v['src']}/{fill['src']}")
    return record, notional_of(pos) + gross - exit_fee


def basis_frame(quotes: pd.DataFrame, bars: pd.DataFrame) -> pd.DataFrame:
    """Quotes plus mid, spread_bps, usd (mid / fx_rate) and basis_bps vs the bar open of the quote's minute."""
    if quotes.empty:
        return quotes
    out = quotes.copy()
    out["ts"] = out["ts"].astype("int64")
    out["mid"] = (out["bid"] + out["ask"]) / 2
    out["spread_bps"] = (out["ask"] - out["bid"]) / out["mid"] * 1e4
    out["usd"] = out["mid"] / out["fx_rate"]
    opens = (bars.drop_duplicates("ts").set_index("ts")["open"].astype(float) if not bars.empty
             else pd.Series(dtype=float))
    bar_open = opens.reindex(out["ts"] // 60 * 60).to_numpy(dtype=float) if len(opens) else np.nan
    out["basis_bps"] = (out["usd"] / bar_open - 1) * 1e4
    return out
