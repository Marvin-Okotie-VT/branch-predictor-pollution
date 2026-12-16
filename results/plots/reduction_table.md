# Share of the baseline's extra main-program mispredictions removed

Direction plus target, per interrupt, vs. the baseline at the same interval. Noise is the largest spread of the baseline's 19-21 or 49-51 tick runs (total mispredictions), divided by the interrupts per run at that interval. n.s. = the baseline's own extra mispredictions are below the noise (nothing measurable to remove); a value in parentheses = the config differs from the baseline by less than the noise.

## qsort

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 0.57 | 0.14 | 4.00 |
| Noise (per interrupt) | 0.45 | 3.47 | 9.25 |
| D1 | (-15%) | n.s. | n.s. |
| D2 live | (20%) | n.s. | n.s. |
| D2 mepc | (54%) | n.s. | n.s. |
| D3 | (35%) | n.s. | n.s. |
| D1+D2 | (-28%) | n.s. | n.s. |
| D2+D3 | (-49%) | n.s. | n.s. |
| D1+D2+D3 | (-42%) | n.s. | n.s. |

## dhrystone

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 4.73 | 6.51 | 9.04 |
| Noise (per interrupt) | 0.28 | 2.53 | 7.11 |
| D1 | 52% | 82% | (24%) |
| D2 live | (6%) | (26%) | (7%) |
| D2 mepc | 7% | (36%) | (2%) |
| D3 | 54% | 45% | (51%) |
| D1+D2 | 48% | 73% | (61%) |
| D2+D3 | 63% | 74% | 98% |
| D1+D2+D3 | 50% | 89% | (66%) |

## crc32

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 0.77 | 1.13 | 0.95 |
| Noise (per interrupt) | 0.02 | 0.12 | 0.32 |
| D1 | -29% | 19% | (26%) |
| D2 live | (-1%) | (-7%) | (-9%) |
| D2 mepc | (-1%) | (-8%) | (-34%) |
| D3 | 14% | 29% | (-6%) |
| D1+D2 | -34% | (-4%) | -43% |
| D2+D3 | 14% | 29% | (-6%) |
| D1+D2+D3 | -34% | (-4%) | -43% |

## edn

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 1.02 | 1.65 | 2.50 |
| Noise (per interrupt) | 0.05 | 0.44 | 1.20 |
| D1 | (-4%) | (18%) | (33%) |
| D2 live | 23% | (27%) | (8%) |
| D2 mepc | 21% | (24%) | (11%) |
| D3 | 31% | 53% | (44%) |
| D1+D2 | (-2%) | 28% | (35%) |
| D2+D3 | 34% | 50% | (46%) |
| D1+D2+D3 | (-1%) | 28% | (40%) |

## statemate

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 3.45 | 6.88 | 11.85 |
| Noise (per interrupt) | 0.09 | 1.38 | 3.95 |
| D1 | 39% | 52% | 65% |
| D2 live | 12% | 27% | 43% |
| D2 mepc | 12% | 39% | 51% |
| D3 | 66% | 74% | 59% |
| D1+D2 | 66% | 76% | 79% |
| D2+D3 | 73% | 80% | 50% |
| D1+D2+D3 | 66% | 74% | 96% |

## slre

| Config | 4 ticks (2K cyc) | ~10K cyc | ~25K cyc |
|---|---|---|---|
| Baseline (extra per interrupt) | 4.21 | 9.60 | 12.90 |
| Noise (per interrupt) | 0.29 | 2.65 | 7.50 |
| D1 | 71% | 68% | 106% |
| D2 live | 13% | (21%) | (47%) |
| D2 mepc | 12% | (19%) | (7%) |
| D3 | 67% | 59% | 85% |
| D1+D2 | 89% | 85% | 112% |
| D2+D3 | 85% | 87% | 113% |
| D1+D2+D3 | 83% | 65% | 73% |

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
