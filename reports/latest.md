# SPY / gold paper signal report

Generated 2026-12-14 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 26 | 26 | 8 |
| trades per symbol-day | 0.000 | 0.867 | 0.867 | 0.267 |
| win rate | n/a | 0.346 | 0.000 | 0.125 |
| exp R | n/a | -0.086 | -37.203 | -1.403 |
| 95% CI low R | n/a | -0.515 | -40.828 | -2.359 |
| 95% CI high R | n/a | 0.343 | -33.579 | -0.446 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -2.041 | -1,302.041 | -14.511 |
| max DD PHP | n/a | 12.263 | 1,302.041 | 14.511 |
| profit factor | n/a | 0.884 | 0.000 | 0.048 |
| % positive days | n/a | 0.300 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 10 | 0.300 | -0.363 | -5.231 | -505.231 |
| SHORT | 16 | 0.375 | 0.087 | 3.190 | -796.810 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.468 | 0.464 | -49.536 |
| 7 | 25 | 0.320 | -0.108 | -2.504 | -1,252.504 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 10 | 0.300 | -0.363 | -5.231 | -505.231 |
| True | 16 | 0.375 | 0.087 | 3.190 | -796.810 |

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
| n | 26 | 26 | 26 |
| win_rate | 0.346 | 0.346 | 0.000 |
| avg_win_php | 1.729 | 1.729 | n/a |
| avg_loss_php | -1.035 | -1.035 | -50.078 |
| expectancy_php | -0.078 | -0.078 | -50.078 |
| expectancy_r | -0.086 | -0.086 | -37.203 |
| ci95_low_r | -0.515 | -0.515 | -40.828 |
| ci95_high_r | 0.343 | 0.343 | -33.579 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.884 | 0.884 | 0.000 |
| total_php | -2.041 | -2.041 | -1,302.041 |
| max_dd_php | 12.263 | 12.263 | 1,302.041 |
| max_dd_r | 7.942 | 7.942 | 967.289 |
| pct_positive_days | 0.300 | 0.300 | 0.000 |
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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 13 | 0.231 | -0.217 | -0.217 | -4.960 |
| SPY | 13 | 0.462 | 0.045 | 0.045 | 2.919 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 10 | 0.000 | -1.129 | -1.129 | -15.614 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 5 | 1.000 | 1.873 | 1.873 | 13.925 |
| TRAIL | 10 | 0.400 | 0.036 | 0.036 | 0.400 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 9 | 0.222 | -0.248 | -0.248 | -4.131 |
| 10 | 9 | 0.333 | -0.008 | -0.008 | 2.447 |
| 11 | 3 | 0.333 | -0.106 | -0.106 | -0.566 |
| 12 | 3 | 0.667 | 0.337 | 0.337 | 1.115 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 5 | 0.200 | -0.340 | -0.340 | -2.319 |
| 8 | 13 | 0.538 | 0.165 | 0.165 | 4.869 |
| 9 | 6 | 0.000 | -0.747 | -0.747 | -6.474 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 8 | 8 | 8 |
| win_rate | 0.500 | 0.125 | 0.000 |
| avg_win_php | 1.123 | 0.740 | n/a |
| avg_loss_php | -1.776 | -2.179 | -50.327 |
| expectancy_php | -0.327 | -1.814 | -50.327 |
| expectancy_r | -0.226 | -1.403 | -39.791 |
| ci95_low_r | -1.208 | -2.359 | -46.416 |
| ci95_high_r | 0.755 | -0.446 | -33.166 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.632 | 0.048 | 0.000 |
| total_php | -2.613 | -14.511 | -402.613 |
| max_dd_php | 3.138 | 14.511 | 402.613 |
| max_dd_r | 2.649 | 11.220 | 318.326 |
| pct_positive_days | 0.571 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 2 | 0.000 | -0.341 | -1.444 | -3.499 |
| XAU | 6 | 0.167 | -0.188 | -1.389 | -11.012 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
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

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.803 | -1.844 | -7.077 |
| 8 | 3 | 0.000 | -0.181 | -1.330 | -5.431 |
| 9 | 2 | 0.500 | 0.571 | -0.848 | -2.003 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 6 |
| legs live / model | 12 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.485 |
| quotes logged | 2891 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -54.296 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 778 | -1.106 | -3.511 | -8.745 |
| 4-6 | 392 | -0.364 | -0.431 | -0.221 |
| 7-10 | 368 | -2.150 | -4.177 | -4.392 |
| S>=7 but gate failed | 368 | -2.150 | -4.177 | -4.392 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 559 | 0.007 | 1.596 | 2.955 |
| 7-10 | 839 | 0.807 | 1.624 | 5.014 |
| S>=6 but gate failed | 1015 | 0.419 | 0.961 | 3.608 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 672 | -1.086 | -3.506 | -8.954 |
| 4-6 | 297 | -2.159 | -3.268 | -2.912 |
| 7-10 | 212 | -0.908 | -3.106 | -7.487 |
| S>=6 but gate failed | 312 | -2.613 | -5.088 | -8.440 |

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
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 |
| 2026-12-11 | XAU | -0.111 | n/a | n/a | 0.000 |
| 2026-12-14 | XAU | -0.777 | n/a | n/a | -3.121 |
