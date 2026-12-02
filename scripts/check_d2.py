#!/usr/bin/env python3
# check_d2.py    
#   Design 2's correctness check, run on a simulation log from the design's config.
#
# CHECKS:
#   - Events come in SAVE, RESTORE, AFTER order, one triple per interrupt.
#   - RESTORE writes back exactly what SAVE stored (history, RAS pos, count, top entry).
#   - AFTER (the cycle the main program's first lookup at mepc happens) still holds that state.
#   - How often the handler had changed the history/RAS by MRET.
#   - How often the mepc checkpoint differed from the live state at the trap (how often the
#     interrupt flushed instructions that had already updated the history/RAS).
import sys
from pathlib import Path

from trace import read_d2_events


def main(argv):
    if len(argv) != 2:
        print(f"usage: {Path(argv[0]).name} <simulation-log>", file=sys.stderr)
        return 2
    try:
        events = read_d2_events(argv[1])
    except (OSError, ValueError) as error:
        print(f"check_d2.py: {error}", file=sys.stderr)
        return 1
    if not events:
        print("check_d2.py: no BP_D2 records found (BPPreserve config? +verbose +intbp_d2=1?)",
              file=sys.stderr)
        return 1

    errors = []
    triples = []
    expected = ("SAVE", "RESTORE", "AFTER")
    for i in range(0, len(events), 3):
        group = events[i:i + 3]
        kinds = tuple(e["kind"] for e in group)
        if kinds != expected[:len(group)]:
            errors.append(f"line {group[0]['line_number']}: expected {expected}, got {kinds}")
            break
        if len(group) == 3:
            triples.append(group)
        else:
            # A run can end inside a handler only if the program exits from it
            errors.append(f"line {group[0]['line_number']}: log ends after {kinds}")

    handler_changed = 0
    flush_hist = flush_ras = 0
    for save, restore, after in triples:
        saved = (save["hist"], save["pos"], save["count"], save["top"])
        restored = (restore["hist"], restore["pos"], restore["count"], restore["top"])
        seen = (after["hist"], after["pos"], after["count"], after["top"])
        if restored != saved:
            errors.append(f"line {restore['line_number']}: restored {restored} != saved {saved}")
        if seen != restored:
            errors.append(f"line {after['line_number']}: state after MRET {seen} != restored {restored}")
        pre = (restore["pre_hist"], restore["pre_pos"], restore["pre_count"])
        if pre != restored[:3]:
            handler_changed += 1
        if save["hist"] != save["live_hist"]:
            flush_hist += 1
        if (save["pos"], save["count"]) != (save["live_pos"], save["live_count"]):
            flush_ras += 1

    n = len(triples)
    if errors:
        for error in errors[:20]:
            print(f"check_d2.py: {error}", file=sys.stderr)
        if len(errors) > 20:
            print(f"check_d2.py: ... {len(errors) - 20} more", file=sys.stderr)
        print(f"Design 2 FAILED ({len(errors)} errors over {n} interrupts)")
        return 1

    print(f"Design 2 passed: {n} interrupts; history and RAS after each MRET equal what was saved.")
    print(f"Handler had changed history/RAS pointer by MRET: {handler_changed}/{n}")
    print(f"Saved history differs from live history at the trap: {flush_hist}/{n}")
    print(f"Saved RAS pos/count differ from live at the trap:    {flush_ras}/{n}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
