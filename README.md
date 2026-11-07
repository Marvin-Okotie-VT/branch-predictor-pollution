# Salvador Gallardo, Marvin Okotie, Ahmed Tawfig

Commit all project code to this repository. If you used any other software or dependencies, include a list as a separate "Dependencies.md" file.

For each project milestone, update the respective Milestone_X md file to comment on the original planned timeline of the project, the current project status, any challenges in your development, and any changes to your plan.
## Project context

**Mitigating Interrupt-Induced Branch Predictor Pollution for Embedded Workloads on the RISC-V Rocket Core.**

An interrupt handler shares the branch predictor with the program it interrupts. While the handler runs, it overwrites predictor state the main program had learned, so the main program mispredicts more after each interrupt until the predictor relearns. Embedded systems can take interrupts every few thousand cycles, so the predictor may never fully recover.

We modify Rocket's branch predictor in three ways:

1. **Training suppression:** the handler can use the predictor but can't update it.
2. **History and RAS preservation:** save the branch history and return-address stack when the interrupt is taken and restore them when the handler returns.
3. **Separate handler predictor:** the handler gets its own small predictor.

We compare each against unmodified Rocket by running bare-metal benchmarks under a periodic timer interrupt in Verilator simulation. The interrupt period ranges from rare to every few thousand cycles, with a trivial and a heavy handler. We measure the main program's slowdown and mispredictions, how quickly the predictor recovers after each interrupt, handler time, and each design's hardware cost.

## Repository layout

| Path | What it is |
| --- | --- |
| `rtl/rocket/` | Copies of rocket-chip's `BTB.scala`, `Frontend.scala`, `RocketCore.scala` (pristine at tag `baseline-src`) and `InterruptBP.scala` |
| `rtl/ROCKET_CHIP_COMMIT` | The rocket-chip commit those copies came from |
| `rtl/config/` | `BPPollutionConfigs.scala`: the Chipyard configs (baseline and one per design) |
| `sw/` | Bare-metal timer-interrupt harness, handlers, benchmarks, Makefile |
| `scripts/` | `link.sh`, `check-baseline-verilog.sh`, sweep and parse scripts |
| `results/` | Parsed results and plots only; raw logs stay on the server |
| `Milestone_*.md` | Milestone reports |

`git diff baseline-src -- rtl/` is exactly our RTL change. Never commit inside Chipyard or rocket-chip.

## Setup

```
git clone git@code.vt.edu:ece5504_f26/final-project-repositories/ahmed-marvin-salvador.git
echo 'export CHIPYARD=$HOME/rocket/chipyard' >> ~/.bashrc && source ~/.bashrc   # adjust if yours differs
git -C $CHIPYARD/generators/rocket-chip rev-parse HEAD    # must match rtl/ROCKET_CHIP_COMMIT
cd ahmed-marvin-salvador && scripts/link.sh
```

`link.sh` makes your Chipyard compile the repo's copies of our files (it replaces Chipyard's copies with links to ours). Rerun it after pulling a new file into `rtl/` or resetting Chipyard. After every pull or branch switch, rebuild the simulator before running it: a simulator only contains the code as it was when it was built.

## Branch-misprediction counter smoke test

From the project repository root, load the Chipyard environment, compile the small test, and run it on the baseline simulator:

```
source "$(conda info --base)/etc/profile.d/conda.sh"
source "$CHIPYARD/env.sh"
mkdir -p sw/build
riscv64-unknown-elf-gcc -O2 -Wall -Wextra -march=rv64imafdc -mabi=lp64d \
  -static -specs=htif_nano.specs sw/counter-smoke.c -o sw/build/counter-smoke.riscv
make -C "$CHIPYARD/sims/verilator" CONFIG=BPBaselineConfig \
  BINARY="$PWD/sw/build/counter-smoke.riscv" run-binary-fast
```

The test configures `mhpmcounter3` for Rocket's branch-misprediction event, runs 2,048 data-dependent conditional branches, and prints the counter. The reported count should be nonzero; its exact value can vary with predictor state.

## Baseline Verilog regression check

Set `CHIPYARD` to the course repo . Record the reference fingerprint once from the baseline design:

```
export CHIPYARD="$HOME/rocket/chipyard"
scripts/check-baseline-verilog.sh --record
```

Commit `scripts/baseline-verilog.sha256` with the project changes. For later checks, run the script without arguments:

```ls -
scripts/check-baseline-verilog.sh
```

The script builds `BPBaselineConfig` if needed and compares the paths and SHA-256 hashes of its generated Verilog/SystemVerilog files with the committed fingerprint. A mismatch exits nonzero and prints the differing files. Investigate mismatches; do not use `--record` to silence an unexplained difference. Re-record only when intentionally establishing a new baseline.
