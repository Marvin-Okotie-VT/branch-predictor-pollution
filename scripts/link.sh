#!/usr/bin/env bash
# link.sh: make a Chipyard checkout compile this repo's RTL and config files.
#
#   scripts/link.sh [chipyard_dir]          link   (default dir: $CHIPYARD)
#   scripts/link.sh --undo [chipyard_dir]   remove links and restore the pristine files
#
# Links every rtl/rocket/*.scala into rocket-chip's rocket/ folder and every
# rtl/config/*.scala into Chipyard's config/ folder, so new files are picked up automatically.
# Safe to rerun. Rerun after cloning and after pulling a new file into rtl/
# AI Assistance: Generated/refactored with assistance from Claude
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

UNDO=0
if [[ "${1:-}" == "--undo" ]]; then UNDO=1; shift; fi
CY_IN="${1:-${CHIPYARD:-}}"
[[ -n "$CY_IN" ]] || { echo "error: export CHIPYARD=<your Chipyard checkout> or pass it as an argument"; exit 1; }
CY="$(cd "$CY_IN" && pwd)"
RCDIR="$CY/generators/rocket-chip"
RC="$RCDIR/src/main/scala/rocket"
CFG="$CY/generators/chipyard/src/main/scala/config"

git -C "$RCDIR" rev-parse HEAD >/dev/null 2>&1 \
  || { echo "error: $RCDIR is not a git checkout"; exit 1; }

# Refuse to link against a different rocket-chip than the one our files came from.
if (( ! UNDO )); then
  want="$(tr -d '[:space:]' < "$REPO/rtl/ROCKET_CHIP_COMMIT")"
  have="$(git -C "$RCDIR" rev-parse HEAD)"
  if [[ "$want" != "$have" ]]; then
    echo "error: rocket-chip is at $have"
    echo "       our files were taken from $want"
    exit 1
  fi
fi

# repo file | file Chipyard compiles
shopt -s nullglob
MAP=()
for f in "$REPO"/rtl/rocket/*.scala; do MAP+=("rtl/rocket/${f##*/}|$RC/${f##*/}"); done
for f in "$REPO"/rtl/config/*.scala; do MAP+=("rtl/config/${f##*/}|$CFG/${f##*/}"); done
shopt -u nullglob

for entry in "${MAP[@]}"; do
  src="$REPO/${entry%%|*}"
  dst="${entry#*|}"
  dir="$(dirname "$dst")"
  name="$(basename "$dst")"

  # Does the upstream repo track this file (BTB.scala) or is it one we added (InterruptBP.scala)?
  tracked=0
  git -C "$dir" ls-files --error-unmatch "$name" >/dev/null 2>&1 && tracked=1

  if (( UNDO )); then
    if [[ -L "$dst" ]]; then
      rm "$dst"
      if (( tracked )); then
        git -C "$dir" checkout -- "$name"
        echo "restored $name"
      else
        echo "removed  $name"
      fi
    fi
    continue
  fi

  if [[ -L "$dst" ]]; then
    if [[ "$(readlink -f "$dst")" == "$(readlink -f "$src")" ]]; then
      echo "ok       $name"
      continue
    fi
    rm "$dst"   # stale link, e.g. from an old clone location
  elif [[ -e "$dst" ]]; then
    if (( ! tracked )); then
      echo "error: $dst exists and isn't from our repo; move it aside first"
      exit 1
    fi
    if ! git -C "$dir" diff --quiet -- "$name"; then
      echo "error: $dst has uncommitted local edits; save them, then run"
      echo "       git -C $dir checkout -- $name"
      exit 1
    fi
    rm "$dst"
  fi

  ln -s "$src" "$dst"
  touch "$src"   # newer mtime so make and sbt rebuild from the linked file
  echo "linked   $name -> ${src#"$REPO"/}"
done

(( UNDO )) || echo "Done. Rebuild with: make -C $CY/sims/verilator CONFIG=<config>"
