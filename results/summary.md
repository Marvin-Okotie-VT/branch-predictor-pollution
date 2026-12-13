# Preliminary results (20261202-1323)

Runs: 72, check=pass: 72. Heavy handler. Values are extra main-program mispredictions per interrupt (main = total - handler), relative to the same config's no-interrupt run. Lower is better. Slowdown is main-program cycles vs the no-interrupt run, so it includes trap entry/exit overhead.

## dhrystone: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | 50 ticks (25,000 cyc) |
|---|---|---|---|
| Baseline | 1.71 | 5.41 | 55.33 |
| D1 suppress | 0.37 | 2.04 | 40.11 |
| D2 live copy | 1.55 | 5.26 | 56.67 |
| D2 mepc copy | 1.31 | 1.32 | 39.44 |
| D1+D2 | 0.53 | 0.99 | 42.44 |
| D3 split | 0.56 | 1.79 | 48.56 |

## dhrystone: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | 50 ticks (25,000 cyc) |
|---|---|---|---|
| Baseline | 2.85 | 10.58 | 26.56 |
| D1 suppress | 1.90 | 8.58 | 14.11 |
| D2 live copy | 2.74 | 11.92 | 25.44 |
| D2 mepc copy | 2.46 | 7.30 | 10.78 |
| D1+D2 | 2.16 | 7.27 | 15.22 |
| D3 split | 1.93 | 6.88 | 17.44 |

## dhrystone: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | 50 ticks (25,000 cyc) |
|---|---|---|---|
| Baseline | 53.01 | 7.33 | 3.31 |
| D1 suppress | 54.95 | 7.23 | 3.05 |
| D2 live copy | 52.50 | 7.34 | 3.31 |
| D2 mepc copy | 52.72 | 7.07 | 2.99 |
| D1+D2 | 55.13 | 7.04 | 3.17 |
| D3 split | 51.68 | 7.03 | 3.29 |

Baseline noise band (dhrystone, 19-21 ticks): main direction mispredictions 1,166 to 1,172 (spread 6).

## qsort: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | 50 ticks (25,000 cyc) |
|---|---|---|---|
| Baseline | 0.18 | 3.44 | 2.50 |
| D1 suppress | 0.21 | 3.28 | 3.75 |
| D2 live copy | 1.09 | 3.30 | 13.88 |
| D2 mepc copy | 0.59 | 3.31 | 10.62 |
| D1+D2 | 0.49 | 1.72 | 8.38 |
| D3 split | 0.62 | 2.06 | 5.50 |

## qsort: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | 50 ticks (25,000 cyc) |
|---|---|---|---|
| Baseline | 0.62 | 0.88 | 0.62 |
| D1 suppress | 1.06 | 1.12 | 1.25 |
| D2 live copy | 0.73 | 0.95 | 0.75 |
| D2 mepc copy | 0.79 | 1.02 | 1.00 |
| D1+D2 | 1.04 | 1.11 | 1.00 |
| D3 split | 0.63 | 0.78 | 1.25 |

## qsort: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | 50 ticks (25,000 cyc) |
|---|---|---|---|
| Baseline | 26.67 | 5.43 | 3.13 |
| D1 suppress | 26.00 | 5.36 | 3.02 |
| D2 live copy | 27.77 | 5.84 | 3.15 |
| D2 mepc copy | 26.18 | 5.56 | 2.80 |
| D1+D2 | 26.81 | 5.51 | 2.86 |
| D3 split | 26.34 | 5.81 | 3.02 |

Baseline noise band (qsort, 19-21 ticks): main direction mispredictions 11,828 to 11,852 (spread 24).
