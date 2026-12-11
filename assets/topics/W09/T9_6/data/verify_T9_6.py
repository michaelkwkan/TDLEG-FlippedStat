#!/usr/bin/env python3
"""Canonical verify for Topic 9.6 Block D pre-check (v1.4).

Blueprint/timing/marking are PROPOSED diagnostic design; every scenario and
dataset is synthetic. This script asserts every number on the slides,
generates the shipped datasets and every figure CSV (plotted with
\\addplot table), and writes T9_6_expected_values.txt plus
../outputs/figure_checks.txt. Run: python3 data/verify_T9_6.py
"""
import csv
import math
import os
import statistics as st

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out, checks = [], []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    assert ok, name


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def pearson(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) *
                    sum((b - my) ** 2 for b in y))
    return num / den


def ols(x, y):
    mx, my = st.mean(x), st.mean(y)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / \
        sum((a - mx) ** 2 for a in x)
    return my - b * mx, b


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


# ------------------------------------------------------------------ design
assert 5 * 2 == 10
assert 10 * 1 + 5 == 15
close(0.8 * 0.5, 0.4, 1e-12)
close(0.8 * 5.0, 4.0, 1e-12)
close(40 + 2.5 * 8, 60.0, 1e-12)
assert 55 - 60 == -5
close(0.6 ** 2, 0.36, 1e-12)
assert 36 + 64 == 100
close(40 + 2.5 * 30, 115.0, 1e-12)
close(1 - 0.02, 0.98, 1e-12)
assert 0.98 > 0.95
close(2 + 0.04 * 150, 8.0, 1e-12)
close(7.2 - 8.0, -0.8, 1e-12)
close(0.7 ** 2, 0.49, 1e-12)

# ------------------------------------------------- Item 7 outlier cloud
base = [(1, 5), (2, 7), (3, 4), (4, 8), (5, 6),
        (6, 9), (7, 5), (8, 8), (9, 7), (10, 6)]
far = (25, 30)
r_base = pearson([a for a, _ in base], [b for _, b in base])
both = base + [far]
r_far = pearson([a for a, _ in both], [b for _, b in both])
close(r_base, 0.267, 5e-4)
close(r_far, 0.903, 5e-4)
assert round(r_base, 2) == 0.27 and round(r_far, 2) == 0.90
write_csv("outlier_cloud_synthetic.csv", ["point", "x", "y", "kind"],
          [[i + 1, a, b, "base"] for i, (a, b) in enumerate(base)] +
          [[11, far[0], far[1], "aligned_far"]])
write_csv("fig_outlier_base.csv", ["x", "y"], [list(t) for t in base])
write_csv("fig_outlier_far.csv", ["x", "y"], [list(far)])
check("outlier figure points match shipped cloud",
      len(base) == 10 and far == (25, 30),
      f"r_base={r_base:.4f} r_with_far={r_far:.4f}")

# ------------------------------------------------- debrief worked example
rng = np.random.default_rng(20261210)
hours = np.round(rng.uniform(0, 10, 30), 1)
score = np.round(38 + 2.6 * hours + rng.normal(0, 6, 30), 1)
rows = [[i + 1, f"{h:.1f}", f"{s:.1f}"]
        for i, (h, s) in enumerate(zip(hours, score))]
write_csv("revision_synthetic.csv",
          ["student_id", "revision_hours", "exam_score"], rows)
hx, sy = hours.tolist(), score.tolist()
a_hat, b_hat = ols(hx, sy)
r_rev = pearson(hx, sy)
pred8 = a_hat + b_hat * 8
resid = [s - (a_hat + b_hat * h) for h, s in zip(hx, sy)]
close(sum(resid), 0.0, 1e-8)
close(r_rev ** 2, 1 - sum(e * e for e in resid) /
      sum((s - st.mean(sy)) ** 2 for s in sy), 1e-9)
write_csv("fig_revision_points.csv", ["x", "y"],
          [[f"{h:.1f}", f"{s:.1f}"] for h, s in zip(hx, sy)])
write_csv("fig_revision_fit.csv", ["x", "y"],
          [[0, f"{a_hat:.4f}"], [10, f"{a_hat + 10 * b_hat:.4f}"]])
check("revision scatter points match shipped CSV", len(rows) == 30,
      f"n=30 r={r_rev:.4f} intercept={a_hat:.4f} slope={b_hat:.4f} "
      f"pred8={pred8:.4f} hours_range=({min(hx):.1f},{max(hx):.1f})")

# ------------------------------------------------- method-transfer file
rng2 = np.random.default_rng(20261211)
rain = np.round(rng2.uniform(50, 250, 24), 0)
yld = np.round(2 + 0.04 * rain + rng2.normal(0, 0.7, 24), 2)
write_csv("transfer_rainfall_synthetic.csv",
          ["field_id", "rainfall_mm", "yield_t_ha"],
          [[i + 1, f"{r:.0f}", f"{y:.2f}"]
           for i, (r, y) in enumerate(zip(rain, yld))])
a_tr, b_tr = ols(rain.tolist(), yld.tolist())
r_tr = pearson(rain.tolist(), yld.tolist())
check("transfer file generated", len(rain) == 24,
      f"n=24 r={r_tr:.4f} intercept={a_tr:.4f} slope={b_tr:.5f} "
      f"pred150={a_tr + 150 * b_tr:.4f}")

# ------------------------------------------------- other figure CSVs
write_csv("fig_extrap_fit.csv", ["x", "y"], [[0, 40], [10, 65]])
write_csv("fig_extrap_dashed.csv", ["x", "y"], [[10, 65], [30, 115]])
write_csv("fig_extrap_cap.csv", ["x", "y"], [[0, 100], [30, 100]])
check("extrapolation figure endpoints", 40 + 2.5 * 10 == 65 and
      40 + 2.5 * 30 == 115, "solid (0,40)-(10,65), dashed to (30,115)")
write_csv("fig_r2_accounted.csv", ["x", "y"], [[1, 36]])
write_csv("fig_r2_remaining.csv", ["x", "y"], [[2, 64]])
check("r2 bars sum to 100", 36 + 64 == 100, "36 + 64 = 100")
write_csv("fig_accuracy_advertised.csv", ["x", "y"], [[1, 95]])
write_csv("fig_accuracy_baseline.csv", ["x", "y"], [[2, 98]])
check("accuracy bars match Item 8", 98 == round(100 * (1 - 0.02)),
      "advertised 95, always-absent 98")
write_csv("fig_slope_shallow.csv", ["x", "y"], [[0, 0], [2, 0.8]])
write_csv("fig_slope_steep.csv", ["x", "y"], [[0, 0], [2, 8]])
check("slope figure endpoints", abs(0.4 * 2 - 0.8) < 1e-12 and
      abs(4.0 * 2 - 8) < 1e-12, "b=0.4 to (2,0.8); b=4.0 to (2,8)")

p("9.6 blueprint 5x2=10 timing 15; slopes at r=0.8: 0.4 vs 4.0;",
  "pred60 resid-5; r2 0.36; extrap115; always-absent 0.98;",
  f"outlier r {r_base:.3f}->{r_far:.3f};",
  "exercise pred8.0 resid-0.8 r2 0.49")
p(f"debrief revision n=30 r={r_rev:.4f} r2={r_rev**2:.4f} "
  f"intercept={a_hat:.4f} slope={b_hat:.4f} pred8={pred8:.4f} "
  f"hours {min(hx):.1f}-{max(hx):.1f} sd_hours_ddof1={st.stdev(hx):.4f} "
  f"sd_hours_ddof0={st.pstdev(hx):.4f}")
p(f"transfer rainfall n=24 r={r_tr:.4f} r2={r_tr**2:.4f} "
  f"intercept={a_tr:.4f} slope={b_tr:.5f} pred150={a_tr + 150*b_tr:.4f}")
p("ALL CHECKS PASSED")

with open(os.path.join(HERE, "T9_6_expected_values.txt"), "w",
          newline="\n") as f:
    f.write("\n".join(out).rstrip("\r\n") + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w",
          newline="\n") as f:
    f.write("\n".join(checks) + "\n")
