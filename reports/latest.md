# SPY / gold paper signal report

Generated 2026-12-03 18:50 UTC. Paper only, not financial advice.

## Careful vs Active vs Coins.ph (all symbols)

| metric | Careful net | Active net | Active net with min fee | Coins.ph net |
|---|---|---|---|---|
| N | 0 | 6 | 6 | 1 |
| trades per symbol-day | 0.000 | 0.667 | 0.667 | 0.111 |
| win rate | n/a | 0.167 | 0.000 | 0.000 |
| exp R | n/a | -0.459 | -34.437 | -2.445 |
| 95% CI low R | n/a | -1.417 | -40.310 | n/a |
| 95% CI high R | n/a | 0.500 | -28.563 | n/a |
| flag | n/a | insufficient sample | insufficient sample | insufficient sample |
| total PHP | n/a | -4.169 | -304.169 | -2.742 |
| max DD PHP | n/a | 6.939 | 304.169 | 2.742 |
| profit factor | n/a | 0.399 | 0.000 | 0.000 |
| % positive days | n/a | 0.333 | 0.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.
Coins.ph XAU: live order-book prices when the alert fires (ask to buy, bid to sell), fee 0.15%/side; model legs use the XAU move and a 20 bp spread.
Coins.ph other symbols (SPY) are simulated: instrument spread/slippage + fee 0.15%/side.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 2 | 0.000 | -1.103 | -2.672 | -102.672 |
| SHORT | 4 | 0.250 | -0.136 | -1.496 | -201.496 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 6 | 0.167 | -0.459 | -4.169 | -304.169 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 2 | 0.000 | -1.103 | -2.672 | -102.672 |
| True | 4 | 0.250 | -0.136 | -1.496 | -201.496 |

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
| n | 6 | 6 | 6 |
| win_rate | 0.167 | 0.167 | 0.000 |
| avg_win_php | 2.771 | 2.771 | n/a |
| avg_loss_php | -1.388 | -1.388 | -50.695 |
| expectancy_php | -0.695 | -0.695 | -50.695 |
| expectancy_r | -0.459 | -0.459 | -34.437 |
| ci95_low_r | -1.417 | -1.417 | -40.310 |
| ci95_high_r | 0.500 | 0.500 | -28.563 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.399 | 0.399 | 0.000 |
| total_php | -4.169 | -4.169 | -304.169 |
| max_dd_php | 6.939 | 6.939 | 304.169 |
| max_dd_r | 4.603 | 4.603 | 206.620 |
| pct_positive_days | 0.333 | 0.333 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Active: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-01 | 1.117 | 1,001.117 |
| 2026-12-02 | -1.717 | 999.400 |
| 2026-12-03 | -3.568 | 995.831 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 4 | 0.250 | -0.136 | -0.136 | -1.496 |
| SPY | 2 | 0.000 | -1.103 | -1.103 | -2.672 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 4 | 0.000 | -1.117 | -1.117 | -6.713 |
| TP | 1 | 1.000 | 1.851 | 1.851 | 2.771 |
| TRAIL | 1 | 0.000 | -0.136 | -0.136 | -0.226 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 1 | 0.000 | -1.108 | -1.108 | -2.324 |
| 10 | 3 | 0.333 | 0.187 | 0.187 | 0.828 |
| 11 | 2 | 0.000 | -1.103 | -1.103 | -2.672 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | -0.136 | -0.136 | -0.226 |
| 8 | 2 | 0.500 | 0.377 | 0.377 | 1.343 |
| 9 | 3 | 0.000 | -1.124 | -1.124 | -5.285 |

## Coins.ph: overall

| metric | gross | net | net_with_min_fee |
|---|---|---|---|
| n | 1 | 1 | 1 |
| win_rate | 0.000 | 0.000 | 0.000 |
| avg_win_php | n/a | n/a | n/a |
| avg_loss_php | -1.246 | -2.742 | -51.246 |
| expectancy_php | -1.246 | -2.742 | -51.246 |
| expectancy_r | -1.111 | -2.445 | -45.684 |
| ci95_low_r | n/a | n/a | n/a |
| ci95_high_r | n/a | n/a | n/a |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 0.000 | 0.000 | 0.000 |
| total_php | -1.246 | -2.742 | -51.246 |
| max_dd_php | 1.246 | 2.742 | 51.246 |
| max_dd_r | 1.111 | 2.445 | 45.684 |
| pct_positive_days | 0.000 | 0.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Coins.ph: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-03 | -2.742 | 997.258 |

### Coins.ph: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| SPY | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 11 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

### Coins.ph: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 9 | 1 | 0.000 | -1.111 | -2.445 | -2.742 |

## Coins.ph: execution (XAUTPHP)

| metric | value |
|---|---|
| trades | 0 |
| legs live / model | 0 / 0 |
| fee per side | 0.15% |
| mean fees per trade (PHP) | n/a |
| quotes logged | 652 |
| median spread (bp) | 19.996 |
| median Coins.ph ÷ USD/PHP vs XAU (bp) | -50.555 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 165 | 1.988 | 2.691 | 1.309 |
| 4-6 | 161 | 1.947 | 2.572 | 7.135 |
| 7-10 | 207 | -3.595 | -6.146 | -5.195 |
| S>=7 but gate failed | 207 | -3.595 | -6.146 | -5.195 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 183 | -0.717 | -1.005 | 2.714 |
| 7-10 | 210 | -1.617 | -3.623 | -2.427 |
| S>=6 but gate failed | 276 | -1.636 | -3.684 | -1.084 |

## Coins.ph: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 65 | 4.142 | 8.724 | 12.267 |
| 4-6 | 53 | -2.671 | -2.229 | 6.165 |
| 7-10 | 58 | -1.723 | -8.566 | -15.012 |
| S>=6 but gate failed | 66 | -2.168 | -9.044 | -16.586 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP | Coins.ph net PHP |
|---|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 | 0.000 |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 | 0.000 |
| 2026-12-02 | SPY | 0.136 | 0.000 | 0.000 | 0.000 |
| 2026-12-03 | SPY | 0.742 | 0.000 | -1.245 | -2.742 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 | n/a |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 | n/a |
| 2026-12-02 | GC=F | 0.212 | 0.000 | -1.717 | n/a |
| 2026-12-03 | GC=F | -0.446 | 0.000 | -2.324 | n/a |
| 2026-12-03 | XAU | -0.585 | n/a | n/a | 0.000 |
