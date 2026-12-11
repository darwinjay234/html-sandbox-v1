# SPY / gold paper signal report

Generated 2026-12-11 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 23 | 23 | 7 |
| trades per symbol-day | 0.000 | 0.852 | 0.852 | 0.259 |
| win rate | n/a | 0.304 | 0.000 | 0.143 |
| exp R | n/a | -0.253 | -36.398 | -1.229 |
| 95% CI low R | n/a | -0.668 | -40.339 | -2.261 |
| 95% CI high R | n/a | 0.162 | -32.458 | -0.196 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -6.271 | -1,156.271 | -11.390 |
| max DD PHP | n/a | 12.263 | 1,156.271 | 11.390 |
| profit factor | n/a | 0.639 | 0.000 | 0.061 |
| % positive days | n/a | 0.222 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 10 | 0.300 | -0.363 | -5.231 | -505.231 |
| SHORT | 13 | 0.308 | -0.168 | -1.039 | -651.039 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 6 | 1 | 1.000 | 0.468 | 0.464 | -49.536 |
| 7 | 22 | 0.273 | -0.286 | -6.734 | -1,106.734 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 10 | 0.300 | -0.363 | -5.231 | -505.231 |
| True | 13 | 0.308 | -0.168 | -1.039 | -651.039 |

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
| n | 23 | 23 | 23 |
| win_rate | 0.304 | 0.304 | 0.000 |
| avg_win_php | 1.588 | 1.588 | n/a |
| avg_loss_php | -1.087 | -1.087 | -50.273 |
| expectancy_php | -0.273 | -0.273 | -50.273 |
| expectancy_r | -0.253 | -0.253 | -36.398 |
| ci95_low_r | -0.668 | -0.668 | -40.339 |
| ci95_high_r | 0.162 | 0.162 | -32.458 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.639 | 0.639 | 0.000 |
| total_php | -6.271 | -6.271 | -1,156.271 |
| max_dd_php | 12.263 | 12.263 | 1,156.271 |
| max_dd_r | 7.942 | 7.942 | 837.159 |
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

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 12 | 0.250 | -0.218 | -0.218 | -4.745 |
| SPY | 11 | 0.364 | -0.291 | -0.291 | -1.526 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 10 | 0.000 | -1.129 | -1.129 | -15.614 |
| TIME | 1 | 0.000 | -0.678 | -0.678 | -0.751 |
| TP | 3 | 1.000 | 1.859 | 1.859 | 9.480 |
| TRAIL | 9 | 0.444 | 0.063 | 0.063 | 0.614 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 8 | 0.250 | -0.253 | -0.253 | -3.917 |
| 10 | 9 | 0.333 | -0.008 | -0.008 | 2.447 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |
| 12 | 2 | 0.500 | -0.443 | -0.443 | -1.223 |
| 14 | 2 | 0.500 | -0.316 | -0.316 | -0.905 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 4 | 0.000 | -0.900 | -0.900 | -4.656 |
| 8 | 13 | 0.538 | 0.165 | 0.165 | 4.869 |
| 9 | 5 | 0.000 | -0.855 | -0.855 | -6.260 |
| 10 | 1 | 0.000 | -0.085 | -0.085 | -0.224 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 7 | 7 | 7 |
| win_rate | 0.571 | 0.143 | 0.000 |
| avg_win_php | 1.123 | 0.740 | n/a |
| avg_loss_php | -1.819 | -2.022 | -50.138 |
| expectancy_php | -0.138 | -1.627 | -50.138 |
| expectancy_r | -0.061 | -1.229 | -39.282 |
| ci95_low_r | -1.131 | -2.261 | -46.844 |
| ci95_high_r | 1.009 | -0.196 | -31.719 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.823 | 0.061 | 0.000 |
| total_php | -0.963 | -11.390 | -350.963 |
| max_dd_php | 3.138 | 11.390 | 350.963 |
| max_dd_r | 2.649 | 8.601 | 274.973 |
| pct_positive_days | 0.667 | 0.000 | 0.000 |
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

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 2 | 0.000 | -0.341 | -1.444 | -3.499 |
| XAU | 5 | 0.200 | 0.051 | -1.143 | -7.891 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 3 | 0.000 | -1.430 | -2.633 | -9.925 |
| TP | 2 | 0.500 | 1.563 | 0.061 | 0.119 |
| TRAIL | 2 | 0.000 | 0.369 | -0.412 | -1.585 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 4 | 0.250 | 0.397 | -0.795 | -4.762 |
| 10 | 2 | 0.000 | -0.452 | -1.488 | -3.886 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 2 | 0.000 | -0.513 | -1.457 | -3.956 |
| 8 | 3 | 0.000 | -0.181 | -1.330 | -5.431 |
| 9 | 2 | 0.500 | 0.571 | -0.848 | -2.003 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 5 |
| legs live / model | 10 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.488 |
| quotes logged | 2572 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -57.116 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 664 | -0.310 | -2.072 | -6.183 |
| 4-6 | 373 | -0.071 | 0.297 | 1.660 |
| 7-10 | 361 | -2.063 | -4.015 | -3.651 |
| S>=7 but gate failed | 361 | -2.063 | -4.015 | -3.651 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 508 | -0.159 | 1.629 | 2.951 |
| 7-10 | 750 | 0.358 | 0.596 | 3.515 |
| S>=6 but gate failed | 895 | 0.174 | 0.388 | 2.680 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 558 | -0.185 | -1.863 | -6.031 |
| 4-6 | 279 | -1.841 | -2.438 | -0.661 |
| 7-10 | 204 | -0.678 | -2.672 | -5.914 |
| S>=6 but gate failed | 295 | -2.512 | -4.784 | -6.856 |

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
| 2026-12-11 | SPY | 0.360 | 0.000 | -0.773 | -0.757 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-08 | GC=F | 0.084 | 0.000 | 0.171 | n/a |
| 2026-12-09 | GC=F | -0.032 | 0.000 | -0.224 | n/a |
| 2026-12-10 | GC=F | -1.914 | 0.000 | -0.224 | n/a |
| 2026-12-11 | GC=F | -0.104 | 0.000 | -1.240 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
| 2026-12-08 | XAU | 0.015 | n/a | n/a | -0.620 |
| 2026-12-09 | XAU | -0.030 | n/a | n/a | -2.389 |
| 2026-12-10 | XAU | -1.969 | n/a | n/a | 0.000 |
| 2026-12-11 | XAU | -0.111 | n/a | n/a | 0.000 |
