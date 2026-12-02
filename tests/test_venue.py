"""Coins.ph client (fake HTTP session), venue fill / close math and the basis table: no network."""

import math

import pandas as pd
import pytest
import requests

from signals.config import resolve_accounts
from signals.paper import TradeRecord
from signals.sources import FetchError
from signals.venue import BOOK_PATH, CoinsPh, basis_frame, get_venue, venue_close, venue_fill
from tests.conftest import BASE_CFG
from tests.test_sources import FakeResponse, FakeSession

BOOK = {"symbol": "XAUTPHP", "bidPrice": "228193", "bidQty": "0.07601", "askPrice": "228649.7", "askQty": "0.07997"}
PAPER = {"fee_rate": 0.0015, "min_fee_php": 0}


def client(responses):
    session = FakeSession(responses)
    return CoinsPh(BASE_CFG["data"], session=session), session


def test_book_parses_the_real_payload():
    venue, session = client([FakeResponse(200, BOOK)])
    assert venue.book("XAUTPHP") == (228193.0, 228649.7) and venue.last_status == 200
    call = session.calls[0]
    assert call["url"].endswith(BOOK_PATH) and call["params"] == {"symbol": "XAUTPHP"}
    assert call["headers"]["User-Agent"] == BASE_CFG["data"]["user_agent"]


@pytest.mark.parametrize("response", [
    FakeResponse(403), FakeResponse(429), FakeResponse(400, {"code": -1121, "msg": "Invalid symbol"}),
    FakeResponse(200, {"code": -1121, "msg": "Invalid symbol"}), requests.ConnectionError("down"),
    FakeResponse(200, {**BOOK, "bidPrice": "228700"}), FakeResponse(200, {**BOOK, "bidPrice": "0"}),
])
def test_book_errors_raise_fetch_error(response):
    venue, _ = client([response])
    with pytest.raises(FetchError):
        venue.book("XAUTPHP")


def test_get_venue_only_with_an_execution_account(cfg):
    assert isinstance(get_venue(resolve_accounts(cfg), cfg["data"]), CoinsPh)
    cfg["accounts"].pop("coins")
    assert get_venue(resolve_accounts(cfg), cfg["data"]) is None


def test_venue_fill_live_and_model():
    quote = {"bid": 99.0, "ask": 101.0}
    buy = venue_fill("BUY", 2000.0, quote, None, 20)
    assert buy == {"price": 101.0, "mid": 100.0, "spread_bps": pytest.approx(200.0), "src": "live"}
    assert venue_fill("SELL", 2000.0, quote, None, 20)["price"] == 99.0
    model = venue_fill("SELL", 2020.0, None, (100.0, 2000.0), 20)      # bar up 1% since the reference
    assert model["mid"] == pytest.approx(101.0) and model["price"] == pytest.approx(101.0 * (1 - 0.001))
    assert model["src"] == "model" and model["spread_bps"] == 20.0


def test_venue_close_math():
    pos = {"qty": 0.0043, "fx_rate": 58.0, "notional_php": 499.25, "entry_fee": 0.75, "risk_per_unit": 6.0,
           "entry_fill": 2000.0,
           "venue": {"entry_php": 101.0, "mid": 100.0, "raw": 2000.0, "qty": 499.25 / 101.0, "src": "live"}}
    record = TradeRecord(trade_id="GC=F-20261125-C1", symbol="GC=F", side="LONG", entry_decision_ts=0, entry_ts=0,
                         entry_fill=2000.0, qty=0.004, fx_rate=58.0, stop0=1994.0, tp=2012.0, risk_per_unit=6.0,
                         exit_ts=60, exit_fill=2010.0, exit_reason="TP", gross_pnl_php=9.9, fees_php=0.0,
                         net_pnl_php=9.9, r_multiple=1.6, net_r=1.6, mfe_r=2.0, mae_r=0.0, minutes_held=1,
                         entry_score=7, account="coins")
    fill = {"price": 102.0, "mid": 102.5, "spread_bps": 10.0, "src": "live"}
    out, cash_back = venue_close(record, pos, fill, PAPER)
    qty = 499.25 / 101.0
    gross, exit_fee = qty * (102.0 - 101.0), 0.0015 * qty * 102.0
    assert out.gross_pnl_php == pytest.approx(gross) and out.fees_php == pytest.approx(0.75 + exit_fee)
    assert out.net_pnl_php == pytest.approx(gross - 0.75 - exit_fee)
    risk_php = 499.25 * 6.0 / 2000.0
    assert out.r_multiple == pytest.approx(gross / risk_php) and out.net_r == pytest.approx(out.net_pnl_php / risk_php)
    assert cash_back == pytest.approx(499.25 + gross - exit_fee)
    assert (out.venue_entry_php, out.venue_exit_php, out.venue_src) == (101.0, 102.0, "live/live")
    assert out.venue_qty == pytest.approx(qty) and out.exit_fill == 2010.0          # GC=F fields kept


def test_basis_frame():
    quotes = pd.DataFrame({"ts": [1_000_000_023, 1_000_000_083], "bid": [99.0, 99.0], "ask": [101.0, 101.0],
                           "fx_rate": [50.0, 50.0]})
    bars = pd.DataFrame({"ts": [1_000_000_020], "open": [2.01], "high": 2.0, "low": 2.0, "close": 2.0,
                         "volume": 1.0})
    out = basis_frame(quotes, bars)
    assert out["mid"].tolist() == [100.0, 100.0] and out["spread_bps"].tolist() == pytest.approx([200.0, 200.0])
    assert out["usd"].tolist() == [2.0, 2.0]
    assert out["basis_bps"].iloc[0] == pytest.approx((2.0 / 2.01 - 1) * 1e4)
    assert math.isnan(out["basis_bps"].iloc[1])                                     # no bar for that minute
    assert basis_frame(pd.DataFrame(columns=["ts", "bid", "ask", "fx_rate"]), bars).empty
