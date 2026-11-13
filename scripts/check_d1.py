#!/usr/bin/env python3
# check_d1.py
# Design 1    
#
# WHAT THIS FILE IS
#   Design 1's correctness check, run on a simulation log from the design's config.
#
# WHY IT MATTERS
#   A predictor change never changes program output, so benchmarks passing doesn't prove the
#   design works. This check does.
#
# DONE WHEN
#   - It reports pass when no predictor table updates happen while the handler runs (and some do on the baseline); and fail otherwise.
#   - Uses scripts/trace.py to read the log; add any printouts the design needs to its RTL.
import sys

if __name__ == "__main__":
    sys.exit("check_d1.py: not implemented yet")
