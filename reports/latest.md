# SPY / gold paper signal report

Generated 2026-12-10 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 20 | 20 | 6 |
| trades per symbol-day | 0.000 | 0.833 | 0.833 | 0.250 |
| win rate | n/a | 0.300 | 0.000 | 0.167 |
| exp R | n/a | -0.197 | -36.042 | -1.360 |
| 95% CI low R | n/a | -0.652 | -40.291 | -2.543 |
| 95% CI high R | n/a | 0.259 | -31.794 | -0.176 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -4.258 | -1,004.258 | -10.633 |
| max DD PHP | n/a | 12.263 | 1,004.258 | 10.633 |
| profit factor | n/a | 0.709 | 0.000 | 0.065 |
| % positive days | n/a | 0.250 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| SHORT | 12 | 0.333 | -0.081 | 0.200 | -599.800 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.468 | 0.464 | -49.536 |
| 7 | 19 | 0.263 | -0.232 | -4.722 | -954.722 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 8 | 0.250 | -0.371 | -4.458 | -404.458 |
| True | 12 | 0.333 | -0.081 | 0.200 | -599.800 |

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
| n | 20 | 20 | 20 |
| win_rate | 0.300 | 0.300 | 0.000 |
| avg_win_php | 1.730 | 1.730 | n/a |
| avg_loss_php | -1.045 | -1.045 | -50.213 |
| expectancy_php | -0.213 | -0.213 | -50.213 |
| expectancy_r | -0.197 | -0.197 | -36.042 |
| ci95_low_r | -0.652 | -0.652 | -40.291 |
| ci95_high_r | 0.259 | 0.259 | -31.794 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.709 | 0.709 | 0.000 |
| total_php | -4.258 | -4.258 | -1,004.258 |
| max_dd_php | 12.263 | 12.263 | 1,004.258 |
| max_dd_r | 7.942 | 7.942 | 720.850 |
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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 11 | 0.273 | -0.127 | -0.127 | -3.505 |
| SPY | 9 | 0.333 | -0.282 | -0.282 | -0.753 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 8 | 0.000 | -1.122 | -1.122 | -12.864 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 3 | 1.000 | 1.859 | 1.859 | 9.480 |
| TRAIL | 8 | 0.375 | 0.018 | 0.018 | -0.123 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 7 | 0.286 | -0.114 | -0.114 | -2.677 |
| 10 | 8 | 0.250 | -0.063 | -0.063 | 1.709 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |
| 12 | 1 | 1.000 | 0.204 | 0.204 | 0.288 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.794 | -0.794 | -3.417 |
| 8 | 11 | 0.545 | 0.255 | 0.255 | 5.642 |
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
| 0-3 | 606 | -0.258 | -2.466 | -6.959 |
| 4-6 | 340 | -0.292 | -0.015 | 1.671 |
| 7-10 | 312 | -2.391 | -4.477 | -4.557 |
| S>=7 but gate failed | 312 | -2.391 | -4.477 | -4.557 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 462 | 0.062 | 2.153 | 4.317 |
| 7-10 | 656 | 0.096 | 0.610 | 3.531 |
| S>=6 but gate failed | 790 | 0.053 | 0.822 | 3.966 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 501 | -0.140 | -2.320 | -6.915 |
| 4-6 | 240 | -2.546 | -3.186 | -1.254 |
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
| 2026-12-10 | SPY | -2.285 | 0.000 | 5.234 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a |
| 2026-12-10 | GC=F | -1.914 | 0.000 | -0.224 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 |
