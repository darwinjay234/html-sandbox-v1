# SPY / gold paper signal report

Generated 2026-12-30 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 55 | 55 | 22 | 11 |
| trades per symbol-day | 0.000 | 0.873 | 0.873 | 0.349 | 0.175 |
| win rate | n/a | 0.382 | 0.000 | 0.136 | 0.273 |
| exp R | n/a | -0.093 | -41.908 | -1.504 | -0.403 |
| 95% CI low R | n/a | -0.374 | -44.271 | -2.027 | -0.939 |
| 95% CI high R | n/a | 0.189 | -39.545 | -0.980 | 0.132 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -5.897 | -2,755.897 | -36.242 | -8.829 |
| max DD PHP | n/a | 12.263 | 2,755.897 | 36.242 | 9.397 |
| profit factor | n/a | 0.823 | 0.000 | 0.038 | 0.362 |
| % positive days | n/a | 0.286 | 0.000 | 0.000 | 0.222 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 23 | 0.391 | -0.163 | -5.494 | -1,155.494 |
| SHORT | 32 | 0.375 | -0.043 | -0.404 | -1,600.404 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 8 | 0.375 | -0.163 | -1.747 | -401.747 |
| 7 | 47 | 0.383 | -0.081 | -4.150 | -2,354.150 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 23 | 0.391 | -0.163 | -5.494 | -1,155.494 |
| True | 32 | 0.375 | -0.043 | -0.404 | -1,600.404 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 4 | 0.250 | -0.379 | -3.000 | -200.822 |
| SHORT | 7 | 0.286 | -0.417 | -5.830 | -352.014 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 11 | 0.273 | -0.403 | -8.829 | -552.836 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 4 | 0.250 | -0.379 | -3.000 | -200.822 |
| True | 7 | 0.286 | -0.417 | -5.830 | -352.014 |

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
| n | 55 | 55 | 55 |
| win_rate | 0.382 | 0.382 | 0.000 |
| avg_win_php | 1.304 | 1.304 | n/a |
| avg_loss_php | -0.979 | -0.979 | -50.107 |
| expectancy_php | -0.107 | -0.107 | -50.107 |
| expectancy_r | -0.093 | -0.093 | -41.908 |
| ci95_low_r | -0.374 | -0.374 | -44.271 |
| ci95_high_r | 0.189 | 0.189 | -39.545 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.823 | 0.823 | 0.000 |
| total_php | -5.897 | -5.897 | -2,755.897 |
| max_dd_php | 12.263 | 12.263 | 2,755.897 |
| max_dd_r | 10.303 | 10.303 | 2,304.937 |
| pct_positive_days | 0.286 | 0.286 | 0.000 |
| sharpe | -2.126 | -2.126 | -53.008 |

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
| 2026-12-18 | -0.306 | 994.614 |
| 2026-12-21 | -1.356 | 993.258 |
| 2026-12-22 | -0.360 | 992.898 |
| 2026-12-23 | -0.094 | 992.804 |
| 2026-12-24 | -0.395 | 992.409 |
| 2026-12-28 | -1.807 | 990.602 |
| 2026-12-29 | 2.167 | 992.769 |
| 2026-12-30 | 1.334 | 994.103 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 26 | 0.269 | -0.296 | -0.296 | -10.959 |
| SPY | 29 | 0.483 | 0.089 | 0.089 | 5.061 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 1.123 | 1.123 | 1.129 |
| SIGNAL | 1 | 0.000 | -0.601 | -0.601 | -0.605 |
| STOP | 19 | 0.000 | -1.152 | -1.152 | -27.549 |
| TIME | 7 | 0.000 | -0.467 | -0.467 | -3.674 |
| TP | 9 | 1.000 | 1.858 | 1.858 | 21.838 |
| TRAIL | 18 | 0.611 | 0.157 | 0.157 | 2.965 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 19 | 0.263 | -0.346 | -0.346 | -8.990 |
| 10 | 16 | 0.500 | 0.219 | 0.219 | 6.005 |
| 11 | 9 | 0.222 | -0.205 | -0.205 | -2.527 |
| 12 | 7 | 0.571 | 0.131 | 0.131 | 1.011 |
| 14 | 4 | 0.500 | -0.280 | -0.280 | -1.396 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.500 | 0.060 | 0.060 | 0.119 |
| 7 | 15 | 0.200 | -0.470 | -0.470 | -8.714 |
| 8 | 25 | 0.560 | 0.225 | 0.225 | 8.540 |
| 9 | 11 | 0.182 | -0.509 | -0.509 | -7.726 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 22 | 22 | 22 |
| win_rate | 0.409 | 0.136 | 0.000 |
| avg_win_php | 1.221 | 0.477 | n/a |
| avg_loss_php | -1.141 | -1.983 | -50.175 |
| expectancy_php | -0.175 | -1.647 | -50.175 |
| expectancy_r | -0.153 | -1.504 | -46.060 |
| ci95_low_r | -0.673 | -2.027 | -49.603 |
| ci95_high_r | 0.367 | -0.980 | -42.516 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.741 | 0.038 | 0.000 |
| total_php | -3.841 | -36.242 | -1,103.841 |
| max_dd_php | 4.646 | 36.242 | 1,103.841 |
| max_dd_r | 4.802 | 33.078 | 1,013.312 |
| pct_positive_days | 0.438 | 0.000 | 0.000 |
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
| 2026-12-18 | -4.056 | 976.800 |
| 2026-12-22 | -0.200 | 976.600 |
| 2026-12-23 | -3.692 | 972.908 |
| 2026-12-24 | -1.857 | 971.051 |
| 2026-12-28 | -4.935 | 966.116 |
| 2026-12-30 | -2.358 | 963.758 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 9 | 0.111 | 0.068 | -1.267 | -12.337 |
| XAU | 13 | 0.154 | -0.306 | -1.667 | -23.905 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 3 | 0.000 | -0.048 | -1.548 | -4.529 |
| STOP | 8 | 0.000 | -1.400 | -2.754 | -24.191 |
| TIME | 3 | 0.000 | -0.371 | -1.704 | -5.571 |
| TP | 5 | 0.600 | 1.567 | 0.105 | 0.612 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 7 | 0.143 | 0.060 | -1.264 | -10.197 |
| 10 | 3 | 0.333 | 0.329 | -0.795 | -3.212 |
| 11 | 3 | 0.000 | -0.539 | -1.818 | -6.255 |
| 12 | 8 | 0.125 | -0.222 | -1.722 | -13.457 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.000 | 0.060 | -1.440 | -2.834 |
| 7 | 8 | 0.125 | -0.441 | -1.768 | -15.480 |
| 8 | 8 | 0.125 | -0.048 | -1.392 | -12.210 |
| 9 | 4 | 0.250 | 0.105 | -1.229 | -5.717 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 13 |
| legs live / model | 26 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.467 |
| quotes logged | 6380 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -46.011 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 11 | 11 | 11 |
| win_rate | 0.273 | 0.273 | 0.000 |
| avg_win_php | 2.213 | 1.671 | n/a |
| avg_loss_php | -1.184 | -1.730 | -50.258 |
| expectancy_php | -0.258 | -0.803 | -50.258 |
| expectancy_r | -0.128 | -0.403 | -25.366 |
| ci95_low_r | -0.664 | -0.939 | -25.878 |
| ci95_high_r | 0.407 | 0.132 | -24.855 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.701 | 0.362 | 0.000 |
| total_php | -2.836 | -8.829 | -552.836 |
| max_dd_php | 6.786 | 9.397 | 552.836 |
| max_dd_r | 3.420 | 4.727 | 279.031 |
| pct_positive_days | 0.222 | 0.222 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Bybit: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-17 | -1.140 | 498.860 |
| 2026-12-18 | -1.280 | 497.580 |
| 2026-12-21 | -1.206 | 496.374 |
| 2026-12-22 | 0.619 | 496.993 |
| 2026-12-23 | -2.759 | 494.234 |
| 2026-12-24 | -1.263 | 492.972 |
| 2026-12-28 | -2.368 | 490.603 |
| 2026-12-29 | 1.818 | 492.421 |
| 2026-12-30 | -1.251 | 491.171 |

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 11 | 0.273 | -0.128 | -0.403 | -8.829 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 0.637 | 0.363 | 0.713 |
| SIGNAL | 3 | 0.000 | -0.541 | -0.816 | -4.837 |
| STOP | 1 | 0.000 | -1.113 | -1.389 | -2.759 |
| TIME | 4 | 0.000 | -0.510 | -0.784 | -6.248 |
| TP | 1 | 1.000 | 1.887 | 1.611 | 3.196 |
| TRAIL | 1 | 1.000 | 0.838 | 0.563 | 1.105 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 8 | 0.250 | -0.092 | -0.367 | -5.826 |
| 10 | 2 | 0.500 | -0.189 | -0.464 | -1.864 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 4 | 0.250 | -0.464 | -0.739 | -5.886 |
| 8 | 7 | 0.286 | 0.063 | -0.212 | -2.944 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1441 | -1.069 | -2.661 | -5.697 |
| 4-6 | 808 | 0.375 | 0.704 | 1.208 |
| 7-10 | 773 | 0.015 | 0.510 | 2.872 |
| S>=7 but gate failed | 773 | 0.015 | 0.510 | 2.872 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | 16.096 | 23.801 | 12.657 |
| 4-6 | 1171 | 0.677 | 1.857 | 3.094 |
| 7-10 | 1710 | 1.155 | 2.364 | 5.401 |
| S>=6 but gate failed | 1973 | 0.914 | 1.925 | 3.693 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1353 | -0.996 | -2.387 | -5.292 |
| 4-6 | 720 | -0.248 | -0.381 | 0.254 |
| 7-10 | 606 | 0.660 | 1.457 | 2.874 |
| S>=6 but gate failed | 790 | -0.507 | -0.606 | -0.549 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 3 | -9.982 | 2.499 | 13.139 |
| 4-6 | 212 | 1.008 | 1.097 | -0.315 |
| 7-10 | 337 | 1.209 | 2.350 | 4.969 |
| S>=6 but gate failed | 349 | 0.990 | 2.581 | 4.982 |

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
| 2026-12-18 | SPY | 1.441 | 0.000 | 1.064 | -1.917 | n/a |
| 2026-12-21 | SPY | 0.031 | 0.000 | -1.135 | 0.000 | n/a |
| 2026-12-22 | SPY | -0.026 | 0.000 | -0.605 | 0.000 | n/a |
| 2026-12-23 | SPY | 0.817 | 0.000 | 1.129 | -0.372 | n/a |
| 2026-12-24 | SPY | 0.474 | 0.000 | -0.395 | -1.857 | n/a |
| 2026-12-28 | SPY | 0.292 | 0.000 | -0.610 | -2.058 | n/a |
| 2026-12-29 | SPY | -0.198 | 0.000 | -0.132 | 0.000 | n/a |
| 2026-12-30 | SPY | -0.927 | 0.000 | 2.470 | 0.000 | n/a |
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
| 2026-12-18 | GC=F | 0.133 | 0.000 | -1.370 | n/a | n/a |
| 2026-12-21 | GC=F | -0.642 | 0.000 | -0.221 | n/a | n/a |
| 2026-12-22 | GC=F | 0.345 | 0.000 | 0.245 | n/a | n/a |
| 2026-12-23 | GC=F | 0.144 | 0.000 | -1.222 | n/a | n/a |
| 2026-12-24 | GC=F | -0.192 | 0.000 | 0.000 | n/a | n/a |
| 2026-12-28 | GC=F | 0.025 | 0.000 | -1.198 | n/a | n/a |
| 2026-12-29 | GC=F | -1.093 | 0.000 | 2.299 | n/a | n/a |
| 2026-12-30 | GC=F | -0.155 | 0.000 | -1.136 | n/a | n/a |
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
| 2026-12-18 | XAU | 0.131 | n/a | n/a | -2.139 | -1.280 |
| 2026-12-21 | XAU | -0.660 | n/a | n/a | 0.000 | -1.206 |
| 2026-12-22 | XAU | 0.397 | n/a | n/a | -0.200 | 0.619 |
| 2026-12-23 | XAU | 0.182 | n/a | n/a | -3.320 | -2.759 |
| 2026-12-24 | XAU | -0.339 | n/a | n/a | 0.000 | -1.263 |
| 2026-12-28 | XAU | -0.017 | n/a | n/a | -2.877 | -2.368 |
| 2026-12-29 | XAU | -1.101 | n/a | n/a | 0.000 | 1.818 |
| 2026-12-30 | XAU | -0.144 | n/a | n/a | -2.358 | -1.251 |
