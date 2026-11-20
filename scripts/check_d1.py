#!/usr/bin/env python3
# Design 1 update check. Run on a log from an interrupt-driven BPSuppressConfig workload.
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
from collections import Counter
from pathlib import Path

from trace import read_d1_updates


def main(argv):
    if len(argv) != 2:
        print(f"usage: {Path(argv[0]).name} <simulation-log>", file=sys.stderr)
        return 2
    try:
        events = read_d1_updates(argv[1])
    except (OSError, ValueError) as error:
        print(f"check_d1.py: {error}", file=sys.stderr)
        return 1
    if not events:
        print("check_d1.py: no Design 1 update records found", file=sys.stderr)
        return 1

    counts = Counter((event["kind"], event["outcome"], event["owner"]) for event in events)
    required = {
        ("BTB", "blocked", "handler"),
        ("BTB", "written", "main"),
        ("BHT", "blocked", "handler"),
        ("BHT", "written", "main"),
    }
    missing = required - counts.keys()
    if missing:
        details = ", ".join(f"{kind} {outcome} owner={owner}" for kind, outcome, owner in sorted(missing))
        print(f"check_d1.py: missing update evidence: {details}", file=sys.stderr)
        return 1
    if any(outcome == "written" and owner == "handler" for _, outcome, owner in counts):
        print("check_d1.py: handler-originated table write detected", file=sys.stderr)
        return 1
    if any(outcome == "blocked" and owner == "main" for _, outcome, owner in counts):
        print("check_d1.py: main-program table update was blocked", file=sys.stderr)
        return 1

    print("Design 1 passed: handler BTB/BHT updates were blocked; main-program updates were written.")
    for (kind, outcome, owner), count in sorted(counts.items()):
        print(f"{kind} {outcome} owner={owner}: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
