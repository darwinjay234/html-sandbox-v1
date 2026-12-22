# SPY / gold paper signal report

Generated 2026-12-22 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 42 | 42 | 16 | 5 |
| trades per symbol-day | 0.000 | 0.875 | 0.875 | 0.333 | 0.104 |
| win rate | n/a | 0.333 | 0.000 | 0.188 | 0.200 |
| exp R | n/a | -0.146 | -39.547 | -1.238 | -0.300 |
| 95% CI low R | n/a | -0.468 | -42.248 | -1.847 | -1.271 |
| 95% CI high R | n/a | 0.176 | -36.847 | -0.629 | 0.672 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -7.102 | -2,107.102 | -23.400 | -3.007 |
| max DD PHP | n/a | 12.263 | 2,107.102 | 23.400 | 3.626 |
| profit factor | n/a | 0.745 | 0.000 | 0.058 | 0.515 |
| % positive days | n/a | 0.250 | 0.000 | 0.000 | 0.250 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 17 | 0.412 | -0.091 | -3.285 | -853.285 |
| SHORT | 25 | 0.280 | -0.183 | -3.818 | -1,253.818 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 5 | 0.400 | -0.286 | -1.871 | -251.871 |
| 7 | 37 | 0.324 | -0.127 | -5.231 | -1,855.231 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 17 | 0.412 | -0.091 | -3.285 | -853.285 |
| True | 25 | 0.280 | -0.183 | -3.818 | -1,253.818 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 2 | 0.500 | 0.160 | 0.619 | -98.285 |
| SHORT | 3 | 0.000 | -0.606 | -3.626 | -151.980 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 5 | 0.200 | -0.300 | -3.007 | -250.265 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 2 | 0.500 | 0.160 | 0.619 | -98.285 |
| True | 3 | 0.000 | -0.606 | -3.626 | -151.980 |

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
| n | 42 | 42 | 42 |
| win_rate | 0.333 | 0.333 | 0.000 |
| avg_win_php | 1.480 | 1.480 | n/a |
| avg_loss_php | -0.994 | -0.994 | -50.169 |
| expectancy_php | -0.169 | -0.169 | -50.169 |
| expectancy_r | -0.146 | -0.146 | -39.547 |
| ci95_low_r | -0.468 | -0.468 | -42.248 |
| ci95_high_r | 0.176 | 0.176 | -36.847 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.745 | 0.745 | 0.000 |
| total_php | -7.102 | -7.102 | -2,107.102 |
| max_dd_php | 12.263 | 12.263 | 2,107.102 |
| max_dd_r | 8.005 | 8.005 | 1,660.994 |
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
| 2026-12-17 | 0.447 | 994.920 |
| 2026-12-18 | -0.306 | 994.614 |
| 2026-12-21 | -1.356 | 993.258 |
| 2026-12-22 | -0.360 | 992.898 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 20 | 0.200 | -0.313 | -0.313 | -9.702 |
| SPY | 22 | 0.455 | 0.006 | 0.006 | 2.599 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SIGNAL | 1 | 0.000 | -0.601 | -0.601 | -0.605 |
| STOP | 16 | 0.000 | -1.140 | -1.140 | -23.879 |
| TIME | 4 | 0.000 | -0.373 | -0.373 | -1.883 |
| TP | 7 | 1.000 | 1.863 | 1.863 | 17.959 |
| TRAIL | 14 | 0.500 | 0.082 | 0.082 | 1.306 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 14 | 0.214 | -0.239 | -0.239 | -5.742 |
| 10 | 13 | 0.385 | 0.037 | 0.037 | 2.777 |
| 11 | 7 | 0.143 | -0.475 | -0.475 | -4.020 |
| 12 | 5 | 0.600 | 0.080 | 0.080 | 0.492 |
| 14 | 3 | 0.667 | -0.112 | -0.112 | -0.610 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.511 | 0.511 | 0.514 |
| 7 | 12 | 0.167 | -0.514 | -0.514 | -7.807 |
| 8 | 18 | 0.500 | 0.183 | 0.183 | 6.005 |
| 9 | 9 | 0.111 | -0.620 | -0.620 | -7.698 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 16 | 16 | 16 |
| win_rate | 0.500 | 0.188 | 0.000 |
| avg_win_php | 1.236 | 0.477 | n/a |
| avg_loss_php | -1.203 | -1.910 | -49.983 |
| expectancy_php | 0.017 | -1.463 | -49.983 |
| expectancy_r | 0.056 | -1.238 | -43.755 |
| ci95_low_r | -0.568 | -1.847 | -48.113 |
| ci95_high_r | 0.680 | -0.629 | -39.397 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 1.028 | 0.058 | 0.000 |
| total_php | 0.268 | -23.400 | -799.732 |
| max_dd_php | 3.336 | 23.400 | 799.732 |
| max_dd_r | 2.970 | 19.812 | 700.078 |
| pct_positive_days | 0.583 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 6 | 0.167 | 0.080 | -1.171 | -8.050 |
| XAU | 10 | 0.200 | 0.042 | -1.279 | -15.350 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 2 | 0.000 | -0.634 | -2.133 | -4.157 |
| STOP | 5 | 0.000 | -1.360 | -2.628 | -15.636 |
| TIME | 1 | 0.000 | -0.114 | -1.117 | -1.656 |
| TP | 5 | 0.600 | 1.567 | 0.105 | 0.612 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 5 | 0.200 | 0.577 | -0.677 | -4.962 |
| 10 | 3 | 0.333 | 0.329 | -0.795 | -3.212 |
| 11 | 2 | 0.000 | -0.613 | -1.781 | -4.398 |
| 12 | 5 | 0.200 | -0.072 | -1.572 | -7.707 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 0.000 | 0.511 | -0.989 | -0.978 |
| 7 | 6 | 0.167 | -0.452 | -1.723 | -11.788 |
| 8 | 6 | 0.167 | 0.346 | -0.946 | -6.975 |
| 9 | 3 | 0.333 | 0.342 | -0.937 | -3.659 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 10 |
| legs live / model | 20 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.475 |
| quotes logged | 4810 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -46.039 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 5 | 5 | 5 |
| win_rate | 0.200 | 0.200 | 0.000 |
| avg_win_php | 3.744 | 3.196 | n/a |
| avg_loss_php | -1.002 | -1.551 | -50.053 |
| expectancy_php | -0.053 | -0.601 | -50.053 |
| expectancy_r | -0.024 | -0.300 | -25.115 |
| ci95_low_r | -0.996 | -1.271 | -26.034 |
| ci95_high_r | 0.948 | 0.672 | -24.195 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.934 | 0.515 | 0.000 |
| total_php | -0.265 | -3.007 | -250.265 |
| max_dd_php | 2.029 | 3.626 | 250.265 |
| max_dd_r | 1.016 | 1.818 | 125.574 |
| pct_positive_days | 0.250 | 0.250 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Bybit: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-17 | -1.140 | 498.860 |
| 2026-12-18 | -1.280 | 497.580 |
| 2026-12-21 | -1.206 | 496.374 |
| 2026-12-22 | 0.619 | 496.993 |

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 5 | 0.200 | -0.024 | -0.300 | -3.007 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SIGNAL | 1 | 0.000 | -0.331 | -0.606 | -1.206 |
| TIME | 3 | 0.000 | -0.559 | -0.834 | -4.997 |
| TP | 1 | 1.000 | 1.887 | 1.611 | 3.196 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 3 | 0.333 | 0.396 | 0.121 | 0.710 |
| 10 | 1 | 0.000 | -1.016 | -1.290 | -2.577 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | -1.016 | -1.290 | -2.577 |
| 8 | 4 | 0.250 | 0.223 | -0.052 | -0.430 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1114 | -0.951 | -2.508 | -5.385 |
| 4-6 | 630 | 0.374 | 0.805 | 2.238 |
| 7-10 | 608 | -0.130 | 0.323 | 2.816 |
| S>=7 but gate failed | 608 | -0.130 | 0.323 | 2.816 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | 16.096 | 23.801 | 12.657 |
| 4-6 | 873 | 0.810 | 2.430 | 3.902 |
| 7-10 | 1338 | 1.089 | 2.274 | 5.298 |
| S>=6 but gate failed | 1591 | 1.001 | 2.083 | 4.188 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1006 | -0.901 | -2.494 | -5.352 |
| 4-6 | 544 | -0.371 | -0.057 | 1.538 |
| 7-10 | 445 | 0.953 | 2.022 | 3.517 |
| S>=6 but gate failed | 611 | -0.664 | -0.681 | 0.195 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | -2.645 | -3.155 | 3.797 |
| 4-6 | 90 | 1.976 | 2.400 | 1.176 |
| 7-10 | 157 | 1.664 | 4.653 | 6.433 |
| S>=6 but gate failed | 152 | 2.386 | 6.921 | 11.403 |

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
| 2026-12-22 | SPY | -0.084 | 0.000 | -0.605 | 0.000 | n/a |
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
