#!/usr/bin/env python3
# parse.py
# Evaluation    
#
# WHAT THIS FILE IS
#   Turns a sweep's raw logs into one results table (CSV) per config in results/.
#
# MUST PROVIDE
#   - One row per run: benchmark, interval, handler, and the values from the RESULT line.
#   - Derived columns: slowdown against the same benchmark's no-interrupt run (handler cycles
#     taken out), and mispredictions in the window after each interrupt (from trace.py).
#   - Column names documented at the top of this file (plot.py reads them).
#
# DONE WHEN
#   - results/<config>.csv exists for the baseline and each design.
import sys

if __name__ == "__main__":
    sys.exit("parse.py: not implemented yet")
