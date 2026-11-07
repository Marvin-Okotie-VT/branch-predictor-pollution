#!/usr/bin/env bash
# check-baseline-verilog.sh
# Workstream A (build and baseline)    Owner: ________
# Project background: README.md, "Project context". Read that first.
#
# WHAT THIS SCRIPT IS
#   A regression check: it proves our RTL changes add no hardware when every design is switched off.
#
# WHY IT MATTERS
#   Make sure none of the three design changes leaks into the baseline
#
# MUST PROVIDE
#   - `scripts/check-baseline-verilog.sh --record`: builds BPBaselineConfig and saves a fingerprint
#     of its generated Verilog to a file committed in scripts/.
#   - `scripts/check-baseline-verilog.sh`: rebuilds and compares. Exit 0 if identical, nonzero if not.
#   Everyone runs this before opening a merge request.
#
# DONE WHEN
#   - Recorded on the baseline-src code, and passes on an unchanged rebuild.
#   - Still passes after Workstream B adds its parameters (they default to off).
#   - Fails if you deliberately change baseline behavior (try it once, then revert).
#
# POINTERS
#   - Chipyard writes each config's Verilog under its sims/verilator/generated-src folder.
#   - Two builds of identical code can differ in timestamps or paths; make sure the fingerprint ignores that.
echo "check-baseline-verilog.sh: not implemented yet" >&2
exit 1
