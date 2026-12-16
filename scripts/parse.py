#!/usr/bin/env python3
# parse.py
#   Turns a sweep's raw logs into one results table (CSV) per config in results/, plus a
#   summary (results/summary.md) with the per-interrupt numbers
#
# USAGE
#   python3 scripts/parse.py <sweep-folder> [results-folder]     (sweep.sh runs it at the end)
#
# COLUMNS (results/<config>.csv; plot.py reads these names)
#   bench interval interval_cycles handler irqs cycles instret dirmiss tgtmiss
#   h_cycles h_instret h_dirmiss h_tgtmiss check        from the RESULT line
#   main_cycles, main_dir, main_tgt     totals minus the handler's share (trap entry/exit in
#                                       crt.S stays in main, the same for every config)
#   slowdown_pct        main_cycles vs the BASELINE's interval-0 run of that benchmark
#   extra_dir, extra_tgt                main mispredictions minus that baseline interval-0 run's
#                       (one common reference for every config: the designs only act during
#                       interrupts, and a config's own interval-0 run differs from the baseline
#                       only through the boot ROM's single interrupt before the program starts)
#   extra_dir_per_irq, extra_tgt_per_irq
#   h_cycles_per_irq

import csv
import sys
from collections import defaultdict
from pathlib import Path

NAMES = {
    "BPBaselineConfig": "Baseline",
    "BPSuppressConfig": "D1 suppress",
    "BPPreserveLiveConfig": "D2 live copy",
    "BPPreserveConfig": "D2 mepc copy",
    "BPSuppressPreserveConfig": "D1+D2",
    "BPSplitConfig": "D3 split",
    "BPSplitPreserveConfig": "D2+D3",
    "BPSuppressSplitPreserveConfig": "D1+D2+D3",
}
RAW = ["bench", "interval", "interval_cycles", "handler", "irqs", "cycles", "instret",
       "dirmiss", "tgtmiss", "h_cycles", "h_instret", "h_dirmiss", "h_tgtmiss", "check"]
DERIVED = ["main_cycles", "main_dir", "main_tgt", "slowdown_pct", "extra_dir",
           "extra_dir_per_irq", "extra_tgt", "extra_tgt_per_irq", "h_cycles_per_irq"]
# Neighbouring intervals averaged as one point, to smooth out where the interrupts happen to land
GROUPS = [((19, 20, 21), "~10K cyc (19-21 ticks)"), ((49, 50, 51), "~25K cyc (49-51 ticks)")]


def read_results(sweep):
    rows = defaultdict(list)
    for log in sorted(Path(sweep).glob("*/*.log")):
        for line in log.open(errors="replace"):
            if "RESULT " not in line:
                continue
            d = dict(kv.split("=", 1) for kv in line[line.index("RESULT "):].split()[1:])
            for k in RAW:
                if k not in ("bench", "handler", "check"):
                    d[k] = int(d[k])
            rows[log.parent.name].append(d)
    return rows


def derive(rows):
    for runs in rows.values():
        for r in runs:
            r["main_dir"] = r["dirmiss"] - r["h_dirmiss"]
            r["main_tgt"] = r["tgtmiss"] - r["h_tgtmiss"]
    ref = {r["bench"]: r for r in rows.get("BPBaselineConfig", []) if r["interval"] == 0}
    for cfg, runs in rows.items():
        for r in runs:
            r["main_cycles"] = r["cycles"] - r["h_cycles"]
            r["main_dir"] = r["dirmiss"] - r["h_dirmiss"]
            r["main_tgt"] = r["tgtmiss"] - r["h_tgtmiss"]
            r["h_cycles_per_irq"] = round(r["h_cycles"] / r["irqs"], 1) if r["irqs"] else 0
            base = ref.get(r["bench"])
            if base is None:
                for k in ("slowdown_pct", "extra_dir", "extra_tgt", "extra_dir_per_irq", "extra_tgt_per_irq"):
                    r[k] = ""
                continue
            r["slowdown_pct"] = round(100 * (r["main_cycles"] - base["cycles"]) / base["cycles"], 2)
            r["extra_dir"] = r["main_dir"] - base["main_dir"]
            r["extra_tgt"] = r["main_tgt"] - base["main_tgt"]
            r["extra_dir_per_irq"] = round(r["extra_dir"] / r["irqs"], 2) if r["irqs"] else ""
            r["extra_tgt_per_irq"] = round(r["extra_tgt"] / r["irqs"], 2) if r["irqs"] else ""


def per_irq(runs, bench, intervals, key):
    sel = [r for r in runs if r["bench"] == bench and r["interval"] in intervals and r["irqs"]]
    if not sel or any(r[key] == "" for r in sel):
        return ""
    return f"{sum(r[key] for r in sel) / sum(r['irqs'] for r in sel):.2f}"


def write_summary(rows, path, sweep):
    order = [c for c in NAMES if c in rows] + sorted(c for c in rows if c not in NAMES)
    present = {r["interval"] for runs in rows.values() for r in runs} - {0}
    groups = [(g, label) for g, label in GROUPS if len(present & set(g)) > 1]
    grouped = {i for g, _ in groups for i in g}
    cols = [(f"{i} ticks ({i * 500:,} cyc)", (i,)) for i in present - grouped]
    cols += [(label, g) for g, label in groups]
    cols.sort(key=lambda c: c[1][len(c[1]) // 2])   # by interval (a group's middle one)
    benches = sorted({r["bench"] for runs in rows.values() for r in runs})
    total = sum(len(v) for v in rows.values())
    passed = sum(r["check"] == "pass" for v in rows.values() for r in v)

    out = [f"# Preliminary results ({Path(sweep).name})", "",
           f"Runs: {total}, check=pass: {passed}. Heavy handler. Values are extra main-program "
           "mispredictions per interrupt (main = total - handler), relative to the baseline's "
           "no-interrupt run (the same reference for every config). Lower is better. Slowdown is main-program cycles vs the "
           "no-interrupt run, so it includes trap entry/exit overhead.", ""]
    for bench in benches:
        for title, key in (("Extra direction mispredictions per interrupt", "extra_dir"),
                           ("Extra target mispredictions per interrupt", "extra_tgt")):
            out += [f"## {bench}: {title.lower()}", "",
                    "| Config | " + " | ".join(c for c, _ in cols) + " |",
                    "|---|" + "---|" * len(cols)]
            for cfg in order:
                cells = [per_irq(rows[cfg], bench, iv, key) for _, iv in cols]
                out.append(f"| {NAMES.get(cfg, cfg)} | " + " | ".join(cells) + " |")
            out.append("")
        out += [f"## {bench}: main-program slowdown (%)", "",
                "| Config | " + " | ".join(c for c, _ in cols) + " |", "|---|" + "---|" * len(cols)]
        for cfg in order:
            cells = []
            for _, iv in cols:
                sel = [r for r in rows[cfg] if r["bench"] == bench and r["interval"] in iv]
                vals = [r["slowdown_pct"] for r in sel if r["slowdown_pct"] != ""]
                cells.append(f"{sum(vals) / len(vals):.2f}" if vals else "")
            out.append(f"| {NAMES.get(cfg, cfg)} | " + " | ".join(cells) + " |")
        out.append("")
        base = rows.get("BPBaselineConfig", [])
        for g, _ in GROUPS:
            band = [r["main_dir"] for r in base if r["bench"] == bench and r["interval"] in g]
            if len(band) > 1:
                out += [f"Baseline noise band ({bench}, {g[0]}-{g[-1]} ticks): main direction "
                        f"mispredictions {min(band):,} to {max(band):,} (spread {max(band) - min(band)}).", ""]
    Path(path).write_text("\n".join(out))


def main(argv):
    if len(argv) not in (2, 3):
        print(f"usage: {Path(argv[0]).name} <sweep-folder> [results-folder]", file=sys.stderr)
        return 2
    sweep = argv[1]
    results = Path(argv[2] if len(argv) == 3 else Path(__file__).resolve().parent.parent / "results")
    rows = read_results(sweep)
    if not rows:
        print(f"parse.py: no RESULT lines under {sweep}", file=sys.stderr)
        return 1
    derive(rows)
    results.mkdir(parents=True, exist_ok=True)
    for cfg, runs in rows.items():
        runs.sort(key=lambda r: (r["bench"], r["interval"]))
        with (results / f"{cfg}.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=RAW + DERIVED)
            w.writeheader()
            w.writerows(runs)
    write_summary(rows, results / "summary.md", sweep)
    bad = [(c, r["bench"], r["interval"]) for c, v in rows.items() for r in v if r["check"] != "pass"]
    print(f"parse.py: {sum(len(v) for v in rows.values())} runs -> {results}/<config>.csv, summary.md")
    if bad:
        print(f"parse.py: check failed in {bad}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
