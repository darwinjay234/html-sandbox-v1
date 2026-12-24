# SPY / gold paper signal report

Generated 2026-12-24 18:16 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph vs Bybit (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net | Bybit net |
|---|---|---|---|---|---|
| N | 0 | 45 | 45 | 19 | 7 |
| trades per symbol-day | 0.000 | 0.833 | 0.833 | 0.352 | 0.130 |
| win rate | n/a | 0.333 | 0.000 | 0.158 | 0.143 |
| exp R | n/a | -0.147 | -40.240 | -1.343 | -0.504 |
| 95% CI low R | n/a | -0.456 | -42.873 | -1.913 | -1.240 |
| 95% CI high R | n/a | 0.162 | -37.606 | -0.773 | 0.232 |
| flag | n/a | not significant | significant | insufficient sample | insufficient sample |
| total PHP | n/a | -7.591 | -2,257.591 | -28.949 | -7.028 |
| max DD PHP | n/a | 12.263 | 2,257.591 | 28.949 | 7.028 |
| profit factor | n/a | 0.742 | 0.000 | 0.047 | 0.313 |
| % positive days | n/a | 0.222 | 0.000 | 0.000 | 0.167 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.
Bybit (XAU): model fills (instrument spread/slippage) + fee 0.055%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 19 | 0.421 | -0.043 | -2.551 | -952.551 |
| SHORT | 26 | 0.269 | -0.223 | -5.040 | -1,305.040 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 7 | 0.429 | -0.100 | -1.137 | -351.137 |
| 7 | 38 | 0.316 | -0.156 | -6.453 | -1,906.453 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 19 | 0.421 | -0.043 | -2.551 | -952.551 |
| True | 26 | 0.269 | -0.223 | -5.040 | -1,305.040 |

## Bybit: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 2 | 0.500 | 0.160 | 0.619 | -98.285 |
| SHORT | 5 | 0.000 | -0.769 | -7.647 | -254.910 |

## Bybit: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 7 | 0.143 | -0.504 | -7.028 | -353.195 |

## Bybit: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 2 | 0.500 | 0.160 | 0.619 | -98.285 |
| True | 5 | 0.000 | -0.769 | -7.647 | -254.910 |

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
| n | 45 | 45 | 45 |
| win_rate | 0.333 | 0.333 | 0.000 |
| avg_win_php | 1.457 | 1.457 | n/a |
| avg_loss_php | -0.981 | -0.981 | -50.169 |
| expectancy_php | -0.169 | -0.169 | -50.169 |
| expectancy_r | -0.147 | -0.147 | -40.240 |
| ci95_low_r | -0.456 | -0.456 | -42.873 |
| ci95_high_r | 0.162 | 0.162 | -37.606 |
| ci_flag | not significant | not significant | significant |
| profit_factor | 0.742 | 0.742 | 0.000 |
| total_php | -7.591 | -7.591 | -2,257.591 |
| max_dd_php | 12.263 | 12.263 | 2,257.591 |
| max_dd_r | 9.204 | 9.204 | 1,810.787 |
| pct_positive_days | 0.222 | 0.222 | 0.000 |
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
| 2026-12-24 | -0.395 | 992.409 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 21 | 0.190 | -0.357 | -0.357 | -10.924 |
| SPY | 24 | 0.458 | 0.036 | 0.036 | 3.333 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 1 | 1.000 | 1.123 | 1.123 | 1.129 |
| SIGNAL | 1 | 0.000 | -0.601 | -0.601 | -0.605 |
| STOP | 17 | 0.000 | -1.144 | -1.144 | -25.102 |
| TIME | 5 | 0.000 | -0.377 | -0.377 | -2.278 |
| TP | 7 | 1.000 | 1.863 | 1.863 | 17.959 |
| TRAIL | 14 | 0.500 | 0.082 | 0.082 | 1.306 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 15 | 0.200 | -0.304 | -0.304 | -6.964 |
| 10 | 13 | 0.385 | 0.037 | 0.037 | 2.777 |
| 11 | 8 | 0.125 | -0.465 | -0.465 | -4.415 |
| 12 | 6 | 0.667 | 0.254 | 0.254 | 1.620 |
| 14 | 3 | 0.667 | -0.112 | -0.112 | -0.610 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.500 | 0.060 | 0.060 | 0.119 |
| 7 | 13 | 0.231 | -0.388 | -0.388 | -6.678 |
| 8 | 19 | 0.474 | 0.109 | 0.109 | 4.783 |
| 9 | 9 | 0.111 | -0.620 | -0.620 | -7.698 |
| 10 | 2 | 0.500 | 0.902 | 0.902 | 1.883 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 19 | 19 | 19 |
| win_rate | 0.474 | 0.158 | 0.000 |
| avg_win_php | 1.221 | 0.477 | n/a |
| avg_loss_php | -1.188 | -1.899 | -50.047 |
| expectancy_php | -0.047 | -1.524 | -50.047 |
| expectancy_r | -0.016 | -1.343 | -44.988 |
| ci95_low_r | -0.592 | -1.913 | -48.879 |
| ci95_high_r | 0.560 | -0.773 | -41.097 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.925 | 0.047 | 0.000 |
| total_php | -0.885 | -28.949 | -950.885 |
| max_dd_php | 3.336 | 28.949 | 950.885 |
| max_dd_r | 2.970 | 25.512 | 854.768 |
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
| 2026-12-18 | -4.056 | 976.800 |
| 2026-12-22 | -0.200 | 976.600 |
| 2026-12-23 | -3.692 | 972.908 |
| 2026-12-24 | -1.857 | 971.051 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 8 | 0.125 | 0.152 | -1.162 | -10.279 |
| XAU | 11 | 0.182 | -0.138 | -1.474 | -18.670 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| EOD | 3 | 0.000 | -0.048 | -1.548 | -4.529 |
| STOP | 6 | 0.000 | -1.456 | -2.762 | -18.956 |
| TIME | 2 | 0.000 | -0.253 | -1.504 | -3.513 |
| TP | 5 | 0.600 | 1.567 | 0.105 | 0.612 |
| TRAIL | 3 | 0.000 | 0.416 | -0.604 | -2.563 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -1.384 | -2.620 | -3.121 |
| 9 | 5 | 0.200 | 0.577 | -0.677 | -4.962 |
| 10 | 3 | 0.333 | 0.329 | -0.795 | -3.212 |
| 11 | 3 | 0.000 | -0.539 | -1.818 | -6.255 |
| 12 | 7 | 0.143 | -0.167 | -1.667 | -11.399 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 6 | 2 | 0.000 | 0.060 | -1.440 | -2.834 |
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
| quotes logged | 5420 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -47.477 |

## Bybit: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 7 | 7 | 7 |
| win_rate | 0.143 | 0.143 | 0.000 |
| avg_win_php | 3.744 | 3.196 | n/a |
| avg_loss_php | -1.156 | -1.704 | -50.456 |
| expectancy_php | -0.456 | -1.004 | -50.456 |
| expectancy_r | -0.228 | -0.504 | -25.360 |
| ci95_low_r | -0.965 | -1.240 | -26.078 |
| ci95_high_r | 0.508 | 0.232 | -24.642 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.540 | 0.313 | 0.000 |
| total_php | -3.195 | -7.028 | -353.195 |
| max_dd_php | 4.959 | 7.028 | 353.195 |
| max_dd_r | 2.493 | 3.526 | 177.521 |
| pct_positive_days | 0.167 | 0.167 | 0.000 |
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

### Bybit: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| XAU | 7 | 0.143 | -0.228 | -0.504 | -7.028 |

### Bybit: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SIGNAL | 2 | 0.000 | -0.347 | -0.623 | -2.468 |
| STOP | 1 | 0.000 | -1.113 | -1.389 | -2.759 |
| TIME | 3 | 0.000 | -0.559 | -0.834 | -4.997 |
| TP | 1 | 1.000 | 1.887 | 1.611 | 3.196 |

### Bybit: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 8 | 1 | 0.000 | -0.295 | -0.570 | -1.140 |
| 9 | 5 | 0.200 | -0.058 | -0.333 | -3.312 |
| 10 | 1 | 0.000 | -1.016 | -1.290 | -2.577 |

### Bybit: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.831 | -1.106 | -6.598 |
| 8 | 4 | 0.250 | 0.223 | -0.052 | -0.430 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1182 | -0.932 | -2.336 | -4.730 |
| 4-6 | 714 | 0.575 | 1.072 | 2.593 |
| 7-10 | 706 | 0.107 | 0.699 | 3.280 |
| S>=7 but gate failed | 706 | 0.107 | 0.699 | 3.280 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1 | 16.096 | 23.801 | 12.657 |
| 4-6 | 987 | 0.752 | 2.194 | 3.510 |
| 7-10 | 1474 | 1.132 | 2.279 | 5.144 |
| S>=6 but gate failed | 1753 | 0.993 | 2.013 | 3.938 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 1083 | -0.785 | -2.032 | -4.325 |
| 4-6 | 632 | -0.219 | -0.074 | 1.844 |
| 7-10 | 544 | 0.903 | 1.887 | 3.546 |
| S>=6 but gate failed | 709 | -0.340 | -0.254 | 0.837 |

## Bybit: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 2 | -7.812 | -3.307 | 11.589 |
| 4-6 | 128 | 0.767 | 0.900 | -0.128 |
| 7-10 | 236 | 1.157 | 1.814 | 2.324 |
| S>=6 but gate failed | 246 | 1.896 | 4.305 | 6.272 |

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
| 2026-12-24 | SPY | 0.469 | 0.000 | -0.395 | -1.857 | n/a |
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
