#!/usr/bin/env python3
"""Verify every number on the Topic 7.4 slides and generate figure CSVs.

Run from the topic directory:  python3 data/verify_T7_4_v14.py
Writes data/*.csv (datasets + figure data) and
data/T7_4_v14_expected_values.txt.  All data are synthetic teaching data,
constructed deterministically (no randomness, so no seed is needed) so that
the sample summaries match the worked example exactly.
"""
import csv
import math
import os

from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
lines = []


def check(name, value, expected, tol=5e-4):
    ok = abs(value - expected) <= tol
    lines.append(f"{name} = {value:.6g} (slide: {expected}) {'OK' if ok else 'FAIL'}")
    assert ok, f"{name}: {value} != {expected}"


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------------------------------------------------------- datasets
# Peak waits: n=16, mean 4.8, s=1.6 exactly (8 symmetric pairs).
a = [2.6, 2.2, 1.8, 1.4, 1.0, 0.6, math.sqrt(1.04), 0.0]
assert abs(2 * sum(x * x for x in a) - 15 * 1.6**2) < 1e-9
peak = [round(4.8 + d, 4) for pair in a for d in (pair, -pair)]
# Off-peak waits: n=16, mean 3.2, s=0.8 exactly (half the deviations).
off = [round(3.2 + d / 2, 4) for pair in a for d in (pair, -pair)]
write_csv("waits_synthetic.csv", ["period", "wait_min"],
          [["peak", v] for v in peak] + [["off_peak", v] for v in off])

# Method-transfer exercise: canteen queue, n=20, mean 6.4, s=1.8 exactly.
b = [3.0, 2.6, 2.2, 1.9, 1.6, 1.3, 1.0, 0.7, 0.4, math.sqrt(0.67)]
assert abs(2 * sum(x * x for x in b) - 19 * 1.8**2) < 1e-9
queue = [round(6.4 + d, 4) for pair in b for d in (pair, -pair)]
write_csv("transfer_queue_synthetic.csv", ["queue_min"], [[v] for v in queue])

# Summary-only illustrative examples used on slides.
write_csv("small_examples.csv",
          ["example", "n", "mean", "sd_or_var", "reference"],
          [["measurements", 25, 52.4, 10.0, 50.0],
           ["manufacturing_fills_g", 21, "", 144.0, ""],
           ["ecology_site1_var", 11, "", 180.0, ""],
           ["ecology_site2_var", 11, "", 60.0, ""]])

import statistics
check("peak mean", statistics.mean(peak), 4.8, 1e-3)
check("peak sd (n-1)", statistics.stdev(peak), 1.6, 1e-3)
check("off-peak mean", statistics.mean(off), 3.2, 1e-3)
check("off-peak sd (n-1)", statistics.stdev(off), 0.8, 1e-3)
check("queue mean", statistics.mean(queue), 6.4, 1e-3)
check("queue sd (n-1)", statistics.stdev(queue), 1.8, 1e-3)
# numpy default ddof=0 trap quoted in the defaults annotation
check("peak sd ddof=0", statistics.pstdev(peak), 1.549, 1e-3)

# ---------------------------------------------------------------- t family
for nu, p2 in [(1, 0.295), (3, 0.139), (5, 0.102), (10, 0.073), (30, 0.055)]:
    check(f"P(|t_{nu}|>2)", 2 * stats.t.sf(2, nu), p2, 1e-3)
check("P(|Z|>2)", 2 * stats.norm.sf(2), 0.046, 1e-3)
for nu, q in [(1, 12.71), (5, 2.57), (10, 2.23), (24, 2.06), (30, 2.04),
              (15, 2.131), (19, 2.093)]:
    check(f"t_{nu},0.975", stats.t.ppf(0.975, nu), q, 5e-3)
check("z_0.975", stats.norm.ppf(0.975), 1.96, 5e-3)
check("t_15,0.95 (one-sided trap)", stats.t.ppf(0.95, 15), 1.753, 1e-3)
check("t_10,0.995 (exercise)", stats.t.ppf(0.995, 10), 3.17, 5e-3)
for nu, v in [(3, 3.0), (5, 1.67), (10, 1.25), (30, 1.07)]:
    check(f"Var(t_{nu})", nu / (nu - 2), v, 5e-3)
check("t crit 8.7% above z", 100 * (stats.t.ppf(0.975, 15) / 1.959964 - 1), 8.7, 0.05)
check("t30 crit about 4% above z", 100 * (stats.t.ppf(0.975, 30) / 1.959964 - 1), 4.0, 0.25)

# ------------------------------------------------------- chi-square and F
for nu, lo, hi in [(10, 3.25, 20.48), (20, 9.59, 34.17), (15, 6.26214, 27.48839)]:
    check(f"chi2_{nu},0.025", stats.chi2.ppf(0.025, nu), lo, 5e-3)
    check(f"chi2_{nu},0.975", stats.chi2.ppf(0.975, nu), hi, 5e-3)
check("chi2_10,0.95 (exercise)", stats.chi2.ppf(0.95, 10), 18.31, 5e-3)
check("chi2_10 endpoint ratio", stats.chi2.ppf(0.975, 10) / stats.chi2.ppf(0.025, 10), 6.3, 0.05)
check("F_5,10 mean", 10 / 8, 1.25)
check("F_10,30 mean", 30 / 28, 1.07, 5e-3)
check("F_5,10,0.975", stats.f.ppf(0.975, 5, 10), 4.24, 5e-3)
check("F_10,10,0.975", stats.f.ppf(0.975, 10, 10), 3.72, 5e-3)
check("F_10,10,0.025 = 1/3.72", stats.f.ppf(0.025, 10, 10), 0.27, 5e-3)
check("P(F_10,10>=3) one-sided", stats.f.sf(3.0, 10, 10), 0.049, 1e-3)
check("two-sided F ecology", 2 * stats.f.sf(3.0, 10, 10), 0.098, 1e-3)
check("P(F_12,20>=2.6) one-sided (exercise)", stats.f.sf(2.6, 12, 20), 0.028, 1e-3)
check("two-sided F exercise", 2 * stats.f.sf(2.6, 12, 20), 0.057, 1e-3)

# ------------------------------------------------------------ worked examples
check("n=25 t stat", (52.4 - 50) / (10 / 5), 1.20)
check("n=25 p", 2 * stats.t.sf(1.20, 24), 0.242, 1e-3)
lo, hi = 20 * 144 / stats.chi2.ppf(0.975, 20), 20 * 144 / stats.chi2.ppf(0.025, 20)
check("manufacturing sigma2 lo", lo, 84.3, 0.05)
check("manufacturing sigma2 hi", hi, 300.3, 0.05)
check("manufacturing sigma lo", math.sqrt(lo), 9.18, 5e-3)
check("manufacturing sigma hi", math.sqrt(hi), 17.33, 5e-3)
check("sigma lo gap", 12 - math.sqrt(lo), 2.8, 0.05)
check("sigma hi gap", math.sqrt(hi) - 12, 5.3, 0.05)

# MTR waits: t for the mean, chi-square for sigma, F for the ratio
se = 1.6 / 4
check("MTR SE", se, 0.40)
check("MTR t stat", (4.8 - 4.0) / se, 2.00)
check("MTR two-sided p", 2 * stats.t.sf(2.0, 15), 0.064, 1e-3)
check("MTR one-sided p (trap)", stats.t.sf(2.0, 15), 0.032, 1e-3)
check("normal shortcut p", 2 * stats.norm.sf(2.0), 0.046, 1e-3)
half = stats.t.ppf(0.975, 15) * se
check("MTR CI half-width", half, 0.853, 1e-3)
check("MTR CI lo", 4.8 - half, 3.95, 5e-3)
check("MTR CI hi", 4.8 + half, 5.65, 5e-3)
slo = math.sqrt(15 * 1.6**2 / stats.chi2.ppf(0.975, 15))
shi = math.sqrt(15 * 1.6**2 / stats.chi2.ppf(0.025, 15))
check("MTR sigma2 lo", slo**2, 1.40, 5e-3)
check("MTR sigma2 hi", shi**2, 6.13, 5e-3)
check("MTR sigma lo", slo, 1.18, 5e-3)
check("MTR sigma hi", shi, 2.48, 5e-3)
check("MTR sigma lo gap", 1.6 - slo, 0.42, 5e-3)
check("MTR sigma hi gap", shi - 1.6, 0.88, 5e-3)
check("MTR F ratio", 1.6**2 / 0.8**2, 4.00)
check("F_15,15,0.975", stats.f.ppf(0.975, 15, 15), 2.86, 5e-3)
check("MTR F upper tail", stats.f.sf(4.0, 15, 15), 0.0054, 5e-4)
check("MTR F two-sided", 2 * stats.f.sf(4.0, 15, 15), 0.011, 1e-3)

# Method-transfer answer (canteen queue vs reference 5.5 min, two-sided)
t_q = (6.4 - 5.5) / (1.8 / math.sqrt(20))
check("transfer t stat", t_q, 2.236, 1e-3)
check("transfer two-sided p", 2 * stats.t.sf(t_q, 19), 0.037, 1e-3)
check("transfer CI lo", 6.4 - stats.t.ppf(0.975, 19) * 1.8 / math.sqrt(20), 5.56, 5e-3)
check("transfer CI hi", 6.4 + stats.t.ppf(0.975, 19) * 1.8 / math.sqrt(20), 7.24, 5e-3)

# CROSS audit numbers
check("chi2_10 symmetric trap lo", 10 - 2 * math.sqrt(20), 1.06, 5e-3)
check("chi2_10 symmetric trap hi", 10 + 2 * math.sqrt(20), 18.94, 5e-3)
check("chi2_5 symmetric trap lo (impossible)", 5 - 2 * math.sqrt(10), -1.32, 5e-3)
check("AI interval ~8% narrow", 100 * (1 - 1.959964 / stats.t.ppf(0.975, 15)), 8.0, 0.1)

# ---------------------------------------------------------------- figures
def trapz(xs, ys):
    return sum((xs[i + 1] - xs[i]) * (ys[i] + ys[i + 1]) / 2 for i in range(len(xs) - 1))


xs = [round(-4 + 0.1 * i, 2) for i in range(81)]
cols = {"normal": stats.norm.pdf(xs), "t1": stats.t.pdf(xs, 1),
        "t3": stats.t.pdf(xs, 3), "t10": stats.t.pdf(xs, 10)}
write_csv("fig_t_densities.csv", ["x", "normal", "t1", "t3", "t10"],
          [[x] + [f"{cols[k][i]:.6f}" for k in cols] for i, x in enumerate(xs)])
for k, dist in [("normal", stats.norm), ("t1", lambda: None)]:
    pass
for k, cdf in [("normal", stats.norm.cdf), ("t1", lambda v: stats.t.cdf(v, 1)),
               ("t3", lambda v: stats.t.cdf(v, 3)), ("t10", lambda v: stats.t.cdf(v, 10))]:
    integ, exact = trapz(xs, list(cols[k])), cdf(4) - cdf(-4)
    lines.append(f"fig_t {k}: integral over [-4,4] = {integ:.4f}, CDF mass = {exact:.4f} "
                 f"(truncated tail {1 - exact:.4f}) {'OK' if abs(integ - exact) < 2e-3 else 'FAIL'}")
    assert abs(integ - exact) < 2e-3

xs = [round(0.01 + 0.1 * i, 2) for i in range(241) if 0.01 + 0.1 * i <= 24.01]
cols = {f"chi2_{nu}": stats.chi2.pdf(xs, nu) for nu in (2, 5, 10)}
write_csv("fig_chisq_densities.csv", ["x"] + list(cols),
          [[x] + [f"{cols[k][i]:.6f}" for k in cols] for i, x in enumerate(xs)])
for nu in (2, 5, 10):
    integ = trapz(xs, list(cols[f"chi2_{nu}"]))
    exact = stats.chi2.cdf(24, nu) - stats.chi2.cdf(0.01, nu)
    lines.append(f"fig_chisq chi2_{nu}: integral = {integ:.4f}, CDF mass = {exact:.4f} "
                 f"{'OK' if abs(integ - exact) < 2e-3 else 'FAIL'}")
    assert abs(integ - exact) < 2e-3

xs = [round(0.01 + 0.05 * i, 2) for i in range(100) if 0.01 + 0.05 * i <= 5.01]
cols = {"f_5_10": stats.f.pdf(xs, 5, 10), "f_10_30": stats.f.pdf(xs, 10, 30)}
write_csv("fig_f_densities.csv", ["x"] + list(cols),
          [[x] + [f"{cols[k][i]:.6f}" for k in cols] for i, x in enumerate(xs)])
for k, (d1, d2) in [("f_5_10", (5, 10)), ("f_10_30", (10, 30))]:
    integ = trapz(xs, list(cols[k]))
    exact = stats.f.cdf(5, d1, d2) - stats.f.cdf(0.01, d1, d2)
    lines.append(f"fig_f {k}: integral = {integ:.4f}, CDF mass = {exact:.4f} "
                 f"(truncated tail {1 - exact:.4f}) {'OK' if abs(integ - exact) < 2e-3 else 'FAIL'}")
    assert abs(integ - exact) < 2e-3

with open(os.path.join(HERE, "T7_4_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(lines) + "\nALL CHECKS PASSED\n")
print("\n".join(lines))
print("ALL CHECKS PASSED")
