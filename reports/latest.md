# SPY / gold paper signal report

Generated 2026-12-15 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 29 | 29 | 9 |
| trades per symbol-day | 0.000 | 0.879 | 0.879 | 0.273 |
| win rate | n/a | 0.345 | 0.000 | 0.111 |
| exp R | n/a | -0.124 | -37.045 | -1.476 |
| 95% CI low R | n/a | -0.516 | -40.319 | -2.332 |
| 95% CI high R | n/a | 0.268 | -33.771 | -0.620 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -3.813 | -1,453.813 | -16.529 |
| max DD PHP | n/a | 12.263 | 1,453.813 | 16.529 |
| profit factor | n/a | 0.806 | 0.000 | 0.043 |
| % positive days | n/a | 0.273 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 10 | 0.300 | -0.363 | -5.231 | -505.231 |
| SHORT | 19 | 0.368 | 0.002 | 1.418 | -948.582 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.468 | 0.464 | -49.536 |
| 7 | 28 | 0.321 | -0.145 | -4.277 | -1,404.277 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 10 | 0.300 | -0.363 | -5.231 | -505.231 |
| True | 19 | 0.368 | 0.002 | 1.418 | -948.582 |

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
| n | 29 | 29 | 29 |
| win_rate | 0.345 | 0.345 | 0.000 |
| avg_win_php | 1.588 | 1.588 | n/a |
| avg_loss_php | -1.036 | -1.036 | -50.131 |
| expectancy_php | -0.131 | -0.131 | -50.131 |
| expectancy_r | -0.124 | -0.124 | -37.045 |
| ci95_low_r | -0.516 | -0.516 | -40.319 |
| ci95_high_r | 0.268 | 0.268 | -33.771 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.806 | 0.806 | 0.000 |
| total_php | -3.813 | -3.813 | -1,453.813 |
| max_dd_php | 12.263 | 12.263 | 1,453.813 |
| max_dd_r | 7.942 | 7.942 | 1,074.310 |
| pct_positive_days | 0.273 | 0.273 | 0.000 |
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
| 2026-12-09 | -1.129 | 990.731 |
| 2026-12-10 | 5.011 | 995.742 |
| 2026-12-11 | -2.013 | 993.729 |
| 2026-12-14 | 4.230 | 997.959 |
| 2026-12-15 | -1.772 | 996.187 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 14 | 0.214 | -0.286 | -0.286 | -6.451 |
| SPY | 15 | 0.467 | 0.027 | 0.027 | 2.638 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 11 | 0.000 | -1.133 | -1.133 | -17.106 |
| TIME | 2 | 0.000 | -0.536 | -0.536 | -1.349 |
| TP | 5 | 1.000 | 1.873 | 1.873 | 13.925 |
| TRAIL | 11 | 0.455 | 0.052 | 0.052 | 0.717 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 10 | 0.200 | -0.340 | -0.340 | -5.623 |
| 10 | 11 | 0.364 | -0.023 | -0.023 | 2.166 |
| 11 | 3 | 0.333 | -0.106 | -0.106 | -0.566 |
| 12 | 3 | 0.667 | 0.337 | 0.337 | 1.115 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 7 | 0.143 | -0.467 | -0.467 | -4.408 |
| 8 | 13 | 0.538 | 0.165 | 0.165 | 4.869 |
| 9 | 7 | 0.143 | -0.610 | -0.610 | -6.157 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 9 | 9 | 9 |
| win_rate | 0.444 | 0.111 | 0.000 |
| avg_win_php | 1.123 | 0.740 | n/a |
| avg_loss_php | -1.532 | -2.159 | -50.352 |
| expectancy_php | -0.352 | -1.837 | -50.352 |
| expectancy_r | -0.264 | -1.476 | -41.122 |
| ci95_low_r | -1.133 | -2.332 | -47.520 |
| ci95_high_r | 0.605 | -0.620 | -34.723 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.587 | 0.043 | 0.000 |
| total_php | -3.167 | -16.529 | -453.167 |
| max_dd_php | 3.167 | 16.529 | 453.167 |
| max_dd_r | 2.856 | 13.287 | 370.096 |
| pct_positive_days | 0.500 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |
| 2026-12-04 | -0.828 | 996.430 |
| 2026-12-07 | -4.054 | 992.376 |
| 2026-12-08 | -0.620 | 991.756 |
| 2026-12-09 | -2.389 | 989.367 |
| 2026-12-11 | -0.757 | 988.610 |
| 2026-12-14 | -3.121 | 985.489 |
| 2026-12-15 | -2.018 | 983.471 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 2 | 0.000 | -0.341 | -1.444 | -3.499 |
| XAU | 7 | 0.143 | -0.242 | -1.486 | -13.029 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 0.000 | -0.567 | -2.066 | -2.018 |
| STOP | 4 | 0.000 | -1.419 | -2.630 | -13.045 |
| TP | 2 | 0.500 | 1.563 | 0.061 | 0.119 |
| TRAIL | 2 | 0.000 | 0.369 | -0.412 | -1.585 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 2 | 0.000 | -0.452 | -1.488 | -3.886 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| 12 | 1 | 0.000 | -0.567 | -2.066 | -2.018 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.803 | -1.844 | -7.077 |
| 8 | 4 | 0.000 | -0.277 | -1.514 | -7.449 |
| 9 | 2 | 0.500 | 0.571 | -0.848 | -2.003 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 7 |
| legs live / model | 14 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.482 |
| quotes logged | 3211 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -54.282 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 847 | -1.396 | -3.774 | -8.723 |
| 4-6 | 404 | -0.348 | -0.735 | -0.089 |
| 7-10 | 400 | -1.834 | -2.953 | -2.552 |
| S>=7 but gate failed | 400 | -1.834 | -2.953 | -2.552 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 583 | 0.248 | 1.863 | 3.018 |
| 7-10 | 928 | 0.997 | 2.018 | 5.812 |
| S>=6 but gate failed | 1097 | 0.748 | 1.613 | 4.351 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 738 | -1.384 | -3.764 | -8.868 |
| 4-6 | 308 | -2.079 | -3.357 | -2.740 |
| 7-10 | 248 | -0.638 | -1.633 | -4.270 |
| S>=6 but gate failed | 349 | -2.242 | -3.801 | -5.581 |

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
| 2026-12-09 | SPY | 0.191 | 0.000 | -0.905 | 0.000 |
| 2026-12-10 | SPY | -2.285 | 0.000 | 5.234 | 0.000 |
| 2026-12-11 | SPY | 0.360 | 0.000 | -0.773 | -0.757 |
| 2026-12-14 | SPY | -1.439 | 0.000 | 4.444 | 0.000 |
| 2026-12-15 | SPY | -1.339 | 0.000 | -0.281 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a |
| 2026-12-10 | GC=F | -1.914 | 0.000 | -0.224 | n/a |
| 2026-12-11 | GC=F | -0.104 | 0.000 | -1.240 | n/a |
| 2026-12-14 | GC=F | -0.881 | 0.000 | -0.215 | n/a |
| 2026-12-15 | GC=F | 0.142 | 0.000 | -1.491 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 |
| 2026-12-11 | XAU | -0.111 | n/a | n/a | 0.000 |
| 2026-12-14 | XAU | -0.777 | n/a | n/a | -3.121 |
| 2026-12-15 | XAU | 0.189 | n/a | n/a | -2.018 |
