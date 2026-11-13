#!/usr/bin/env bash
# check-baseline-verilog.sh
# Record with --record once on the baseline design, then run without arguments
# to compare the current generated hardware against that committed fingerprint.
set -euo pipefail

usage() {
  echo "Usage: $0 [--record]" >&2
  echo "Set CHIPYARD to the course Chipyard checkout before running." >&2
}

if (($# > 1)) || { (($# == 1)) && [[ "$1" != "--record" ]]; }; then
  usage
  exit 2
fi

record=0
if (($# == 1)); then
  record=1
fi

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
chipyard="${CHIPYARD:-}"
if [[ -z "$chipyard" || ! -d "$chipyard" ]]; then
  echo "error: set CHIPYARD to your Chipyard checkout" >&2
  exit 1
fi

if [[ ! -f "$chipyard/env.sh" || ! -d "$chipyard/sims/verilator" ]]; then
  echo "error: CHIPYARD does not look like a Chipyard checkout: $chipyard" >&2
  exit 1
fi

# Chipyard's env.sh activates its Conda environment. Initialize Conda first
# when invoked from a shell that has the conda executable but not its hook.
if ! declare -F conda >/dev/null && command -v conda >/dev/null 2>&1; then
  conda_base="$(conda info --base)"
  if [[ -f "$conda_base/etc/profile.d/conda.sh" ]]; then
    source "$conda_base/etc/profile.d/conda.sh"
  fi
fi
set +u
source "$chipyard/env.sh"
set -u

make -C "$chipyard/sims/verilator" CONFIG=BPBaselineConfig

generated="$chipyard/sims/verilator/generated-src/chipyard.harness.TestHarness.BPBaselineConfig"
if [[ ! -d "$generated" ]]; then
  echo "error: expected generated Verilog directory was not created: $generated" >&2
  exit 1
fi

fingerprint="$repo/scripts/baseline-verilog.sha256"
temporary="$(mktemp)"
trap 'rm -f "$temporary"' EXIT

(
  cd "$generated"
  find . -type f \( -name '*.v' -o -name '*.sv' \) -print0 \
    | LC_ALL=C sort -z \
    | while IFS= read -r -d '' f; do
        # Drop Chisel source-location comments (// @[path:line:col]) and normalize Scala file
        # references in assertion messages. Both contain the builder's absolute path and line
        # numbers, which change without any hardware change.
        h="$(sed -E -e 's#[[:space:]]*// @\[[^]]*\]##' \
                    -e 's#[A-Za-z0-9_./-]*\.scala(:[0-9]+)*#<src>#g' "$f" | sha256sum | cut -d' ' -f1)"
        printf '%s  %s\n' "$h" "$f"
      done
) > "$temporary"

if [[ ! -s "$temporary" ]]; then
  echo "error: no generated Verilog/SystemVerilog files found under $generated" >&2
  exit 1
fi

if ((record)); then
  cp "$temporary" "$fingerprint"
  echo "Recorded $(wc -l < "$fingerprint") generated HDL files in ${fingerprint#"$repo"/}"
elif [[ ! -f "$fingerprint" ]]; then
  echo "error: no baseline fingerprint found at ${fingerprint#"$repo"/}" >&2
  echo "       establish it from the baseline design with: $0 --record" >&2
  exit 1
elif diff -u "$fingerprint" "$temporary"; then
  echo "Baseline Verilog matches ${fingerprint#"$repo"/} ($(wc -l < "$temporary") files)"
else
  echo "error: generated baseline Verilog differs from ${fingerprint#"$repo"/}" >&2
  echo "       inspect the diff above; use --record only to intentionally replace the baseline" >&2
  exit 1
fi
