"""Performance report from trades, signals and archived 1m bars -> reports/latest.md + reports/summary.csv."""

from __future__ import annotations

import argparse
import math
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from signals.config import load_config
from signals.sessions import ET
from signals.store import Store, from_iso

BASES = {"gross": ("gross_pnl_php", "r_multiple"), "net": ("net_pnl_php", "net_r")}
SCORE_BUCKETS = [("0-3", 0, 3), ("4-6", 4, 6), ("7-10", 7, 10)]
HORIZONS = [15, 30, 60]


def _et(iso_series: pd.Series) -> pd.Series:
    return pd.to_datetime(iso_series, utc=True).dt.tz_convert(ET)


def running_stats(trades: pd.DataFrame, symbol: str) -> dict:
    """Net N / win rate / expectancy (PHP) for one symbol, for the SELL alert."""
    rows = trades.loc[trades["symbol"] == symbol, "net_pnl_php"].astype(float)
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


def prepare_trades(trades: pd.DataFrame) -> pd.DataFrame:
    if trades.empty:
        return trades
    trades = trades.copy()
    trades["exit_et"] = _et(trades["exit_ts"])
    trades["entry_hour"] = _et(trades["entry_ts"]).dt.hour
    trades["exit_day"] = trades["exit_et"].dt.date
    return trades.sort_values("exit_et").reset_index(drop=True)


def summary_frame(trades: pd.DataFrame, symbols: list[str], per_symbol: float) -> pd.DataFrame:
    """One row per scope (all + each symbol) and basis (gross/net); trades come from prepare_trades."""
    summary = []
    scopes = [("all", trades, per_symbol * len(symbols))]
    if not trades.empty:
        scopes += [(symbol, trades[trades["symbol"] == symbol], per_symbol) for symbol in symbols]
    for scope, frame, start in scopes:
        for basis, (pnl_col, r_col) in BASES.items():
            stats = (trade_stats(frame[pnl_col], frame[r_col], frame["exit_day"], start)
                     if not frame.empty else {"n": 0})
            summary.append({"scope": scope, "basis": basis, **stats})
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


def signal_quality(rows: pd.DataFrame) -> list[list]:
    if rows.empty:
        return []
    table = []
    score = rows["score"].astype(int)
    groups = [(label, rows[(score >= lo) & (score <= hi)]) for label, lo, hi in SCORE_BUCKETS]
    failed = rows["failed_gates"].fillna("").astype(str)
    groups.append(("S>=7 but gate failed", rows[(score >= 7) & (failed != "") & (rows["action"] == "HOLD")]))
    for label, group in groups:
        table.append([label, len(group), *[float(group[f"fwd_{h}m_bps"].mean()) for h in HORIZONS]])
    return table


def benchmark(store: Store, symbols: list[str], trades: pd.DataFrame, start_equity: float) -> list[list]:
    """Per day and symbol: window buy-and-hold % (first open -> last close) vs strategy net P/L."""
    rows = []
    for symbol in symbols:
        folder = store.bars_path(symbol, "x").parent
        for path in sorted(folder.glob("*.csv")):
            bars = pd.read_csv(path)
            if bars.empty:
                continue
            day = path.stem
            bh = (float(bars["close"].iloc[-1]) / float(bars["open"].iloc[0]) - 1) * 100
            net = 0.0
            if not trades.empty:
                mask = (trades["symbol"] == symbol) & (trades["exit_day"].astype(str) == day)
                net = float(trades.loc[mask, "net_pnl_php"].sum())
            rows.append([day, symbol, bh, net, net / start_equity * 100])
    return rows


def build_report(store: Store, cfg: dict) -> tuple[str, pd.DataFrame]:
    symbols = list(cfg["instruments"])
    per_symbol = float(cfg["paper"]["starting_equity_php_per_symbol"])
    trades = prepare_trades(store.load_trades())
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = ["# SPY / gold paper signal report", "", f"Generated {now}. Paper only, not financial advice.", ""]

    summary_df = summary_frame(trades, symbols, per_symbol)

    lines += ["## Overall (both symbols)", ""]
    overall = summary_df[summary_df["scope"] == "all"].set_index("basis")
    metrics = [column for column in summary_df.columns if column not in ("scope", "basis")]
    lines += _table(["metric", "gross", "net"],
                    [[metric, overall.loc["gross"].get(metric, "n/a"), overall.loc["net"].get(metric, "n/a")]
                     for metric in metrics])
    lines += ["", "R uses gross P/L per unit risk (fee-independent); net R includes the PHP fees.", ""]

    if trades.empty:
        lines += ["No closed trades yet.", ""]
    else:
        lines += ["## Equity curve (net, all symbols)", ""]
        daily = trades.groupby("exit_day")["net_pnl_php"].sum()
        equity = per_symbol * len(symbols) + daily.cumsum()
        lines += _table(["day", "net PHP", "equity PHP"], [[str(d), daily[d], equity[d]] for d in daily.index])
        headers = ["N", "win rate (net)", "exp R gross", "exp R net", "net PHP"]
        for title, column in [("symbol", "symbol"), ("exit reason", "exit_reason"),
                              ("entry hour (ET)", "entry_hour"), ("entry score", "entry_score")]:
            lines += ["", f"## By {title}", ""] + _table([title, *headers], breakdown(trades, column))

    closes = {}
    for symbol in symbols:
        bars = store.load_archived_bars(symbol)
        if not bars.empty:
            closes[symbol] = bars.drop_duplicates("ts").set_index("ts")["close"].astype(float)
    quality = signal_quality(forward_returns(store.load_signals(), closes))
    lines += ["", "## Signal quality (forward return, bps)", ""]
    lines += _table(["score bucket", "N", *[f"+{h}m" for h in HORIZONS]], quality) if quality else ["No signals yet."]

    bench = benchmark(store, symbols, trades, per_symbol)
    lines += ["", "## Benchmark: window buy-and-hold vs strategy", ""]
    lines += (_table(["day", "symbol", "buy&hold %", "strategy net PHP", "strategy net % of ledger"], bench)
              if bench else ["No archived bars yet."])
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
