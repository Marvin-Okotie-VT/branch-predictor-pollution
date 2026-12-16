#!/usr/bin/env python3
# plot.py
#   Makes the report's figures and its reduction table from results/<config>.csv
#   (written by parse.py) into results/plots/.
#
# USAGE
#   python3 scripts/plot.py [results-folder]          (default: results)
#
# OUTPUT (results/plots/)
#   fig_dhrystone_qsort.png   Figure 1: Dhrystone and qsort, shared y axis
#   fig_embench.png           Figure 2: crc32, edn, statemate, slre
#   reduction_table.md        % of the baseline's extra mispredictions each config removes, per
#                             benchmark at 4 ticks, ~10K and ~25K cycles; plus handler
#                             mispredictions per interrupt by config
#   reduction_table.csv       the same numbers, one row per benchmark, config and interval
#
# Plot Interpretation:
#   Extra main-program mispredictions per interrupt at ~10K cycles between interrupts: the
#   19, 20 and 21-tick runs pooled (sum of extra mispredictions / sum of interrupts, the same
#   way parse.py averages them). Each bar stacks direction mispredictions (BHT and history) and
#   target mispredictions (BTB and RAS). A negative part is drawn below zero.
#   The shaded strip is the range of the baseline's three runs, each taken on its own: the
#   spread that comes only from where the interrupts happen to land.

import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

CONFIGS = [   # bar order: baseline, single designs, then combinations
    ("BPBaselineConfig", "Baseline"),
    ("BPSuppressConfig", "D1"),
    ("BPPreserveLiveConfig", "D2 live"),
    ("BPPreserveConfig", "D2 mepc"),
    ("BPSplitConfig", "D3"),
    ("BPSuppressPreserveConfig", "D1+D2"),
    ("BPSplitPreserveConfig", "D2+D3"),
    ("BPSuppressSplitPreserveConfig", "D1+D2+D3"),
]
POINTS = [((4,), "4 ticks (2K cyc)"), ((19, 20, 21), "~10K cyc"), ((49, 50, 51), "~25K cyc")]
BAR_POINT = (19, 20, 21)
BENCH_ORDER = ["qsort", "dhrystone", "crc32", "edn", "statemate", "slre"]

DIR_COLOR = "#257de0"     # categorical slot 1 (validated pair with slot 2)
TGT_COLOR = "#f47230"     # categorical slot 2
BAND_COLOR = "#d9d9d9"
TEXT = "#191919"
GRID = "#e6e6e6"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "axes.edgecolor": "#999999", "axes.labelcolor": TEXT,
    "xtick.color": TEXT, "ytick.color": TEXT, "text.color": TEXT,
    "savefig.dpi": 300,
})


def load(results):
    data = {}
    for cfg, _ in CONFIGS:
        f = Path(results) / f"{cfg}.csv"
        if f.exists():
            data[cfg] = list(csv.DictReader(f.open()))
    return data


def runs(data, cfg, bench, intervals):
    return [r for r in data.get(cfg, [])
            if r["bench"] == bench and int(r["interval"]) in intervals
            and int(r["irqs"]) > 0 and r["extra_dir"] != ""]


def pooled(data, cfg, bench, intervals):
    """(direction, target) extra mispredictions per interrupt, pooled over the intervals."""
    sel = runs(data, cfg, bench, intervals)
    if not sel:
        return None
    n = sum(int(r["irqs"]) for r in sel)
    return (sum(int(r["extra_dir"]) for r in sel) / n,
            sum(int(r["extra_tgt"]) for r in sel) / n)


def band(data, bench, intervals):
    """Range of the baseline's total extra per interrupt over its separate runs."""
    sel = runs(data, "BPBaselineConfig", bench, intervals)
    if len(sel) < 2:
        return None
    tot = [(int(r["extra_dir"]) + int(r["extra_tgt"])) / int(r["irqs"]) for r in sel]
    return min(tot), max(tot)


def noise_per_irq(data, bench, intervals):
    """Run-to-run noise at a point, per interrupt. Where interrupts land moves a run's total
    main-program mispredictions by about the same count at any interval, so the largest spread
    of the baseline's grouped runs (19-21, 49-51 ticks) is divided by the interrupts per run
    at this point."""
    spread = 0
    for ivs, _ in POINTS:
        sel = runs(data, "BPBaselineConfig", bench, ivs)
        if len(sel) > 1:
            tot = [int(r["main_dir"]) + int(r["main_tgt"]) for r in sel]
            spread = max(spread, max(tot) - min(tot))
    sel = runs(data, "BPBaselineConfig", bench, intervals)
    if not sel or not spread:
        return None
    return spread / (sum(int(r["irqs"]) for r in sel) / len(sel))


def panel(ax, data, bench, show_ylabel):
    present = [(c, label) for c, label in CONFIGS if c in data]
    x = range(len(present))
    b = band(data, bench, BAR_POINT)
    if b:
        ax.axhspan(b[0], b[1], color=BAND_COLOR, zorder=0, lw=0)
    for i, (cfg, _) in enumerate(present):
        v = pooled(data, cfg, bench, BAR_POINT)
        if v is None:
            continue
        up, down = 0.0, 0.0
        for value, color in ((v[0], DIR_COLOR), (v[1], TGT_COLOR)):
            if value >= 0:
                ax.bar(i, value, bottom=up, width=0.72, color=color, edgecolor="white", linewidth=0.6, zorder=2)
                up += value
            else:
                ax.bar(i, value, bottom=down, width=0.72, color=color, edgecolor="white", linewidth=0.6, zorder=2)
                down += value
    ax.axhline(0, color="#999999", lw=0.6, zorder=1)
    ax.set_xticks(list(x))
    ax.set_xticklabels([label for _, label in present], rotation=55, ha="right", rotation_mode="anchor")
    ax.set_title(bench)
    ax.yaxis.grid(True, color=GRID, lw=0.5, zorder=0)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    if show_ylabel:
        ax.set_ylabel("Extra mispredictions\nper interrupt")


def legend(fig, y, ncol):
    handles = [Patch(color=DIR_COLOR, label="Direction (BHT, history)"),
               Patch(color=TGT_COLOR, label="Target (BTB, RAS)"),
               Patch(color=BAND_COLOR, label="Baseline range (19, 20, 21 ticks)")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol,
               frameon=False, handlelength=1.2, columnspacing=1.2)


def figure(data, benches, out, width, sharey):
    fig, axes = plt.subplots(1, len(benches), figsize=(width, 2.5), sharey=sharey)
    for k, (ax, bench) in enumerate(zip(axes, benches)):
        panel(ax, data, bench, show_ylabel=(k == 0))
    narrow = width < 5   # one IEEE column: legend in two rows
    if narrow:
        fig.set_figheight(2.9)
    legend(fig, 1.0, 2 if narrow else 3)
    fig.tight_layout(rect=(0, 0, 1, 0.86 if narrow else 0.9))
    fig.savefig(out)
    plt.close(fig)
    print("wrote", out)


def tables(data, out_dir):
    seen = {r["bench"] for rows in data.values() for r in rows}
    benches = [b for b in BENCH_ORDER if b in seen] + sorted(seen - set(BENCH_ORDER))
    designs = [(c, l) for c, l in CONFIGS[1:] if c in data]
    long_rows = []
    md = ["# Share of the baseline's extra main-program mispredictions removed", "",
          "Direction plus target, per interrupt, vs. the baseline at the same interval. "
          "Noise is the largest spread of the baseline's 19-21 or 49-51 tick runs (total "
          "mispredictions), divided by the interrupts per run at that interval. "
          "n.s. = the baseline's own extra mispredictions are below the noise (nothing measurable "
          "to remove); a value in parentheses = the config differs from the baseline by less "
          "than the noise.", ""]
    for bench in benches:
        md += [f"## {bench}", "",
               "| Config | " + " | ".join(label for _, label in POINTS) + " |",
               "|---|" + "---|" * len(POINTS)]
        base = {}
        for ivs, label in POINTS:
            v = pooled(data, "BPBaselineConfig", bench, ivs)
            noise = noise_per_irq(data, bench, ivs) or 0.0
            total = (v[0] + v[1]) if v else None
            base[ivs] = (total, total is not None and total > noise, noise)
        md.append("| Baseline (extra per interrupt) | " + " | ".join(
            f"{base[ivs][0]:.2f}" if base[ivs][0] is not None else "" for ivs, _ in POINTS) + " |")
        md.append("| Noise (per interrupt) | " + " | ".join(
            f"{base[ivs][2]:.2f}" for ivs, _ in POINTS) + " |")
        for cfg, label in designs:
            cells = []
            for ivs, plabel in POINTS:
                v = pooled(data, cfg, bench, ivs)
                total, ok, noise = base[ivs]
                if v is None or total is None:
                    cells.append("")
                    continue
                pct = 100 * (total - (v[0] + v[1])) / total if total else 0.0
                long_rows.append({"bench": bench, "config": cfg, "point": plabel,
                                  "baseline_extra_per_irq": round(total, 3),
                                  "config_extra_per_irq": round(v[0] + v[1], 3),
                                  "removed_pct": round(pct, 1), "noise_per_irq": round(noise, 3),
                                  "baseline_significant": ok,
                                  "difference_significant": abs(total - (v[0] + v[1])) > noise})
                if not ok:
                    cells.append("n.s.")
                elif abs(total - (v[0] + v[1])) > noise:
                    cells.append(f"{pct:.0f}%")
                else:
                    cells.append(f"({pct:.0f}%)")
            md.append(f"| {label} | " + " | ".join(cells) + " |")
        md.append("")

    md += ["## Handler mispredictions per interrupt (direction + target, ~10K cycles)", "",
           "| Config | " + " | ".join(benches) + " |", "|---|" + "---|" * len(benches)]
    for cfg, label in CONFIGS:
        if cfg not in data:
            continue
        cells = []
        for bench in benches:
            sel = runs(data, cfg, bench, BAR_POINT)
            n = sum(int(r["irqs"]) for r in sel)
            cells.append(f"{sum(int(r['h_dirmiss']) + int(r['h_tgtmiss']) for r in sel) / n:.1f}" if n else "")
        md.append(f"| {label} | " + " | ".join(cells) + " |")

    (out_dir / "reduction_table.md").write_text("\n".join(md) + "\n")
    with (out_dir / "reduction_table.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(long_rows[0].keys()) if long_rows else ["bench"])
        w.writeheader()
        w.writerows(long_rows)
    print("wrote", out_dir / "reduction_table.md")


def main(argv):
    results = Path(argv[1]) if len(argv) > 1 else Path("results")
    data = load(results)
    if "BPBaselineConfig" not in data:
        sys.exit(f"plot.py: no BPBaselineConfig.csv in {results}")
    out_dir = results / "plots"
    out_dir.mkdir(exist_ok=True)
    figure(data, ["dhrystone", "qsort"], out_dir / "fig_dhrystone_qsort.png", 3.5, sharey=True)
    figure(data, ["crc32", "edn", "statemate", "slre"], out_dir / "fig_embench.png", 7.16, sharey=False)
    tables(data, out_dir)


if __name__ == "__main__":
    main(sys.argv)