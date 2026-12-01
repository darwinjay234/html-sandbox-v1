# SPY / gold paper signal report

Generated 2026-12-01 21:04 UTC. Paper only, not financial advice.

## Careful vs Active (all symbols)

| metric | Careful net | Active net | Active net with min fee |
|---|---|---|---|
| N | 0 | 3 | 3 |
| trades per symbol-day | 0.000 | 0.750 | 0.750 |
| win rate | n/a | 0.333 | 0.000 |
| exp R | n/a | 0.206 | -33.741 |
| 95% CI low R | n/a | -1.494 | -39.398 |
| 95% CI high R | n/a | 1.907 | -28.084 |
| flag | n/a | insufficient sample | insufficient sample |
| total PHP | n/a | 1.117 | -148.883 |
| max DD PHP | n/a | 1.654 | 148.883 |
| profit factor | n/a | 1.675 | 0.000 |
| % positive days | n/a | 1.000 | 0.000 |

R uses P/L per unit risk; net includes the account's fees. "net with min fee" charges PHP 25 per side (PHP 50 per trade) to a fee-free account for comparison.

## Active: by side

| side | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| LONG | 1 | 0.000 | -1.096 | -1.428 | -51.428 |
| SHORT | 2 | 0.500 | 0.857 | 2.545 | -97.455 |

## Active: by entry threshold

| entry threshold | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| 7 | 3 | 0.333 | 0.206 | 1.117 | -148.883 |

## Active: by regime alignment

| regime alignment | N | win rate (net) | exp R net | net PHP | net PHP with min fee |
|---|---|---|---|---|---|
| False | 1 | 0.000 | -1.096 | -1.428 | -51.428 |
| True | 2 | 0.500 | 0.857 | 2.545 | -97.455 |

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
| n | 3 | 3 | 3 |
| win_rate | 0.333 | 0.333 | 0.000 |
| avg_win_php | 2.771 | 2.771 | n/a |
| avg_loss_php | -0.827 | -0.827 | -49.628 |
| expectancy_php | 0.372 | 0.372 | -49.628 |
| expectancy_r | 0.206 | 0.206 | -33.741 |
| ci95_low_r | -1.494 | -1.494 | -39.398 |
| ci95_high_r | 1.907 | 1.907 | -28.084 |
| ci_flag | insufficient sample | insufficient sample | insufficient sample |
| profit_factor | 1.675 | 1.675 | 0.000 |
| total_php | 1.117 | 1.117 | -148.883 |
| max_dd_php | 1.654 | 1.654 | 148.883 |
| max_dd_r | 1.232 | 1.232 | 101.224 |
| pct_positive_days | 1.000 | 1.000 | 0.000 |
| sharpe | n/a | n/a | n/a |

### Active: equity curve (net, all symbols)

| day | net PHP | equity PHP |
|---|---|---|
| 2026-12-01 | 1.117 | 1,001.117 |

### Active: by symbol

| symbol | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| GC=F | 2 | 0.500 | 0.857 | 0.857 | 2.545 |
| SPY | 1 | 0.000 | -1.096 | -1.096 | -1.428 |

### Active: by exit reason

| exit reason | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| STOP | 1 | 0.000 | -1.096 | -1.096 | -1.428 |
| TP | 1 | 1.000 | 1.851 | 1.851 | 2.771 |
| TRAIL | 1 | 0.000 | -0.136 | -0.136 | -0.226 |

### Active: by entry hour (ET)

| entry hour (ET) | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 10 | 2 | 0.500 | 0.857 | 0.857 | 2.545 |
| 11 | 1 | 0.000 | -1.096 | -1.096 | -1.428 |

### Active: by entry score

| entry score | N | win rate (net) | exp R gross | exp R net | net PHP |
|---|---|---|---|---|---|
| 7 | 1 | 0.000 | -0.136 | -0.136 | -0.226 |
| 8 | 2 | 0.500 | 0.377 | 0.377 | 1.343 |

## Careful: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 86 | -1.418 | -3.620 | -7.334 |
| 4-6 | 84 | 5.429 | 6.132 | 8.070 |
| 7-10 | 110 | -4.757 | -5.447 | -2.084 |
| S>=7 but gate failed | 110 | -4.757 | -5.447 | -2.084 |

## Active: signal quality (forward return in the signal's direction, bps)

| score bucket | N | +15m | +30m | +60m |
|---|---|---|---|---|
| 0-3 | 0 | n/a | n/a | n/a |
| 4-6 | 59 | -1.411 | -1.898 | 8.181 |
| 7-10 | 81 | 1.258 | 3.362 | 9.841 |
| S>=6 but gate failed | 106 | -0.248 | 1.424 | 11.883 |

## Benchmark: window buy-and-hold vs each account

| day | symbol | buy&hold % | Careful net PHP | Active net PHP |
|---|---|---|---|---|
| 2026-11-30 | SPY | 0.031 | 0.000 | 0.000 |
| 2026-12-01 | SPY | 0.495 | 0.000 | -1.428 |
| 2026-11-30 | GC=F | -0.234 | 0.000 | 0.000 |
| 2026-12-01 | GC=F | -1.670 | 0.000 | 2.545 |
