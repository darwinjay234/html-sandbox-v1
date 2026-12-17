# SPY / Gold Paper Signal Engine

A pure-Python, rule-based (no LLM) **paper-trading** signal engine for **SPY** (S&P 500 ETF) and **GC=F**
(COMEX gold futures). It fetches closed 1-minute bars from Yahoo Finance every 60 seconds, makes a decision on
every closed 5-minute bar, simulates paper trades in PHP ledgers for four accounts side by side (**Careful**:
long only, **Active**: long and short, **Coins.ph**: Active's rules, long only, on SPY and on live spot gold
(XAU) priced from the Coins.ph XAUT/PHP order book, and **Bybit**: Coins.ph's rules, long and short, gold
perpetual, wider stops; see [Accounts](#accounts)), and posts alerts to Discord.
If a Yahoo poll fails, one Twelve Data request fills the gap (see [Data caveats](#data-caveats)).

> **Paper only, not financial advice.** No orders are ever sent anywhere. The numbers are a research log for
> checking whether a simple rule set has any edge after realistic small-account costs.

---

## How it works

```
every 60 s ──► fetch closed 1m bars (period1 = last bar - 15 min) ──► merge
                                                                    │
            BAR events (each new 1m bar)  ◄─────────────────────────┤
            DECIDE events (each newly completed 5m bucket, at T+5m) ◄┘
                    │ sorted by time, DECIDE before a BAR with the same timestamp
                    ▼
   DECIDE: features -> score 0-10 -> BUY / SELL / HOLD (logged)   BAR: fill pending order at its open,
                                                                       then stop / target / trail checks
```

The same event path runs live, at warm-up, and when a restarted job back-fills missed bars, so a day split
across two jobs produces the same trades as one uninterrupted job. Cursors in `state.json` (`last_ts`,
`last_decision`, shared by all accounts) make processing idempotent. Features are computed once per 5m bar;
then every account decides on them and fills on its own ledger, so one account can never change another's
trades.

### Windows (America/New_York, `exchange_calendars`)

The engine only runs on **XNYS session days**.

| | SPY | GC=F |
|---|---|---|
| Window | XNYS open..close (09:30-16:00, 13:00 on early close) | 08:20-13:30 clipped to the CMES session (ends 13:00 on early close) |
| Entries allowed | open + 15 min .. close - 30 min | 08:35 .. end - 30 min |
| Flatten | close - 10 min | end - 10 min |
| VWAP anchor | open | 08:20 |
| 1h bars anchored at | :30 | :20 |
| Max data lag for entries | 3 min | 15 min |

XAU (Coins.ph's live spot gold) uses the GC=F window with a 3 min max lag. Each symbol is polled from window
open - 5 min until close + max lag + 2 min. Event blackouts
(`event_blackouts.yaml`) block BUYs only.

**News windows (automatic):** accounts with `news_blackout: true` (Careful, Coins.ph and Bybit; Active trades through
news so the two gold accounts show the difference) open nothing from 15 min before to 30 min after each
high-impact USD release (NFP, CPI, FOMC, ...), and an open position is closed at the first 5m decision inside
that window (exit reason `NEWS`). The list comes from the ForexFactory weekly calendar, read once at session
start and saved to the data branch; if the feed fails the engine uses this week's saved copy, and if that is
missing too, the hand-kept `news_fallback.yaml` (FOMC / NFP / CPI only). The session-start message says which
one was used.

### Bars and indicators

| Item | Formula |
|---|---|
| Closed 1m bar | `ts % 60 == 0` and `ts + 60 <= meta.regularMarketTime`; NaN price rows dropped, NaN volume -> 0 |
| 5m bar | buckets `[T, T+5m)` aligned to epoch; complete iff `T+5m <= data_time`; O first, H max, L min, C last, V sum |
| 1h bar | same, offset by the anchor minute; last bin with end <= decision time |
| EMA(n) | `ewm(span=n, adjust=False, min_periods=n)` |
| RSI 14 (Wilder) | `ewm(alpha=1/14, adjust=False, min_periods=14)` of gains/losses; 100 if only gains, 50 if flat |
| MACD 12/26/9 | histogram = MACD - signal |
| ATR 14 (Wilder) | `ewm(alpha=1/14)` of true range; TR = H - L after a gap > 30 min |
| Session VWAP | 1m bars from the anchor to T+5m: sum(TP x V) / sum(V), TP = (H+L+C)/3; mean TP if volume is 0 |
| RVOL | 5m volume / mean 5m volume at the same ET time over the previous 5 sessions (NaN if < 3) |
| h1 trend | 1h close > EMA20(1h) |
| Daily regime | completed daily bars only (today's partial bar dropped); SMA200 with a 2% band: ON above SMA x 1.02, OFF below SMA x 0.98, else unchanged; starts OFF |

Indicators run continuously across sessions; only VWAP resets each day.

### Score (0-10, last closed 5m bar)

| Item | Points |
|---|---|
| `ema_trend`: EMA9 > EMA21 | 2 |
| `above_vwap`: close > VWAP | 2 |
| `macd_hist_pos`: histogram > 0 | 1 |
| `macd_hist_rising`: histogram above previous bar | 1 |
| `rsi_zone`: 50 <= RSI <= 70 | 1 |
| `fresh_trigger`: EMA9 crossed above EMA21, or close crossed above VWAP, within the last 3 bars (today's session) | 1 |
| `rvol`: RVOL >= 1.2 | 1 |
| `h1_trend` | 1 |

### Decision

**Flat -> BUY** when score >= 7 and every gate passes; otherwise HOLD with the failed gate names logged:
`regime_on`, `core` (ema_trend and above_vwap), `in_entry_window`, `fresh` (decision not older than the max
data lag), `not_blackout`, `not_news` (only for accounts with `news_blackout: true`), `no_pending`,
`entries_today` (< 2), `cooldown_over` (15 min after an exit, 30 after a stop), `rsi_max` (RSI < 75),
`atr_sane` (5..80 bps of price), `no_data_jump` (no 1m close-to-close move > 1% in the last 30 min),
`fx_available`, `insufficient_cash` (cash must exceed the minimum fee).

**Long -> SELL** when the bar end reaches the flatten time (`EOD`), inside a news window (`NEWS`, accounts with
`news_blackout: true`) or when score <= 3 (`SIGNAL`); else HOLD.

Bias: BULLISH if score >= 6 and regime ON; BEARISH if score <= 3 or regime OFF; else NEUTRAL.

### Paper fills and risk

- Orders fill at the **open of the next 1m bar** with `ts >= decision time`; a BUY is cancelled if no bar
  arrives within 3 min.
- `buy = raw x (1 + slip/1e4 + spread/2e4)`, `sell = raw x (1 - slip/1e4 - spread/2e4)`; slippage 2 bp, spread
  SPY 1 bp, GC=F 5 bp.
- risk = max(1.5 x ATR, 10 bp of fill); stop = fill - risk; target = fill + 2R. Breakeven once the highest high
  reaches fill + 1R, then trail at highest high - 2 x ATR (ATR frozen at entry).
- On each closed 1m bar while long: stop first (fill at min(stop, open), reason STOP, or TRAIL once raised),
  else target (TP); then update the high, breakeven and trail. Stop beats target in the same bar.
- Max 1 position and 2 entries per symbol per day; flatten before the close. A position left open by a dead
  job is replayed on that day's bars up to the flatten time; if those bars are missing it closes at the next
  available open as `EOD_LATE`.

### Money: PHP ledger and fees

- Starting equity **PHP 1,000**, split **PHP 500 per symbol**. Prices are USD and converted with the USD/PHP
  rate (`PHP=X`) fetched at session start. Fractional quantity, 100% of the symbol's cash per entry, no leverage.
- Fee per side = max(notional x `fee_rate`, `min_fee_php`) = **PHP 25** by default. Quantity is solved so that
  `qty x fill x fx + fee = cash`.
- On PHP 500 that is about **5% per side, about 10% per round trip**. This deliberately models the minimum fee
  a small retail account really pays: a strategy has to clear it to be worth trading with this capital. The
  gross P/L (after spread and slippage, before fees) is logged too, so the signal quality can be judged
  separately from the account size. R multiples use gross P/L per unit of risk; `net_r` includes fees.

### Accounts

Four paper ledgers trade the same bars. **Careful** is the original rule set above (the top-level `strategy`,
`risk` and `paper` sections). **Active**, **Coins.ph** and **Bybit** (`accounts.active` / `accounts.coins` /
`accounts.bybit` in `config.yaml`) only list what they change:

| | Careful | Active | Coins.ph | Bybit |
|---|---|---|---|---|
| Symbols | SPY, GC=F | SPY, GC=F | SPY (simulated: Coins.ph has no SPY) and XAU (live spot gold, Twelve Data) | XAU only |
| Sides | LONG only | LONG and SHORT (the side with the higher score wins; SHORT mirrors every score item) | LONG only (spot: no shorting) | LONG and SHORT (perpetual) |
| Rules | as above | the rows below | as Active | as Coins.ph |
| Daily regime gate | required (regime ON) | shown as info only | as Active | as Coins.ph |
| Opening range | not used | LONG needs close > high of the first 30 min, SHORT close < low (no entries until 10:00 ET for SPY) | as Active | as Coins.ph |
| Min entry score | 7 | 7 for the first entry; 6 if the first entry comes 2 h or more after entries open; 7 again after | as Active | as Coins.ph |
| Entries / losses per day | 2 / no limit | 2 / 1 (stops for the day after a losing trade) | as Active | as Coins.ph |
| Time stop | none | exit after 60 min if not at breakeven and not in profit (`TIME`) | as Active | as Coins.ph |
| News windows | on | off (trades through news) | on (the only rule that differs from Active) | on |
| Risk floor | 10 bp of fill | 20 bp of fill | as Active | 40 bp of fill |
| Money | PHP 500 per symbol | PHP 500 per symbol | PHP 500 per symbol (PHP 1,000 in all) | PHP 500 |
| Prices | instrument + spread/slippage | instrument + spread/slippage | XAU: Coins.ph XAUT/PHP ask (buy) / bid (sell) when the alert fires; SPY: SPY + spread/slippage (simulated) | XAU + 5 bp spread / 2 bp slippage (model) |
| Fees | PHP 25 per side | none (the report also shows it with PHP 25 per side: `net_with_min_fee`) | 0.15% per side (Coins.ph spot taker, tier 0), on both symbols | 0.055% per side (Bybit perpetual taker, non-VIP) |
| Trade ids | `SPY-20261125-1` | `SPY-20261125-A1` | `XAU-20261125-C1`, `SPY-20261125-C1` | `XAU-20261125-B1` |
| Alert tag | `[CAREFUL]` | `[ACTIVE]` | `[COINS.PH]` | `[BYBIT]` |

A SHORT is the long math with the sign flipped: it sells at the next open (fill below the raw price), the stop
is above the fill, the target below, breakeven once the lowest low reaches fill - 1R, then the stop trails at
lowest low + 2 x ATR and never moves up. Exits are `COVER` (EOD, SIGNAL when the short score is <= 3, TIME,
or STOP / TRAIL / TP on the 1m bars). The ledger reserves 100% of the cash as the short's notional and gets
notional + P/L back at the exit (no leverage, no borrow fees). Alerts and digests are tagged `[CAREFUL]` /
`[ACTIVE]` / `[COINS.PH]` / `[BYBIT]`; the bias of a two-sided account is BULLISH or BEARISH for whichever side scores >= 6 and higher.

**How to read the comparison** (first table of `reports/latest.md` and the dashboard's Performance panel):
compare *Careful net* with *Active net with min fee* for the same costs, and *Active net* to see what a broker
without a minimum fee would give. Gross R (fee-free) tells you whether the signals have an edge at all.
*Coins.ph net* is what the gold trades would really have paid on Coins.ph, plus the simulated SPY trades.
Compare *Coins.ph* with *Bybit* on the XAU scope (Bybit trades gold only); for like-for-like, use Bybit's
"by side" LONG rows, since Coins.ph can't short.

#### Coins.ph account (what Coins.ph would really pay)

- **What it models:** someone who acts on each gold alert straight away on Coins.ph. Long only, Active's rules;
  only the money and the gold bars differ. The engine reads Coins.ph's public XAUT/PHP book ticker once a
  minute (no API key) and prices each fill from the latest quote: buy at the ask, sell at the bid. Stops and
  targets are detected on the XAU bars and sold at the Coins.ph bid when the exit alert goes out.
- **Experiment: live spot gold (XAU).** Coins.ph decides on its own instrument `XAU`: Twelve Data `XAU/USD`
  1m bars, about 1-2 min old instead of GC=F's ~10 min, and spot like XAUT (no futures premium). Careful and
  Active keep GC=F, so the two gold feeds can be compared minute for minute (same 08:20-13:30 window). Not a
  perfectly fair comparison: XAU has no volume, so the rvol point is never earned and VWAP is a plain average
  of typical prices; XAU's daily regime is GC=F's (info only, Coins.ph doesn't gate on it). If Twelve Data
  fails, XAU uses Yahoo GC=F shifted by the measured price gap, which is ~10 min late, so it goes STALE (no
  entries; exits still apply).
- **SPY is simulated.** Coins.ph has no SPY market, so its SPY trades use the shared Yahoo SPY bars with SPY's
  spread/slippage model plus the 0.15% Coins.ph fee per side. `venue_src` is blank for them and their alerts
  say "Simulated Coins.ph fill".
- **Ledger:** spend = cash / 1.0015; XAUT bought = spend / ask; gross = XAUT x (bid at exit - ask at entry);
  fees = 0.15% of each leg's PHP value; cash back = XAUT x bid - exit fee; R = gross / (PHP at risk), PHP at
  risk = spend x (stop distance / GC=F entry). No FX conversion: the P/L is in PHP from PHP prices.
- **Model legs:** without a fresh quote (Coins.ph down or blocked, or bars replayed after a restart) a leg is
  priced from a model: the reference Coins.ph mid moved by the GC=F change since then, +- half of
  `fallback_spread_bps` (20 bp). An entry without a quote uses GC=F x USD/PHP as the reference; an exit uses its
  own entry; a model entry always closes on a model exit. `venue_src` in `trades.csv` says which:
  `live/live`, `live/model` or `model/model`.
- **Why the Coins.ph price is not the chart price:** XAUT/PHP ÷ USD/PHP tracks spot gold (within 0.03% of
  Yahoo XAUT-USD on 2026-12-02); GC=F is a futures contract that trades 0.5-1% above spot, and `PHP=X` is a
  daily close. The gap is shown on the dashboard and in the report; it is not a cost.
- **Costs:** spread ~20 bp + 2 x 0.15% fee is about **0.5% per round trip, ≈ 1.7R** at the usual ~30 bp risk.
  With 2R targets that needs roughly a **90% win rate** to break even. Don't go live unless *Coins.ph net* is
  positive after at least 30 trades.

#### Bybit account (gold perpetual, long and short)

- **What it models:** the same gold alerts traded on Bybit's XAUTUSDT perpetual (1 XAUT = 1 oz) instead of
  Coins.ph spot. Coins.ph's rules, but it can also short, and its stops are wider.
- **Why model fills:** Bybit's API returns HTTP 403 to US IPs, including GitHub's runners. So there is no live
  quote: fills are the XAU price plus XAU's spread/slippage model (5 bp spread, 2 bp slippage), plus the fee.
- **Costs are conservative:** about 9 bp per round trip from the model (≈ 0.22R at the 40 bp floor), more than
  Bybit's 1-tick book. The taker fee is 0.055% per side (non-VIP), 0.11% per round trip.
- **Why a 40 bp stop floor:** at 40 bp the 0.11% round-trip fee is ≈ 0.28R (Coins.ph's costs are ≈ 1.2R at its
  ~25 bp stops). Sizing uses all the ledger's cash, so a full stop costs about PHP 2-2.5.
- **Funding is ignored.** The 16:00 UTC funding falls inside the gold window, but at ~0.003% per 4 h it is about
  PHP 0.02 a trade.
- **1x isolated margin:** no leverage, the position is the ledger's cash.
- **Minimum order:** the real minimum is 0.002 XAUT (5 USDT min notional), so PHP 500 is marginal, and too small
  above about $3,900/oz.
- **Not included:** the cost of turning PHP into USDT and back.
- **Decisions and prices use XAU spot,** not the perpetual's own price.
- **Paper only:** the PH SEC advisory (Aug 2025) names Bybit as unlicensed in the Philippines.

**Honest expectations:** both accounts together are expected to trade about **2 times a day** across both
symbols, often less. Don't read anything into fewer than **30 trades** per account, and don't tune before about
**100**. With a 2R target the break-even win rate is roughly **40-48%** once spread, slippage and stops that
trail out near breakeven are counted; a short-term win rate above that is mostly luck until the sample is large.

---

## Data caveats

- **Yahoo Finance chart v8 is unofficial**: no key, no SLA, it can rate-limit (HTTP 429), change format or
  vanish. The client sends `User-Agent: research-client/1.0` (the default python agent gets 429), fails over
  query1 -> query2 and retries after 1 s and 3 s.
- **GC=F is about 10 minutes delayed** on Yahoo, hence the 15-minute max lag for gold entries and the later
  poll tail. Alerts say "≈10 min delayed".
- **XAUUSD=X (spot gold) is not available** on Yahoo's chart API, so the futures contract is used (Coins.ph's
  XAU comes from Twelve Data instead, see Accounts).
- 1m history is limited to 8 days per request (`range=7d` works, `1mo` returns 422). Yahoo sometimes leaves
  gaps (for example the last minutes of the 2026-11-27 early close have no prices).
- **The first bar of a `period1` request is partial** (volume 0 or tiny, open slightly off), so incremental
  polls drop it and keep the stored copy; the warm-up `range` request is unaffected.
- **Backup source (Twelve Data):** when a Yahoo 1m poll fails (after its own retries), the engine asks Twelve
  Data once for the same minutes (SPY -> `SPY`, GC=F -> `XAU/USD`). The backup prices are shifted by the median
  gap between the two sources over the last ~60 shared minutes (about 0 for SPY, the futures premium for gold),
  so stops and ATR stay comparable. The backup is refused (the symbol goes STALE as before) with fewer than 10
  shared minutes, a gap over 2% (wrong symbol), at warm-up, or before Yahoo has answered once in the run.
  Gold backup bars have no volume and Twelve Data's live SPY volume is only ~5% of the market, so the rvol
  point usually fails during an outage (conservative). When Yahoo answers again, its bars replace the backup
  minutes in memory and in `bars/1m`. Signal rows say `source=twelvedata` for those minutes; Discord gets one
  "BACKUP" alert (at most every 30 min per symbol) and a "back on Yahoo" log line. Without the
  `TWELVEDATA_API_KEY` secret nothing changes for SPY and GC=F (Yahoo only).
- **Twelve Data credits (free Basic plan: 8 per minute, 800 per day):** XAU uses ~322 a day (1 per polled
  minute plus a 1-credit warm-up per job). Backup calls stop after 450 Twelve Data requests in one job, so a
  full-day Yahoo outage stays under 800. The probe uses 4. Going over only means HTTP 429, i.e. STALE.
- A failed fetch (and failed backup) marks the symbol STALE: no new entries, exits are applied when data
  returns, and a Discord alert is sent at most every 30 min per symbol.

---

## Hosting

- One long GitHub Actions job per trading day (`.github/workflows/scanner.yml`, "SPY-Gold Signal Session"),
  looping every minute for up to 340 min (job timeout 350).
- Triggered by **cron-job.org** via `workflow_dispatch` at **minute 10, hours 12-20 UTC, Mon-Fri**. The first
  trigger that is no more than 15 min before the first window (08:20 ET gold) starts the session; earlier ones
  exit immediately.
- **Hot-spare chaining**: the concurrency group `signal-session` queues later triggers behind the running job.
  When a job reaches its runtime limit it saves state, and the next queued trigger resumes from that state with
  the same event path. Triggers after the day is over exit at once.
- Keep the repository **public**: Actions minutes are free for public repos.
- The job checks out the orphan `data` branch into `_data/` and commits/pushes it (`signals/persist.py`) on
  every trade, every 15 min (`schedule.checkpoint_every_min`) and at the end (plus an `if: always()` final step).
  Each checkpoint also rewrites the dashboard JSON (see [Dashboard](#dashboard)).

## Data branch layout (`data` branch, `_data/` locally)

```
state/state.json                      version 2: fx_rate, cursors.<SYM> (last_ts, last_decision) and
                                      accounts.<account>.<SYM> (cash, position, pending order, day,
                                      entries_today, losses_today, cooldown, trade_seq)
logs/signals/YYYY-MM.csv              every decision, one row per account (BUY/SELL/SHORT/COVER/HOLD, side,
                                      LONG and SHORT scores, threshold) with all features and failed gates
logs/trades.csv                       closed paper trades (account, side, gross and net PHP, R, MFE/MAE, exit reason;
                                      Coins.ph trades add venue_entry_php, venue_exit_php, venue_qty, venue_src)
logs/quotes/XAUTPHP/YYYY-MM-DD.csv    Coins.ph book once a minute while gold is polled: ts, bid, ask, fx_rate (~12 KB/day)
news/ff_YYYY-MM-DD.json               ForexFactory calendar of the week starting that Sunday, as fetched (news backup)
logs/runs.csv                         one row per job: counts, fetch errors, max lag per symbol, status
bars/1m/<SYM>/YYYY-MM-DD.csv          in-window 1m bars (GC=F stored as GC_F)
reports/latest.md, reports/summary.csv  (summary has one row per account, scope and basis)
dashboard/manifest.json               dashboard status, stats, recent trades, runs, list of chart days
dashboard/days/<SYM>/YYYY-MM-DD.json  one chart day: S/R levels, trend channel, engine VWAP/EMA, signals, trades
```

Files written by the single-account version are upgraded automatically: the old `state.json` becomes the
`careful` account, and an old CSV header is rewritten once with the new columns (old rows read as
`account=careful`, `side=LONG`).

## Config reference (`config.yaml`)

| Section | Keys |
|---|---|
| `data` | source, hosts, user_agent, timeout_s, retry_delays_s, warmup_1m_range, daily_range, poll_overlap_min, fx_symbol, stale_alert_every_min; optional `twelvedata` (api_key_env, base_url, warmup_days) and `backup` (min_overlap_bars, max_gap_pct, max_twelvedata_calls; needs `twelvedata`) |
| `instruments.<SYM>` | optional source (default `data.source`, or `twelvedata`), source_symbols (per source, at most 2, e.g. `{yahoo: GC=F, twelvedata: XAU/USD}`; the other one is the backup), calendar, window (start/end `session` or HH:MM, entry_delay_min, entry_cutoff_min, flatten_min), h1_offset_min, costs (spread_bps, slippage_bps), max_data_lag_min, lag_note |
| `regime` | sma_period, band_pct |
| `indicators` | ema_fast, ema_slow, rsi_period, macd_fast/slow/signal, atr_period, atr_gap_reset_min, rvol_sessions, rvol_min_sessions, h1_ema, opening_range_min |
| `strategy` | weights, buy_score, sell_score, bullish_score, rsi_zone, rsi_max_entry, fresh_lookback_bars, rvol_min, atr_bps_range, data_jump_pct, data_jump_window_min, max_entries_per_day, cooldown_min, cooldown_after_stop_min |
| `risk` | atr_mult, min_risk_bps, take_profit_r (null disables), breakeven_r, trail_atr_mult |
| `paper` | starting_equity_php_per_symbol, fee_rate, min_fee_php, fill_timeout_min, min_fee_scenario_php (optional: the "what if PHP 25/side" in reports and alerts) |
| `accounts.<name>` | label, id_tag (unique, goes into trade ids), and optional `strategy` / `risk` / `paper` overrides merged onto the top-level sections. Account-only strategy keys: sides, regime_gate, range_break_gate, entry_score_schedule (`[[minutes after entry start, min score], ...]`), max_losses_per_day, time_stop_min, news_blackout (true/false). Optional `symbols` (default: all instruments) and `execution` (venue `coins_ph`, symbol, instrument = the one symbol priced on the venue, fallback_spread_bps; long only; the account's other symbols get simulated fills). Without `accounts` only Careful runs |
| `schedule` | timezone, trading_calendar, prestart_min, poll_lead_min, poll_tail_min, max_runtime_min, loop_offset_s, checkpoint_every_min, event_blackouts_file |
| `notify` | digest_every_min, log_channel_prefix, max_chars |
| `storage` | data_dir |
| `dashboard` | levels (sessions, pivot_bars, cluster_atr, min_touches, min_separation_atr, per_side), channel (bars, min_bars, stdev_mult) |
| `news` | feed_url (ForexFactory weekly JSON), country (USD), impacts ([High]), before_min (15), after_min (30), fallback_file (news_fallback.yaml) |

The config is validated on load; a missing key or out-of-range value stops the job before it trades.

## Running locally

```bash
python -m venv .venv && .venv/bin/pip install -r requirements-dev.txt   # Windows: .venv\Scripts\pip
pytest -q                                                               # no network needed
python run_session.py --mode probe                                      # fetch SPY, GC=F, XAU, PHP=X, Coins.ph, news feed (and Twelve Data) once; print status and lag
python run_session.py --mode once --data-dir _data                      # one warm-up + one decision pass
python run_session.py --mode session --data-dir _data --max-runtime-min 60
python -m signals.report --data-dir _data                               # rebuild reports/latest.md
python -m signals.dashboard --data-dir _data --rebuild                  # rebuild all dashboard JSON
```

Without `ALERT_WEBHOOK_URL` / bot credentials the Discord messages are only logged. Without `PERSIST_GIT=1`
nothing is committed.

Discord: `ALERT_WEBHOOK_URL` gets BUY / SELL / SHORT / COVER / STALE / ERROR alerts. With `DISCORD_BOT_TOKEN`,
`DISCORD_GUILD_ID` and `LOG_CATEGORY_ID` the bot posts the session start, an hourly digest and the session end
summary to a monthly `#signals-YYYY-MM` channel. HOLD decisions are never posted.

## Reading the report

`reports/latest.md` is rebuilt at the end of every session:

- **Careful vs Active vs Coins.ph vs Bybit**: the four accounts side by side (net, and Active with the PHP
  25/side fee), plus trades per symbol-day; then Active and Bybit by side, by entry threshold and by regime
  alignment (a LONG with the regime ON or a SHORT with it OFF).
- **Coins.ph: execution (XAUTPHP)**: XAU trades, live / model legs, fee per side, mean fees per trade, quotes
  logged, median spread and the median gap between Coins.ph ÷ USD/PHP and XAU (bp).
- **Per account, gross vs net (vs net with min fee)**: N, win rate, average win/loss, expectancy (PHP and R), 95% CI of the mean R
  (flagged "insufficient sample" below 30 trades, "not significant" if the interval contains 0), profit
  factor, max drawdown (PHP and cumulative R), % positive days, Sharpe (only with >= 20 trading days).
- **Breakdowns** by symbol, exit reason, entry hour (ET) and entry score.
- **Signal quality** per account: forward returns +15/+30/+60 min (bps, from archived 1m closes, sign flipped
  for SHORT rows so a gain is always positive) per score bucket (0-3, 4-6, 7-10) and for rows that reached the
  lowest entry score but failed a gate. If the 7-10 bucket does not beat 0-3, the score
  is not predictive.
- **Benchmark**: each day's window buy-and-hold vs each account's net P/L.

Gross shows whether the signals work; net shows whether they work for a PHP 500 account with PHP 25 fees.

---

## Dashboard

**https://darwinjay234.github.io/html-sandbox-v1/** - a read-only chart of each day's bars with the engine's
levels, indicators, signals and paper trades, plus status, performance and job health. Paper only.

**One-time setup:** repo Settings -> Pages -> Build and deployment: "Deploy from a branch", branch `main`,
folder `/docs` -> Save. Wait 1-2 minutes for the first deploy.

**How it updates:** nothing to do by hand. At every engine checkpoint (every ~15 min, on each BUY/SELL and at
session end) `signals/dashboard.py` writes `dashboard/` JSON to the `data` branch, which is pushed with the rest
of the data. The page (`docs/index.html`, `docs/app.js`, `docs/style.css`, plain JavaScript, no build step)
reads it straight from `raw.githubusercontent.com`; GitHub's cache adds up to 5 minutes. While the tab is
visible on weekdays 08:00-16:30 ET the page re-checks every 5 minutes, and also when you switch back to the
tab or press **Refresh**. If you were on the newest day it follows the next one automatically.

**Controls** (remembered in your browser):

| Control | Default | What it does |
|---|---|---|
| Symbol / Day | SPY / newest day | which archived day to chart |
| Account All / Careful / Active / Coins.ph / Bybit | All | which account's status cards, trades, signals and markers to show (the comparison table always shows all). Coins.ph cards add the last Coins.ph bid/ask and its gap to the GC=F chart; Recent trades has a Coins.ph PHP column (entry -> exit, "(model)" unless both legs were live) |
| Bars 1m / 5m | 5m | 5m bars are built from the 1m bars like the engine (epoch-aligned buckets) |
| Style Candles / Baseline | Candles | Baseline colors the close above/below the day's first open (dotted "Open" line) |
| Time ET / PH | ET | axis and table times in New York or Manila time |
| Theme | your system setting | dark / light |
| Support/Resistance | on | yellow price lines, labelled R/S + number of touches (thicker at 3+) |
| Trades | on | entry / exit markers: LONG `BUY` arrow up below the bar, SHORT `SHORT` arrow down above it, exits the other way with reason and R; Active's markers start with `A`, Coins.ph's with `C`, Bybit's with `B` (on the GC=F scale). Entry, Stop, Target and Exit lines for the clicked trade, else today's open position, else the day's last trade |
| VWAP | on | the engine's session VWAP |
| Trend channel | off | regression channel over the day's last 5m bars; the legend shows its direction and r² |
| EMA 9/21 | off | the engine's EMA fast/slow |

Click a row under **Recent trades** to jump to that trade's day and draw its lines.

**VWAP/EMA are the engine's decision-time values** (from `logs/signals`), not recomputed in the browser: the
live Yahoo volumes the engine saw differ from the archived bars, so a recomputation would not match the
decisions. Each value is plotted at its 5m bar (on the 1m chart at that bucket's last minute).

**Support/resistance** (`dashboard.levels`): the 1m bars of the last `sessions` (5) archived days up to the
chart day are resampled to 5m. A swing high is a 5m bar whose high is above the `pivot_bars` (3) bars before it
and at least as high as the 3 after it (swing low mirrored). Pivots are grouped by price into clusters no wider
than `cluster_atr` (0.5) x ATR14 of the 5m bars. Clusters with fewer than `min_touches` (2) pivots are dropped;
the rest are taken strongest first (most touches, then most recent) and skipped if closer than
`min_separation_atr` (1.0) x ATR to one already taken. The `per_side` (3) nearest above the last close are
resistance (R), the 3 nearest at or below it support (S).

**Trend channel** (`dashboard.channel`): a least-squares line through the last `bars` (36 = 3 h) 5m closes of
the chart day, with bands at +- `stdev_mult` (2.0) x the standard deviation of the residuals. Needs at least
`min_bars` (12) bars. Direction is "flat" when the fitted move over the window is smaller than one standard
deviation, else up/down; r² near 0 means there is no real trend.

**Local preview** (no push needed):

```bash
git worktree add _data data                                   # or: git worktree add --detach _data origin/data
python -m signals.dashboard --data-dir _data --rebuild
python -m http.server 8000                                    # from the repo root
# open http://localhost:8000/docs/?data=/_data/
git worktree remove _data --force                             # when done
```

`?data=<url>` points the page at any data folder; without it the page reads the `data` branch of the repo it is
served from.

**Troubleshooting**

- *Blank page or "chart library did not load"*: the chart script comes from cdn.jsdelivr.net; check that it
  is not blocked and reload. The browser console (F12) shows any error.
- *"No dashboard data yet"*: `dashboard/manifest.json` is not on the data branch yet; it appears after the
  engine's next checkpoint, or run `python -m signals.dashboard --data-dir _data` and push the data branch.
- *"GitHub rate limit, retry in a few minutes"* (HTTP 429): raw.githubusercontent.com throttles many quick
  reloads; wait a few minutes.
- *Stale numbers*: the header shows when the data was generated. Up to ~20 min old during a session is normal
  (15 min checkpoint + 5 min cache); much older means the job is not running - check **Health** and the
  Actions tab.

---

## Future ideas / reminders

- **Swing ledger (miranda rules): daily SMA200 ±2% switch + 1h close > EMA20 + RSI<70, hold overnight, stop
  entry−3×ATR22, exit when switch OFF — run as a second paper ledger for comparison; skipped in v1 by choice.**
- OANDA or broker data source for XAUUSD / US500 (`source_symbols` already maps per source; add a class in
  `signals/sources.py` and `get_source`).
- Backtest (v1.1) over Yahoo 5m (60 days) and the archived 1m bars.
- Swap GC=F for GLD if the ~10 min gold delay turns out to be a problem.

## Owner TODO (after merge)

1. [ ] Pause the cron-job.org job before merging.
2. [ ] `git tag crypto-scanner-final <last crypto commit> && git push origin crypto-scanner-final`.
3. [ ] Create & push the orphan `data` branch: `git switch --orphan data`, add skeleton dirs (`state/`, `logs/`,
   `bars/`, `reports/` with `.gitkeep` + a README), commit, `git push -u origin data`, switch back to main.
4. [ ] Merge branch `spy-gold-engine` into main and push.
5. [ ] Delete the unused `COINGECKO_API_KEY` secret; keep `ALERT_WEBHOOK_URL`, `DISCORD_BOT_TOKEN`,
   `DISCORD_GUILD_ID`, `LOG_CATEGORY_ID`.
6. [ ] Actions -> "SPY-Gold Signal Session" -> Run workflow with mode=probe during US market hours; confirm
   HTTP 200, bar counts, SPY and gold lag in Discord.
7. [ ] Update cron-job.org: same URL/token, body `{"ref":"main","inputs":{"mode":"session"}}`, schedule
   minute 10, hours 12-20 UTC, Mon-Fri.
8. [ ] `event_blackouts.yaml` is optional now (US news is automatic): use it only for one-off events; it
   blocks entries for all accounts.
9. [ ] Watch the first week: `logs/runs.csv`, lag columns, Discord alerts.
10. [ ] Don't tune parameters until there are >= 30 trades per symbol; review `reports/latest.md`.
11. [ ] Keep the repo public (free Actions minutes). Committing every 60 days isn't required for
    `workflow_dispatch`, but keep the repo active.
12. [ ] Move the crypto code to project-miranda-ai if it isn't there already (the tag keeps it reachable).
13. [ ] Enable the dashboard: Settings -> Pages -> Deploy from a branch -> `main` `/docs` -> Save, then open
    https://darwinjay234.github.io/html-sandbox-v1/ after 1-2 minutes.
14. [ ] After merging the Active account: nothing to run by hand. The first session migrates `state.json`,
    upgrades the CSV headers, and rebuilds every dashboard day bundle because the manifest schema changed
    (`python -m signals.dashboard --data-dir _data --rebuild` is not required). Judge Active only after
    ~30 trades.
15. [ ] After merging the Coins.ph account: Actions -> Run workflow with mode=probe and look for
    "Coins.ph XAUTPHP: HTTP 200". If it says FAILED / 403 the account still runs, but every price is a model
    price. Once, compare the probe's bid/ask with the Coins.ph app's XAUT/PHP Spot screen.
16. [ ] After merging the news windows: run the probe once and look for "News feed: HTTP 200".
17. [ ] Twelve Data backup and Coins.ph live gold: add the repository secret `TWELVEDATA_API_KEY` (Settings ->
    Secrets and variables -> Actions; free key from twelvedata.com). Then run the probe during US market hours
    and check: "XAU (twelvedata): HTTP 200" with a lag of 1-3 min, the "backup" lines (HTTP 200, gap vs yahoo
    about 0 for SPY and the futures premium for gold) and "Twelve Data credits today". Without the secret
    Careful and Active run on Yahoo as before, but Coins.ph's XAU goes STALE (no gold entries).
    Merge after a session has ended (positions flat): the old Coins.ph GC=F ledger stays in `state.json`
    unused and a new XAU ledger starts at PHP 500.
18. [ ] Each December: extend `news_fallback.yaml` with next year's FOMC / NFP / CPI dates (links at the top of
    the file).
19. [ ] After merging Bybit: nothing to run; the first session adds a PHP 500 Bybit XAU ledger; judge after
    about 30 trades.
