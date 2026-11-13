#!/usr/bin/env bash
# sweep.sh
# Evaluation    
#
# WHAT THIS SCRIPT IS
#   Runs a set of benchmark binaries on one or more configs and keeps the raw output.
#
# WHY IT MATTERS
#   Every result in the report comes from these runs, so they must be repeatable: same binaries
#   on every config, and a record of exactly which code produced each log.
#
# MUST PROVIDE
#   - Inputs: config name(s) and binaries (as named by sw/Makefile).
#   - Raw logs in one folder per config on the server (not committed), never overwriting an
#     earlier run, with the repo commit recorded next to them.
#   - A few runs at a time, so the shared server isn't overloaded.
#
# DONE WHEN
#   - A baseline sweep over every benchmark, interval and handler completes.
#
# POINTERS
#   - Long sweeps: run inside tmux so a dropped SSH session doesn't stop them.
echo "sweep.sh: not implemented yet" >&2
exit 1
