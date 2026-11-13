#!/usr/bin/env python3
# trace.py
# RTL flag and measurement   
#
# WHAT THIS FILE IS
#   Reads the printouts our RTL adds to a simulation log (each misprediction, each change of the
#   handler-active signal, plus anything a design adds) and turns them into a list of events.
#   Every check script and parse.py imports it, so the log format is defined in one place.
#
# MUST PROVIDE
#   - The printout format, documented at the top of this file (it must match the printf lines
#     in the RTL).
#   - A function that takes a log file and returns its events in cycle order.
#   - Run on its own (python3 scripts/trace.py <log>): a short summary, e.g. counts per event type.
#
# DONE WHEN
#   - check_flag.py works on a real log from an interrupted run.
import sys

if __name__ == "__main__":
    sys.exit("trace.py: not implemented yet")
