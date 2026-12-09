# SPY / gold paper signal report

Generated 2026-12-09 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 17 | 17 | 6 |
| trades per symbol-day | 0.000 | 0.810 | 0.810 | 0.286 |
| win rate | n/a | 0.235 | 0.000 | 0.167 |
| exp R | n/a | -0.353 | -38.158 | -1.360 |
| 95% CI low R | n/a | -0.818 | -42.084 | -2.543 |
| 95% CI high R | n/a | 0.112 | -34.231 | -0.176 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -9.269 | -859.269 | -10.633 |
| max DD PHP | n/a | 12.040 | 859.269 | 10.633 |
| profit factor | n/a | 0.357 | 0.000 | 0.065 |
| % positive days | n/a | 0.143 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| SHORT | 9 | 0.222 | -0.337 | -4.810 | -454.810 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.468 | 0.464 | -49.536 |
| 7 | 16 | 0.188 | -0.405 | -9.732 | -809.732 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| True | 9 | 0.222 | -0.337 | -4.810 | -454.810 |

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
| n | 17 | 17 | 17 |
| win_rate | 0.235 | 0.235 | 0.000 |
| avg_win_php | 1.286 | 1.286 | n/a |
| avg_loss_php | -1.109 | -1.109 | -50.545 |
| expectancy_php | -0.545 | -0.545 | -50.545 |
| expectancy_r | -0.353 | -0.353 | -38.158 |
| ci95_low_r | -0.818 | -0.818 | -42.084 |
| ci95_high_r | 0.112 | 0.112 | -34.231 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.357 | 0.357 | 0.000 |
| total_php | -9.269 | -9.269 | -859.269 |
| max_dd_php | 12.040 | 12.040 | 859.269 |
| max_dd_r | 7.857 | 7.857 | 648.679 |
| pct_positive_days | 0.143 | 0.143 | 0.000 |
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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 10 | 0.300 | -0.131 | -0.131 | -3.282 |
| SPY | 7 | 0.143 | -0.671 | -0.671 | -5.987 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 8 | 0.000 | -1.122 | -1.122 | -12.864 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 2 | 1.000 | 1.812 | 1.812 | 4.534 |
| TRAIL | 6 | 0.333 | 0.004 | 0.004 | -0.187 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 6 | 0.333 | -0.119 | -0.119 | -2.454 |
| 10 | 7 | 0.143 | -0.350 | -0.350 | -3.237 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.794 | -0.794 | -3.417 |
| 8 | 9 | 0.444 | 0.072 | 0.072 | 0.407 |
| 9 | 5 | 0.000 | -0.855 | -0.855 | -6.260 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 6 | 6 | 6 |
| win_rate | 0.500 | 0.167 | 0.000 |
| avg_win_php | 1.253 | 0.740 | n/a |
| avg_loss_php | -1.819 | -2.274 | -50.283 |
| expectancy_php | -0.283 | -1.772 | -50.283 |
| expectancy_r | -0.143 | -1.360 | -41.021 |
| ci95_low_r | -1.394 | -2.543 | -49.009 |
| ci95_high_r | 1.109 | -0.176 | -33.032 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.689 | 0.065 | 0.000 |
| total_php | -1.697 | -10.633 | -301.697 |
| max_dd_php | 3.138 | 10.633 | 301.697 |
| max_dd_r | 2.649 | 8.157 | 246.123 |
| pct_positive_days | 0.600 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |
| 2026-12-04 | -0.828 | 996.430 |
| 2026-12-07 | -4.054 | 992.376 |
| 2026-12-08 | -0.620 | 991.756 |
| 2026-12-09 | -2.389 | 989.367 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| XAU | 5 | 0.200 | 0.051 | -1.143 | -7.891 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 3 | 0.000 | -1.430 | -2.633 | -9.925 |
| TP | 2 | 0.500 | 1.563 | 0.061 | 0.119 |
| TRAIL | 1 | 0.000 | 0.308 | -0.381 | -0.828 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 1 | 0.000 | -1.334 | -2.533 | -3.129 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 2 | 0.000 | -0.513 | -1.457 | -3.956 |
| 8 | 2 | 0.000 | -0.486 | -1.774 | -4.674 |
| 9 | 2 | 0.500 | 0.571 | -0.848 | -2.003 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 5 |
| legs live / model | 10 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.488 |
| quotes logged | 1932 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -62.969 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 484 | 1.448 | 0.582 | -1.300 |
| 4-6 | 328 | 0.738 | 1.215 | 4.176 |
| 7-10 | 306 | -1.837 | -2.852 | -1.962 |
| S>=7 but gate failed | 306 | -1.837 | -2.852 | -1.962 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 436 | 0.011 | 1.978 | 4.322 |
| 7-10 | 542 | -0.765 | -1.219 | 0.185 |
| S>=6 but gate failed | 709 | -0.161 | 0.485 | 3.219 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 377 | 2.006 | 1.515 | 0.107 |
| 4-6 | 233 | -1.699 | -2.011 | 1.697 |
| 7-10 | 151 | 1.295 | 0.629 | -1.833 |
| S>=6 but gate failed | 234 | -1.153 | -2.381 | -2.291 |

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
| 2026-12-09 | SPY | 0.334 | 0.000 | -0.905 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
