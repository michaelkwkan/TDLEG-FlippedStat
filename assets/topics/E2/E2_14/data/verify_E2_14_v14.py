#!/usr/bin/env python3
"""Verify every slide number for Topic E2.14 (v1.4) and generate all CSVs.

Python 3.12.3, standard library only. Run from the topic folder:
    python3 data/verify_E2_14_v14.py
Writes data/*.csv (inputs read back and asserted, figure CSVs),
data/E2_14_v14_expected_values.txt and outputs/figure_checks.txt.
"""
import csv
import math
import pathlib
import statistics

TOPIC = pathlib.Path(__file__).resolve().parent.parent
DATA = TOPIC / "data"
OUT = TOPIC / "outputs"
OUT.mkdir(exist_ok=True)
lines = []
checks = []


def log(s):
    lines.append(s)
    print(s)


def close(a, b, tol=5e-4, label=""):
    assert abs(a - b) <= tol, f"{label}: {a} != {b} (tol {tol})"


def p1(p0, OR):
    return OR * p0 / (1 - p0 + OR * p0)


def write_csv(name, header, rows):
    with (DATA / name).open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def read_csv(name):
    with (DATA / name).open(newline="") as fh:
        return list(csv.DictReader(fh))


# --- Input datasets (stipulated synthetic teaching constructions) ---
grid = [0.01, 0.10, 0.35, 0.50, 0.70]          # Part B grid, OR = 1.52
write_csv("baseline_grid_synthetic.csv",
          ["baseline_risk", "odds_ratio"],
          [[f"{p:.2f}", "1.52"] for p in grid])
transfer = [0.05, 0.20, 0.40, 0.60]            # transfer grid, OR = 0.60
write_csv("transfer_scenarios_synthetic.csv",
          ["baseline_risk", "odds_ratio"],
          [[f"{p:.2f}", "0.60"] for p in transfer])

# Read the shipped inputs back and assert them (no silent drift).
rows = read_csv("baseline_grid_synthetic.csv")
assert len(rows) == 5
assert [float(r["baseline_risk"]) for r in rows] == grid
assert all(float(r["odds_ratio"]) == 1.52 for r in rows)
assert all(v.strip() != "" for r in rows for v in r.values())  # no missing
trows = read_csv("transfer_scenarios_synthetic.csv")
assert len(trows) == 4
assert [float(r["baseline_risk"]) for r in trows] == transfer
assert all(float(r["odds_ratio"]) == 0.60 for r in trows)
assert all(v.strip() != "" for r in trows for v in r.values())
log("inputs read back: baseline grid 5 rows OR=1.52, transfer 4 rows "
    "OR=0.60, no missing values in either file")

# --- Table of five baselines (OR = 1.52) ---
table = [0.01, 0.10, 0.30, 0.50, 0.70]
exp_p1 = [0.015, 0.144, 0.394, 0.603, 0.780]  # v1.2 printed 0.145/0.395; exact values round to 0.144/0.394
exp_rr = [1.51, 1.44, 1.31, 1.21, 1.11]
exp_rd = [0.5, 4.4, 9.4, 10.3, 8.0]  # pp, 1 dp; v1.2 printed 4.5/9.5, exact 4.45/9.45 round to 4.4/9.4
for p0, e1, er, ed in zip(table, exp_p1, exp_rr, exp_rd):
    close(p1(p0, 1.52), e1, 5e-4, f"table p1 {p0}")
    close(p1(p0, 1.52) / p0, er, 5e-3, f"table RR {p0}")
    assert round(100 * (p1(p0, 1.52) - p0), 1) == ed, f"table RD {p0}"
    log(f"table OR=1.52 p0={p0:.2f} p1={p1(p0,1.52):.4f} "
        f"RR={p1(p0,1.52)/p0:.4f} RD_pp={100*(p1(p0,1.52)-p0):+.2f}")

# Code grid (0.35 in place of 0.30): converted risks printed by R/Python.
code_p1 = [round(p1(p, 1.52), 3) for p in grid]
assert code_p1 == [0.015, 0.144, 0.450, 0.603, 0.780], code_p1
log(f"code grid converted risks (3 dp): {code_p1}")

# --- Honours check (IMS-adapted; credited on Credits slide only) ---
close(p1(0.076, 2.38), 0.164, 5e-4, "honours p1")  # slide rounds to 0.163/0.164
close(p1(0.076, 2.38), 0.1637, 5e-4, "honours p1 exact")
close(p1(0.076, 2.38) / 0.076, 2.15, 5e-3, "honours RR")
log(f"honours p0=0.076 OR=2.38 p1={p1(0.076,2.38):.4f} "
    f"RR={p1(0.076,2.38)/0.076:.4f}")

# --- Reminder at p0 = 0.35, Wald log-OR CI converted endpointwise ---
close(p1(0.35, 1.52), 0.450, 5e-4, "reminder p1")
close(p1(0.35, 1.52) / 0.35, 1.29, 5e-3, "reminder RR")
close(100 * (p1(0.35, 1.52) - 0.35), 10.0, 0.06, "reminder RD pp")
close(1 / (p1(0.35, 1.52) - 0.35), 10.0, 0.05, "NNT")
lo, hi = p1(0.35, 0.85), p1(0.35, 2.70)  # Wald CI for OR: 0.85 to 2.70
close(lo, 0.314, 5e-4, "CI low p1")
close(hi, 0.592, 5e-4, "CI high p1")
close(100 * (lo - 0.35), -3.6, 0.06, "CI low RD pp")
close(100 * (hi - 0.35), 24.2, 0.06, "CI high RD pp")
assert lo - 0.35 < 0 < hi - 0.35  # RD interval includes 0, NNT unbounded
log(f"reminder p0=0.35 p1={p1(0.35,1.52):.4f} RR={p1(0.35,1.52)/0.35:.4f} "
    f"RD_pp={100*(p1(0.35,1.52)-0.35):+.2f} NNT={1/(p1(0.35,1.52)-0.35):.2f}")
log(f"Wald OR CI (0.85, 2.70) converted at p0=0.35: p1 in "
    f"({lo:.4f}, {hi:.4f}), RD_pp in ({100*(lo-0.35):+.2f}, "
    f"{100*(hi-0.35):+.2f}) includes 0")

# --- Proposition spot checks: RR between 1 and OR, both directions ---
for OR in (1.52, 2.0, 3.0):
    for p0 in (0.01, 0.10, 0.30, 0.50, 0.70, 0.90):
        assert 1 < p1(p0, OR) / p0 < OR
for OR in (0.50, 0.81):
    for p0 in (0.01, 0.10, 0.30, 0.50, 0.70, 0.90):
        assert OR < p1(p0, OR) / p0 < 1
log("proposition spot checks: 1<RR<OR for OR>1 and OR<RR<1 for OR<1 "
    "on a 30-point grid")

# --- Where the risk difference peaks ---
for OR, ep, ed in [(1.52, 0.45, 10.4), (2.0, 0.41, 17.2), (3.0, 0.37, 26.8)]:
    ps = 1 / (1 + math.sqrt(OR))
    close(ps, ep, 5e-3, f"peak p0 OR={OR}")
    close(100 * (p1(ps, OR) - ps), ed, 0.06, f"peak RD OR={OR}")
    close(p1(ps, OR), 1 - ps, 1e-12, f"peak p1=1-p0 OR={OR}")
    # numeric confirmation that it is the maximum
    gridmax = max(p1(x / 1000, OR) - x / 1000 for x in range(1, 1000))
    close(gridmax, p1(ps, OR) - ps, 1e-4, f"peak is max OR={OR}")
    log(f"peak OR={OR} p0*={ps:.4f} p1*={p1(ps,OR):.4f} "
        f"RDmax_pp={100*(p1(ps,OR)-ps):.2f}")

# --- Impossible doubling, rare outcomes, clinic, exercises ---
close(p1(0.70, 2.0), 0.824, 5e-4, "doubling p1")
close(p1(0.70, 2.0) / 0.70, 1.18, 5e-3, "doubling RR")
close(100 * (p1(0.70, 2.0) - 0.70), 12.4, 0.06, "doubling RD")
assert 2 * 0.70 > 1
log(f"doubling p0=0.70 OR=2 p1={p1(0.70,2.0):.4f} "
    f"RR={p1(0.70,2.0)/0.70:.4f} RD_pp={100*(p1(0.70,2.0)-0.70):+.2f}; "
    f"naive 1.40 impossible")
for p0, e1, er in [(0.01, 0.029, 2.94), (0.10, 0.250, 2.50), (0.30, None, 1.88)]:
    if e1 is not None:
        close(p1(p0, 3.0), e1, 5e-4, f"rare p1 {p0}")
    close(p1(p0, 3.0) / p0, er, 5e-3, f"rare RR {p0}")
    log(f"rare OR=3 p0={p0:.2f} p1={p1(p0,3.0):.4f} RR={p1(p0,3.0)/p0:.4f}")
close(3.0 / (p1(0.01, 3.0) / 0.01) - 1, 0.02, 2e-3, "rare 2% overstate")
close(p1(0.40, 0.50), 0.250, 1e-12, "clinic p1")
close(p1(0.40, 0.50) / 0.40, 0.625, 1e-12, "clinic RR")
close(100 * (p1(0.40, 0.50) - 0.40), -15.0, 1e-9, "clinic RD")
log("clinic p0=0.40 OR=0.50 p1=0.2500 RR=0.6250 RD_pp=-15.00 "
    "(37.5% lower risk, halved odds)")
# Exercise 1, 2, 4, 5, 6
close(p1(0.30, 2.0), 0.462, 5e-4, "ex1 p1")
close(p1(0.30, 2.0) / 0.30, 1.54, 5e-3, "ex1 RR")
close(100 * (p1(0.30, 2.0) - 0.30), 16.2, 0.06, "ex1 RD")
close(p1(0.45, 0.81), 0.399, 5e-4, "ex2 p1")
close(p1(0.45, 0.81) / 0.45, 0.89, 5e-3, "ex2 RR")
close(p1(0.70, 1.52), 0.780, 5e-4, "ex4 p1")
close(p1(0.70, 1.52) / 0.70, 1.11, 5e-3, "ex4 RR")
assert 0.70 * 1.52 > 1
close(p1(0.10, 3.0), 0.250, 1e-12, "ex6 p1")
close(100 * (p1(0.10, 3.0) - 0.10), 15.0, 1e-9, "ex6 RD")
log("exercises: ex1 p1=0.4615 RR=1.5385 RD=+16.15pp; ex2 p1=0.3986 "
    "RR=0.8857 (11% not 19%); ex4 p1=0.7801 RR=1.1144; "
    "ex6 p1=0.2500 RD=+15.00pp RR=2.50")

# --- Defaults comparison numbers (sd of the five RDs, median RD) ---
rds = [p1(p, 1.52) - p for p in grid]
close(statistics.stdev(rds), 0.0416, 5e-5, "sd n-1")
close(statistics.pstdev(rds), 0.0372, 5e-5, "sd n")
close(statistics.median(rds), 0.0801, 5e-5, "median RD")
log(f"RDs code grid: {[round(r,4) for r in rds]}; sd(n-1)="
    f"{statistics.stdev(rds):.4f} sd(n)={statistics.pstdev(rds):.4f} "
    f"median={statistics.median(rds):.4f}")

# --- Transfer exercise expected results (OR = 0.60) ---
for p0 in transfer:
    log(f"transfer p0={p0:.2f} p1={p1(p0,0.60):.4f} "
        f"RR={p1(p0,0.60)/p0:.4f} RD_pp={100*(p1(p0,0.60)-p0):+.2f}")
trds = [p1(p, 0.60) - p for p in transfer]
close(statistics.stdev(trds), 0.0486, 5e-5, "transfer sd n-1")
close(statistics.pstdev(trds), 0.0421, 5e-5, "transfer sd n")
close(statistics.median(trds), -0.0919, 5e-5, "transfer median RD")
log(f"transfer RD sd(n-1)={statistics.stdev(trds):.4f} "
    f"sd(n)={statistics.pstdev(trds):.4f} "
    f"median={statistics.median(trds):.4f}")

# --- Figure CSVs (plotted with \addplot table; nothing hand-typed) ---
xs = [i / 100 for i in range(0, 101)]
write_csv("fig_conversion_curves.csv", ["p0", "or1", "or152", "or2", "or3"],
          [[f"{x:.2f}", f"{x:.4f}", f"{p1(x,1.52):.4f}",
            f"{p1(x,2.0):.4f}", f"{p1(x,3.0):.4f}"] for x in xs])
write_csv("fig_conversion_points.csv", ["p0", "p1"],
          [["0.35", f"{p1(0.35,1.52):.4f}"], ["0.70", f"{p1(0.70,2.0):.4f}"]])
write_csv("fig_rd_curves.csv", ["p0", "rd152", "rd2", "rd3"],
          [[f"{x:.2f}", f"{p1(x,1.52)-x:.4f}", f"{p1(x,2.0)-x:.4f}",
            f"{p1(x,3.0)-x:.4f}"] for x in xs])
write_csv("fig_baseline_bars.csv", ["idx", "p0", "baseline", "converted"],
          [[i + 1, f"{p:.2f}", f"{p:.4f}", f"{p1(p,1.52):.4f}"]
           for i, p in enumerate(grid)])

# Automated figure checks against the CSVs actually plotted.
cur = read_csv("fig_conversion_curves.csv")
assert len(cur) == 101
for r in cur:
    x = float(r["p0"])
    for col, OR in [("or152", 1.52), ("or2", 2.0), ("or3", 3.0)]:
        close(float(r[col]), p1(x, OR), 5e-5, f"curve {col} {x}")
    assert 0 <= float(r["or3"]) <= 1
checks.append("conversion curves: 101 rows, every plotted value equals "
              "OR*p0/(1-p0+OR*p0) to 5e-5, all inside [0,1] -- PASS")
pts = read_csv("fig_conversion_points.csv")
close(float(pts[0]["p1"]), 0.450, 5e-4, "point reminder")
close(float(pts[1]["p1"]), 0.824, 5e-4, "point doubling")
checks.append("conversion points: (0.35, 0.450) reminder and "
              "(0.70, 0.824) doubling match asserted conversions -- PASS")
rdc = read_csv("fig_rd_curves.csv")
for col, OR, ed in [("rd152", 1.52, 0.1043), ("rd2", 2.0, 0.1716),
                    ("rd3", 3.0, 0.2679)]:
    peak = max(float(r[col]) for r in rdc)
    close(peak, ed, 5e-4, f"rd curve peak {col}")
checks.append("RD curves: plotted maxima 0.1043 / 0.1716 / 0.2679 match "
              "asserted peak risk differences for OR 1.52 / 2 / 3 -- PASS")
bars = read_csv("fig_baseline_bars.csv")
assert len(bars) == 5
for r, p in zip(bars, grid):
    close(float(r["baseline"]), p, 1e-9, "bar baseline")
    close(float(r["converted"]), p1(p, 1.52), 5e-5, "bar converted")
checks.append("baseline bars: 5 categories, baseline and converted bars "
              "match the code-grid conversions, one bar per category "
              "per series (grouped, shared categories) -- PASS")
for c in checks:
    log("FIGURE CHECK " + c)

(DATA / "E2_14_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
(OUT / "figure_checks.txt").write_text("\n".join(checks) + "\n")
print("ALL CHECKS PASSED")
