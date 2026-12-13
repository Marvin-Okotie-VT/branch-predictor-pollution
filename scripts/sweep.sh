#!/usr/bin/env bash
# sweep.sh
# Evaluation    
#
# WHAT THIS SCRIPT IS
#   Runs a set of benchmark binaries on one or more configs and keeps the raw output.
#
# USAGE (from anywhere, Chipyard environment loaded)
#   nohup scripts/sweep.sh > ~/sweep.txt 2>&1 &
#   Override any setting with an environment variable, e.g.
#   CONFIGS="BPBaselineConfig BPPreserveConfig" INTERVALS="0 20" JOBS=2 scripts/sweep.sh
#
# WHAT IT DOES
#   1. Builds every benchmark binary at every interval (sw/Makefile naming).
#   2. Builds each config's simulator, one at a time; a config that fails to build is skipped.
#   3. Runs every config x benchmark x interval, JOBS at a time, and copies each run's .log
#      (RESULT line) and .out (printfs) into $SWEEP/<config>/. Design 2 configs get +intbp_d2=1.
#   4. Runs check_d2.py on Design 2 configs and check_d1.py on Design 1 configs -> checks.txt.
#   5. Runs parse.py -> results/<config>.csv and results/summary.md.
#   Each sweep gets a new folder (never overwrites), with the repo commit in commit.txt.
set -u

REPO=$(cd "$(dirname "$0")/.." && pwd)
: "${CHIPYARD:?CHIPYARD is not set}"
CONFIGS=${CONFIGS:-"BPBaselineConfig BPSuppressConfig BPPreserveLiveConfig BPPreserveConfig BPSuppressPreserveConfig BPSplitConfig"}
BENCHES=${BENCHES:-"qsort dhrystone crc32 edn statemate slre"}
INTERVALS=${INTERVALS:-"0 4 19 20 21 50"}
HANDLER=${HANDLER:-heavy}
JOBS=${JOBS:-3}
SWEEP=${SWEEP:-$HOME/sweeps/$(date +%Y%m%d-%H%M)}
SIMDIR=$CHIPYARD/sims/verilator
OUTROOT=$SIMDIR/output/chipyard.harness.TestHarness

mkdir -p "$SWEEP"
{ git -C "$REPO" rev-parse HEAD; git -C "$REPO" status --short; } > "$SWEEP/commit.txt"
echo "configs=$CONFIGS benches=$BENCHES intervals=$INTERVALS handler=$HANDLER" > "$SWEEP/settings.txt"
echo "sweep folder: $SWEEP"

# 1. Binaries (BENCHES in sw/Makefile must include every benchmark listed above)
for i in $INTERVALS; do
  make -C "$REPO/sw" --no-print-directory INTERVAL=$i HANDLER=$HANDLER benches \
    || { echo "!! binary build failed at INTERVAL=$i"; exit 1; }
done

# 2. Simulators
ok_configs=""
for cfg in $CONFIGS; do
  echo "== simulator $cfg ($(date +%H:%M))"
  if make -C "$SIMDIR" CONFIG=$cfg > "$SWEEP/build-$cfg.txt" 2>&1; then
    ok_configs="$ok_configs $cfg"
  else
    echo "!! $cfg failed to build; skipped (see $SWEEP/build-$cfg.txt)"
  fi
done

# 3. Runs, JOBS at a time
run_one() {
  local cfg=$1 bench=$2 i=$3 tag flags=""
  if [ "$i" = 0 ]; then tag=none; else tag=$HANDLER; fi
  local name=${bench}_i${i}_${tag}
  case $cfg in *Preserve*) flags="+intbp_d2=1" ;; esac
  mkdir -p "$SWEEP/$cfg"
  make -C "$SIMDIR" CONFIG=$cfg run-binary-hex BINARY="$REPO/sw/build/$name.riscv" \
    EXTRA_SIM_FLAGS="$flags" > "$SWEEP/$cfg/$name.make.txt" 2>&1
  cp "$OUTROOT.$cfg/$name.log" "$OUTROOT.$cfg/$name.out" "$SWEEP/$cfg/" 2>/dev/null
  echo "done $cfg $name ($(date +%H:%M)): $(grep -o 'check=[a-z]*' "$SWEEP/$cfg/$name.log" 2>/dev/null || echo 'NO RESULT')"
}
for cfg in $ok_configs; do
  for bench in $BENCHES; do
    for i in $INTERVALS; do
      while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n; done
      run_one "$cfg" "$bench" "$i" &
    done
  done
done
wait

# 4. Design checks
{
  for cfg in $ok_configs; do
    for bench in $BENCHES; do
      for i in $INTERVALS; do
        [ "$i" = 0 ] && continue
        f=$SWEEP/$cfg/${bench}_i${i}_${HANDLER}.out
        case $cfg in *Preserve*) echo "== check_d2 $cfg $bench $i"; python3 "$REPO/scripts/check_d2.py" "$f" ;; esac
        case $cfg in *Suppress*) echo "== check_d1 $cfg $bench $i"; python3 "$REPO/scripts/check_d1.py" "$f" ;; esac
      done
    done
  done
} > "$SWEEP/checks.txt" 2>&1
echo "checks: $(grep -c 'passed' "$SWEEP/checks.txt") of $(grep -c '^== ' "$SWEEP/checks.txt") passed -> $SWEEP/checks.txt"

# 5. Tables
python3 "$REPO/scripts/parse.py" "$SWEEP" "$REPO/results"
echo "finished $(date +%H:%M): $REPO/results/summary.md"
