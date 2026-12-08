# SPY / gold paper signal report

Generated 2026-12-08 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 14 | 14 | 4 |
| trades per symbol-day | 0.000 | 0.778 | 0.778 | 0.222 |
| win rate | n/a | 0.214 | 0.000 | 0.000 |
| exp R | n/a | -0.368 | -36.203 | -1.593 |
| 95% CI low R | n/a | -0.912 | -40.138 | -2.845 |
| 95% CI high R | n/a | 0.177 | -32.267 | -0.342 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -8.140 | -708.140 | -8.244 |
| max DD PHP | n/a | 10.911 | 708.140 | 8.244 |
| profit factor | n/a | 0.365 | 0.000 | 0.000 |
| % positive days | n/a | 0.167 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 7 | 0.286 | -0.392 | -4.235 | -354.235 |
| SHORT | 7 | 0.143 | -0.344 | -3.905 | -353.905 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 14 | 0.214 | -0.368 | -8.140 | -708.140 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 7 | 0.286 | -0.392 | -4.235 | -354.235 |
| True | 7 | 0.143 | -0.344 | -3.905 | -353.905 |

## Careful: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 0 | 0 | 0 |
| win_rate | n/a | n/a | n/a |
| avg_win_php | n/a | n/a | n/a |
| avg_loss_php | n/a | n/a | n/a |
| expectancy_php | n/a | n/a | n/a |
| expectancy_r | n/a | n/a | n/a |
| ci95_low_r | n/a | n/a | n/a |
| ci95_high_r | n/a | n/a | n/a |
| ci_flag | n/a | n/a | n/a |
| profit_factor | n/a | n/a | n/a |
| total_php | n/a | n/a | n/a |
| max_dd_php | n/a | n/a | n/a |
| max_dd_r | n/a | n/a | n/a |
| pct_positive_days | n/a | n/a | n/a |
| sharpe | n/a | n/a | n/a |

No closed trades yet.

## Active: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 14 | 14 | 14 |
| win_rate | 0.214 | 0.214 | 0.000 |
| avg_win_php | 1.560 | 1.560 | n/a |
| avg_loss_php | -1.165 | -1.165 | -50.581 |
| expectancy_php | -0.581 | -0.581 | -50.581 |
| expectancy_r | -0.368 | -0.368 | -36.203 |
| ci95_low_r | -0.912 | -0.912 | -40.138 |
| ci95_high_r | 0.177 | 0.177 | -32.267 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.365 | 0.365 | 0.000 |
| total_php | -8.140 | -8.140 | -708.140 |
| max_dd_php | 10.911 | 10.911 | 708.140 |
| max_dd_r | 7.000 | 7.000 | 506.839 |
| pct_positive_days | 0.167 | 0.167 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Active: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-01 | 1.117 | 1,001.117 |
| 2026-12-02 | -1.717 | 999.400 |
| 2026-12-03 | -3.568 | 995.831 |
| 2026-12-04 | -1.759 | 994.073 |
| 2026-12-07 | -1.633 | 992.440 |
| 2026-12-08 | -0.580 | 991.860 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 9 | 0.333 | -0.120 | -0.120 | -3.058 |
| SPY | 5 | 0.000 | -0.813 | -0.813 | -5.081 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 7 | 0.000 | -1.125 | -1.125 | -11.495 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 2 | 1.000 | 1.812 | 1.812 | 4.534 |
| TRAIL | 4 | 0.250 | -0.055 | -0.055 | -0.427 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 5 | 0.400 | -0.098 | -0.098 | -2.230 |
| 10 | 7 | 0.143 | -0.350 | -0.350 | -3.237 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.794 | -0.794 | -3.417 |
| 8 | 7 | 0.429 | 0.183 | 0.183 | 1.313 |
| 9 | 4 | 0.000 | -1.012 | -1.012 | -6.036 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 4 | 4 | 4 |
| win_rate | 0.500 | 0.000 | 0.000 |
| avg_win_php | 0.768 | n/a | n/a |
| avg_loss_php | -1.904 | -2.061 | -50.568 |
| expectancy_php | -0.568 | -2.061 | -50.568 |
| expectancy_r | -0.444 | -1.593 | -38.981 |
| ci95_low_r | -1.672 | -2.845 | -50.671 |
| ci95_high_r | 0.785 | -0.342 | -27.291 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.403 | 0.000 | 0.000 |
| total_php | -2.273 | -8.244 | -202.273 |
| max_dd_php | 3.138 | 8.244 | 202.273 |
| max_dd_r | 2.649 | 6.373 | 155.924 |
| pct_positive_days | 0.500 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |
| 2026-12-04 | -0.828 | 996.430 |
| 2026-12-07 | -4.054 | 992.376 |
| 2026-12-08 | -0.620 | 991.756 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| XAU | 3 | 0.000 | -0.221 | -1.309 | -5.502 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 2 | 0.000 | -1.479 | -2.683 | -6.796 |
| TP | 1 | 0.000 | 0.874 | -0.627 | -0.620 |
| TRAIL | 1 | 0.000 | 0.308 | -0.381 | -0.828 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 3 | 0.000 | -0.221 | -1.309 | -5.502 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | 0.308 | -0.381 | -0.828 |
| 8 | 2 | 0.000 | -0.486 | -1.774 | -4.674 |
| 9 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 3 |
| legs live / model | 6 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.492 |
| quotes logged | 1612 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -67.767 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 397 | 1.974 | 1.562 | 1.439 |
| 4-6 | 307 | 0.882 | 2.029 | 4.600 |
| 7-10 | 274 | -2.080 | -3.391 | -2.149 |
| S>=7 but gate failed | 274 | -2.080 | -3.391 | -2.149 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 394 | -0.516 | 0.685 | 3.281 |
| 7-10 | 444 | -0.735 | -1.317 | -0.896 |
| S>=6 but gate failed | 588 | -0.010 | 0.325 | 2.588 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 289 | 2.921 | 3.208 | 4.208 |
| 4-6 | 214 | -1.735 | -1.275 | 2.203 |
| 7-10 | 118 | 1.502 | 0.339 | -2.504 |
| S>=6 but gate failed | 199 | -0.246 | -1.047 | -1.324 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP |
|---|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 | 0.000 |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 | 0.000 |
| 2026-12-02 | SPY | 0.136 | 0.000 | 0.000 | 0.000 |
| 2026-12-03 | SPY | 0.810 | 0.000 | -1.245 | -2.742 |
| 2026-12-04 | SPY | -0.813 | 0.000 | -1.534 | 0.000 |
| 2026-12-07 | SPY | -0.303 | 0.000 | -0.124 | 0.000 |
| 2026-12-08 | SPY | 0.287 | 0.000 | -0.751 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
