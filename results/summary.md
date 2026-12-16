# Preliminary results (20261214-1926)

Runs: 384, check=pass: 384. Heavy handler. Values are extra main-program mispredictions per interrupt (main = total - handler), relative to the baseline's no-interrupt run (the same reference for every config). Lower is better. Slowdown is main-program cycles vs the no-interrupt run, so it includes trap entry/exit overhead.

## crc32: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 0.01 | 0.01 | 0.00 |
| D1 suppress | 0.00 | 0.01 | 0.03 |
| D2 live copy | 0.00 | 0.00 | 0.00 |
| D2 mepc copy | 0.00 | 0.00 | 0.00 |
| D1+D2 | 0.00 | 0.00 | 0.00 |
| D3 split | 0.00 | 0.00 | 0.00 |
| D2+D3 | 0.00 | 0.00 | 0.00 |
| D1+D2+D3 | 0.00 | 0.00 | 0.00 |

## crc32: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 0.76 | 1.12 | 0.95 |
| D1 suppress | 0.99 | 0.91 | 0.68 |
| D2 live copy | 0.78 | 1.21 | 1.03 |
| D2 mepc copy | 0.78 | 1.22 | 1.27 |
| D1+D2 | 1.03 | 1.18 | 1.35 |
| D3 split | 0.66 | 0.81 | 1.00 |
| D2+D3 | 0.66 | 0.81 | 1.00 |
| D1+D2+D3 | 1.03 | 1.18 | 1.35 |

## crc32: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 9.78 | 1.58 | 0.70 |
| D1 suppress | 10.31 | 1.55 | 0.68 |
| D2 live copy | 9.77 | 1.59 | 0.69 |
| D2 mepc copy | 9.78 | 1.58 | 0.69 |
| D1+D2 | 10.33 | 1.50 | 0.69 |
| D3 split | 9.76 | 1.56 | 0.69 |
| D2+D3 | 9.76 | 1.56 | 0.69 |
| D1+D2+D3 | 10.33 | 1.50 | 0.69 |

Baseline noise band (crc32, 19-21 ticks): main direction mispredictions 36 to 37 (spread 1).

Baseline noise band (crc32, 49-51 ticks): main direction mispredictions 36 to 36 (spread 0).

## dhrystone: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.52 | 2.55 | 3.89 |
| D1 suppress | 0.42 | -0.04 | 1.52 |
| D2 live copy | 2.34 | 2.38 | 4.22 |
| D2 mepc copy | 2.34 | 2.03 | 2.74 |
| D1+D2 | 0.24 | 0.30 | -0.15 |
| D3 split | 0.41 | 0.42 | 1.11 |
| D2+D3 | 0.19 | 0.18 | -0.15 |
| D1+D2+D3 | 0.26 | -0.04 | 0.33 |

## dhrystone: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.21 | 3.96 | 5.15 |
| D1 suppress | 1.84 | 1.23 | 5.37 |
| D2 live copy | 2.13 | 2.41 | 4.19 |
| D2 mepc copy | 2.08 | 2.13 | 6.07 |
| D1+D2 | 2.21 | 1.47 | 3.70 |
| D3 split | 1.77 | 3.17 | 3.30 |
| D2+D3 | 1.54 | 1.53 | 0.37 |
| D1+D2+D3 | 2.11 | 0.73 | 2.74 |

## dhrystone: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 51.26 | 5.91 | 2.26 |
| D1 suppress | 53.34 | 5.78 | 2.18 |
| D2 live copy | 51.18 | 5.74 | 2.17 |
| D2 mepc copy | 51.41 | 5.84 | 2.25 |
| D1+D2 | 53.77 | 5.79 | 2.13 |
| D3 split | 49.72 | 5.81 | 2.19 |
| D2+D3 | 49.47 | 5.75 | 2.08 |
| D1+D2+D3 | 53.64 | 5.73 | 2.18 |

Baseline noise band (dhrystone, 19-21 ticks): main direction mispredictions 1,176 to 1,215 (spread 39).

Baseline noise band (dhrystone, 49-51 ticks): main direction mispredictions 1,151 to 1,188 (spread 37).

## edn: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | -0.01 | 0.33 | 0.57 |
| D1 suppress | 0.01 | 0.09 | 0.12 |
| D2 live copy | -0.03 | 0.22 | 0.53 |
| D2 mepc copy | 0.05 | 0.28 | 0.68 |
| D1+D2 | 0.02 | 0.04 | 0.17 |
| D3 split | 0.04 | 0.06 | 0.20 |
| D2+D3 | 0.02 | 0.09 | 0.17 |
| D1+D2+D3 | 0.01 | 0.00 | 0.12 |

## edn: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 1.03 | 1.31 | 1.93 |
| D1 suppress | 1.05 | 1.26 | 1.55 |
| D2 live copy | 0.82 | 0.98 | 1.77 |
| D2 mepc copy | 0.76 | 0.98 | 1.55 |
| D1+D2 | 1.02 | 1.15 | 1.45 |
| D3 split | 0.67 | 0.72 | 1.20 |
| D2+D3 | 0.66 | 0.73 | 1.18 |
| D1+D2+D3 | 1.03 | 1.19 | 1.38 |

## edn: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 26.57 | 3.87 | 1.57 |
| D1 suppress | 28.37 | 3.99 | 1.73 |
| D2 live copy | 26.72 | 3.88 | 1.56 |
| D2 mepc copy | 26.62 | 3.88 | 1.70 |
| D1+D2 | 28.92 | 3.66 | 1.76 |
| D3 split | 26.72 | 3.85 | 1.73 |
| D2+D3 | 26.43 | 3.85 | 1.74 |
| D1+D2+D3 | 28.35 | 3.70 | 1.74 |

Baseline noise band (edn, 19-21 ticks): main direction mispredictions 1,261 to 1,269 (spread 8).

Baseline noise band (edn, 49-51 ticks): main direction mispredictions 1,259 to 1,264 (spread 5).

## qsort: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | -0.08 | -0.78 | 2.88 |
| D1 suppress | -0.34 | -1.83 | 2.71 |
| D2 live copy | -0.31 | -4.08 | -4.12 |
| D2 mepc copy | -0.48 | -1.75 | -1.79 |
| D1+D2 | -0.30 | -2.00 | -1.83 |
| D3 split | -0.26 | -1.14 | -3.08 |
| D2+D3 | 0.25 | -0.67 | -6.38 |
| D1+D2+D3 | -0.21 | -1.53 | -2.75 |

## qsort: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 0.65 | 0.92 | 1.12 |
| D1 suppress | 0.99 | 1.11 | 1.17 |
| D2 live copy | 0.76 | 0.72 | 0.88 |
| D2 mepc copy | 0.74 | 0.89 | 0.88 |
| D1+D2 | 1.03 | 1.11 | 1.12 |
| D3 split | 0.63 | 0.60 | 0.79 |
| D2+D3 | 0.60 | 0.62 | 0.67 |
| D1+D2+D3 | 1.02 | 1.11 | 1.21 |

## qsort: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 25.64 | 4.84 | 2.99 |
| D1 suppress | 26.85 | 5.56 | 3.04 |
| D2 live copy | 25.79 | 5.04 | 2.94 |
| D2 mepc copy | 25.94 | 4.99 | 3.17 |
| D1+D2 | 26.96 | 5.04 | 2.96 |
| D3 split | 26.49 | 4.74 | 2.89 |
| D2+D3 | 25.78 | 4.64 | 2.97 |
| D1+D2+D3 | 26.55 | 4.98 | 2.99 |

Baseline noise band (qsort, 19-21 ticks): main direction mispredictions 11,774 to 11,848 (spread 74).

Baseline noise band (qsort, 49-51 ticks): main direction mispredictions 11,824 to 11,873 (spread 49).

## slre: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.95 | 7.75 | 10.13 |
| D1 suppress | 0.19 | 0.49 | -3.70 |
| D2 live copy | 2.61 | 6.04 | 4.73 |
| D2 mepc copy | 2.51 | 7.18 | 9.53 |
| D1+D2 | -0.79 | -0.89 | -4.73 |
| D3 split | 0.32 | 1.52 | -1.30 |
| D2+D3 | -0.50 | -0.53 | -4.83 |
| D1+D2+D3 | -0.46 | 1.40 | 0.20 |

## slre: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 1.26 | 1.85 | 2.77 |
| D1 suppress | 1.04 | 2.54 | 2.97 |
| D2 live copy | 1.05 | 1.56 | 2.13 |
| D2 mepc copy | 1.21 | 0.60 | 2.40 |
| D1+D2 | 1.24 | 2.33 | 3.13 |
| D3 split | 1.09 | 2.39 | 3.20 |
| D2+D3 | 1.12 | 1.82 | 3.20 |
| D1+D2+D3 | 1.20 | 1.92 | 3.33 |

## slre: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 55.47 | 7.42 | 2.82 |
| D1 suppress | 57.49 | 7.17 | 2.72 |
| D2 live copy | 56.05 | 7.30 | 2.76 |
| D2 mepc copy | 55.45 | 7.32 | 2.88 |
| D1+D2 | 57.22 | 7.11 | 2.62 |
| D3 split | 54.77 | 7.13 | 2.61 |
| D2+D3 | 53.42 | 7.05 | 2.56 |
| D1+D2+D3 | 58.23 | 7.22 | 2.71 |

Baseline noise band (slre, 19-21 ticks): main direction mispredictions 6,993 to 7,051 (spread 58).

Baseline noise band (slre, 49-51 ticks): main direction mispredictions 6,881 to 6,911 (spread 30).

## statemate: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.18 | 4.40 | 8.39 |
| D1 suppress | 0.69 | 0.75 | 1.37 |
| D2 live copy | 1.76 | 3.63 | 5.27 |
| D2 mepc copy | 1.71 | 3.24 | 5.76 |
| D1+D2 | -0.20 | -0.03 | 1.90 |
| D3 split | -0.10 | 0.56 | 3.22 |
| D2+D3 | -0.29 | 0.38 | 3.95 |
| D1+D2+D3 | -0.19 | 0.33 | 0.32 |

## statemate: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 1.27 | 2.48 | 3.46 |
| D1 suppress | 1.41 | 2.54 | 2.80 |
| D2 live copy | 1.29 | 1.38 | 1.46 |
| D2 mepc copy | 1.32 | 0.97 | 0.05 |
| D1+D2 | 1.36 | 1.68 | 0.61 |
| D3 split | 1.27 | 1.23 | 1.68 |
| D2+D3 | 1.22 | 1.02 | 2.00 |
| D1+D2+D3 | 1.37 | 1.47 | 0.20 |

## statemate: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 139.75 | 9.23 | 3.40 |
| D1 suppress | 151.21 | 8.96 | 3.23 |
| D2 live copy | 139.37 | 9.13 | 3.28 |
| D2 mepc copy | 138.89 | 9.09 | 3.24 |
| D1+D2 | 149.27 | 8.85 | 3.20 |
| D3 split | 132.82 | 8.90 | 3.22 |
| D2+D3 | 132.28 | 8.73 | 3.29 |
| D1+D2+D3 | 146.45 | 8.88 | 3.12 |

Baseline noise band (statemate, 19-21 ticks): main direction mispredictions 1,950 to 1,968 (spread 18).

Baseline noise band (statemate, 49-51 ticks): main direction mispredictions 1,894 to 1,910 (spread 16).
