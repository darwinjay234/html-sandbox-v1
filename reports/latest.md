# SPY / gold paper signal report

Generated 2026-12-09 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 15 | 15 | 6 |
| trades per symbol-day | 0.000 | 0.714 | 0.714 | 0.286 |
| win rate | n/a | 0.200 | 0.000 | 0.167 |
| exp R | n/a | -0.358 | -37.158 | -1.360 |
| 95% CI low R | n/a | -0.866 | -41.273 | -2.543 |
| 95% CI high R | n/a | 0.149 | -33.043 | -0.176 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -8.363 | -758.363 | -10.633 |
| max DD PHP | n/a | 11.134 | 758.363 | 10.633 |
| profit factor | n/a | 0.359 | 0.000 | 0.065 |
| % positive days | n/a | 0.143 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| SHORT | 7 | 0.143 | -0.344 | -3.905 | -353.905 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 15 | 0.200 | -0.358 | -8.363 | -758.363 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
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
| n | 15 | 15 | 15 |
| win_rate | 0.200 | 0.200 | 0.000 |
| avg_win_php | 1.560 | 1.560 | n/a |
| avg_loss_php | -1.087 | -1.087 | -50.558 |
| expectancy_php | -0.558 | -0.558 | -50.558 |
| expectancy_r | -0.358 | -0.358 | -37.158 |
| ci95_low_r | -0.866 | -0.866 | -41.273 |
| ci95_high_r | 0.149 | 0.149 | -33.043 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.359 | 0.359 | 0.000 |
| total_php | -8.363 | -8.363 | -758.363 |
| max_dd_php | 11.134 | 11.134 | 758.363 |
| max_dd_r | 7.225 | 7.225 | 557.371 |
| pct_positive_days | 0.143 | 0.143 | 0.000 |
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
| 2026-12-09 | -0.224 | 991.637 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 10 | 0.300 | -0.131 | -0.131 | -3.282 |
| SPY | 5 | 0.000 | -0.813 | -0.813 | -5.081 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 7 | 0.000 | -1.125 | -1.125 | -11.495 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 2 | 1.000 | 1.812 | 1.812 | 4.534 |
| TRAIL | 5 | 0.200 | -0.089 | -0.089 | -0.651 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 6 | 0.333 | -0.119 | -0.119 | -2.454 |
| 10 | 7 | 0.143 | -0.350 | -0.350 | -3.237 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.794 | -0.794 | -3.417 |
| 8 | 7 | 0.429 | 0.183 | 0.183 | 1.313 |
| 9 | 5 | 0.000 | -0.855 | -0.855 | -6.260 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 6 | 6 | 6 |
| win_rate | 0.500 | 0.167 | 0.000 |
| avg_win_php | 1.253 | 0.740 | n/a |
| avg_loss_php | -1.819 | -2.274 | -50.283 |
| expectancy_php | -0.283 | -1.772 | -50.283 |
| expectancy_r | -0.143 | -1.360 | -41.021 |
| ci95_low_r | -1.394 | -2.543 | -49.009 |
| ci95_high_r | 1.109 | -0.176 | -33.032 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.689 | 0.065 | 0.000 |
| total_php | -1.697 | -10.633 | -301.697 |
| max_dd_php | 3.138 | 10.633 | 301.697 |
| max_dd_r | 2.649 | 8.157 | 246.123 |
| pct_positive_days | 0.600 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |
| 2026-12-04 | -0.828 | 996.430 |
| 2026-12-07 | -4.054 | 992.376 |
| 2026-12-08 | -0.620 | 991.756 |
| 2026-12-09 | -2.389 | 989.367 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| XAU | 5 | 0.200 | 0.051 | -1.143 | -7.891 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 3 | 0.000 | -1.430 | -2.633 | -9.925 |
| TP | 2 | 0.500 | 1.563 | 0.061 | 0.119 |
| TRAIL | 1 | 0.000 | 0.308 | -0.381 | -0.828 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 1 | 0.000 | -1.334 | -2.533 | -3.129 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 2 | 0.000 | -0.513 | -1.457 | -3.956 |
| 8 | 2 | 0.000 | -0.486 | -1.774 | -4.674 |
| 9 | 2 | 0.500 | 0.571 | -0.848 | -2.003 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 5 |
| legs live / model | 10 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.488 |
| quotes logged | 1932 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -62.969 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 462 | 1.540 | 0.816 | 0.056 |
| 4-6 | 327 | 0.787 | 1.633 | 4.188 |
| 7-10 | 303 | -1.837 | -2.852 | -1.962 |
| S>=7 but gate failed | 303 | -1.837 | -2.852 | -1.962 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 431 | -0.383 | 0.861 | 3.133 |
| 7-10 | 521 | -0.522 | -0.767 | 0.009 |
| S>=6 but gate failed | 689 | -0.017 | 0.433 | 2.623 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 355 | 2.165 | 1.889 | 2.012 |
| 4-6 | 232 | -1.653 | -1.454 | 1.689 |
| 7-10 | 148 | 1.295 | 0.629 | -1.833 |
| S>=6 but gate failed | 231 | -1.153 | -2.381 | -2.291 |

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
| 2026-12-09 | SPY | 0.003 | 0.000 | 0.000 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
