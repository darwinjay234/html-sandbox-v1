"""Performance report from trades, signals and archived 1m bars -> reports/latest.md + reports/summary.csv.

Every table is per paper account (Careful, Active, ...); the first section compares the accounts side by side.
"""

from __future__ import annotations

import argparse
import logging
import math
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from signals.config import load_config, resolve_accounts
from signals.sessions import ET
from signals.store import Store, from_iso
from signals.strategy import lowest_entry_score
from signals.venue import basis_frame

LOGGER = logging.getLogger(__name__)

BASES = {"gross": ("gross_pnl_php", "r_multiple"), "net": ("net_pnl_php", "net_r"),
         "net_with_min_fee": ("net_with_min_fee_php", "net_with_min_fee_r")}
SCORE_BUCKETS = [("0-3", 0, 3), ("4-6", 4, 6), ("7-10", 7, 10)]
HORIZONS = [15, 30, 60]


def _et(iso_series: pd.Series) -> pd.Series:
    return pd.to_datetime(iso_series, utc=True).dt.tz_convert(ET)


def running_stats(trades: pd.DataFrame, symbol: str, account: str = "careful") -> dict:
    """Net N / win rate / expectancy (PHP) for one account and symbol, for the exit alert."""
    mask = (trades["symbol"] == symbol) & (trades["account"] == account)
    rows = trades.loc[mask, "net_pnl_php"].astype(float)
    if rows.empty:
        return {"n": 0, "win_rate": 0.0, "expectancy_php": 0.0}
    return {"n": len(rows), "win_rate": float((rows > 0).mean()), "expectancy_php": float(rows.mean())}


def _max_drawdown(curve: pd.Series, start: float) -> float:
    peaks = np.maximum.accumulate(np.concatenate([[start], curve.to_numpy(dtype=float)]))
    return float((peaks[1:] - curve.to_numpy(dtype=float)).max()) if len(curve) else 0.0


def trade_stats(pnl: pd.Series, r: pd.Series, days: pd.Series, start_equity: float) -> dict:
    """Summary statistics for one P/L basis; pnl/r/days aligned in exit order."""
    pnl, r = pnl.astype(float).reset_index(drop=True), r.astype(float).reset_index(drop=True)
    n = len(pnl)
    out = {"n": n}
    if n == 0:
        return out
    wins, losses = pnl[pnl > 0], pnl[pnl <= 0]
    mean_r = float(r.mean())
    se = float(r.std(ddof=1)) / math.sqrt(n) if n > 1 else float("nan")
    ci_low, ci_high = mean_r - 1.96 * se, mean_r + 1.96 * se
    if n < 30:
        flag = "insufficient sample"
    elif ci_low <= 0 <= ci_high:
        flag = "not significant"
    else:
        flag = "significant"
    loss_sum = float(losses.sum())
    daily = pnl.groupby(days.reset_index(drop=True)).sum()
    sharpe = (float(daily.mean() / daily.std(ddof=1) * math.sqrt(252))
              if len(daily) >= 20 and daily.std(ddof=1) > 0 else float("nan"))
    out.update({
        "win_rate": len(wins) / n,
        "avg_win_php": float(wins.mean()) if len(wins) else float("nan"),
        "avg_loss_php": float(losses.mean()) if len(losses) else float("nan"),
        "expectancy_php": float(pnl.mean()),
        "expectancy_r": mean_r,
        "ci95_low_r": ci_low,
        "ci95_high_r": ci_high,
        "ci_flag": flag,
        "profit_factor": float(wins.sum()) / -loss_sum if loss_sum < 0 else float("inf"),
        "total_php": float(pnl.sum()),
        "max_dd_php": _max_drawdown(start_equity + pnl.cumsum(), start_equity),
        "max_dd_r": _max_drawdown(r.cumsum(), 0.0),
        "pct_positive_days": float((daily > 0).mean()),
        "sharpe": sharpe,
    })
    return out


def prepare_trades(trades: pd.DataFrame, min_fee_php: float) -> pd.DataFrame:
    """Add ET times, the min-fee what-if (gross - 2 x min_fee_php) and regime alignment; sort by exit."""
    if trades.empty:
        return trades
    trades = trades.copy()
    trades["exit_et"] = _et(trades["exit_ts"])
    trades["entry_hour"] = _et(trades["entry_ts"]).dt.hour
    trades["exit_day"] = trades["exit_et"].dt.date
    trades["net_with_min_fee_php"] = trades["gross_pnl_php"].astype(float) - 2 * min_fee_php
    risk_php = trades["qty"] * trades["risk_per_unit"] * trades["fx_rate"]
    trades["net_with_min_fee_r"] = trades["net_with_min_fee_php"] / risk_php
    regime = trades.get("regime_on", pd.Series("", index=trades.index)).astype(str).str.lower()
    trades["regime_aligned"] = (((trades["side"] == "LONG") & (regime == "true"))
                                | ((trades["side"] == "SHORT") & (regime == "false")))
    return trades.sort_values("exit_et").reset_index(drop=True)


def summary_frame(trades: pd.DataFrame, symbols: list[str], starts: dict[str, float],
                  symbols_of: dict[str, list[str]] | None = None) -> pd.DataFrame:
    """One row per account, scope (all + each of its symbols) and basis; starts = {account: PHP per symbol}.

    trades come from prepare_trades; symbols_of = {account: its symbols} (default: all symbols).
    """
    summary = []
    for account, per_symbol in starts.items():
        own_symbols = (symbols_of or {}).get(account, symbols)
        own = trades[trades["account"] == account] if not trades.empty else trades
        if not own.empty:
            own = own[own["symbol"].isin(own_symbols)]     # trades on symbols the account no longer has don't count
        scopes = [("all", own, per_symbol * len(own_symbols))]
        if not own.empty:
            scopes += [(symbol, own[own["symbol"] == symbol], per_symbol) for symbol in own_symbols]
        for scope, frame, start in scopes:
            for basis, (pnl_col, r_col) in BASES.items():
                stats = (trade_stats(frame[pnl_col], frame[r_col], frame["exit_day"], start)
                         if not frame.empty else {"n": 0})
                summary.append({"account": account, "scope": scope, "basis": basis, **stats})
    return pd.DataFrame(summary)


def _fmt(value) -> str:
    if isinstance(value, float):
        return "n/a" if math.isnan(value) else ("inf" if math.isinf(value) else f"{value:,.3f}")
    return str(value)


def _table(headers: list[str], rows: list[list]) -> list[str]:
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(_fmt(cell) for cell in row) + " |" for row in rows]
    return lines


def breakdown(trades: pd.DataFrame, column: str) -> list[list]:
    rows = []
    for key, group in trades.groupby(column, sort=True):
        rows.append([key, len(group), float((group["net_pnl_php"] > 0).mean()), float(group["r_multiple"].mean()),
                     float(group["net_r"].mean()), float(group["net_pnl_php"].sum())])
    return rows


def side_breakdown(trades: pd.DataFrame, column: str) -> list[list]:
    """N, win rate, exp R net, net PHP and net PHP with the min fee per value of column."""
    rows = []
    for key, group in trades.groupby(column, sort=True, dropna=False):
        rows.append([key, len(group), float((group["net_pnl_php"] > 0).mean()), float(group["net_r"].mean()),
                     float(group["net_pnl_php"].sum()), float(group["net_with_min_fee_php"].sum())])
    return rows


def forward_returns(signals: pd.DataFrame, closes_by_symbol: dict[str, pd.Series]) -> pd.DataFrame:
    """Per signal row: forward return in bps of the 1m close +h min after the decision (vs close at decision)."""
    if signals.empty:
        return signals
    out = signals.copy()
    decision = out["decision_ts"].map(from_iso)
    for horizon in HORIZONS:
        out[f"fwd_{horizon}m_bps"] = float("nan")
    for symbol, closes in closes_by_symbol.items():
        mask = out["symbol"] == symbol
        base = closes.reindex(decision[mask] - 60).to_numpy()
        for horizon in HORIZONS:
            later = closes.reindex(decision[mask] + horizon * 60 - 60).to_numpy()
            out.loc[mask, f"fwd_{horizon}m_bps"] = (later / base - 1) * 1e4
    return out


def signal_quality(rows: pd.DataFrame, min_score: int = 7) -> list[list]:
    """Mean forward return per score bucket, signed by each row's side (a SHORT gains when price falls)."""
    if rows.empty:
        return []
    table = []
    score = rows["score"].astype(int)
    sign = np.where(rows["side"] == "SHORT", -1.0, 1.0)
    groups = [(label, (score >= lo) & (score <= hi)) for label, lo, hi in SCORE_BUCKETS]
    failed = rows["failed_gates"].fillna("").astype(str)
    groups.append((f"S>={min_score} but gate failed", (score >= min_score) & (failed != "") & (rows["action"] == "HOLD")))
    for label, mask in groups:
        table.append([label, int(mask.sum()),
                      *[float((rows[f"fwd_{h}m_bps"] * sign)[mask].mean()) for h in HORIZONS]])
    return table


def benchmark(store: Store, symbols: list[str], trades: pd.DataFrame, accounts: list[str],
              symbols_of: dict[str, list[str]] | None = None) -> list[list]:
    """Per day and symbol: window buy-and-hold % (first open -> last close) vs each account's net P/L.

    NaN (n/a) for a symbol the account does not trade.
    """
    rows = []
    for symbol in symbols:
        folder = store.bars_path(symbol, "x").parent
        for path in sorted(folder.glob("*.csv")):
            bars = pd.read_csv(path)
            if bars.empty:
                continue
            day = path.stem
            bh = (float(bars["close"].iloc[-1]) / float(bars["open"].iloc[0]) - 1) * 100
            nets = []
            for account in accounts:
                net = 0.0 if symbol in (symbols_of or {}).get(account, symbols) else float("nan")
                if net == net and not trades.empty:
                    mask = ((trades["symbol"] == symbol) & (trades["account"] == account)
                            & (trades["exit_day"].astype(str) == day))
                    net = float(trades.loc[mask, "net_pnl_php"].sum())
                nets.append(net)
            rows.append([day, symbol, bh, *nets])
    return rows


def comparison(summary_df: pd.DataFrame, accounts: dict, symbol_days: int) -> tuple[list[str], list[list]]:
    """Accounts side by side: one column per account (net), plus "net with min fee" for fee-free accounts."""
    columns = []
    for name, acc in accounts.items():
        columns.append((f"{acc['label']} net", name, "net"))
        if acc["paper"]["min_fee_php"] == 0 and acc["paper"]["fee_rate"] == 0:
            columns.append((f"{acc['label']} net with min fee", name, "net_with_min_fee"))
    stats = []
    for _, name, basis in columns:
        row = summary_df[(summary_df["account"] == name) & (summary_df["scope"] == "all")
                         & (summary_df["basis"] == basis)]
        stats.append(row.iloc[0].to_dict() if not row.empty else {"n": 0})
    metrics = [("N", "n"), ("win rate", "win_rate"), ("exp R", "expectancy_r"), ("95% CI low R", "ci95_low_r"),
               ("95% CI high R", "ci95_high_r"), ("flag", "ci_flag"), ("total PHP", "total_php"),
               ("max DD PHP", "max_dd_php"), ("profit factor", "profit_factor"), ("% positive days", "pct_positive_days")]
    rows = []
    for title, key in metrics:
        rows.append([title, *[s.get(key, "n/a") for s in stats]])
        if key == "n":
            rows.append(["trades per symbol-day", *[(s["n"] / symbol_days if symbol_days else float("nan"))
                                                    for s in stats]])
    return ["metric", *[title for title, _, _ in columns]], rows


def account_detail(trades: pd.DataFrame, summary_df: pd.DataFrame, name: str, label: str, start: float) -> list[str]:
    """The per-account tables: overall by basis, equity curve and the breakdowns."""
    lines = [f"## {label}: overall", ""]
    own = summary_df[(summary_df["account"] == name) & (summary_df["scope"] == "all")].set_index("basis")
    metrics = [column for column in summary_df.columns if column not in ("account", "scope", "basis")]
    bases = list(BASES)
    lines += _table(["metric", *bases], [[metric, *[own.loc[b].get(metric, "n/a") for b in bases]]
                                         for metric in metrics])
    lines += [""]
    if trades.empty:
        return lines + ["No closed trades yet.", ""]
    lines += [f"### {label}: equity curve (net, all symbols)", ""]
    daily = trades.groupby("exit_day")["net_pnl_php"].sum()
    equity = start + daily.cumsum()
    lines += _table(["day", "net PHP", "equity PHP"], [[str(d), daily[d], equity[d]] for d in daily.index])
    headers = ["N", "win rate (net)", "exp R gross", "exp R net", "net PHP"]
    for title, column in [("symbol", "symbol"), ("exit reason", "exit_reason"),
                          ("entry hour (ET)", "entry_hour"), ("entry score", "entry_score")]:
        lines += ["", f"### {label}: by {title}", ""] + _table([title, *headers], breakdown(trades, column))
    return lines + [""]


def venue_section(trades: pd.DataFrame, store: Store, acc: dict) -> list[str]:
    """Execution table of a venue-priced account's venue instrument: live vs model legs, fees, spread, price gap."""
    execution = acc["execution"]
    symbol, venue_symbol = execution["instrument"], execution["symbol"]
    if not trades.empty:
        trades = trades[trades["symbol"] == symbol]
    src = trades["venue_src"].dropna().astype(str) if "venue_src" in trades.columns else pd.Series(dtype=str)
    legs = [leg for value in src for leg in value.split("/")]
    quotes = basis_frame(store.load_quotes(venue_symbol), store.load_archived_bars(symbol))

    def median(column: str) -> float:
        return float(quotes[column].median()) if not quotes.empty else float("nan")

    rows = [["trades", len(trades)], ["legs live / model", f"{legs.count('live')} / {legs.count('model')}"],
            ["fee per side", f"{acc['paper']['fee_rate'] * 100:g}%"],
            ["mean fees per trade (PHP)", float(trades["fees_php"].mean()) if not trades.empty else float("nan")],
            ["quotes logged", len(quotes)], ["median spread (bp)", median("spread_bps")],
            [f"median Coins.ph ÷ USD/PHP vs {symbol} (bp)", median("basis_bps")]]
    return [f"## {acc['label']}: execution ({venue_symbol})", ""] + _table(["metric", "value"], rows) + [""]


def build_report(store: Store, cfg: dict) -> tuple[str, pd.DataFrame]:
    symbols = list(cfg["instruments"])
    accounts = resolve_accounts(cfg)
    starts = {name: float(acc["paper"]["starting_equity_php_per_symbol"]) for name, acc in accounts.items()}
    symbols_of = {name: acc["symbols"] for name, acc in accounts.items()}
    min_fee = float(cfg["paper"].get("min_fee_scenario_php", 0))
    trades = prepare_trades(store.load_trades(), min_fee)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = ["# SPY / gold paper signal report", "", f"Generated {now}. Paper only, not financial advice.", ""]

    summary_df = summary_frame(trades, symbols, starts, symbols_of)
    symbol_days = sum(len(store.archived_days(symbol)) for symbol in symbols)
    title = " vs ".join(acc["label"] for acc in accounts.values())
    lines += [f"## {title} (all symbols)", ""]
    headers, rows = comparison(summary_df, accounts, symbol_days)
    lines += _table(headers, rows)
    lines += ["", f"R uses P/L per unit risk; net includes the account's fees. \"net with min fee\" charges "
                  f"PHP {min_fee:g} per side (PHP {2 * min_fee:g} per trade) to a fee-free account for comparison."]
    for acc in accounts.values():
        if acc["execution"]:
            instrument, fee = acc["execution"]["instrument"], f"{acc['paper']['fee_rate'] * 100:g}%/side"
            others = [symbol for symbol in acc["symbols"] if symbol != instrument]
            lines += [f"{acc['label']} {instrument}: live order-book prices when the alert fires (ask to buy, bid to "
                      f"sell), fee {fee}; model legs use the {instrument} move and a "
                      f"{acc['execution']['fallback_spread_bps']:g} bp spread."]
            if others:
                lines += [f"{acc['label']} other symbols ({', '.join(others)}) are simulated: instrument "
                          f"spread/slippage + fee {fee}."]
        elif acc["paper"]["fee_rate"] > 0 and acc["symbols"]:
            lines += [f"{acc['label']} ({', '.join(acc['symbols'])}): model fills (instrument spread/slippage) + fee "
                      f"{acc['paper']['fee_rate'] * 100:g}%/side."]
    lines += [""]

    for name, acc in accounts.items():
        own = trades[trades["account"] == name] if not trades.empty else trades
        if len(acc["strategy"]["sides"]) > 1 and not own.empty:
            headers = ["N", "win rate (net)", "exp R net", "net PHP", "net PHP with min fee"]
            for label, column in [("side", "side"), ("entry threshold", "entry_threshold"),
                                  ("regime alignment", "regime_aligned")]:
                lines += [f"## {acc['label']}: by {label}", ""] + _table([label, *headers], side_breakdown(own, column))
                lines += [""]

    for name, acc in accounts.items():
        own = trades[trades["account"] == name] if not trades.empty else trades
        lines += account_detail(own, summary_df, name, acc["label"], starts[name] * len(acc["symbols"]))
        if acc["execution"] and acc["execution"]["instrument"] in acc["symbols"]:
            try:
                lines += venue_section(own, store, acc)
            except Exception as exc:  # noqa: BLE001 - the venue table must never drop the rest of the report
                LOGGER.exception("Venue section failed: %s", exc)

    closes = {}
    for symbol in symbols:
        bars = store.load_archived_bars(symbol)
        if not bars.empty:
            closes[symbol] = bars.drop_duplicates("ts").set_index("ts")["close"].astype(float)
    signals = forward_returns(store.load_signals(), closes)
    for name, acc in accounts.items():
        rows = signals[signals["account"] == name] if not signals.empty else signals
        quality = signal_quality(rows, lowest_entry_score(acc["strategy"]))
        lines += [f"## {acc['label']}: signal quality (forward return in the signal's direction, bps)", ""]
        lines += (_table(["score bucket", "N", *[f"+{h}m" for h in HORIZONS]], quality) if quality
                  else ["No signals yet."])
        lines += [""]

    bench = benchmark(store, symbols, trades, list(accounts), symbols_of)
    lines += ["## Benchmark: window buy-and-hold vs each account", ""]
    lines += (_table(["day", "symbol", "buy&hold %", *[f"{acc['label']} net PHP" for acc in accounts.values()]],
                     bench) if bench else ["No archived bars yet."])
    return "\n".join(lines) + "\n", summary_df


def write_report(store: Store, cfg: dict) -> None:
    text, summary = build_report(store, cfg)
    folder = store.root / "reports"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "latest.md").write_text(text, encoding="utf-8")
    summary.to_csv(folder / "summary.csv", index=False)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write reports/latest.md and summary.csv.")
    parser.add_argument("--data-dir", default="_data")
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args(argv)
    write_report(Store(args.data_dir), load_config(args.config))
    print(f"Report written to {args.data_dir}/reports/latest.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
