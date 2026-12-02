# SPY / gold paper signal report

Generated 2026-12-02 21:04 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 4 | 4 | 0 |
| trades per symbol-day | 0.000 | 0.667 | 0.667 | 0.000 |
| win rate | n/a | 0.250 | 0.000 | n/a |
| exp R | n/a | -0.133 | -33.982 | n/a |
| 95% CI low R | n/a | -1.508 | -38.010 | n/a |
| 95% CI high R | n/a | 1.241 | -29.954 | n/a |
| flag | n/a | insufficient sample | insufficient sample | n/a |
| total PHP | n/a | -0.600 | -200.600 | n/a |
| max DD PHP | n/a | 3.371 | 200.600 | n/a |
| profit factor | n/a | 0.822 | 0.000 | n/a |
| % positive days | n/a | 0.500 | 0.000 | n/a |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the GC=F move and a 20 bp spread.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 1 | 0.000 | -1.096 | -1.428 | -51.428 |
| SHORT | 3 | 0.333 | 0.187 | 0.828 | -149.172 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 4 | 0.250 | -0.133 | -0.600 | -200.600 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 1 | 0.000 | -1.096 | -1.428 | -51.428 |
| True | 3 | 0.333 | 0.187 | 0.828 | -149.172 |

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
| n | 4 | 4 | 4 |
| win_rate | 0.250 | 0.250 | 0.000 |
| avg_win_php | 2.771 | 2.771 | n/a |
| avg_loss_php | -1.124 | -1.124 | -50.150 |
| expectancy_php | -0.150 | -0.150 | -50.150 |
| expectancy_r | -0.133 | -0.133 | -33.982 |
| ci95_low_r | -1.508 | -1.508 | -38.010 |
| ci95_high_r | 1.241 | 1.241 | -29.954 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.822 | 0.822 | 0.000 |
| total_php | -0.600 | -0.600 | -200.600 |
| max_dd_php | 3.371 | 3.371 | 200.600 |
| max_dd_r | 2.384 | 2.384 | 135.929 |
| pct_positive_days | 0.500 | 0.500 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Active: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-01 | 1.117 | 1,001.117 |
| 2026-12-02 | -1.717 | 999.400 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 3 | 0.333 | 0.187 | 0.187 | 0.828 |
| SPY | 1 | 0.000 | -1.096 | -1.096 | -1.428 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 2 | 0.000 | -1.124 | -1.124 | -3.145 |
| TP | 1 | 1.000 | 1.851 | 1.851 | 2.771 |
| TRAIL | 1 | 0.000 | -0.136 | -0.136 | -0.226 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 10 | 3 | 0.333 | 0.187 | 0.187 | 0.828 |
| 11 | 1 | 0.000 | -1.096 | -1.096 | -1.428 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | -0.136 | -0.136 | -0.226 |
| 8 | 2 | 0.500 | 0.377 | 0.377 | 1.343 |
| 9 | 1 | 0.000 | -1.152 | -1.152 | -1.717 |

## Coins.ph: overall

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

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 0 |
| legs live / model | 0 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | n/a |
| quotes logged | 332 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs GC=F (bp) | -98.110 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 126 | 0.820 | 0.425 | -2.318 |
| 4-6 | 128 | 3.570 | 4.235 | 5.574 |
| 7-10 | 165 | -3.808 | -6.227 | -3.255 |
| S>=7 but gate failed | 165 | -3.808 | -6.227 | -3.255 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 124 | -0.835 | -1.183 | 2.841 |
| 7-10 | 155 | -0.949 | -2.444 | 1.574 |
| S>=6 but gate failed | 203 | -1.195 | -2.729 | 2.391 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 29 | 2.616 | 5.700 | 5.300 |
| 4-6 | 18 | -5.032 | -7.026 | -9.023 |
| 7-10 | 15 | 2.104 | -15.000 | -28.242 |
| S>=6 but gate failed | 19 | 1.549 | -15.448 | -28.103 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP |
|---|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 | n/a |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 | n/a |
| 2026-12-02 | SPY | 0.136 | 0.000 | 0.000 | n/a |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | 0.000 |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | 0.000 |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | 0.000 |
