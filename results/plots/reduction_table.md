# Share of the baseline's extra main-program mispredictions removed

Direction plus target, per interrupt, vs. the baseline at the same interval. Noise is the largest spread of the baseline's 19-21 or 49-51 tick runs (total mispredictions), divided by the interrupts per run at that interval. n.s. = the baseline's own extra mispredictions are below the noise (nothing measurable to remove); a value in parentheses = the config differs from the baseline by less than the noise.

## qsort

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 0.57 | 0.14 | 4.00 |
| Noise (per interrupt) | 0.45 | 3.47 | 9.25 |
| D1 | (-14%) | n.s. | n.s. |
| D2 live | (20%) | n.s. | n.s. |
| D2 mepc | (55%) | n.s. | n.s. |
| D3 | (36%) | n.s. | n.s. |
| D1+D2 | (-27%) | n.s. | n.s. |
| D2+D3 | (-48%) | n.s. | n.s. |
| D1+D2+D3 | (-41%) | n.s. | n.s. |

## dhrystone

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 4.73 | 6.51 | 9.04 |
| Noise (per interrupt) | 0.28 | 2.53 | 7.11 |
| D1 | 49% | 60% | (-20%) |
| D2 live | (6%) | (26%) | (7%) |
| D2 mepc | (1%) | (-1%) | (-73%) |
| D3 | 50% | (23%) | (7%) |
| D1+D2 | 45% | 51% | (16%) |
| D2+D3 | 60% | 52% | (53%) |
| D1+D2+D3 | 47% | 68% | (22%) |

## crc32

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 0.77 | 1.13 | 0.95 |
| Noise (per interrupt) | 0.02 | 0.12 | 0.32 |
| D1 | -28% | 24% | 43% |
| D2 live | (-1%) | (-7%) | (-9%) |
| D2 mepc | (-0%) | (-3%) | (-17%) |
| D3 | 15% | 34% | (11%) |
| D1+D2 | -32% | (1%) | (-26%) |
| D2+D3 | 15% | 34% | (11%) |
| D1+D2+D3 | -32% | (1%) | (-26%) |

## edn

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 1.02 | 1.65 | 2.50 |
| Noise (per interrupt) | 0.05 | 0.44 | 1.20 |
| D1 | (-0%) | 37% | 66% |
| D2 live | 23% | (27%) | (8%) |
| D2 mepc | 25% | 42% | (44%) |
| D3 | 35% | 71% | 77% |
| D1+D2 | (2%) | 47% | 68% |
| D2+D3 | 38% | 69% | 79% |
| D1+D2+D3 | (2%) | 47% | 73% |

## statemate

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 3.45 | 6.88 | 11.85 |
| Noise (per interrupt) | 0.09 | 1.38 | 3.95 |
| D1 | 39% | 53% | 65% |
| D2 live | 12% | 27% | 43% |
| D2 mepc | 12% | 33% | 41% |
| D3 | 66% | 74% | 59% |
| D1+D2 | 66% | 76% | 79% |
| D2+D3 | 73% | 80% | 50% |
| D1+D2+D3 | 66% | 74% | 96% |

## slre

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 4.21 | 9.60 | 12.90 |
| Noise (per interrupt) | 0.29 | 2.65 | 7.50 |
| D1 | 79% | 102% | 177% |
| D2 live | 8% | (-0%) | (2%) |
| D2 mepc | 17% | 40% | (52%) |
| D3 | 60% | 34% | (32%) |
| D1+D2 | 83% | 60% | 59% |
| D2+D3 | 79% | 61% | 59% |
| D1+D2+D3 | 77% | 40% | (19%) |

## Handler mispredictions per interrupt (direction + target, ~10K cycles)

| Config | qsort | dhrystone | crc32 | edn | statemate | slre |
|---|---|---|---|---|---|---|
| Baseline | 29.6 | 29.4 | 27.6 | 28.9 | 30.4 | 34.2 |
| D1 | 51.0 | 52.4 | 53.0 | 52.7 | 52.6 | 51.9 |
| D2 live | 29.0 | 29.4 | 27.7 | 29.2 | 30.8 | 34.2 |
| D2 mepc | 29.2 | 29.4 | 27.7 | 28.8 | 30.0 | 34.6 |
| D3 | 29.0 | 28.2 | 28.0 | 28.2 | 28.2 | 28.1 |
| D1+D2 | 51.2 | 52.7 | 53.0 | 52.7 | 52.9 | 51.8 |
| D2+D3 | 29.2 | 28.2 | 28.0 | 28.2 | 28.2 | 28.1 |
| D1+D2+D3 | 52.4 | 52.7 | 53.0 | 53.1 | 53.3 | 52.8 |
