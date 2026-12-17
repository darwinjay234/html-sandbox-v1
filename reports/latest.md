# SPY / gold paper signal report

Generated 2026-12-17 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 34 | 34 | 12 | 1 |
| trades per symbol-day | 0.000 | 0.872 | 0.872 | 0.308 | 0.026 |
| win rate | n/a | 0.353 | 0.000 | 0.167 | 0.000 |
| exp R | n/a | -0.129 | -37.877 | -1.281 | -0.570 |
| 95% CI low R | n/a | -0.471 | -40.855 | -1.961 | n/a |
| 95% CI high R | n/a | 0.213 | -34.899 | -0.601 | n/a |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -5.080 | -1,705.080 | -19.144 | -1.140 |
| max DD PHP | n/a | 12.263 | 1,705.080 | 19.144 | 1.140 |
| profit factor | n/a | 0.767 | 0.000 | 0.038 | 0.000 |
| % positive days | n/a | 0.308 | 0.000 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 13 | 0.385 | -0.226 | -4.593 | -654.593 |
| SHORT | 21 | 0.333 | -0.068 | -0.487 | -1,050.487 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 4 | 0.500 | -0.076 | -0.736 | -200.736 |
| 7 | 30 | 0.333 | -0.136 | -4.344 | -1,504.344 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 13 | 0.385 | -0.226 | -4.593 | -654.593 |
| True | 21 | 0.333 | -0.068 | -0.487 | -1,050.487 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| SHORT | 1 | 0.000 | -0.570 | -1.140 | -50.589 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | -0.570 | -1.140 | -50.589 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| True | 1 | 0.000 | -0.570 | -1.140 | -50.589 |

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
| n | 34 | 34 | 34 |
| win_rate | 0.353 | 0.353 | 0.000 |
| avg_win_php | 1.391 | 1.391 | n/a |
| avg_loss_php | -0.989 | -0.989 | -50.149 |
| expectancy_php | -0.149 | -0.149 | -50.149 |
| expectancy_r | -0.129 | -0.129 | -37.877 |
| ci95_low_r | -0.471 | -0.471 | -40.855 |
| ci95_high_r | 0.213 | 0.213 | -34.899 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.767 | 0.767 | 0.000 |
| total_php | -5.080 | -5.080 | -1,705.080 |
| max_dd_php | 12.263 | 12.263 | 1,705.080 |
| max_dd_r | 7.942 | 7.942 | 1,287.829 |
| pct_positive_days | 0.308 | 0.308 | 0.000 |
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
| 2026-12-16 | -1.714 | 994.473 |
| 2026-12-17 | 0.447 | 994.920 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 16 | 0.188 | -0.342 | -0.342 | -8.356 |
| SPY | 18 | 0.500 | 0.061 | 0.061 | 3.276 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 12 | 0.000 | -1.136 | -1.136 | -18.648 |
| TIME | 4 | 0.000 | -0.373 | -0.373 | -1.883 |
| TP | 5 | 1.000 | 1.873 | 1.873 | 13.925 |
| TRAIL | 13 | 0.538 | 0.106 | 0.106 | 1.527 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 11 | 0.182 | -0.337 | -0.337 | -5.986 |
| 10 | 11 | 0.364 | -0.023 | -0.023 | 2.166 |
| 11 | 5 | 0.200 | -0.320 | -0.320 | -2.280 |
| 12 | 4 | 0.750 | 0.381 | 0.381 | 1.629 |
| 14 | 3 | 0.667 | -0.112 | -0.112 | -0.610 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.511 | 0.511 | 0.514 |
| 7 | 9 | 0.222 | -0.365 | -0.365 | -4.476 |
| 8 | 14 | 0.500 | 0.070 | 0.070 | 3.326 |
| 9 | 8 | 0.125 | -0.548 | -0.548 | -6.328 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 12 | 12 | 12 |
| win_rate | 0.500 | 0.167 | 0.000 |
| avg_win_php | 1.080 | 0.379 | n/a |
| avg_loss_php | -1.305 | -1.990 | -50.113 |
| expectancy_php | -0.113 | -1.595 | -50.113 |
| expectancy_r | -0.038 | -1.281 | -41.992 |
| ci95_low_r | -0.749 | -1.961 | -47.302 |
| ci95_high_r | 0.672 | -0.601 | -36.682 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.827 | 0.038 | 0.000 |
| total_php | -1.351 | -19.144 | -601.351 |
| max_dd_php | 3.336 | 19.144 | 601.351 |
| max_dd_r | 2.970 | 15.374 | 503.905 |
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
| 2026-12-16 | -1.656 | 981.815 |
| 2026-12-17 | -0.959 | 980.856 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 4 | 0.000 | -0.071 | -1.249 | -6.133 |
| XAU | 8 | 0.250 | -0.022 | -1.297 | -13.011 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 0.000 | -0.567 | -2.066 | -2.018 |
| STOP | 4 | 0.000 | -1.419 | -2.630 | -13.045 |
| TIME | 1 | 0.000 | -0.114 | -1.117 | -1.656 |
| TP | 3 | 0.667 | 1.549 | 0.047 | 0.138 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 2 | 0.000 | -0.452 | -1.488 | -3.886 |
| 11 | 2 | 0.000 | -0.613 | -1.781 | -4.398 |
| 12 | 3 | 0.333 | 0.488 | -1.012 | -2.977 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 0.000 | 0.511 | -0.989 | -0.978 |
| 7 | 4 | 0.250 | -0.222 | -1.379 | -7.059 |
| 8 | 4 | 0.000 | -0.277 | -1.514 | -7.449 |
| 9 | 3 | 0.333 | 0.342 | -0.937 | -3.659 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 8 |
| legs live / model | 16 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.480 |
| quotes logged | 3850 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -49.796 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 1 | 1 | 1 |
| win_rate | 0.000 | 0.000 | 0.000 |
| avg_win_php | n/a | n/a | n/a |
| avg_loss_php | -0.589 | -1.140 | -50.589 |
| expectancy_php | -0.589 | -1.140 | -50.589 |
| expectancy_r | -0.295 | -0.570 | -25.309 |
| ci95_low_r | n/a | n/a | n/a |
| ci95_high_r | n/a | n/a | n/a |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.000 | 0.000 | 0.000 |
| total_php | -0.589 | -1.140 | -50.589 |
| max_dd_php | 0.589 | 1.140 | 50.589 |
| max_dd_r | 0.295 | 0.570 | 25.309 |
| pct_positive_days | 0.000 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Bybit: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-17 | -1.140 | 498.860 |

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 1 | 0.000 | -0.295 | -0.570 | -1.140 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| TIME | 1 | 0.000 | -0.295 | -0.570 | -1.140 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 959 | -1.101 | -3.099 | -6.919 |
| 4-6 | 510 | 0.050 | 0.445 | 1.937 |
| 7-10 | 489 | -0.668 | -0.717 | 1.500 |
| S>=7 but gate failed | 489 | -0.668 | -0.717 | 1.500 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 714 | 0.861 | 2.814 | 4.713 |
| 7-10 | 1104 | 0.986 | 2.146 | 5.749 |
| S>=6 but gate failed | 1295 | 0.953 | 2.136 | 5.010 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 850 | -1.029 | -3.025 | -6.855 |
| 4-6 | 421 | -1.173 | -1.210 | 0.287 |
| 7-10 | 330 | 0.680 | 1.295 | 2.124 |
| S>=6 but gate failed | 458 | -1.074 | -1.169 | -0.139 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 18 | 2.615 | -3.130 | -16.463 |
| 7-10 | 44 | 2.622 | 10.625 | 18.739 |
| S>=6 but gate failed | 45 | 2.903 | 12.130 | 19.479 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP | Bybit net PHP |
|---|---|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 | 0.000 | n/a |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 | 0.000 | n/a |
| 2026-12-02 | SPY | 0.136 | 0.000 | 0.000 | 0.000 | n/a |
| 2026-12-03 | SPY | 0.810 | 0.000 | -1.245 | -2.742 | n/a |
| 2026-12-04 | SPY | -0.813 | 0.000 | -1.534 | 0.000 | n/a |
| 2026-12-07 | SPY | -0.303 | 0.000 | -0.124 | 0.000 | n/a |
| 2026-12-08 | SPY | 0.287 | 0.000 | -0.751 | 0.000 | n/a |
| 2026-12-09 | SPY | 0.191 | 0.000 | -0.905 | 0.000 | n/a |
| 2026-12-10 | SPY | -2.285 | 0.000 | 5.234 | 0.000 | n/a |
| 2026-12-11 | SPY | 0.360 | 0.000 | -0.773 | -0.757 | n/a |
| 2026-12-14 | SPY | -1.439 | 0.000 | 4.444 | 0.000 | n/a |
| 2026-12-15 | SPY | -1.824 | 0.000 | -0.281 | 0.000 | n/a |
| 2026-12-16 | SPY | 0.606 | 0.000 | -0.171 | -1.656 | n/a |
| 2026-12-17 | SPY | 2.006 | 0.000 | 0.810 | -0.978 | n/a |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a | n/a |
| 2026-12-10 | GC=F | -1.914 | 0.000 | -0.224 | n/a | n/a |
| 2026-12-11 | GC=F | -0.104 | 0.000 | -1.240 | n/a | n/a |
| 2026-12-14 | GC=F | -0.881 | 0.000 | -0.215 | n/a | n/a |
| 2026-12-15 | GC=F | 0.142 | 0.000 | -1.491 | n/a | n/a |
| 2026-12-16 | GC=F | -0.631 | 0.000 | -1.543 | n/a | n/a |
| 2026-12-17 | GC=F | 0.772 | 0.000 | -0.363 | n/a | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 | 0.000 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 | 0.000 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 | 0.000 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 | 0.000 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 | 0.000 |
| 2026-12-11 | XAU | -0.111 | n/a | n/a | 0.000 | 0.000 |
| 2026-12-14 | XAU | -0.777 | n/a | n/a | -3.121 | 0.000 |
| 2026-12-15 | XAU | 0.189 | n/a | n/a | -2.018 | 0.000 |
| 2026-12-16 | XAU | -0.554 | n/a | n/a | 0.000 | 0.000 |
| 2026-12-17 | XAU | 0.862 | n/a | n/a | 0.018 | -1.140 |
