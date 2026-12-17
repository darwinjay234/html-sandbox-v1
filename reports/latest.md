# SPY / gold paper signal report

Generated 2026-12-17 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 32 | 32 | 11 | 1 |
| trades per symbol-day | 0.000 | 0.821 | 0.821 | 0.282 | 0.026 |
| win rate | n/a | 0.312 | 0.000 | 0.182 | 0.000 |
| exp R | n/a | -0.162 | -37.162 | -1.308 | -0.570 |
| 95% CI low R | n/a | -0.523 | -40.154 | -2.050 | n/a |
| 95% CI high R | n/a | 0.199 | -34.170 | -0.565 | n/a |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -5.890 | -1,605.890 | -18.167 | -1.140 |
| max DD PHP | n/a | 12.263 | 1,605.890 | 18.185 | 1.140 |
| profit factor | n/a | 0.729 | 0.000 | 0.040 | 0.000 |
| % positive days | n/a | 0.231 | 0.000 | 0.100 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 11 | 0.273 | -0.340 | -5.403 | -555.403 |
| SHORT | 21 | 0.333 | -0.068 | -0.487 | -1,050.487 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 3 | 0.333 | -0.271 | -1.250 | -151.250 |
| 7 | 29 | 0.310 | -0.151 | -4.640 | -1,454.640 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 11 | 0.273 | -0.340 | -5.403 | -555.403 |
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
| n | 32 | 32 | 32 |
| win_rate | 0.312 | 0.312 | 0.000 |
| avg_win_php | 1.588 | 1.588 | n/a |
| avg_loss_php | -0.989 | -0.989 | -50.184 |
| expectancy_php | -0.184 | -0.184 | -50.184 |
| expectancy_r | -0.162 | -0.162 | -37.162 |
| ci95_low_r | -0.523 | -0.523 | -40.154 |
| ci95_high_r | 0.199 | 0.199 | -34.170 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.729 | 0.729 | 0.000 |
| total_php | -5.890 | -5.890 | -1,605.890 |
| max_dd_php | 12.263 | 12.263 | 1,605.890 |
| max_dd_r | 7.942 | 7.942 | 1,189.176 |
| pct_positive_days | 0.231 | 0.231 | 0.000 |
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
| 2026-12-17 | -0.363 | 994.110 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 16 | 0.188 | -0.342 | -0.342 | -8.356 |
| SPY | 16 | 0.438 | 0.018 | 0.018 | 2.466 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 12 | 0.000 | -1.136 | -1.136 | -18.648 |
| TIME | 4 | 0.000 | -0.373 | -0.373 | -1.883 |
| TP | 5 | 1.000 | 1.873 | 1.873 | 13.925 |
| TRAIL | 11 | 0.455 | 0.052 | 0.052 | 0.717 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 11 | 0.182 | -0.337 | -0.337 | -5.986 |
| 10 | 11 | 0.364 | -0.023 | -0.023 | 2.166 |
| 11 | 5 | 0.200 | -0.320 | -0.320 | -2.280 |
| 12 | 3 | 0.667 | 0.337 | 0.337 | 1.115 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 8 | 0.125 | -0.447 | -0.447 | -4.771 |
| 8 | 14 | 0.500 | 0.070 | 0.070 | 3.326 |
| 9 | 8 | 0.125 | -0.548 | -0.548 | -6.328 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 11 | 11 | 11 |
| win_rate | 0.455 | 0.182 | 0.000 |
| avg_win_php | 1.194 | 0.379 | n/a |
| avg_loss_php | -1.305 | -2.103 | -50.169 |
| expectancy_php | -0.169 | -1.652 | -50.169 |
| expectancy_r | -0.088 | -1.308 | -41.256 |
| ci95_low_r | -0.859 | -2.050 | -46.854 |
| ci95_high_r | 0.683 | -0.565 | -35.658 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.763 | 0.040 | 0.000 |
| total_php | -1.856 | -18.167 | -551.856 |
| max_dd_php | 3.336 | 18.185 | 551.856 |
| max_dd_r | 2.970 | 14.404 | 453.819 |
| pct_positive_days | 0.500 | 0.100 | 0.000 |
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
| 2026-12-17 | 0.018 | 981.833 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 3 | 0.000 | -0.265 | -1.335 | -5.156 |
| XAU | 8 | 0.250 | -0.022 | -1.297 | -13.011 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 0.000 | -0.567 | -2.066 | -2.018 |
| STOP | 4 | 0.000 | -1.419 | -2.630 | -13.045 |
| TIME | 1 | 0.000 | -0.114 | -1.117 | -1.656 |
| TP | 3 | 0.667 | 1.549 | 0.047 | 0.138 |
| TRAIL | 2 | 0.000 | 0.369 | -0.412 | -1.585 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 2 | 0.000 | -0.452 | -1.488 | -3.886 |
| 11 | 2 | 0.000 | -0.613 | -1.781 | -4.398 |
| 12 | 2 | 0.500 | 0.477 | -1.024 | -1.999 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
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
| 0-3 | 959 | -1.102 | -3.101 | -6.920 |
| 4-6 | 503 | -0.076 | 0.395 | 1.797 |
| 7-10 | 470 | -0.651 | -0.791 | 1.353 |
| S>=7 but gate failed | 470 | -0.651 | -0.791 | 1.353 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 707 | 0.781 | 2.805 | 4.673 |
| 7-10 | 1085 | 1.021 | 2.167 | 5.750 |
| S>=6 but gate failed | 1287 | 0.936 | 2.132 | 4.953 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 850 | -1.029 | -3.025 | -6.855 |
| 4-6 | 414 | -1.354 | -1.311 | 0.060 |
| 7-10 | 311 | 0.777 | 1.300 | 1.929 |
| S>=6 but gate failed | 434 | -1.273 | -1.485 | -0.690 |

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
| 2026-12-17 | SPY | 1.702 | 0.000 | 0.000 | 0.000 | n/a |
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
| 2026-12-17 | GC=F | 0.775 | 0.000 | -0.363 | n/a | n/a |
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
