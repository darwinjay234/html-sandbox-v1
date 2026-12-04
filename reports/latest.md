# SPY / gold paper signal report

Generated 2026-12-04 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 8 | 8 | 2 |
| trades per symbol-day | 0.000 | 0.667 | 0.667 | 0.167 |
| win rate | n/a | 0.125 | 0.000 | 0.000 |
| exp R | n/a | -0.492 | -33.171 | -1.413 |
| 95% CI low R | n/a | -1.219 | -38.481 | -3.435 |
| 95% CI high R | n/a | 0.234 | -27.862 | 0.610 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -5.927 | -405.927 | -3.570 |
| max DD PHP | n/a | 8.698 | 405.927 | 3.570 |
| profit factor | n/a | 0.319 | 0.000 | 0.000 |
| % positive days | n/a | 0.250 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 3 | 0.000 | -0.769 | -2.897 | -152.897 |
| SHORT | 5 | 0.200 | -0.327 | -3.030 | -253.030 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 8 | 0.125 | -0.492 | -5.927 | -405.927 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 3 | 0.000 | -0.769 | -2.897 | -152.897 |
| True | 5 | 0.200 | -0.327 | -3.030 | -253.030 |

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
| n | 8 | 8 | 8 |
| win_rate | 0.125 | 0.125 | 0.000 |
| avg_win_php | 2.771 | 2.771 | n/a |
| avg_loss_php | -1.243 | -1.243 | -50.741 |
| expectancy_php | -0.741 | -0.741 | -50.741 |
| expectancy_r | -0.492 | -0.492 | -33.171 |
| ci95_low_r | -1.219 | -1.219 | -38.481 |
| ci95_high_r | 0.234 | 0.234 | -27.862 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.319 | 0.319 | 0.000 |
| total_php | -5.927 | -5.927 | -405.927 |
| max_dd_php | 8.698 | 8.698 | 405.927 |
| max_dd_r | 5.790 | 5.790 | 265.370 |
| pct_positive_days | 0.250 | 0.250 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Active: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-01 | 1.117 | 1,001.117 |
| 2026-12-02 | -1.717 | 999.400 |
| 2026-12-03 | -3.568 | 995.831 |
| 2026-12-04 | -1.759 | 994.073 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 5 | 0.200 | -0.129 | -0.129 | -1.720 |
| SPY | 3 | 0.000 | -1.098 | -1.098 | -4.207 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 5 | 0.000 | -1.111 | -1.111 | -8.248 |
| TP | 1 | 1.000 | 1.851 | 1.851 | 2.771 |
| TRAIL | 2 | 0.000 | -0.118 | -0.118 | -0.451 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 2 | 0.000 | -0.604 | -0.604 | -2.548 |
| 10 | 4 | 0.250 | -0.132 | -0.132 | -0.707 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 2 | 0.000 | -0.612 | -0.612 | -1.761 |
| 8 | 3 | 0.333 | 0.219 | 0.219 | 1.119 |
| 9 | 3 | 0.000 | -1.124 | -1.124 | -5.285 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 2 | 2 | 2 |
| win_rate | 0.500 | 0.000 | 0.000 |
| avg_win_php | 0.671 | n/a | n/a |
| avg_loss_php | -1.246 | -1.785 | -50.288 |
| expectancy_php | -0.288 | -1.785 | -50.288 |
| expectancy_r | -0.401 | -1.413 | -34.179 |
| ci95_low_r | -1.792 | -3.435 | -56.728 |
| ci95_high_r | 0.990 | 0.610 | -11.629 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.538 | 0.000 | 0.000 |
| total_php | -0.575 | -3.570 | -100.575 |
| max_dd_php | 1.246 | 3.570 | 100.575 |
| max_dd_r | 1.111 | 2.825 | 68.357 |
| pct_positive_days | 0.500 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |
| 2026-12-04 | -0.828 | 996.430 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| XAU | 1 | 0.000 | 0.308 | -0.381 | -0.828 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| TRAIL | 1 | 0.000 | 0.308 | -0.381 | -0.828 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 1 | 0.000 | 0.308 | -0.381 | -0.828 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | 0.308 | -0.381 | -0.828 |
| 9 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 1 |
| legs live / model | 2 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.499 |
| quotes logged | 972 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -57.164 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 238 | 2.690 | 2.547 | 1.191 |
| 4-6 | 217 | 1.664 | 2.063 | 7.008 |
| 7-10 | 244 | -2.259 | -2.575 | -0.238 |
| S>=7 but gate failed | 244 | -2.259 | -2.575 | -0.238 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 263 | -1.174 | -1.137 | 3.387 |
| 7-10 | 296 | -0.008 | 0.480 | 2.705 |
| S>=6 but gate failed | 403 | 0.411 | 0.566 | 4.299 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 138 | 4.294 | 5.264 | 6.099 |
| 4-6 | 115 | -1.602 | -0.729 | 7.623 |
| 7-10 | 89 | 2.573 | 2.336 | 0.596 |
| S>=6 but gate failed | 122 | 1.554 | 0.370 | 0.665 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP |
|---|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 | 0.000 |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 | 0.000 |
| 2026-12-02 | SPY | 0.136 | 0.000 | 0.000 | 0.000 |
| 2026-12-03 | SPY | 0.810 | 0.000 | -1.245 | -2.742 |
| 2026-12-04 | SPY | -0.813 | 0.000 | -1.534 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.302 | 0.000 | -0.224 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
