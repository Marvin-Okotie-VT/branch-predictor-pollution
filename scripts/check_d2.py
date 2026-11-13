#!/usr/bin/env python3
# check_d2.py
# Design 2    
#
# WHAT THIS FILE IS
#   Design 2's correctness check, run on a simulation log from the design's config.
#
# WHY IT MATTERS
#   A predictor change never changes program output, so benchmarks passing doesn't prove the
#   design works. This check does.
#
# DONE WHEN
#   - It reports pass when the history and RAS right after each return equal what was saved at interrupt entry; and fail otherwise.
#   - Uses scripts/trace.py to read the log; add any printouts the design needs to its RTL.
import sys

if __name__ == "__main__":
    sys.exit("check_d2.py: not implemented yet")
