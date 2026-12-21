# SPY / gold paper signal report

Generated 2026-12-21 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 39 | 39 | 15 | 3 |
| trades per symbol-day | 0.000 | 0.867 | 0.867 | 0.333 | 0.067 |
| win rate | n/a | 0.333 | 0.000 | 0.200 | 0.000 |
| exp R | n/a | -0.158 | -39.132 | -1.307 | -0.606 |
| 95% CI low R | n/a | -0.485 | -41.962 | -1.942 | -0.647 |
| 95% CI high R | n/a | 0.170 | -36.302 | -0.672 | -0.565 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -6.742 | -1,956.742 | -23.200 | -3.626 |
| max DD PHP | n/a | 12.263 | 1,956.742 | 23.200 | 3.626 |
| profit factor | n/a | 0.737 | 0.000 | 0.058 | 0.000 |
| % positive days | n/a | 0.267 | 0.000 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 15 | 0.400 | -0.145 | -3.529 | -753.529 |
| SHORT | 24 | 0.292 | -0.166 | -3.213 | -1,203.213 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 5 | 0.400 | -0.286 | -1.871 | -251.871 |
| 7 | 34 | 0.324 | -0.139 | -4.871 | -1,704.871 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 15 | 0.400 | -0.145 | -3.529 | -753.529 |
| True | 24 | 0.292 | -0.166 | -3.213 | -1,203.213 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| SHORT | 3 | 0.000 | -0.606 | -3.626 | -151.980 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.606 | -3.626 | -151.980 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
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
| n | 39 | 39 | 39 |
| win_rate | 0.333 | 0.333 | 0.000 |
| avg_win_php | 1.453 | 1.453 | n/a |
| avg_loss_php | -0.986 | -0.986 | -50.173 |
| expectancy_php | -0.173 | -0.173 | -50.173 |
| expectancy_r | -0.158 | -0.158 | -39.132 |
| ci95_low_r | -0.485 | -0.485 | -41.962 |
| ci95_high_r | 0.170 | 0.170 | -36.302 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.737 | 0.737 | 0.000 |
| total_php | -6.742 | -6.742 | -1,956.742 |
| max_dd_php | 12.263 | 12.263 | 1,956.742 |
| max_dd_r | 8.005 | 8.005 | 1,526.151 |
| pct_positive_days | 0.267 | 0.267 | 0.000 |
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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 18 | 0.167 | -0.383 | -0.383 | -9.947 |
| SPY | 21 | 0.476 | 0.035 | 0.035 | 3.205 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 15 | 0.000 | -1.138 | -1.138 | -22.290 |
| TIME | 4 | 0.000 | -0.373 | -0.373 | -1.883 |
| TP | 6 | 1.000 | 1.876 | 1.876 | 16.125 |
| TRAIL | 14 | 0.500 | 0.082 | 0.082 | 1.306 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 13 | 0.154 | -0.394 | -0.394 | -7.576 |
| 10 | 12 | 0.417 | 0.137 | 0.137 | 4.367 |
| 11 | 6 | 0.167 | -0.454 | -0.454 | -3.415 |
| 12 | 5 | 0.600 | 0.080 | 0.080 | 0.492 |
| 14 | 3 | 0.667 | -0.112 | -0.112 | -0.610 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.511 | 0.511 | 0.514 |
| 7 | 10 | 0.200 | -0.441 | -0.441 | -5.613 |
| 8 | 17 | 0.471 | 0.089 | 0.089 | 4.171 |
| 9 | 9 | 0.111 | -0.620 | -0.620 | -7.698 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 15 | 15 | 15 |
| win_rate | 0.467 | 0.200 | 0.000 |
| avg_win_php | 1.233 | 0.477 | n/a |
| avg_loss_php | -1.203 | -2.053 | -50.066 |
| expectancy_php | -0.066 | -1.547 | -50.066 |
| expectancy_r | -0.026 | -1.307 | -43.316 |
| ci95_low_r | -0.670 | -1.942 | -47.882 |
| ci95_high_r | 0.618 | -0.672 | -38.749 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.897 | 0.058 | 0.000 |
| total_php | -0.987 | -23.200 | -750.987 |
| max_dd_php | 3.336 | 23.200 | 750.987 |
| max_dd_r | 2.970 | 19.605 | 649.733 |
| pct_positive_days | 0.545 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 6 | 0.167 | 0.080 | -1.171 | -8.050 |
| XAU | 9 | 0.222 | -0.097 | -1.398 | -15.150 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 2 | 0.000 | -0.634 | -2.133 | -4.157 |
| STOP | 5 | 0.000 | -1.360 | -2.628 | -15.636 |
| TIME | 1 | 0.000 | -0.114 | -1.117 | -1.656 |
| TP | 4 | 0.750 | 1.635 | 0.183 | 0.812 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 3 | 0.333 | 0.329 | -0.795 | -3.212 |
| 11 | 2 | 0.000 | -0.613 | -1.781 | -4.398 |
| 12 | 5 | 0.200 | -0.072 | -1.572 | -7.707 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 0.000 | 0.511 | -0.989 | -0.978 |
| 7 | 6 | 0.167 | -0.452 | -1.723 | -11.788 |
| 8 | 5 | 0.200 | 0.156 | -1.093 | -6.775 |
| 9 | 3 | 0.333 | 0.342 | -0.937 | -3.659 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 9 |
| legs live / model | 18 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.477 |
| quotes logged | 4490 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -47.189 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 3 | 3 | 3 |
| win_rate | 0.000 | 0.000 | 0.000 |
| avg_win_php | n/a | n/a | n/a |
| avg_loss_php | -0.660 | -1.209 | -50.660 |
| expectancy_php | -0.660 | -1.209 | -50.660 |
| expectancy_r | -0.331 | -0.606 | -25.404 |
| ci95_low_r | -0.372 | -0.647 | -25.499 |
| ci95_high_r | -0.290 | -0.565 | -25.309 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.000 | 0.000 | 0.000 |
| total_php | -1.980 | -3.626 | -151.980 |
| max_dd_php | 1.980 | 3.626 | 151.980 |
| max_dd_r | 0.993 | 1.818 | 76.213 |
| pct_positive_days | 0.000 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Bybit: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-17 | -1.140 | 498.860 |
| 2026-12-18 | -1.280 | 497.580 |
| 2026-12-21 | -1.206 | 496.374 |

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 3 | 0.000 | -0.331 | -0.606 | -3.626 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SIGNAL | 1 | 0.000 | -0.331 | -0.606 | -1.206 |
| TIME | 2 | 0.000 | -0.331 | -0.606 | -2.420 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 2 | 0.000 | -0.349 | -0.624 | -2.486 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 3 | 0.000 | -0.331 | -0.606 | -3.626 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1044 | -1.024 | -2.750 | -5.935 |
| 4-6 | 600 | 0.299 | 0.800 | 2.417 |
| 7-10 | 568 | -0.273 | 0.087 | 2.946 |
| S>=7 but gate failed | 568 | -0.273 | 0.087 | 2.946 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 820 | 0.839 | 2.686 | 4.303 |
| 7-10 | 1252 | 1.057 | 2.264 | 5.685 |
| S>=6 but gate failed | 1489 | 0.973 | 2.197 | 4.658 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 939 | -0.963 | -2.697 | -5.760 |
| 4-6 | 509 | -0.526 | -0.245 | 1.383 |
| 7-10 | 407 | 0.819 | 1.853 | 3.781 |
| S>=6 but gate failed | 565 | -0.686 | -0.405 | 1.216 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | -2.645 | -3.155 | 3.797 |
| 4-6 | 63 | 1.041 | 0.506 | -1.691 |
| 7-10 | 122 | 1.925 | 5.111 | 6.464 |
| S>=6 but gate failed | 122 | 2.680 | 7.611 | 12.266 |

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
| 2026-12-21 | SPY | -0.083 | 0.000 | -1.135 | 0.000 | n/a |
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
| 2026-12-21 | GC=F | -0.634 | 0.000 | -0.221 | n/a | n/a |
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
