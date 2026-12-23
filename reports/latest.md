# SPY / gold paper signal report

Generated 2026-12-23 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 44 | 44 | 18 | 6 |
| trades per symbol-day | 0.000 | 0.863 | 0.863 | 0.353 | 0.118 |
| win rate | n/a | 0.341 | 0.000 | 0.167 | 0.167 |
| exp R | n/a | -0.142 | -40.017 | -1.312 | -0.481 |
| 95% CI low R | n/a | -0.457 | -42.674 | -1.912 | -1.351 |
| 95% CI high R | n/a | 0.174 | -37.361 | -0.713 | 0.388 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -7.196 | -2,207.196 | -27.092 | -5.766 |
| max DD PHP | n/a | 12.263 | 2,207.196 | 27.092 | 5.766 |
| profit factor | n/a | 0.752 | 0.000 | 0.050 | 0.357 |
| % positive days | n/a | 0.235 | 0.000 | 0.000 | 0.200 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 18 | 0.444 | -0.024 | -2.156 | -902.156 |
| SHORT | 26 | 0.269 | -0.223 | -5.040 | -1,305.040 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 6 | 0.500 | -0.051 | -0.743 | -300.743 |
| 7 | 38 | 0.316 | -0.156 | -6.453 | -1,906.453 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 18 | 0.444 | -0.024 | -2.156 | -902.156 |
| True | 26 | 0.269 | -0.223 | -5.040 | -1,305.040 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 2 | 0.500 | 0.160 | 0.619 | -98.285 |
| SHORT | 4 | 0.000 | -0.802 | -6.385 | -204.191 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 6 | 0.167 | -0.481 | -5.766 | -302.476 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 2 | 0.500 | 0.160 | 0.619 | -98.285 |
| True | 4 | 0.000 | -0.802 | -6.385 | -204.191 |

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
| n | 44 | 44 | 44 |
| win_rate | 0.341 | 0.341 | 0.000 |
| avg_win_php | 1.457 | 1.457 | n/a |
| avg_loss_php | -1.002 | -1.002 | -50.164 |
| expectancy_php | -0.164 | -0.164 | -50.164 |
| expectancy_r | -0.142 | -0.142 | -40.017 |
| ci95_low_r | -0.457 | -0.457 | -42.674 |
| ci95_high_r | 0.174 | 0.174 | -37.361 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.752 | 0.752 | 0.000 |
| total_php | -7.196 | -7.196 | -2,207.196 |
| max_dd_php | 12.263 | 12.263 | 2,207.196 |
| max_dd_r | 9.204 | 9.204 | 1,760.765 |
| pct_positive_days | 0.235 | 0.235 | 0.000 |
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
| 2026-12-23 | -0.094 | 992.804 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 21 | 0.190 | -0.357 | -0.357 | -10.924 |
| SPY | 23 | 0.478 | 0.055 | 0.055 | 3.728 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 1.123 | 1.123 | 1.129 |
| SIGNAL | 1 | 0.000 | -0.601 | -0.601 | -0.605 |
| STOP | 17 | 0.000 | -1.144 | -1.144 | -25.102 |
| TIME | 4 | 0.000 | -0.373 | -0.373 | -1.883 |
| TP | 7 | 1.000 | 1.863 | 1.863 | 17.959 |
| TRAIL | 14 | 0.500 | 0.082 | 0.082 | 1.306 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 15 | 0.200 | -0.304 | -0.304 | -6.964 |
| 10 | 13 | 0.385 | 0.037 | 0.037 | 2.777 |
| 11 | 7 | 0.143 | -0.475 | -0.475 | -4.020 |
| 12 | 6 | 0.667 | 0.254 | 0.254 | 1.620 |
| 14 | 3 | 0.667 | -0.112 | -0.112 | -0.610 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.511 | 0.511 | 0.514 |
| 7 | 13 | 0.231 | -0.388 | -0.388 | -6.678 |
| 8 | 19 | 0.474 | 0.109 | 0.109 | 4.783 |
| 9 | 9 | 0.111 | -0.620 | -0.620 | -7.698 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 18 | 18 | 18 |
| win_rate | 0.500 | 0.167 | 0.000 |
| avg_win_php | 1.221 | 0.477 | n/a |
| avg_loss_php | -1.277 | -1.902 | -50.028 |
| expectancy_php | -0.028 | -1.505 | -50.028 |
| expectancy_r | 0.005 | -1.312 | -44.636 |
| ci95_low_r | -0.602 | -1.912 | -48.684 |
| ci95_high_r | 0.612 | -0.713 | -40.587 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.956 | 0.050 | 0.000 |
| total_php | -0.500 | -27.092 | -900.500 |
| max_dd_php | 3.336 | 27.092 | 900.500 |
| max_dd_r | 2.970 | 23.621 | 803.443 |
| pct_positive_days | 0.538 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 7 | 0.143 | 0.229 | -1.058 | -8.422 |
| XAU | 11 | 0.182 | -0.138 | -1.474 | -18.670 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 3 | 0.000 | -0.048 | -1.548 | -4.529 |
| STOP | 6 | 0.000 | -1.456 | -2.762 | -18.956 |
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
| 12 | 7 | 0.143 | -0.167 | -1.667 | -11.399 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 1 | 0.000 | 0.511 | -0.989 | -0.978 |
| 7 | 8 | 0.125 | -0.441 | -1.768 | -15.480 |
| 8 | 6 | 0.167 | 0.346 | -0.946 | -6.975 |
| 9 | 3 | 0.333 | 0.342 | -0.937 | -3.659 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 11 |
| legs live / model | 22 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.473 |
| quotes logged | 5130 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -46.171 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 6 | 6 | 6 |
| win_rate | 0.167 | 0.167 | 0.000 |
| avg_win_php | 3.744 | 3.196 | n/a |
| avg_loss_php | -1.244 | -1.792 | -50.413 |
| expectancy_php | -0.413 | -0.961 | -50.413 |
| expectancy_r | -0.206 | -0.481 | -25.309 |
| ci95_low_r | -1.076 | -1.351 | -26.150 |
| ci95_high_r | 0.664 | 0.388 | -24.467 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.602 | 0.357 | 0.000 |
| total_php | -2.476 | -5.766 | -302.476 |
| max_dd_php | 4.240 | 5.766 | 302.476 |
| max_dd_r | 2.129 | 2.887 | 151.852 |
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

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 6 | 0.167 | -0.206 | -0.481 | -5.766 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SIGNAL | 1 | 0.000 | -0.331 | -0.606 | -1.206 |
| STOP | 1 | 0.000 | -1.113 | -1.389 | -2.759 |
| TIME | 3 | 0.000 | -0.559 | -0.834 | -4.997 |
| TP | 1 | 1.000 | 1.887 | 1.611 | 3.196 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 4 | 0.250 | 0.019 | -0.257 | -2.049 |
| 10 | 1 | 0.000 | -1.016 | -1.290 | -2.577 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 2 | 0.000 | -1.064 | -1.339 | -5.336 |
| 8 | 4 | 0.250 | 0.223 | -0.052 | -0.430 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1154 | -0.917 | -2.356 | -4.766 |
| 4-6 | 681 | 0.464 | 0.916 | 2.662 |
| 7-10 | 683 | 0.130 | 0.827 | 3.590 |
| S>=7 but gate failed | 683 | 0.130 | 0.827 | 3.590 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | 16.096 | 23.801 | 12.657 |
| 4-6 | 936 | 0.706 | 2.250 | 3.533 |
| 7-10 | 1441 | 1.172 | 2.369 | 5.337 |
| S>=6 but gate failed | 1698 | 1.021 | 2.090 | 4.090 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1043 | -0.818 | -2.189 | -4.587 |
| 4-6 | 599 | -0.302 | -0.065 | 2.021 |
| 7-10 | 519 | 1.138 | 2.384 | 4.268 |
| S>=6 but gate failed | 676 | -0.317 | -0.063 | 1.265 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | -2.645 | -3.155 | 3.797 |
| 4-6 | 112 | 0.924 | 0.494 | -0.501 |
| 7-10 | 197 | 1.698 | 3.810 | 5.312 |
| S>=6 but gate failed | 206 | 2.520 | 6.119 | 9.078 |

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
