"""Data directory layout: state/state.json, logs/*.csv, bars/1m/<SYM>/<date>.csv, reports/, dashboard/."""

from __future__ import annotations

import csv
import json
import os
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from signals.bars import merge_bars
from signals.paper import TRADE_COLUMNS
from signals.sources import empty_bars

SIGNAL_COLUMNS = ["decision_ts", "bar_ts", "symbol", "data_lag_s", "close", "regime_on", "sma200", "pct_vs_sma",
                  "ema9", "ema21", "vwap", "rsi", "macd_hist", "atr", "rvol", "h1_close", "h1_ema20", "score",
                  "parts", "failed_gates", "action", "bias", "source"]
TS_COLUMNS = ["entry_decision_ts", "entry_ts", "exit_ts"]
RUN_COLUMNS = ["started_utc", "ended_utc", "mode", "fx_rate", "decisions", "buys", "sells", "fetch_errors",
               "max_lag_s", "status"]


def iso(epoch: float | None) -> str:
    """Epoch seconds -> ISO-8601 UTC text used in the CSV logs."""
    return "" if epoch is None else datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def from_iso(text: str) -> int:
    return int(datetime.strptime(str(text), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).timestamp())


def safe_symbol(symbol: str) -> str:
    """Directory-safe symbol name (GC=F -> GC_F)."""
    return "".join(ch if ch.isalnum() or ch in "-." else "_" for ch in symbol)


def new_symbol_state(cash_php: float) -> dict:
    return {"cash_php": float(cash_php), "position": None, "pending": None, "day": None, "entries_today": 0,
            "cooldown_until": None, "last_ts": None, "last_decision": None, "trade_seq": 0}


def _write_text(path: Path, text: str) -> None:
    """Write via a temp file and os.replace so readers never see a half-written file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    try:
        os.replace(tmp, path)  # atomic on Linux (CI)
    except PermissionError:  # Windows can briefly lock the target; fall back to a direct write
        path.write_text(text, encoding="utf-8")
        tmp.unlink(missing_ok=True)


class Store:
    def __init__(self, data_dir: str | Path) -> None:
        self.root = Path(data_dir)

    @property
    def state_path(self) -> Path:
        return self.root / "state" / "state.json"

    def load_state(self, symbols: list[str], starting_cash_php: float) -> dict:
        state = json.loads(self.state_path.read_text(encoding="utf-8")) if self.state_path.exists() else {}
        state.setdefault("symbols", {})
        for symbol in symbols:
            state["symbols"].setdefault(symbol, new_symbol_state(starting_cash_php))
        return state

    def save_state(self, state: dict) -> None:
        _write_text(self.state_path, json.dumps(state, indent=2, sort_keys=True))

    def write_json(self, relative: str, obj) -> Path:
        """Compact strict JSON (no NaN/inf) at root/relative; returns the path."""
        path = self.root / relative
        _write_text(path, json.dumps(obj, separators=(",", ":"), allow_nan=False, ensure_ascii=False))
        return path

    def _append(self, path: Path, columns: list[str], row: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        new = not path.exists()
        with path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
            if new:
                writer.writeheader()
            writer.writerow(row)

    def append_signal(self, row: dict) -> None:
        month = str(row["decision_ts"])[:7]
        self._append(self.root / "logs" / "signals" / f"{month}.csv", SIGNAL_COLUMNS, row)

    def append_trade(self, record) -> None:
        row = asdict(record) if is_dataclass(record) else dict(record)
        row.update({key: iso(row[key]) for key in TS_COLUMNS if isinstance(row[key], (int, float))})
        self._append(self.root / "logs" / "trades.csv", TRADE_COLUMNS, row)

    def append_run(self, row: dict) -> None:
        self._append(self.root / "logs" / "runs.csv", RUN_COLUMNS, row)

    def bars_path(self, symbol: str, day: str) -> Path:
        return self.root / "bars" / "1m" / safe_symbol(symbol) / f"{day}.csv"

    def archive_bars(self, symbol: str, day: str, bars: pd.DataFrame) -> None:
        """Merge bars into bars/1m/<SYM>/<day>.csv (idempotent)."""
        if bars.empty:
            return
        path = self.bars_path(symbol, day)
        path.parent.mkdir(parents=True, exist_ok=True)
        old = pd.read_csv(path) if path.exists() else None
        merge_bars(old, bars).to_csv(path, index=False)

    def load_trades(self) -> pd.DataFrame:
        path = self.root / "logs" / "trades.csv"
        return pd.read_csv(path) if path.exists() else pd.DataFrame(columns=TRADE_COLUMNS)

    def load_signals(self, months: list[str] | None = None) -> pd.DataFrame:
        """All monthly signal logs, or only the given YYYY-MM months."""
        files = sorted((self.root / "logs" / "signals").glob("*.csv"))
        if months is not None:
            files = [path for path in files if path.stem in set(months)]
        frames = [pd.read_csv(path) for path in files]
        return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=SIGNAL_COLUMNS)

    def archived_days(self, symbol: str) -> list[str]:
        """Sorted YYYY-MM-DD dates that have an archived 1m bar file."""
        return sorted(path.stem for path in self.bars_path(symbol, "x").parent.glob("*.csv"))

    def load_day_bars(self, symbol: str, day: str) -> pd.DataFrame:
        path = self.bars_path(symbol, day)
        return pd.read_csv(path) if path.exists() else empty_bars()

    def load_archived_bars(self, symbol: str) -> pd.DataFrame:
        files = sorted((self.root / "bars" / "1m" / safe_symbol(symbol)).glob("*.csv"))
        frames = [pd.read_csv(path) for path in files]
        return pd.concat(frames, ignore_index=True).sort_values("ts") if frames else pd.DataFrame()
