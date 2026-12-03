"""Session engine: poll closed 1m bars, decide on each closed 5m bar, simulate paper fills and exits.

Per symbol, new 1m bars become BAR events and newly completed in-window 5m buckets become DECIDE events at
T+5m; events run in time order (DECIDE before a BAR with the same timestamp). Live polling, warm-up and
restart backfill all use this one path, and state (last_ts / last_decision) makes it idempotent.

Several paper accounts (config `accounts`, e.g. Careful and Active) trade the same bars: features are computed
once per decision, then each account decides and fills on its own ledger. The bar cursors are shared.
An account trades only its own `symbols`. One with `execution` (Coins.ph) decides on the same bars but prices
its fills from the venue's order book (signals/venue.py), fetched once a minute after the bar polls.
With a news feed (signals/news.py), accounts with news_blackout on skip entries and exit around big US releases.
"""

from __future__ import annotations

import logging
import time

from signals import dashboard, notify, report
from signals.bars import completed_5m_buckets, merge_bars
from signals.config import resolve_accounts
from signals.news import load_news, today_text
from signals.paper import close_position, equity_php, intrabar_exit, open_position, side_of, update_trailing
from signals.persist import git_checkpoint
from signals.regime import Regime, daily_regime
from signals.sessions import (active_blackout, day_windows, et_date, et_epoch, fmt_et, load_blackouts,
                              session_bounds)
from signals.sources import empty_bars, fetch_fx
from signals.store import iso
from signals.strategy import compute_features, decide
from signals.venue import QUOTE_MAX_AGE_S, venue_close, venue_fill

LOGGER = logging.getLogger(__name__)
KEEP_DAYS = 8
OFF = Regime(False, float("nan"), float("nan"), float("nan"))
PENDING_FEATURES = ["bar_ts", "regime_on", "regime_close", "sma200", "pct_vs_sma", "or_high", "or_low"]
ENTRY_SIDE = {"BUY": "LONG", "SHORT": "SHORT"}


def _round(value):
    return round(value, 6) if isinstance(value, float) else value


class Engine:
    def __init__(self, cfg: dict, source, store, notifier, clock=time.time, checkpoint=git_checkpoint,
                 announce: bool = True, mode: str = "session", venue=None, news=None, sources=None) -> None:
        self.cfg, self.source, self.store, self.notifier, self.clock = cfg, source, store, notifier, clock
        self.sources = sources or {}        # {symbol: its own source} (XAU: Twelve Data), else `source`
        self.checkpoint, self.announce, self.mode = checkpoint, announce, mode
        self.symbols = list(cfg["instruments"])
        self.accounts = resolve_accounts(cfg)
        # Per symbol, the accounts that trade it (config order, so Careful/Active rows keep their order).
        self.symbol_accounts = {symbol: [name for name, acc in self.accounts.items() if symbol in acc["symbols"]]
                                for symbol in self.symbols}
        pairs = [(name, symbol) for symbol, names in self.symbol_accounts.items() for name in names]
        self.venue = venue
        self.news = news                    # news feed client (signals/news.py), None = no news windows
        self.news_windows: list = []
        self.news_source: str | None = None
        # Venue symbol (XAUTPHP) -> the instrument it prices (XAU); the account's other symbols are simulated.
        self.venue_symbols = {ex["symbol"]: ex["instrument"] for acc in self.accounts.values()
                              if (ex := acc["execution"]) and ex["instrument"] in acc["symbols"]}
        self.quotes: dict[str, dict] = {}
        self.bars = {symbol: empty_bars() for symbol in self.symbols}
        self.data_time: dict[str, int | None] = dict.fromkeys(self.symbols)
        self.regimes = dict.fromkeys(self.symbols, OFF)
        self.stale = dict.fromkeys(self.symbols, False)
        self.last_stale_alert: dict[str, float | None] = dict.fromkeys(self.symbols)
        self.feed: dict[str, str | None] = dict.fromkeys(self.symbols)          # source of the last batch
        self.last_backup_alert: dict[str, float | None] = dict.fromkeys(self.symbols)
        self.last_eval: dict[tuple, tuple | None] = dict.fromkeys(pairs)    # (account, symbol) -> (features, out)
        self.max_lag = dict.fromkeys(self.symbols, 0.0)
        self.trades_today: dict[tuple, list] = {pair: [] for pair in pairs}
        self.counts = {"decisions": 0, "buys": 0, "sells": 0, "fetch_errors": 0}
        self.state: dict = {}
        self.windows: dict = {}
        self.blackouts: list = []
        self.fx: float | None = None
        self.today = None
        self.keep_from = 0
        self.started = self.last_checkpoint = self.last_digest = None

    # ----- lifecycle -------------------------------------------------------------------------------------
    def warm_up(self) -> None:
        """Load state, FX, daily regimes and ~5 days of 1m bars, then replay anything missed since last run."""
        now = self.clock()
        self.started = self.last_checkpoint = self.last_digest = now
        self.today = et_date(now)
        # History starts at a fixed ET midnight so indicator seeding is identical across restarts.
        self.keep_from = et_epoch(self.today, "00:00") - KEEP_DAYS * 86400
        self.windows = day_windows(self.today, self.cfg)
        self.blackouts = load_blackouts(self.cfg["schedule"]["event_blackouts_file"])
        self.news_windows, self.news_source = load_news(self.news, self.store, self.today, self.cfg["news"])
        cash = {name: acc["paper"]["starting_equity_php_per_symbol"] for name, acc in self.accounts.items()}
        symbols_of = {name: acc["symbols"] for name, acc in self.accounts.items()}
        self.state = self.store.load_state(self.symbols, cash, symbols_of)
        self._check_unmanaged()
        self.fx = self._fetch_fx()
        for symbol in self.symbols:
            for name in self.symbol_accounts[symbol]:
                st = self._ledger(name, symbol)
                if st["day"] != self.today.isoformat():
                    st.update(day=self.today.isoformat(), entries_today=0, losses_today=0)
            try:
                daily = self._src(symbol).fetch_daily(self._source_symbol(symbol), self.cfg["data"]["daily_range"])
                self.regimes[symbol] = daily_regime(daily, self.today, self.cfg["regime"]["sma_period"],
                                                    self.cfg["regime"]["band_pct"])
            except Exception as exc:  # noqa: BLE001 - any source failure keeps the regime OFF (fail safe)
                self.counts["fetch_errors"] += 1
                LOGGER.error("%s daily fetch failed (%s); regime OFF.", symbol, exc)
            self._poll(symbol, now, warm=True)
        self._fetch_quotes(now)
        self.store.save_state(self.state)
        if self.announce:
            self.notifier.log(notify.format_session_start(self._session_info()))

    def on_minute(self, now: float | None = None) -> None:
        now = self.clock() if now is None else now
        for symbol in self.symbols:
            if self._polling(symbol, now):
                self._poll(symbol, now)
        self._fetch_quotes(now)  # after the bar polls, so a slow venue never delays Careful/Active
        if now - self.last_checkpoint >= self.cfg["schedule"]["checkpoint_every_min"] * 60:
            self._checkpoint("Periodic signal checkpoint")
        if self.announce and now - self.last_digest >= self.cfg["notify"]["digest_every_min"] * 60:
            self.last_digest = now
            self.notifier.log(notify.format_digest(self._digest_info(now)))

    def finish(self, status: str = "ok") -> None:
        """Persist state and bars, log the run, write the report, post the summary and checkpoint."""
        now = self.clock()
        self._archive()
        self.store.save_state(self.state)
        lags = ";".join(f"{symbol}:{self.max_lag[symbol]:.0f}" for symbol in self.symbols)
        self.store.append_run({"started_utc": iso(self.started), "ended_utc": iso(now), "mode": self.mode,
                               "fx_rate": self.fx, "max_lag_s": lags, "status": status, **self.counts})
        try:
            report.write_report(self.store, self.cfg)
        except Exception as exc:  # noqa: BLE001 - a report bug must not lose the session's data
            LOGGER.exception("Report failed: %s", exc)
        if self.announce:
            self.notifier.log(notify.format_session_end(self._end_info()))
        self._checkpoint("Signal session end")

    # ----- data ------------------------------------------------------------------------------------------
    def _ledger(self, name: str, symbol: str) -> dict:
        return self.state["accounts"][name][symbol]

    def _src(self, symbol: str):
        return self.sources.get(symbol, self.source)

    def _source_symbol(self, symbol: str) -> str:
        return self.cfg["instruments"][symbol]["source_symbols"][self._src(symbol).name]

    def _check_unmanaged(self) -> None:
        """Alert once if a ledger this config no longer trades (e.g. Coins.ph GC=F) holds a position or order."""
        orphans = [f"{name} {symbol}" for name, ledgers in self.state["accounts"].items()
                   for symbol, st in ledgers.items()
                   if symbol not in self.accounts.get(name, {}).get("symbols", [])
                   and (st.get("position") or st.get("pending"))]
        if orphans:
            self.notifier.alert(notify.format_error(f"open position or order not managed by this config: "
                                                    f"{', '.join(orphans)}"))

    def _fetch_fx(self) -> float | None:
        try:
            self.state["fx_rate"] = fetch_fx(self.source, self.cfg["data"]["fx_symbol"])
            LOGGER.info("USD/PHP rate %.4f", self.state["fx_rate"])
        except Exception as exc:  # noqa: BLE001
            self.counts["fetch_errors"] += 1
            LOGGER.error("FX fetch failed (%s); using last saved rate %s.", exc, self.state.get("fx_rate"))
        return self.state.get("fx_rate")

    def _polling(self, symbol: str, now: float) -> bool:
        window = self.windows.get(symbol)
        if window is None:
            return False
        sched, inst = self.cfg["schedule"], self.cfg["instruments"][symbol]
        tail = (inst["max_data_lag_min"] + sched["poll_tail_min"]) * 60
        return window.open - sched["poll_lead_min"] * 60 <= now <= window.close + tail

    def _poll(self, symbol: str, now: float, warm: bool = False) -> None:
        bars = self.bars[symbol]
        start = None if warm or bars.empty else int(bars["ts"].iloc[-1]) - self.cfg["data"]["poll_overlap_min"] * 60
        try:
            batch = self._src(symbol).fetch_1m(self._source_symbol(symbol), start)
        except Exception as exc:  # noqa: BLE001 - network/HTTP/schema errors all mean "stale"
            self.counts["fetch_errors"] += 1
            self._mark_stale(symbol, now, str(exc))
            return
        self._note_feed(symbol, batch.source, now)
        merged = merge_bars(bars, batch.bars)
        self.bars[symbol] = merged.loc[merged["ts"] >= self.keep_from].reset_index(drop=True)
        self.data_time[symbol] = max(self.data_time[symbol] or 0, batch.data_time)
        lag = now - self.data_time[symbol]
        window = self.windows.get(symbol)
        if window and window.open + 300 <= now <= window.close:
            self.max_lag[symbol] = max(self.max_lag[symbol], lag)
            limit = (self.cfg["instruments"][symbol]["max_data_lag_min"] + 2) * 60
            if lag > limit:
                self._mark_stale(symbol, now, f"data {lag / 60:.1f} min old")
            elif self.stale[symbol]:
                self.stale[symbol] = False
                LOGGER.info("%s data is fresh again.", symbol)
        self.process_new_bars(symbol)

    def _note_feed(self, symbol: str, feed: str, now: float) -> None:
        """Alert (throttled) on a switch to the backup source, log the switch back."""
        old, primary = self.feed[symbol], self._src(symbol).name
        self.feed[symbol] = feed
        if old is None or old == feed:
            return
        text = notify.format_feed(symbol, feed, primary, now)
        last = self.last_backup_alert[symbol]
        if feed != primary and (last is None or now - last >= self.cfg["data"]["stale_alert_every_min"] * 60):
            self.last_backup_alert[symbol] = now
            self.notifier.alert(text)
        else:
            self.notifier.log(text)

    def _fetch_quotes(self, now: float) -> None:
        """One venue quote per venue symbol while its instrument is polled; cached for fills and logged."""
        if self.venue is None:
            return
        for venue_symbol, symbol in self.venue_symbols.items():
            if not self._polling(symbol, now):
                continue
            try:
                bid, ask = self.venue.book(venue_symbol)
            except Exception as exc:  # noqa: BLE001 - no quote just means "model" fills
                LOGGER.warning("%s %s quote failed: %s", self.venue.label, venue_symbol, exc)
                continue
            self.quotes[venue_symbol] = {"ts": now, "bid": bid, "ask": ask}
            self.store.append_quote(venue_symbol, et_date(now).isoformat(),
                                    {"ts": int(now), "bid": bid, "ask": ask, "fx_rate": self.fx})

    def _venue_fill(self, name: str, symbol: str, side: str, ts: int, raw: float, pos: dict | None = None) -> dict:
        """Live venue price if the quote is fresh, the bar is no replay and (exits) the entry was live; else model."""
        execution, now = self.accounts[name]["execution"], self.clock()
        quote = self.quotes.get(execution["symbol"])
        replay_s = (self.cfg["instruments"][symbol]["max_data_lag_min"] + 2) * 60
        live = (quote is not None and now - quote["ts"] <= QUOTE_MAX_AGE_S and now - ts <= replay_s
                and (pos is None or pos["venue"]["src"] == "live"))
        ref = None if live else ((raw * self.fx, raw) if pos is None else (pos["venue"]["mid"], pos["venue"]["raw"]))
        return venue_fill(side, raw, quote, ref, execution["fallback_spread_bps"])

    def _mark_stale(self, symbol: str, now: float, reason: str) -> None:
        self.stale[symbol] = True
        LOGGER.warning("%s STALE: %s", symbol, reason)
        last = self.last_stale_alert[symbol]
        if last is None or now - last >= self.cfg["data"]["stale_alert_every_min"] * 60:
            self.last_stale_alert[symbol] = now
            self.notifier.alert(notify.format_stale(symbol, reason, now))

    # ----- events ----------------------------------------------------------------------------------------
    def process_new_bars(self, symbol: str) -> None:
        """Run BAR and DECIDE events newer than the saved cursors, in time order."""
        cursor, bars, data_time = self.state["cursors"][symbol], self.bars[symbol], self.data_time[symbol]
        if bars.empty or data_time is None:
            return
        new = bars if cursor["last_ts"] is None else bars.loc[bars["ts"] > cursor["last_ts"]]
        events = [(int(row.ts), 1, row._asdict()) for row in new.itertuples(index=False)]
        window = self.windows.get(symbol)
        if window:
            buckets = completed_5m_buckets(bars.loc[bars["ts"] >= window.open], data_time)["ts"]
            last = cursor["last_decision"] if cursor["last_decision"] is not None else -1
            due = buckets[(buckets >= window.open) & (buckets + 300 <= window.close) & (buckets > last)]
            events += [(int(ts) + 300, 0, int(ts)) for ts in due]
        for _, kind, payload in sorted(events, key=lambda event: (event[0], event[1])):
            if kind == 0:
                self._decide(symbol, payload)
            else:
                for name in self.symbol_accounts[symbol]:
                    self._on_bar(name, symbol, payload)
                cursor["last_ts"] = int(payload["ts"])
        if events:
            self.store.save_state(self.state)

    def _decide(self, symbol: str, bar_ts: int) -> None:
        inst, window, decision_ts = self.cfg["instruments"][symbol], self.windows[symbol], bar_ts + 300
        self.state["cursors"][symbol]["last_decision"] = bar_ts
        features = compute_features(self.bars[symbol], decision_ts, window, inst, self.cfg, self.regimes[symbol])
        if features is None:
            return
        now = self.clock()
        self.counts["decisions"] += 1
        for name in self.symbol_accounts[symbol]:
            self._decide_account(name, symbol, features, now)

    def _decide_account(self, name: str, symbol: str, features: dict, now: float) -> None:
        """One account's decision on a closed 5m bar: maybe queue an order, and log one signal row."""
        acc, st, inst = self.accounts[name], self._ledger(name, symbol), self.cfg["instruments"][symbol]
        decision_ts, pending = features["decision_ts"], st["pending"]
        ctx = {"in_position": st["position"] is not None, "position": st["position"], "pending": pending is not None,
               "entries_today": st["entries_today"], "losses_today": st["losses_today"],
               "cooldown_until": st["cooldown_until"], "blackout": active_blackout(self.blackouts, decision_ts),
               "news": active_blackout(self.news_windows, decision_ts), "now": now, "window": self.windows[symbol],
               "max_data_lag_min": inst["max_data_lag_min"], "cash_php": st["cash_php"],
               "min_fee_php": acc["paper"]["min_fee_php"], "fx": self.fx}
        out = decide(features, ctx, acc["strategy"])
        if out["action"] in ENTRY_SIDE:
            st["pending"] = {"side": out["action"], "decision_ts": decision_ts, "atr": features["atr"],
                             "lag_s": now - decision_ts, "score": out["score"], "parts": out["parts"],
                             "threshold": out["threshold"],
                             "features": {key: features[key] for key in PENDING_FEATURES}}
        elif out["action"] in ("SELL", "COVER") and pending is None:
            st["pending"] = {"side": out["action"], "decision_ts": decision_ts, "reason": out["reason"]}
        self.last_eval[(name, symbol)] = (features, out)
        row = {key: _round(value) for key, value in features.items()}
        row.update(decision_ts=iso(decision_ts), bar_ts=iso(features["bar_ts"]), symbol=symbol,
                   data_lag_s=round(now - decision_ts), score=out["score"],
                   parts=";".join(f"{k}:{v}" for k, v in out["parts"].items()),
                   failed_gates=";".join(out["failed_gates"]), action=out["action"], bias=out["bias"],
                   source=self.feed[symbol] or self._src(symbol).name, account=name, side=out["side"],
                   score_long=out["scores"]["LONG"], score_short=out["scores"]["SHORT"], threshold=out["threshold"])
        self.store.append_signal(row)

    def _on_bar(self, name: str, symbol: str, bar: dict) -> None:
        st, ts = self._ledger(name, symbol), int(bar["ts"])
        pending = st["pending"]
        if pending and ts >= pending["decision_ts"]:
            st["pending"] = None
            if pending["side"] in ENTRY_SIDE:
                timeout = self.accounts[name]["paper"]["fill_timeout_min"] * 60
                if st["position"] is None and ts - pending["decision_ts"] <= timeout:
                    self._open(name, symbol, pending, bar)
                else:
                    LOGGER.info("%s %s pending %s from %s cancelled (no bar within timeout).", name, symbol,
                                pending["side"], fmt_et(pending["decision_ts"]))
            elif st["position"] is not None:
                late = ts >= st["position"]["window_close"]
                self._close(name, symbol, bar["open"], ts, "EOD_LATE" if late else pending["reason"])
                return
        pos = st["position"]
        if pos is None:
            return
        if ts >= pos["flatten_at"]:
            self._close(name, symbol, bar["open"], ts, "EOD" if ts < pos["window_close"] else "EOD_LATE")
            return
        hit = intrabar_exit(pos, bar)
        if hit:
            self._close(name, symbol, hit[0], ts, hit[1])
        else:
            st["position"] = update_trailing(pos, bar, self.accounts[name]["risk"])

    def _open(self, name: str, symbol: str, pending: dict, bar: dict) -> None:
        acc, st, inst = self.accounts[name], self._ledger(name, symbol), self.cfg["instruments"][symbol]
        window, action = self.windows.get(symbol), pending["side"]
        if window is None or self.fx is None:
            LOGGER.warning("%s %s %s skipped: no window or FX rate.", name, symbol, action)
            return
        ts, side = int(bar["ts"]), ENTRY_SIDE[action]
        trade_id = f"{symbol}-{fmt_et(ts, '%Y%m%d')}-{acc['id_tag']}{st['trade_seq'] + 1}"
        costs, fill, note, execution = inst["costs"], None, "", acc["execution"]
        if execution and execution["instrument"] == symbol:
            fill = self._venue_fill(name, symbol, "BUY", ts, float(bar["open"]))
            costs = {"spread_bps": fill["spread_bps"], "slippage_bps": 0.0}
        elif execution:  # e.g. SPY on Coins.ph: no market there, so the instrument's cost model + the account fee
            note = (f"Simulated {acc['label']} fill: no {symbol} market on {acc['label']} ({symbol} spread model "
                    f"+ fee {acc['paper']['fee_rate'] * 100:g}%/side)")
        pos = open_position(side, st["cash_php"], bar["open"], self.fx, pending["atr"], ts, pending["decision_ts"],
                            symbol=symbol, trade_id=trade_id, score=pending["score"], costs=costs,
                            risk=acc["risk"], paper=acc["paper"], flatten_at=window.flatten_at,
                            window_close=window.close, account=name, threshold=pending.get("threshold"),
                            regime_on=pending["features"]["regime_on"])
        if pos is None:
            LOGGER.warning("%s %s %s skipped: insufficient cash.", name, symbol, action)
            return
        if fill:
            pos["venue"] = {"entry_php": fill["price"], "mid": fill["mid"], "raw": float(bar["open"]),
                            "qty": pos["notional_php"] / fill["price"], "src": fill["src"]}
        st["trade_seq"] += 1
        st["cash_php"] -= pos["notional_php"] + pos["entry_fee"]
        st["position"] = pos
        st["entries_today"] += 1
        self.counts["buys"] += 1
        strat = acc["strategy"]
        decision = {"score": pending["score"], "parts": pending["parts"], "side": side,
                    "threshold": pending.get("threshold", strat["buy_score"]), "regime_gate": strat["regime_gate"]}
        self.notifier.alert(notify.format_entry(
            acc["label"], symbol, pos, pending["features"], decision, weights=strat["weights"],
            lag_s=pending["lag_s"], lag_note=inst.get("lag_note", ""), entries_today=st["entries_today"],
            max_entries=strat["max_entries_per_day"], atr_mult=acc["risk"]["atr_mult"], note=note))
        self._checkpoint(f"Paper {acc['label']} {action} {symbol}")

    def _close(self, name: str, symbol: str, raw_exit: float, ts: int, reason: str) -> None:
        acc, st = self.accounts[name], self._ledger(name, symbol)
        strat = acc["strategy"]
        pos = st["position"]
        action = "SELL" if side_of(pos) == "LONG" else "COVER"
        costs, fill = self.cfg["instruments"][symbol]["costs"], None
        if pos.get("venue"):
            fill = self._venue_fill(name, symbol, "SELL", ts, float(raw_exit), pos)
            costs = {"spread_bps": fill["spread_bps"], "slippage_bps": 0.0}
        record, cash_back = close_position(pos, raw_exit, ts, reason, costs, acc["paper"])
        if fill:
            record, cash_back = venue_close(record, pos, fill, acc["paper"])
        st["cash_php"] += cash_back
        st["position"] = None
        st["pending"] = None
        # A prior-day position replayed at warm-up does not count against today's loss limit.
        if record.net_pnl_php < 0 and et_date(ts).isoformat() == st["day"]:
            st["losses_today"] += 1
        cooldown = strat["cooldown_after_stop_min"] if reason == "STOP" else strat["cooldown_min"]
        st["cooldown_until"] = ts + cooldown * 60
        self.store.append_trade(record)
        self.counts["sells"] += 1
        self.trades_today[(name, symbol)].append(record)
        stats = report.running_stats(self.store.load_trades(), symbol, name)
        self.notifier.alert(notify.format_exit(acc["label"], record, st["cash_php"], stats,
                                               min_fee_scenario_php=self.cfg["paper"].get("min_fee_scenario_php")))
        self._checkpoint(f"Paper {acc['label']} {action} {symbol} {reason}")

    # ----- persistence and summaries -----------------------------------------------------------------------
    def _archive(self) -> None:
        for symbol, window in self.windows.items():
            bars = self.bars[symbol]
            rows = bars.loc[(bars["ts"] >= window.open) & (bars["ts"] < window.close)]
            self.store.archive_bars(symbol, self.today.isoformat(), rows)

    def _checkpoint(self, message: str) -> None:
        self._archive()
        self.store.save_state(self.state)
        try:
            dashboard.write_dashboard(self.store, self.cfg, self.clock())
        except Exception as exc:  # noqa: BLE001 - a dashboard bug must never block the data push
            LOGGER.exception("Dashboard update failed: %s", exc)
        self.checkpoint(str(self.store.root), message)
        self.last_checkpoint = self.clock()

    def equity(self, name: str, symbol: str) -> float:
        st, bars = self._ledger(name, symbol), self.bars[symbol]
        pos = st["position"]
        last = float(bars["close"].iloc[-1]) if not bars.empty else (pos["entry_fill"] if pos else 0.0)
        return equity_php(st["cash_php"], pos, last)

    def _position_text(self, name: str, symbol: str) -> str:
        pos = self._ledger(name, symbol)["position"]
        if pos is None:
            return "flat"
        if pos.get("venue"):
            return f"long {pos['venue']['qty']:.6f} XAUT @ PHP {pos['venue']['entry_php']:,.1f}"
        return f"{side_of(pos).lower()} {pos['qty']:.6f} @ {pos['entry_fill']:,.2f} stop {pos['stop']:,.2f}"

    def _score_text(self, name: str, out: dict) -> str:
        """"score 7" for a long-only account, "L6/S2" for a two-sided one."""
        if not out:
            return "score n/a"
        if "SHORT" in self.accounts[name]["strategy"]["sides"]:
            return f"L{out['scores']['LONG']}/S{out['scores']['SHORT']}"
        return f"score {out['score']}"

    def _accounts_info(self, symbol: str) -> dict:
        """{label: score, bias, position, equity, trades and net today} for the start / digest / end messages."""
        rows = {}
        for name in self.symbol_accounts[symbol]:
            acc = self.accounts[name]
            out = (self.last_eval[(name, symbol)] or ({}, {}))[1]
            trades = self.trades_today[(name, symbol)]
            rows[acc["label"]] = {"score": self._score_text(name, out), "bias": out.get("bias", ""),
                                  "position": self._position_text(name, symbol), "equity": self.equity(name, symbol),
                                  "trades": len(trades), "net": sum(trade.net_pnl_php for trade in trades)}
        return rows

    def _session_info(self) -> dict:
        symbols = {}
        for symbol, window in self.windows.items():
            regime = self.regimes[symbol]
            symbols[symbol] = {
                "window": f"{fmt_et(window.open)}-{fmt_et(window.close)}",
                "entries": f"{fmt_et(window.entry_start)}-{fmt_et(window.entry_end)}",
                "flatten": fmt_et(window.flatten_at),
                "regime": notify.regime_line({"regime_on": regime.on, "regime_close": regime.close,
                                              "sma200": regime.sma, "pct_vs_sma": regime.pct}),
                "accounts": self._accounts_info(symbol),
            }
        bounds = session_bounds(self.cfg["schedule"]["trading_calendar"], self.today)
        day_type = "early close" if bounds and fmt_et(bounds[1]) < "16:00" else "regular"
        day_start = et_epoch(self.today, "00:00")
        names = sorted({item["name"] for item in self.blackouts
                        if item["start"] < day_start + 86400 and item["end"] > day_start})
        news_accounts = [acc["label"] for acc in self.accounts.values()
                         if acc["strategy"]["news_blackout"] and acc["symbols"]]
        return {"date": self.today.isoformat(), "day_type": day_type, "symbols": symbols,
                "fx": f"{self.fx:.3f}" if self.fx else "unavailable", "blackouts": ", ".join(names),
                "news": today_text(self.news_windows, self.today), "news_source": self.news_source,
                "news_accounts": ", ".join(news_accounts)}

    def _digest_info(self, now: float) -> dict:
        symbols = {}
        for symbol in self.symbols:
            data_time = self.data_time[symbol]
            evaluations = (self.last_eval[(name, symbol)] for name in self.symbol_accounts[symbol])
            evaluation = next((ev for ev in evaluations if ev), None)
            symbols[symbol] = {
                "close": f"{evaluation[0]['close']:,.2f}" if evaluation else "n/a",
                "lag": f"{now - data_time:.0f}s" if data_time else "n/a",
                "status": self._status(symbol),
                "accounts": self._accounts_info(symbol),
            }
        return {"time": fmt_et(now), "symbols": symbols}

    def _status(self, symbol: str) -> str:
        feed = self.feed[symbol]
        if self.stale[symbol]:
            return "STALE"
        return "ok" if feed in (None, self._src(symbol).name) else f"ok via {feed}"

    def _end_info(self) -> dict:
        symbols = {symbol: {"accounts": self._accounts_info(symbol)} for symbol in self.symbols}
        return {"date": self.today.isoformat() if self.today else "", "symbols": symbols, **self.counts}
