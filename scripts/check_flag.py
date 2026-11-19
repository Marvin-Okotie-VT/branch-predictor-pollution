#!/usr/bin/env python3
# check_flag.py
# Workstream B (RTL flag and measurement)    Owner: Ahmed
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
import argparse
import re
from bisect import bisect_left, bisect_right
from pathlib import Path
from trace import read_events

TIMER_CAUSE = 0x8000000000000007
MRET = 0x30200073

def check(log_file, trap_entry, mret_pc):
    """
    Check flag transitions against retirement records fora  single hart.
    """
    events = read_events(log_file)

    if not events:
        raise ValueError("no trace events found")

    if {event.hart for event in events} != {0}:
        raise ValueError("this checker expects hart 0 only")

    commits = [event for event in events if event.kind == "COMMIT"]
    cycles = [event.cycle for event in commits]

    if not commits:
        raise ValueError("no COMMIT records found")

    active = False
    entry = None
    timer_pairs = []
    other_pairs = 0

    # Check all flag transitions, including startup software interrupts.
    for event in events:
        if event.kind != "FLAG":
            continue

        old = event.fields["old"]
        new = event.fields["new"]

        if (old, new) not in {(0,1), (1,0)}:
            raise ValueError(
                f"line {event.line_number}: invalid flag transition"
            )

        if old != int(active):
            raise ValueError(
                f"line {event.line_number}: inconsistent flag state"
            )

        if new == 1:
            if not (event.fields["cause"] & (1 << 63)):
                raise ValueError("flag entry does not have an interrupt cause")
            entry = event
        else:
            if entry is None:
                raise ValueError("flag return without an entry")

            if entry.fields["cause"] == TIMER_CAUSE:
                timer_pairs.append((entry, event))
            else:
                other_pairs += 1

            entry = None

        active = bool(new)

    if active:
        raise ValueError("trace ends with the handler flag active")

    if not timer_pairs:
        raise ValueError("no completed timer interrupts found")

    text = Path(log_file).read_text(errors="replace")

    # Read the actual software count rather than assuming a fixed value.
    reports = re.findall(
        r"\binterval_ticks=(\d+)\s+irqs=(\d+)\b",
        text
    )

    if len(reports) != 1:
        raise ValueError("expected exactly one qsort interrupt summary")

    interval, software_count = map(int, reports[0])

    if interval <=0:
        raise ValueError("expected interrupts to be enabled")

    if len(timer_pairs) != software_count:
        raise ValueError(
            f"timer entries={len(timer_pairs)}, "
            f"software irqs={software_count}"
        )

    if "*** PASSED ***" not in text:
        raise ValueError("simulation success marker is missing")

    for number, (start, end) in enumerate(timer_pairs, start =1):
        label = f"timer interrupts {number}"

        if end.cycle <= start.cycle:
            raise ValueError(f"{label}: invalid entry/return timsestamps")

        if start.fields["target"] != trap_entry:
            raise ValueError(f"{label}: unexpected trap-entry target")

        # Locate the first retired instruction at or after interrupt entry.
        first_index = bisect_left(cycles, start.cycle)

        if first_index == len(commits):
            raise ValueError(f"{label}: no handler retirement")

        first = commits[first_index]

        if first.fields["pc"] != trap_entry or first.cycle >= end.cycle:
            raise ValueError(
                f"{label}: first handler retirement is not trap_entry"
            )

        if end.fields["pc"] != mret_pc:
            raise ValueError(f"{label}: flag cleared at the wrong PC")

        # Check instructions retiring in the same cycle as flag clearing.
        left = bisect_left(cycles, end.cycle)
        right = bisect_right(cycles, end.cycle)

        returns = [
            event
            for event in commits[left:right]
            if event.fields["pc"] == mret_pc
            and event.fields["inst"] == MRET
        ]

        if len(returns) != 1:
            raise ValueError(
                f"{label}: flag clearing does not coincide with retired MRET"
            )

        # Marvin's harness returns to the interrupted PC unchanged.
        if end.fields["target"] != start.fields["pc"]:
            raise ValueError(
                f"{label}: return target differs from interrupted PC"
            )

        if right == len(commits):
            raise ValueError(f"{label}: no retirement after return")

        if commits[right].fields["pc"] != end.fields["target"]:
            raise ValueError(f"{label}: first resumed instruction has wrong PC")

    print(f"PASS: {len(timer_pairs)} timer interrupt pairs checked")
    print(f"Software interrupt count matches: {software_count}")
    print(f"Trap entry, retiring MRET, and resumed PC checks passed")
    print(f"Other interrupt pairs checked for transition consistency: {other_pairs}")
    print("Scope: retirement-level checks; frontend fetch timing is not checked")


def main():
    parser = argparse.ArgumentParser(
        description="Check interrupt flag transition against retired instructions"
    )
    parser.add_argument("log", help="Simulation log")
    parser.add_argument(
        "--trap-entry", required=True, type=lambda value: int(value, 0)
    )
    parser.add_argument(
        "--mret-pc", required=True, type=lambda value: int(value, 0)
    )
    args = parser.parse_args()

    try:
        check(args.log, args.trap_entry, args.mret_pc)
    except (OSError, ValueError) as error:
        parser.exit(1, f"FAIL: {error}\n")


if __name__ == "__main__":
    main()
