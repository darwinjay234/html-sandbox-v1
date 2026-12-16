# SPY / gold paper signal report

Generated 2026-12-16 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 31 | 31 | 10 |
| trades per symbol-day | 0.000 | 0.861 | 0.861 | 0.278 |
| win rate | n/a | 0.323 | 0.000 | 0.100 |
| exp R | n/a | -0.157 | -36.991 | -1.440 |
| 95% CI low R | n/a | -0.530 | -40.062 | -2.209 |
| 95% CI high R | n/a | 0.215 | -33.920 | -0.671 |
| flag | n/a | not significant | significant | insufficient sample |
| total PHP | n/a | -5.527 | -1,555.527 | -18.185 |
| max DD PHP | n/a | 12.263 | 1,555.527 | 18.185 |
| profit factor | n/a | 0.742 | 0.000 | 0.039 |
| % positive days | n/a | 0.250 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 11 | 0.273 | -0.340 | -5.403 | -555.403 |
| SHORT | 20 | 0.350 | -0.057 | -0.124 | -1,000.124 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 3 | 0.333 | -0.271 | -1.250 | -151.250 |
| 7 | 28 | 0.321 | -0.145 | -4.277 | -1,404.277 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 11 | 0.273 | -0.340 | -5.403 | -555.403 |
| True | 20 | 0.350 | -0.057 | -0.124 | -1,000.124 |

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
| n | 31 | 31 | 31 |
| win_rate | 0.323 | 0.323 | 0.000 |
| avg_win_php | 1.588 | 1.588 | n/a |
| avg_loss_php | -1.019 | -1.019 | -50.178 |
| expectancy_php | -0.178 | -0.178 | -50.178 |
| expectancy_r | -0.157 | -0.157 | -36.991 |
| ci95_low_r | -0.530 | -0.530 | -40.062 |
| ci95_high_r | 0.215 | 0.215 | -33.920 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.742 | 0.742 | 0.000 |
| total_php | -5.527 | -5.527 | -1,555.527 |
| max_dd_php | 12.263 | 12.263 | 1,555.527 |
| max_dd_r | 7.942 | 7.942 | 1,146.730 |
| pct_positive_days | 0.250 | 0.250 | 0.000 |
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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 15 | 0.200 | -0.344 | -0.344 | -7.993 |
| SPY | 16 | 0.438 | 0.018 | 0.018 | 2.466 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 12 | 0.000 | -1.136 | -1.136 | -18.648 |
| TIME | 3 | 0.000 | -0.395 | -0.395 | -1.520 |
| TP | 5 | 1.000 | 1.873 | 1.873 | 13.925 |
| TRAIL | 11 | 0.455 | 0.052 | 0.052 | 0.717 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 10 | 0.200 | -0.340 | -0.340 | -5.623 |
| 10 | 11 | 0.364 | -0.023 | -0.023 | 2.166 |
| 11 | 5 | 0.200 | -0.320 | -0.320 | -2.280 |
| 12 | 3 | 0.667 | 0.337 | 0.337 | 1.115 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 7 | 0.143 | -0.467 | -0.467 | -4.408 |
| 8 | 14 | 0.500 | 0.070 | 0.070 | 3.326 |
| 9 | 8 | 0.125 | -0.548 | -0.548 | -6.328 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 10 | 10 | 10 |
| win_rate | 0.400 | 0.100 | 0.000 |
| avg_win_php | 1.123 | 0.740 | n/a |
| avg_loss_php | -1.305 | -2.103 | -50.334 |
| expectancy_php | -0.334 | -1.819 | -50.334 |
| expectancy_r | -0.249 | -1.440 | -40.393 |
| ci95_low_r | -1.027 | -2.209 | -46.291 |
| ci95_high_r | 0.528 | -0.671 | -34.494 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.574 | 0.039 | 0.000 |
| total_php | -3.336 | -18.185 | -503.336 |
| max_dd_php | 3.336 | 18.185 | 503.336 |
| max_dd_r | 2.970 | 14.404 | 403.926 |
| pct_positive_days | 0.444 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 3 | 0.000 | -0.265 | -1.335 | -5.156 |
| XAU | 7 | 0.143 | -0.242 | -1.486 | -13.029 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 0.000 | -0.567 | -2.066 | -2.018 |
| STOP | 4 | 0.000 | -1.419 | -2.630 | -13.045 |
| TIME | 1 | 0.000 | -0.114 | -1.117 | -1.656 |
| TP | 2 | 0.500 | 1.563 | 0.061 | 0.119 |
| TRAIL | 2 | 0.000 | 0.369 | -0.412 | -1.585 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 2 | 0.000 | -0.452 | -1.488 | -3.886 |
| 11 | 2 | 0.000 | -0.613 | -1.781 | -4.398 |
| 12 | 1 | 0.000 | -0.567 | -2.066 | -2.018 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.803 | -1.844 | -7.077 |
| 8 | 4 | 0.000 | -0.277 | -1.514 | -7.449 |
| 9 | 3 | 0.333 | 0.342 | -0.937 | -3.659 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 7 |
| legs live / model | 14 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.482 |
| quotes logged | 3531 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -52.060 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 934 | -1.189 | -3.239 | -7.423 |
| 4-6 | 445 | -0.526 | -1.027 | -1.540 |
| 7-10 | 413 | -1.889 | -3.119 | -2.368 |
| S>=7 but gate failed | 413 | -1.889 | -3.119 | -2.368 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 643 | 0.368 | 1.811 | 2.584 |
| 7-10 | 1009 | 0.663 | 1.460 | 4.748 |
| S>=6 but gate failed | 1194 | 0.437 | 1.150 | 3.408 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 824 | -1.123 | -3.196 | -7.443 |
| 4-6 | 351 | -2.281 | -3.396 | -4.441 |
| 7-10 | 260 | -0.646 | -1.795 | -3.668 |
| S>=6 but gate failed | 364 | -2.623 | -4.157 | -6.324 |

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
| 2026-12-15 | SPY | -1.824 | 0.000 | -0.281 | 0.000 |
| 2026-12-16 | SPY | 0.747 | 0.000 | -0.171 | -1.656 |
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
| 2026-12-16 | GC=F | -0.623 | 0.000 | -1.543 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 |
| 2026-12-11 | XAU | -0.111 | n/a | n/a | 0.000 |
| 2026-12-14 | XAU | -0.777 | n/a | n/a | -3.121 |
| 2026-12-15 | XAU | 0.189 | n/a | n/a | -2.018 |
| 2026-12-16 | XAU | -0.554 | n/a | n/a | 0.000 |
