#!/usr/bin/env python3
# trace.py
# RTL flag and measurement   
#   Reads the printouts our RTL adds to a simulation log (each misprediction, each change of the
#   handler-active signal, plus anything a design adds) and turns them into a list of events.
#   Every check script and parse.py imports it, so the log format is defined in one place.


# LOG FORMAT
#   INTBP FLAG cycle=<decimal> hart=<decimal> old=<0|1> new=<0|1>
#              pc=<hex> target=<hex> cause=<hex>
#   INTBP COMMIT cycle=<decimal> hart=<decimal> pc=<hex> inst=<hex>
# Each event occupies one log line. Spaces after '=' are allowed.
# Unrelated simulator output is ignored.
#   BP_D2_SAVE hist=<hex> pos=<dec> count=<dec> top=<hex>
#              live_hist=<hex> live_pos=<dec> live_count=<dec>
#   BP_D2_RESTORE hist=<hex> pos=<dec> count=<dec> top=<hex>
#                 pre_hist=<hex> pre_pos=<dec> pre_count=<dec>
#   BP_D2_AFTER hist=<hex> pos=<dec> count=<dec> top=<hex>
#   (Design 2, BTB.scala; printed with +verbose +intbp_d2=1)

import argparse
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


# Match the event prefix, allowing other text before it on the log line
EVENT = re.compile(r"\bINTBP\s+([A-Z][A-Z0-9_]*)\s+(.*)") 
D1_UPDATE = re.compile(
    r"\bBP_D1_UPDATE\s+kind=(BTB|BHT)\s+outcome=(blocked|written)\s+"
    r"owner=(handler|main)\s+pc=0x([0-9a-fA-F]+)\s*$"
)

D2_EVENT = re.compile(r"\bBP_D2_(SAVE|RESTORE|AFTER)\s+(.*)")
D2_REQUIRED = {
    "SAVE": {"hist", "pos", "count", "top", "live_hist", "live_pos", "live_count"},
    "RESTORE": {"hist", "pos", "count", "top", "pre_hist", "pre_pos", "pre_count"},
    "AFTER": {"hist", "pos", "count", "top"},
}

# Extract numeric key=value fields, including padded decimal values.
FIELD = re.compile(
    r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*"
    r"(0[xX][0-9a-fA-F]+|[0-9]+)(?=\s|$)"
)

# Dictionary mapping event names to sets of field names
REQUIRED = {
    "FLAG": {"cycle", "hart", "old", "new", "pc", "target", "cause"},
    "COMMIT": {"cycle", "hart", "pc", "inst"},
}

# class for one parsed event
@dataclass # provides a constructor
class TraceEvent:
    kind: str          # Ex: "FLAG"
    fields: dict       # Ex: {"cycle": 138051, "hart": 0, }
    line_number: int   # The line number in the log

    # Helper function to access time stamp
    @property
    def cycle(self):
        return self.fields["cycle"]

   # Helper function to access hardware-thread ID
    @property
    def hart(self):
        return self.fields["hart"]

# Actual function that reads the log
def read_events(log_file):
    """
    Return parsed events; refect incomplete or malformed INTBP records.
    """
    events = []      # List that hold parsed objects
    last_cycle = {}  # Dictionary recording latest time stamp for each hart

    with Path(log_file).open(errors="replace") as log:
        for line_number, line in enumerate(log, start=1): # read line by line
            match = EVENT.search(line) # looks for INTBP event within line
            if match is None:
                continue # skip to next line

            kind, payload = match.groups() # gets event name and remaining text
            fields = {}

            for field in FIELD.finditer(payload):
                name, value = field.groups()
                if name in fields:
                    raise ValueError(
                        f"line {line_number}: duplicate field {name}"
                    )

                base = 16 if value.lower().startswith("0x") else 10
                fields[name] = int(value, base)

            # Don't silently accept textx that the field parser missed.
            if FIELD.sub("", payload).strip():
                raise ValueError(
                    f"line {line_number}: malformed {kind} record"
                )

            required = REQUIRED.get(kind, {"cycle", "hart"})
            missing = required - fields.keys()
            if missing:
                raise ValueError(
                    f"line {line_number}: missing fields {sorted(missing)}"
                )

            if kind == "FLAG":
                if (fields["old"], fields["new"]) not in {(0,1), (1,0)}:
                    raise ValueError(
                        f"line {line_number}: invalid flag transition"
                    )

            event = TraceEvent(kind, fields, line_number)

            # A timestamp moving backward on one hart needs investigation
            previous = last_cycle.get(event.hart)
            if previous is not None and event.cycle < previous:
                raise ValueError(
                    f"line {line_number}: timestamp moved backward"
                )
            last_cycle[event.hart] = event.cycle
            events.append(event)

        return sorted(events, key=lambda event: (event.cycle, event.line_number))


def read_d1_updates(log_file):
    """Return parsed Design 1 table-update records in log order."""
    updates = []
    with Path(log_file).open(errors="replace") as log:
        for line_number, line in enumerate(log, start=1):
            if "BP_D1_UPDATE" not in line:
                continue
            match = D1_UPDATE.search(line.strip())
            if match is None:
                raise ValueError(f"line {line_number}: malformed BP_D1_UPDATE record")
            kind, outcome, owner, pc = match.groups()
            updates.append({
                "kind": kind,
                "outcome": outcome,
                "owner": owner,
                "pc": int(pc, 16),
                "line_number": line_number,
            })
    return updates

def read_d2_events(log_file):
    """Return Design 2 save/restore records in log order: [{"kind": ..., <fields>...}]."""
    events = []
    with Path(log_file).open(errors="replace") as log:
        for line_number, line in enumerate(log, start=1):
            match = D2_EVENT.search(line)
            if match is None:
                continue
            kind, payload = match.groups()
            fields = {}
            for field in FIELD.finditer(payload):
                name, value = field.groups()
                base = 16 if value.lower().startswith("0x") else 10
                fields[name] = int(value, base)
            if FIELD.sub("", payload).strip():
                raise ValueError(f"line {line_number}: malformed BP_D2_{kind} record")
            missing = D2_REQUIRED[kind] - fields.keys()
            if missing:
                raise ValueError(f"line {line_number}: BP_D2_{kind} missing fields {sorted(missing)}")
            fields["kind"] = kind
            fields["line_number"] = line_number
            events.append(fields)
    return events

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", help="Simulator log containing INTBP records")
    args = parser.parse_args()

    try:
        events = read_events(args.log)
    except (OSError, ValueError) as error:
        parser.exit(1, f"trace.py: {error}\n")

    if not events:
        parser.exit(1, "trace.py: no INTBP events found\n")

    print(f"Parsed {len(events)} events")
    print(f"Cycle range: {events[0].cycle} to {events[-1].cycle}")

    for kind, count in sorted(Counter(e.kind for e in events).items()):
        print(f"{kind}: {count}")

    timer_entries = sum(
        e.kind == "FLAG"
        and e.fields["new"] == 1
        and e.fields["cause"] == 0x8000000000000007
        for e in events
    )

    print(f"Machine timer interrupt entries: {timer_entries}")

if __name__ == "__main__":
    main()