# SPY / gold paper signal report

Generated 2026-12-29 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 51 | 51 | 21 | 10 |
| trades per symbol-day | 0.000 | 0.850 | 0.850 | 0.350 | 0.167 |
| win rate | n/a | 0.353 | 0.000 | 0.143 | 0.300 |
| exp R | n/a | -0.127 | -41.320 | -1.458 | -0.380 |
| 95% CI low R | n/a | -0.416 | -43.796 | -1.998 | -0.970 |
| 95% CI high R | n/a | 0.163 | -38.844 | -0.917 | 0.210 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -7.231 | -2,557.231 | -33.884 | -7.579 |
| max DD PHP | n/a | 12.263 | 2,557.231 | 33.884 | 9.397 |
| profit factor | n/a | 0.774 | 0.000 | 0.041 | 0.398 |
| % positive days | n/a | 0.250 | 0.000 | 0.000 | 0.250 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 21 | 0.381 | -0.126 | -4.358 | -1,054.358 |
| SHORT | 30 | 0.333 | -0.127 | -2.873 | -1,502.873 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 8 | 0.375 | -0.163 | -1.747 | -401.747 |
| 7 | 43 | 0.349 | -0.120 | -5.484 | -2,155.484 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 21 | 0.381 | -0.126 | -4.358 | -1,054.358 |
| True | 30 | 0.333 | -0.127 | -2.873 | -1,502.873 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 3 | 0.333 | -0.294 | -1.749 | -150.112 |
| SHORT | 7 | 0.286 | -0.417 | -5.830 | -352.014 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 10 | 0.300 | -0.380 | -7.579 | -502.126 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 3 | 0.333 | -0.294 | -1.749 | -150.112 |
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
| n | 51 | 51 | 51 |
| win_rate | 0.353 | 0.353 | 0.000 |
| avg_win_php | 1.378 | 1.378 | n/a |
| avg_loss_php | -0.971 | -0.971 | -50.142 |
| expectancy_php | -0.142 | -0.142 | -50.142 |
| expectancy_r | -0.127 | -0.127 | -41.320 |
| ci95_low_r | -0.416 | -0.416 | -43.796 |
| ci95_high_r | 0.163 | 0.163 | -38.844 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.774 | 0.774 | 0.000 |
| total_php | -7.231 | -7.231 | -2,557.231 |
| max_dd_php | 12.263 | 12.263 | 2,557.231 |
| max_dd_r | 10.303 | 10.303 | 2,107.310 |
| pct_positive_days | 0.250 | 0.250 | 0.000 |
| sharpe | -2.710 | -2.710 | -54.747 |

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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 24 | 0.250 | -0.275 | -0.275 | -9.823 |
| SPY | 27 | 0.444 | 0.005 | 0.005 | 2.592 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 1.123 | 1.123 | 1.129 |
| SIGNAL | 1 | 0.000 | -0.601 | -0.601 | -0.605 |
| STOP | 18 | 0.000 | -1.149 | -1.149 | -26.300 |
| TIME | 7 | 0.000 | -0.467 | -0.467 | -3.674 |
| TP | 8 | 1.000 | 1.855 | 1.855 | 19.950 |
| TRAIL | 16 | 0.562 | 0.133 | 0.133 | 2.268 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 17 | 0.235 | -0.322 | -0.322 | -7.854 |
| 10 | 15 | 0.467 | 0.195 | 0.195 | 5.422 |
| 11 | 8 | 0.125 | -0.465 | -0.465 | -4.415 |
| 12 | 7 | 0.571 | 0.131 | 0.131 | 1.011 |
| 14 | 4 | 0.500 | -0.280 | -0.280 | -1.396 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.500 | 0.060 | 0.060 | 0.119 |
| 7 | 14 | 0.214 | -0.416 | -0.416 | -7.464 |
| 8 | 23 | 0.522 | 0.158 | 0.158 | 6.538 |
| 9 | 10 | 0.100 | -0.618 | -0.618 | -8.308 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 21 | 21 | 21 |
| win_rate | 0.429 | 0.143 | 0.000 |
| avg_win_php | 1.221 | 0.477 | n/a |
| avg_loss_php | -1.159 | -1.962 | -50.139 |
| expectancy_php | -0.139 | -1.614 | -50.139 |
| expectancy_r | -0.114 | -1.458 | -45.715 |
| ci95_low_r | -0.654 | -1.998 | -49.363 |
| ci95_high_r | 0.425 | -0.917 | -42.067 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.790 | 0.041 | 0.000 |
| total_php | -2.914 | -33.884 | -1,052.914 |
| max_dd_php | 3.720 | 33.884 | 1,052.914 |
| max_dd_r | 3.833 | 30.610 | 960.012 |
| pct_positive_days | 0.467 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 9 | 0.111 | 0.068 | -1.267 | -12.337 |
| XAU | 12 | 0.167 | -0.251 | -1.601 | -21.547 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 3 | 0.000 | -0.048 | -1.548 | -4.529 |
| STOP | 7 | 0.000 | -1.461 | -2.795 | -21.833 |
| TIME | 3 | 0.000 | -0.371 | -1.704 | -5.571 |
| TP | 5 | 0.600 | 1.567 | 0.105 | 0.612 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 6 | 0.167 | 0.231 | -1.063 | -7.839 |
| 10 | 3 | 0.333 | 0.329 | -0.795 | -3.212 |
| 11 | 3 | 0.000 | -0.539 | -1.818 | -6.255 |
| 12 | 8 | 0.125 | -0.222 | -1.722 | -13.457 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.000 | 0.060 | -1.440 | -2.834 |
| 7 | 8 | 0.125 | -0.441 | -1.768 | -15.480 |
| 8 | 7 | 0.143 | 0.083 | -1.238 | -9.852 |
| 9 | 4 | 0.250 | 0.105 | -1.229 | -5.717 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 12 |
| legs live / model | 24 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.470 |
| quotes logged | 6060 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -46.216 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 10 | 10 | 10 |
| win_rate | 0.300 | 0.300 | 0.000 |
| avg_win_php | 2.213 | 1.671 | n/a |
| avg_loss_php | -1.252 | -1.799 | -50.213 |
| expectancy_php | -0.213 | -0.758 | -50.213 |
| expectancy_r | -0.105 | -0.380 | -25.327 |
| ci95_low_r | -0.695 | -0.970 | -25.886 |
| ci95_high_r | 0.485 | 0.210 | -24.768 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.757 | 0.398 | 0.000 |
| total_php | -2.126 | -7.579 | -502.126 |
| max_dd_php | 6.786 | 9.397 | 502.126 |
| max_dd_r | 3.420 | 4.727 | 253.272 |
| pct_positive_days | 0.250 | 0.250 | 0.000 |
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

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 10 | 0.300 | -0.105 | -0.380 | -7.579 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 0.637 | 0.363 | 0.713 |
| SIGNAL | 3 | 0.000 | -0.541 | -0.816 | -4.837 |
| STOP | 1 | 0.000 | -1.113 | -1.389 | -2.759 |
| TIME | 3 | 0.000 | -0.559 | -0.834 | -4.997 |
| TP | 1 | 1.000 | 1.887 | 1.611 | 3.196 |
| TRAIL | 1 | 1.000 | 0.838 | 0.563 | 1.105 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 7 | 0.286 | -0.054 | -0.329 | -4.575 |
| 10 | 2 | 0.500 | -0.189 | -0.464 | -1.864 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 4 | 0.250 | -0.464 | -0.739 | -5.886 |
| 8 | 6 | 0.333 | 0.134 | -0.141 | -1.693 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1342 | -0.889 | -2.338 | -5.050 |
| 4-6 | 779 | 0.321 | 0.751 | 1.914 |
| 7-10 | 761 | 0.013 | 0.488 | 3.075 |
| S>=7 but gate failed | 761 | 0.013 | 0.488 | 3.075 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | 16.096 | 23.801 | 12.657 |
| 4-6 | 1113 | 0.607 | 1.820 | 3.417 |
| 7-10 | 1628 | 1.049 | 2.185 | 5.159 |
| S>=6 but gate failed | 1892 | 0.828 | 1.822 | 3.718 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1253 | -0.800 | -2.055 | -4.638 |
| 4-6 | 686 | -0.347 | -0.330 | 1.264 |
| 7-10 | 600 | 0.693 | 1.477 | 2.977 |
| S>=6 but gate failed | 771 | -0.462 | -0.402 | 0.457 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 3 | -9.982 | 2.499 | 13.139 |
| 4-6 | 175 | 0.826 | 1.039 | 1.771 |
| 7-10 | 312 | 0.647 | 1.427 | 3.427 |
| S>=6 but gate failed | 314 | 0.515 | 1.819 | 3.840 |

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
