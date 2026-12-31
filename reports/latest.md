# SPY / gold paper signal report

Generated 2026-12-31 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 57 | 57 | 23 | 12 |
| trades per symbol-day | 0.000 | 0.864 | 0.864 | 0.348 | 0.182 |
| win rate | n/a | 0.404 | 0.000 | 0.130 | 0.250 |
| exp R | n/a | -0.048 | -42.071 | -1.516 | -0.460 |
| 95% CI low R | n/a | -0.329 | -44.364 | -2.017 | -0.961 |
| 95% CI high R | n/a | 0.232 | -39.778 | -1.016 | 0.041 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -3.375 | -2,853.375 | -38.159 | -10.948 |
| max DD PHP | n/a | 12.263 | 2,853.375 | 38.159 | 10.948 |
| profit factor | n/a | 0.899 | 0.000 | 0.036 | 0.314 |
| % positive days | n/a | 0.318 | 0.000 | 0.000 | 0.200 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 23 | 0.391 | -0.163 | -5.494 | -1,155.494 |
| SHORT | 34 | 0.412 | 0.029 | 2.119 | -1,697.881 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 8 | 0.375 | -0.163 | -1.747 | -401.747 |
| 7 | 49 | 0.408 | -0.029 | -1.628 | -2,451.628 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 23 | 0.391 | -0.163 | -5.494 | -1,155.494 |
| True | 34 | 0.412 | 0.029 | 2.119 | -1,697.881 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 5 | 0.200 | -0.519 | -5.118 | -252.401 |
| SHORT | 7 | 0.286 | -0.417 | -5.830 | -352.014 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 12 | 0.250 | -0.460 | -10.948 | -604.415 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 5 | 0.200 | -0.519 | -5.118 | -252.401 |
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
| n | 57 | 57 | 57 |
| win_rate | 0.404 | 0.404 | 0.000 |
| avg_win_php | 1.300 | 1.300 | n/a |
| avg_loss_php | -0.979 | -0.979 | -50.059 |
| expectancy_php | -0.059 | -0.059 | -50.059 |
| expectancy_r | -0.048 | -0.048 | -42.071 |
| ci95_low_r | -0.329 | -0.329 | -44.364 |
| ci95_high_r | 0.232 | 0.232 | -39.778 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.899 | 0.899 | 0.000 |
| total_php | -3.375 | -3.375 | -2,853.375 |
| max_dd_php | 12.263 | 12.263 | 2,853.375 |
| max_dd_r | 10.303 | 10.303 | 2,398.044 |
| pct_positive_days | 0.318 | 0.318 | 0.000 |
| sharpe | -1.142 | -1.142 | -52.761 |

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
| 2026-12-31 | 2.523 | 996.625 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 26 | 0.269 | -0.296 | -0.296 | -10.959 |
| SPY | 31 | 0.516 | 0.160 | 0.160 | 7.584 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 1.123 | 1.123 | 1.129 |
| SIGNAL | 1 | 0.000 | -0.601 | -0.601 | -0.605 |
| STOP | 19 | 0.000 | -1.152 | -1.152 | -27.549 |
| TIME | 7 | 0.000 | -0.467 | -0.467 | -3.674 |
| TP | 10 | 1.000 | 1.860 | 1.860 | 23.878 |
| TRAIL | 19 | 0.632 | 0.173 | 0.173 | 3.447 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 19 | 0.263 | -0.346 | -0.346 | -8.990 |
| 10 | 17 | 0.529 | 0.317 | 0.317 | 8.045 |
| 11 | 9 | 0.222 | -0.205 | -0.205 | -2.527 |
| 12 | 8 | 0.625 | 0.174 | 0.174 | 1.493 |
| 14 | 4 | 0.500 | -0.280 | -0.280 | -1.396 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.500 | 0.060 | 0.060 | 0.119 |
| 7 | 16 | 0.250 | -0.410 | -0.410 | -8.232 |
| 8 | 25 | 0.560 | 0.225 | 0.225 | 8.540 |
| 9 | 12 | 0.250 | -0.310 | -0.310 | -5.685 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 23 | 23 | 23 |
| win_rate | 0.391 | 0.130 | 0.000 |
| avg_win_php | 1.221 | 0.477 | n/a |
| avg_loss_php | -1.095 | -1.980 | -50.188 |
| expectancy_php | -0.188 | -1.659 | -50.188 |
| expectancy_r | -0.167 | -1.516 | -46.115 |
| ci95_low_r | -0.664 | -2.017 | -49.503 |
| ci95_high_r | 0.331 | -1.016 | -42.728 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.717 | 0.036 | 0.000 |
| total_php | -4.332 | -38.159 | -1,154.332 |
| max_dd_php | 5.137 | 38.159 | 1,154.332 |
| max_dd_r | 5.263 | 34.875 | 1,060.656 |
| pct_positive_days | 0.412 | 0.000 | 0.000 |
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
| 2026-12-31 | -1.917 | 961.841 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 9 | 0.111 | 0.068 | -1.267 | -12.337 |
| XAU | 14 | 0.143 | -0.317 | -1.677 | -25.822 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 3 | 0.000 | -0.048 | -1.548 | -4.529 |
| STOP | 9 | 0.000 | -1.295 | -2.648 | -26.108 |
| TIME | 3 | 0.000 | -0.371 | -1.704 | -5.571 |
| TP | 5 | 0.600 | 1.567 | 0.105 | 0.612 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 8 | 0.125 | -0.005 | -1.331 | -12.114 |
| 10 | 3 | 0.333 | 0.329 | -0.795 | -3.212 |
| 11 | 3 | 0.000 | -0.539 | -1.818 | -6.255 |
| 12 | 8 | 0.125 | -0.222 | -1.722 | -13.457 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.000 | 0.060 | -1.440 | -2.834 |
| 7 | 9 | 0.111 | -0.443 | -1.771 | -17.397 |
| 8 | 8 | 0.125 | -0.048 | -1.392 | -12.210 |
| 9 | 4 | 0.250 | 0.105 | -1.229 | -5.717 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 14 |
| legs live / model | 28 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.464 |
| quotes logged | 6700 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -46.875 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 12 | 12 | 12 |
| win_rate | 0.250 | 0.250 | 0.000 |
| avg_win_php | 2.213 | 1.671 | n/a |
| avg_loss_php | -1.228 | -1.774 | -50.368 |
| expectancy_php | -0.368 | -0.912 | -50.368 |
| expectancy_r | -0.185 | -0.460 | -25.442 |
| ci95_low_r | -0.686 | -0.961 | -25.931 |
| ci95_high_r | 0.317 | 0.041 | -24.952 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.601 | 0.314 | 0.000 |
| total_php | -4.415 | -10.948 | -604.415 |
| max_dd_php | 6.786 | 10.948 | 604.415 |
| max_dd_r | 3.420 | 5.515 | 305.299 |
| pct_positive_days | 0.200 | 0.200 | 0.000 |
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
| 2026-12-31 | -2.118 | 489.052 |

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 12 | 0.250 | -0.185 | -0.460 | -10.948 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 0.637 | 0.363 | 0.713 |
| SIGNAL | 4 | 0.000 | -0.607 | -0.881 | -6.955 |
| STOP | 1 | 0.000 | -1.113 | -1.389 | -2.759 |
| TIME | 4 | 0.000 | -0.510 | -0.784 | -6.248 |
| TP | 1 | 1.000 | 1.887 | 1.611 | 3.196 |
| TRAIL | 1 | 1.000 | 0.838 | 0.563 | 1.105 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 9 | 0.222 | -0.171 | -0.446 | -7.944 |
| 10 | 2 | 0.500 | -0.189 | -0.464 | -1.864 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 5 | 0.200 | -0.532 | -0.807 | -8.004 |
| 8 | 7 | 0.286 | 0.063 | -0.212 | -2.944 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1509 | -1.048 | -2.657 | -5.732 |
| 4-6 | 840 | 0.208 | 0.533 | 1.138 |
| 7-10 | 807 | 0.270 | 0.848 | 3.058 |
| S>=7 but gate failed | 807 | 0.270 | 0.848 | 3.058 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | 16.096 | 23.801 | 12.657 |
| 4-6 | 1227 | 0.652 | 1.949 | 3.238 |
| 7-10 | 1788 | 1.246 | 2.517 | 5.561 |
| S>=6 but gate failed | 2065 | 0.896 | 1.945 | 3.747 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1420 | -0.943 | -2.302 | -5.319 |
| 4-6 | 753 | -0.374 | -0.483 | 0.132 |
| 7-10 | 646 | 0.960 | 1.786 | 3.204 |
| S>=6 but gate failed | 847 | -0.235 | -0.385 | -0.298 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 4 | -7.504 | -2.723 | 9.235 |
| 4-6 | 239 | 0.402 | -0.107 | -2.051 |
| 7-10 | 371 | 1.465 | 2.352 | 4.923 |
| S>=6 but gate failed | 396 | 1.172 | 2.296 | 5.229 |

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
| 2026-12-31 | SPY | -0.715 | 0.000 | 2.523 | 0.000 | n/a |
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
| 2026-12-31 | GC=F | 0.738 | 0.000 | 0.000 | n/a | n/a |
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
| 2026-12-31 | XAU | 0.867 | n/a | n/a | -1.917 | -2.118 |
