#!/usr/bin/env python3
# check_flag.py
# Workstream B (RTL flag and measurement)    Owner: ________
#
# WHAT THIS FILE IS
#   Checks the handler-active signal against a log from an interrupted run
#   (e.g. qsort built with INTERVAL=4, run on BPTrackingCheckConfig).
#
# WHY IT MATTERS
#   Every design changes the predictor only while this signal is on. If it turns on late or off
#   early, all three designs would be measured wrong, and we might miss it.
#
# DONE WHEN
#   - It reports pass when every turn-on lines up with the first handler instruction, every
#     turn-off with the return to the main program, and the number of turn-ons equals the
#     interrupt count the program printed; and fail otherwise.
import sys

if __name__ == "__main__":
    sys.exit("check_flag.py: not implemented yet")
