#!/usr/bin/env python3
"""Black-and-white versions of the two paper figures (conference template: print is B/W).

Usage (repository root):   python3 scripts/make_figures_bw.py
Reads : results_summary.csv, results_new_linux.csv, results_new_windows.csv
Writes: figures/speedups_bw.pdf|png and figures/parallel_scaling_bw.pdf|png
Every bar and point is a value from the CSV files; nothing is typed in by hand.
"""
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

plt.rcParams.update({"font.family": "serif",
                     "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
                     "font.size": 9, "axes.linewidth": 0.8, "pdf.fonttype": 42})

# ------------------------------------------------------------ speed-ups of P1, P2, B1
rows = list(csv.DictReader(open("results_summary.csv")))


def get(env, exp, method):
    return next(r for r in rows
                if r["environment"] == env and r["experiment"] == exp and r["method"] == method)


items = [("Regex-free\nloader", "person1_regex", "Optimized_NoRegex"),
         ("Hash vs. sorted\nfile + binary\nsearch (full\nvalues)", "person2_bsearch", "Binary_Search"),
         ("Storable\ncache\n(root set)", "mce", "Storable Binary Cache"),
         ("Sorted file +\nbinary search\n(root set)", "mce", "Sorted + Binary Search"),
         ("MCE,\n4 workers", "mce", "MCE (4 workers)")]
envs = [("linux_ubuntu_performance", "Ubuntu 24.04 (performance governor)", "////", "white"),
        ("windows_high_performance", "Windows 10 (High performance)", "", "0.35")]

fig, ax = plt.subplots(figsize=(4.6, 3.5), dpi=300)
w = 0.36
print("Fig. 3 values (speed-up, 95% CI):")
for j, (env, lab, hatch, fc) in enumerate(envs):
    xs = [i + (j - 0.5) * w for i in range(len(items))]
    ys, lo, hi = [], [], []
    for (_, exp, m) in items:
        r = get(env, exp, m)
        s = float(r["speedup_of_means"])
        a, b = map(float, r["speedup_ci95"].split("-"))
        ys.append(s)
        lo.append(s - a)
        hi.append(b - s)
        print("  %-26s %-24s %6.2f (%.2f-%.2f)" % (env, m, s, a, b))
    ax.bar(xs, ys, w, color=fc, edgecolor="black", hatch=hatch, lw=0.8, label=lab, zorder=2)
    ax.errorbar(xs, ys, yerr=[lo, hi], fmt="none", ecolor="black", elinewidth=0.9, capsize=2, zorder=3)
ax.axhline(1, color="black", lw=0.9, ls="--", zorder=1)
ax.set_yscale("log")
ax.set_ylim(0.3, 30)
ax.yaxis.set_major_locator(FixedLocator([0.5, 1, 2, 5, 10, 20]))
ax.yaxis.set_major_formatter(FixedFormatter(["0.5", "1", "2", "5", "10", "20"]))
ax.yaxis.set_minor_locator(NullLocator())
ax.set_xticks(range(len(items)))
ax.set_xticklabels([i[0] for i in items], fontsize=7.5)
ax.set_ylabel("Speed-up over own baseline (log scale)")
ax.legend(fontsize=7.5, loc="upper left", edgecolor="0.6")
ax.grid(axis="y", color="0.85", lw=0.5, zorder=0)
fig.tight_layout()
fig.savefig("figures/speedups_bw.pdf")
fig.savefig("figures/speedups_bw.png", dpi=300)
plt.close(fig)

# ------------------------------------------------------------ parallel analyzer scaling
data = {"Ubuntu": list(csv.DictReader(open("results_new_linux.csv"))),
        "Windows": list(csv.DictReader(open("results_new_windows.csv")))}


def pts(osname, words):
    out = []
    for k in (1, 2, 4, 8):
        r = next(x for x in data[osname] if x["experiment"] == "parallel_analyzer"
                 and x["size"] == "%d words" % words and x["method"] == "%d process(es)" % k)
        s = float(r["ratio"])
        lo, hi = (s, s) if not r["ratio_ci95"] else map(float, r["ratio_ci95"].split("-"))
        out.append((k, s, s - lo, hi - s))
    return out


fig, ax = plt.subplots(figsize=(4.6, 3.4), dpi=300)
ax.plot([1, 8], [1, 8], color="black", ls=":", lw=1, label="ideal")
marker = {100: "o", 1000: "s", 5000: "^"}
shade = {100: "0.55", 1000: "0.3", 5000: "black"}
print("Fig. 2 values (speed-up at 2, 4, 8 processes):")
for words in (100, 1000, 5000):
    for osname, ls, fill in (("Ubuntu", "-", True), ("Windows", "--", False)):
        p = pts(osname, words)
        c = shade[words]
        print("  %5d words %-8s %s" % (words, osname, [round(a[1], 2) for a in p[1:]]))
        ax.plot([a[0] for a in p], [a[1] for a in p], color=c, ls=ls, lw=1.2, marker=marker[words],
                ms=5.5, mfc=c if fill else "white", mec=c, mew=1.1,
                label="%d words, %s" % (words, osname))
        ax.errorbar([a[0] for a in p], [a[1] for a in p],
                    yerr=[[a[2] for a in p], [a[3] for a in p]],
                    fmt="none", ecolor=c, elinewidth=0.9, capsize=2)
ax.set_xscale("log", base=2)
ax.set_yscale("log", base=2)
ax.xaxis.set_major_locator(FixedLocator([1, 2, 4, 8]))
ax.xaxis.set_major_formatter(FixedFormatter(["1", "2", "4", "8"]))
ax.yaxis.set_major_locator(FixedLocator([0.5, 1, 2, 4, 8]))
ax.yaxis.set_major_formatter(FixedFormatter(["0.5", "1", "2", "4", "8"]))
ax.xaxis.set_minor_locator(NullLocator())
ax.yaxis.set_minor_locator(NullLocator())
ax.set_xlim(0.9, 9)
ax.set_ylim(0.45, 9)
ax.set_xlabel("Analyzer processes")
ax.set_ylabel("Speed-up over one process")
ax.legend(fontsize=7.5, ncol=2, edgecolor="0.6", loc="upper left", handlelength=2.6)
fig.tight_layout()
fig.savefig("figures/parallel_scaling_bw.pdf")
fig.savefig("figures/parallel_scaling_bw.png", dpi=300)
plt.close(fig)
print("black-and-white figures written to figures/")
