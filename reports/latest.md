# SPY / gold paper signal report

Generated 2026-12-10 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 19 | 19 | 6 |
| trades per symbol-day | 0.000 | 0.792 | 0.792 | 0.250 |
| win rate | n/a | 0.263 | 0.000 | 0.167 |
| exp R | n/a | -0.218 | -36.087 | -1.360 |
| 95% CI low R | n/a | -0.696 | -40.565 | -2.543 |
| 95% CI high R | n/a | 0.260 | -31.610 | -0.176 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -4.546 | -954.546 | -10.633 |
| max DD PHP | n/a | 12.263 | 954.546 | 10.633 |
| profit factor | n/a | 0.689 | 0.000 | 0.065 |
| % positive days | n/a | 0.250 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| SHORT | 11 | 0.273 | -0.106 | -0.087 | -550.087 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.468 | 0.464 | -49.536 |
| 7 | 18 | 0.222 | -0.256 | -5.009 | -905.009 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| True | 11 | 0.273 | -0.106 | -0.087 | -550.087 |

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
| n | 19 | 19 | 19 |
| win_rate | 0.263 | 0.263 | 0.000 |
| avg_win_php | 2.018 | 2.018 | n/a |
| avg_loss_php | -1.045 | -1.045 | -50.239 |
| expectancy_php | -0.239 | -0.239 | -50.239 |
| expectancy_r | -0.218 | -0.218 | -36.087 |
| ci95_low_r | -0.696 | -0.696 | -40.565 |
| ci95_high_r | 0.260 | 0.260 | -31.610 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.689 | 0.689 | 0.000 |
| total_php | -4.546 | -4.546 | -954.546 |
| max_dd_php | 12.263 | 12.263 | 954.546 |
| max_dd_r | 7.942 | 7.942 | 685.656 |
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
| 2026-12-10 | 4.723 | 995.454 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 11 | 0.273 | -0.127 | -0.127 | -3.505 |
| SPY | 8 | 0.250 | -0.343 | -0.343 | -1.040 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 8 | 0.000 | -1.122 | -1.122 | -12.864 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 3 | 1.000 | 1.859 | 1.859 | 9.480 |
| TRAIL | 7 | 0.286 | -0.009 | -0.009 | -0.411 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 7 | 0.286 | -0.114 | -0.114 | -2.677 |
| 10 | 8 | 0.250 | -0.063 | -0.063 | 1.709 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.794 | -0.794 | -3.417 |
| 8 | 10 | 0.500 | 0.260 | 0.260 | 5.354 |
| 9 | 5 | 0.000 | -0.855 | -0.855 | -6.260 |
| 10 | 1 | 0.000 | -0.085 | -0.085 | -0.224 |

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
| quotes logged | 2252 |
| median spread (bp) | 19.995 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -57.693 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 580 | -0.156 | -2.461 | -6.789 |
| 4-6 | 340 | -0.280 | 0.001 | 1.681 |
| 7-10 | 312 | -2.391 | -4.478 | -4.557 |
| S>=7 but gate failed | 312 | -2.391 | -4.478 | -4.557 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 456 | -0.103 | 2.145 | 4.228 |
| 7-10 | 636 | 0.117 | 0.547 | 3.284 |
| S>=6 but gate failed | 772 | -0.079 | 0.712 | 3.832 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 475 | -0.003 | -2.299 | -6.694 |
| 4-6 | 240 | -2.547 | -3.186 | -1.254 |
| 7-10 | 160 | -0.687 | -3.357 | -7.791 |
| S>=6 but gate failed | 244 | -2.561 | -4.911 | -6.910 |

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
| 2026-12-10 | SPY | -1.652 | 0.000 | 4.947 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a |
| 2026-12-10 | GC=F | -1.904 | 0.000 | -0.224 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 |
