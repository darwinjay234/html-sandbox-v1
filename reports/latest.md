# SPY / gold paper signal report

Generated 2026-12-07 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 11 | 11 | 3 |
| trades per symbol-day | 0.000 | 0.733 | 0.733 | 0.200 |
| win rate | n/a | 0.182 | 0.000 | 0.000 |
| exp R | n/a | -0.462 | -34.064 | -1.915 |
| 95% CI low R | n/a | -1.011 | -37.964 | -3.443 |
| 95% CI high R | n/a | 0.087 | -30.165 | -0.387 |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -7.560 | -557.560 | -7.624 |
| max DD PHP | n/a | 10.331 | 557.560 | 7.624 |
| profit factor | n/a | 0.279 | 0.000 | 0.000 |
| % positive days | n/a | 0.200 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 5 | 0.200 | -0.671 | -4.405 | -254.405 |
| SHORT | 6 | 0.167 | -0.288 | -3.154 | -303.154 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 11 | 0.182 | -0.462 | -7.560 | -557.560 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 5 | 0.200 | -0.671 | -4.405 | -254.405 |
| True | 6 | 0.167 | -0.288 | -3.154 | -303.154 |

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
| n | 11 | 11 | 11 |
| win_rate | 0.182 | 0.182 | 0.000 |
| avg_win_php | 1.459 | 1.459 | n/a |
| avg_loss_php | -1.164 | -1.164 | -50.687 |
| expectancy_php | -0.687 | -0.687 | -50.687 |
| expectancy_r | -0.462 | -0.462 | -34.064 |
| ci95_low_r | -1.011 | -1.011 | -37.964 |
| ci95_high_r | 0.087 | 0.087 | -30.165 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.279 | 0.279 | 0.000 |
| total_php | -7.560 | -7.560 | -557.560 |
| max_dd_php | 10.331 | 10.331 | 557.560 |
| max_dd_r | 6.932 | 6.932 | 374.709 |
| pct_positive_days | 0.200 | 0.200 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Active: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-01 | 1.117 | 1,001.117 |
| 2026-12-02 | -1.717 | 999.400 |
| 2026-12-03 | -3.568 | 995.831 |
| 2026-12-04 | -1.759 | 994.073 |
| 2026-12-07 | -1.633 | 992.440 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 7 | 0.286 | -0.242 | -0.242 | -3.229 |
| SPY | 4 | 0.000 | -0.847 | -0.847 | -4.331 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 6 | 0.000 | -1.119 | -1.119 | -9.903 |
| TP | 1 | 1.000 | 1.851 | 1.851 | 2.771 |
| TRAIL | 4 | 0.250 | -0.055 | -0.055 | -0.427 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 3 | 0.333 | -0.367 | -0.367 | -2.401 |
| 10 | 6 | 0.167 | -0.296 | -0.296 | -2.487 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 3 | 0.000 | -0.794 | -0.794 | -3.417 |
| 8 | 5 | 0.400 | 0.134 | 0.134 | 1.142 |
| 9 | 3 | 0.000 | -1.124 | -1.124 | -5.285 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 3 | 3 | 3 |
| win_rate | 0.333 | 0.000 | 0.000 |
| avg_win_php | 0.671 | n/a | n/a |
| avg_loss_php | -1.904 | -2.541 | -51.046 |
| expectancy_php | -1.046 | -2.541 | -51.046 |
| expectancy_r | -0.883 | -1.915 | -35.410 |
| ci95_low_r | -2.122 | -3.443 | -48.651 |
| ci95_high_r | 0.356 | -0.387 | -22.169 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.176 | 0.000 | 0.000 |
| total_php | -3.138 | -7.624 | -153.138 |
| max_dd_php | 3.138 | 7.624 | 153.138 |
| max_dd_r | 2.649 | 5.746 | 106.229 |
| pct_positive_days | 0.333 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |
| 2026-12-04 | -0.828 | 996.430 |
| 2026-12-07 | -4.054 | 992.376 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 1 | 0.000 | -1.111 | -2.445 | -2.742 |
| XAU | 2 | 0.000 | -0.769 | -1.651 | -4.882 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 2 | 0.000 | -1.479 | -2.683 | -6.796 |
| TRAIL | 1 | 0.000 | 0.308 | -0.381 | -0.828 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 2 | 0.000 | -0.769 | -1.651 | -4.882 |
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | 0.308 | -0.381 | -0.828 |
| 8 | 1 | 0.000 | -1.846 | -2.921 | -4.054 |
| 9 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 2 |
| legs live / model | 4 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | 1.495 |
| quotes logged | 1292 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -69.925 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 343 | 1.964 | 1.374 | 0.383 |
| 4-6 | 243 | 0.974 | 1.826 | 5.500 |
| 7-10 | 253 | -2.233 | -3.270 | -2.029 |
| S>=7 but gate failed | 253 | -2.233 | -3.270 | -2.029 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 314 | -0.585 | -0.016 | 3.622 |
| 7-10 | 385 | -0.456 | -0.433 | 0.515 |
| S>=6 but gate failed | 504 | 0.215 | 0.634 | 3.237 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 246 | 2.767 | 2.578 | 2.798 |
| 4-6 | 143 | -3.170 | -2.397 | 2.747 |
| 7-10 | 93 | 3.096 | 2.110 | -1.564 |
| S>=6 but gate failed | 136 | 0.847 | -0.210 | -0.875 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP |
|---|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 | 0.000 |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 | 0.000 |
| 2026-12-02 | SPY | 0.136 | 0.000 | 0.000 | 0.000 |
| 2026-12-03 | SPY | 0.810 | 0.000 | -1.245 | -2.742 |
| 2026-12-04 | SPY | -0.813 | 0.000 | -1.534 | 0.000 |
| 2026-12-07 | SPY | -0.303 | 0.000 | -0.124 | 0.000 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.430 | 0.000 | -2.324 | n/a |
| 2026-12-04 | GC=F | 3.299 | 0.000 | -0.224 | n/a |
| 2026-12-07 | GC=F | -0.066 | 0.000 | -1.509 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
| 2026-12-04 | XAU | 3.325 | n/a | n/a | -0.828 |
| 2026-12-07 | XAU | 0.048 | n/a | n/a | -4.054 |
