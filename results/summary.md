# Preliminary results (20261214-1926)

Runs: 384, check=pass: 384. Heavy handler. Values are extra main-program mispredictions per interrupt (main = total - handler), relative to the same config's no-interrupt run. Lower is better. Slowdown is main-program cycles vs the no-interrupt run, so it includes trap entry/exit overhead.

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
| D1 suppress | 0.98 | 0.85 | 0.51 |
| D2 live copy | 0.78 | 1.21 | 1.03 |
| D2 mepc copy | 0.77 | 1.16 | 1.11 |
| D1+D2 | 1.02 | 1.12 | 1.19 |
| D3 split | 0.65 | 0.75 | 0.84 |
| D2+D3 | 0.65 | 0.75 | 0.84 |
| D1+D2+D3 | 1.02 | 1.12 | 1.19 |

## crc32: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 9.78 | 1.58 | 0.70 |
| D1 suppress | 10.32 | 1.56 | 0.69 |
| D2 live copy | 9.77 | 1.59 | 0.69 |
| D2 mepc copy | 9.79 | 1.59 | 0.70 |
| D1+D2 | 10.34 | 1.51 | 0.70 |
| D3 split | 9.77 | 1.57 | 0.69 |
| D2+D3 | 9.77 | 1.57 | 0.69 |
| D1+D2+D3 | 10.34 | 1.51 | 0.70 |

Baseline noise band (crc32, 19-21 ticks): main direction mispredictions 36 to 37 (spread 1).

Baseline noise band (crc32, 49-51 ticks): main direction mispredictions 36 to 36 (spread 0).

## dhrystone: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.52 | 2.55 | 3.89 |
| D1 suppress | 0.40 | -0.19 | 1.07 |
| D2 live copy | 2.34 | 2.38 | 4.22 |
| D2 mepc copy | 2.37 | 2.30 | 3.52 |
| D1+D2 | 0.22 | 0.14 | -0.59 |
| D3 split | 0.40 | 0.26 | 0.67 |
| D2+D3 | 0.17 | 0.03 | -0.59 |
| D1+D2+D3 | 0.24 | -0.19 | -0.11 |

## dhrystone: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.21 | 3.96 | 5.15 |
| D1 suppress | 2.00 | 2.79 | 9.81 |
| D2 live copy | 2.13 | 2.41 | 4.19 |
| D2 mepc copy | 2.32 | 4.26 | 12.07 |
| D1+D2 | 2.37 | 3.03 | 8.15 |
| D3 split | 1.95 | 4.75 | 7.74 |
| D2+D3 | 1.71 | 3.11 | 4.81 |
| D1+D2+D3 | 2.27 | 2.29 | 7.19 |

## dhrystone: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 51.26 | 5.91 | 2.26 |
| D1 suppress | 53.46 | 5.86 | 2.25 |
| D2 live copy | 51.18 | 5.74 | 2.17 |
| D2 mepc copy | 51.55 | 5.94 | 2.35 |
| D1+D2 | 53.88 | 5.87 | 2.21 |
| D3 split | 49.83 | 5.89 | 2.27 |
| D2+D3 | 49.58 | 5.83 | 2.16 |
| D1+D2+D3 | 53.75 | 5.81 | 2.25 |

Baseline noise band (dhrystone, 19-21 ticks): main direction mispredictions 1,176 to 1,215 (spread 39).

Baseline noise band (dhrystone, 49-51 ticks): main direction mispredictions 1,151 to 1,188 (spread 37).

## edn: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | -0.01 | 0.33 | 0.57 |
| D1 suppress | -0.01 | -0.10 | -0.40 |
| D2 live copy | -0.03 | 0.22 | 0.53 |
| D2 mepc copy | 0.03 | 0.08 | 0.15 |
| D1+D2 | -0.01 | -0.16 | -0.35 |
| D3 split | 0.01 | -0.14 | -0.33 |
| D2+D3 | -0.01 | -0.10 | -0.35 |
| D1+D2+D3 | -0.01 | -0.19 | -0.40 |

## edn: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 1.03 | 1.31 | 1.93 |
| D1 suppress | 1.04 | 1.15 | 1.25 |
| D2 live copy | 0.82 | 0.98 | 1.77 |
| D2 mepc copy | 0.74 | 0.87 | 1.25 |
| D1+D2 | 1.01 | 1.04 | 1.15 |
| D3 split | 0.65 | 0.61 | 0.90 |
| D2+D3 | 0.64 | 0.62 | 0.88 |
| D1+D2+D3 | 1.01 | 1.07 | 1.07 |

## edn: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 26.57 | 3.87 | 1.57 |
| D1 suppress | 28.27 | 3.91 | 1.65 |
| D2 live copy | 26.72 | 3.88 | 1.56 |
| D2 mepc copy | 26.53 | 3.80 | 1.62 |
| D1+D2 | 28.83 | 3.58 | 1.68 |
| D3 split | 26.63 | 3.77 | 1.66 |
| D2+D3 | 26.33 | 3.77 | 1.66 |
| D1+D2+D3 | 28.25 | 3.62 | 1.66 |

Baseline noise band (edn, 19-21 ticks): main direction mispredictions 1,261 to 1,269 (spread 8).

Baseline noise band (edn, 49-51 ticks): main direction mispredictions 1,259 to 1,264 (spread 5).

## qsort: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | -0.08 | -0.78 | 2.88 |
| D1 suppress | -0.34 | -1.88 | 2.58 |
| D2 live copy | -0.31 | -4.08 | -4.12 |
| D2 mepc copy | -0.48 | -1.80 | -1.92 |
| D1+D2 | -0.31 | -2.05 | -1.96 |
| D3 split | -0.26 | -1.19 | -3.21 |
| D2+D3 | 0.24 | -0.72 | -6.50 |
| D1+D2+D3 | -0.21 | -1.58 | -2.88 |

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
| D1 suppress | 26.97 | 5.67 | 3.14 |
| D2 live copy | 25.79 | 5.04 | 2.94 |
| D2 mepc copy | 26.06 | 5.09 | 3.27 |
| D1+D2 | 27.08 | 5.14 | 3.06 |
| D3 split | 26.61 | 4.84 | 2.99 |
| D2+D3 | 25.90 | 4.74 | 3.07 |
| D1+D2+D3 | 26.68 | 5.08 | 3.09 |

Baseline noise band (qsort, 19-21 ticks): main direction mispredictions 11,774 to 11,848 (spread 74).

Baseline noise band (qsort, 49-51 ticks): main direction mispredictions 11,824 to 11,873 (spread 49).

## slre: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.95 | 7.75 | 10.13 |
| D1 suppress | 0.01 | -1.20 | -8.50 |
| D2 live copy | 2.90 | 8.72 | 12.33 |
| D2 mepc copy | 2.37 | 5.94 | 6.03 |
| D1+D2 | -0.52 | 1.75 | 2.77 |
| D3 split | 0.61 | 4.16 | 6.20 |
| D2+D3 | -0.21 | 2.12 | 2.67 |
| D1+D2+D3 | -0.19 | 4.05 | 7.70 |

## slre: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 1.26 | 1.85 | 2.77 |
| D1 suppress | 0.88 | 0.99 | -1.43 |
| D2 live copy | 0.98 | 0.93 | 0.33 |
| D2 mepc copy | 1.13 | -0.21 | 0.10 |
| D1+D2 | 1.22 | 2.12 | 2.53 |
| D3 split | 1.06 | 2.18 | 2.60 |
| D2+D3 | 1.10 | 1.61 | 2.60 |
| D1+D2+D3 | 1.18 | 1.71 | 2.73 |

## slre: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 55.47 | 7.42 | 2.82 |
| D1 suppress | 57.31 | 7.05 | 2.61 |
| D2 live copy | 56.16 | 7.38 | 2.84 |
| D2 mepc copy | 55.31 | 7.23 | 2.78 |
| D1+D2 | 57.37 | 7.22 | 2.72 |
| D3 split | 54.92 | 7.24 | 2.72 |
| D2+D3 | 53.58 | 7.16 | 2.66 |
| D1+D2+D3 | 58.39 | 7.33 | 2.81 |

Baseline noise band (slre, 19-21 ticks): main direction mispredictions 6,993 to 7,051 (spread 58).

Baseline noise band (slre, 49-51 ticks): main direction mispredictions 6,881 to 6,911 (spread 30).

## statemate: extra direction mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 2.18 | 4.40 | 8.39 |
| D1 suppress | 0.64 | -0.12 | -1.12 |
| D2 live copy | 1.76 | 3.63 | 5.27 |
| D2 mepc copy | 1.71 | 3.26 | 5.83 |
| D1+D2 | -0.25 | -0.90 | -0.59 |
| D3 split | -0.16 | -0.31 | 0.73 |
| D2+D3 | -0.34 | -0.49 | 1.46 |
| D1+D2+D3 | -0.24 | -0.54 | -2.17 |

## statemate: extra target mispredictions per interrupt

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 1.27 | 2.48 | 3.46 |
| D1 suppress | 1.45 | 3.38 | 5.22 |
| D2 live copy | 1.29 | 1.38 | 1.46 |
| D2 mepc copy | 1.34 | 1.36 | 1.15 |
| D1+D2 | 1.41 | 2.52 | 3.02 |
| D3 split | 1.32 | 2.08 | 4.10 |
| D2+D3 | 1.28 | 1.86 | 4.41 |
| D1+D2+D3 | 1.41 | 2.32 | 2.61 |

## statemate: main-program slowdown (%)

| Config | 4 ticks (2,000 cyc) | ~10K cyc (19-21 ticks) | ~25K cyc (49-51 ticks) |
|---|---|---|---|
| Baseline | 139.75 | 9.23 | 3.40 |
| D1 suppress | 151.27 | 8.98 | 3.26 |
| D2 live copy | 139.37 | 9.13 | 3.28 |
| D2 mepc copy | 138.90 | 9.09 | 3.24 |
| D1+D2 | 149.33 | 8.88 | 3.22 |
| D3 split | 132.88 | 8.93 | 3.25 |
| D2+D3 | 132.34 | 8.76 | 3.32 |
| D1+D2+D3 | 146.51 | 8.90 | 3.15 |

Baseline noise band (statemate, 19-21 ticks): main direction mispredictions 1,950 to 1,968 (spread 18).

Baseline noise band (statemate, 49-51 ticks): main direction mispredictions 1,894 to 1,910 (spread 16).
