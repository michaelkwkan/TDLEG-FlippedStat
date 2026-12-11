#!/usr/bin/env python3
"""Verify every number/figure in Topic 8.2 v1.4; regenerate datasets + figure CSVs.

Run from the topic folder:  python3 data/verify_T8_2_v14.py
Writes data/*.csv (datasets + fig_*.csv), data/expected_values.txt and
outputs/figure_checks.txt. Pure standard library (math/csv) so it runs
anywhere; shipped R/Python analysis code uses base R / pandas+scipy.
All data are synthetic teaching summaries (estimate + standard error).
"""
import csv, math, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
Z = 1.959963984540054
lines, checks = [], []
def log(s=""): lines.append(s); print(s)
def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, name
def Phi(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
def p_norm(z): return 2 * (1 - Phi(abs(z)))
def t_pdf(t, df):
    return math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / \
        math.sqrt(df * math.pi) * (1 + t * t / df) ** (-(df + 1) / 2)
def p_t(t, df):  # two-sided, Simpson integration of the tail
    a, b, m = abs(t), abs(t) + 60.0, 20000
    h = (b - a) / m
    s = t_pdf(a, df) + t_pdf(b, df)
    for i in range(1, m):
        s += (4 if i % 2 else 2) * t_pdf(a + i * h, df)
    return 2 * s * h / 3
def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# ---------- shipped synthetic datasets (summary-level) ----------
effect_rows = [[36, 1.5, 9], [144, 1.5, 9], [576, 1.5, 9]]
write_csv("data/effect_vs_n_synthetic.csv",
          ["n", "effect_points", "sigma_points"], effect_rows)
write_csv("data/prior_posterior_synthetic.csv",
          ["prior_ha", "power", "alpha"],
          [[0.01, 0.80, 0.05], [0.10, 0.80, 0.05], [0.50, 0.80, 0.05]])
practical_rows = [["huge_n_platform", 10000, 0.4, 0.15, 3.0, "points"],
                  ["pilot", 36, 6.0, 3.5, 3.0, "points"],
                  ["conversion", 250000, 0.20, 0.06, 0.5, "percentage_points"]]
write_csv("data/practical_significance_synthetic.csv",
          ["study", "n", "effect", "se", "worthwhile", "unit"], practical_rows)
write_csv("data/exercises_synthetic.csv",
          ["item", "effect", "se", "worthwhile", "unit"],
          [["drug_blood_pressure", 0.9, 0.3, 2.0, "mmHg"],
           ["pilot_refusal", 4.0, 2.5, 3.0, "points"]])
write_csv("data/transfer_reminder_synthetic.csv",
          ["study", "n", "effect", "se", "worthwhile", "unit"],
          [["library_reminder", 64, 1.2, 0.5, 2.0, "points"]])
write_csv("data/worked_examples_synthetic.csv",
          ["example", "effect", "se", "worthwhile", "unit"],
          [["study_app_topic_8_1", 3.2, 1.5, 3.0, "points"]] +
          [[r[0], r[2], r[3], r[4], r[5]] for r in practical_rows])

# ---------- 8.2.1 numbers ----------
log("Topic 8.2 v1.4 expected values (all synthetic teaching summaries)")
z_app = 3.2 / 1.5
log(f"study app z = {z_app:.4f} (slide 2.13); normal p = {p_norm(z_app):.4f} (0.033)")
log(f"study app t35 p = {p_t(z_app, 35):.4f} (slide 0.040)")
tcrit35 = 2.030108  # qt(0.975, 35), cross-checked in R output
log(f"study app 95% t CI = ({3.2 - tcrit35*1.5:.3f}, {3.2 + tcrit35*1.5:.3f}) (slide 0.2 to 6.2)")
assert round(z_app, 2) == 2.13 and round(p_norm(z_app), 3) == 0.033
assert round(p_t(z_app, 35), 3) == 0.040
for n, eff, sig in effect_rows:
    se, z = sig / math.sqrt(n), eff / (sig / math.sqrt(n))
    log(f"same effect n={n}: SE={se:.3f} z={z:.2f} normal p={p_norm(z):.6f} "
        f"t p={p_t(z, n-1):.6f} 95% normal CI=({eff-Z*se:.3f},{eff+Z*se:.3f})")
assert [round(p_norm(1.5/(9/math.sqrt(n))), 3) for n in (36, 144)] == [0.317, 0.046]
assert abs(p_norm(4.0) - 0.000063) < 5e-7
log(f"same p: 0.4/0.2 = {0.4/0.2:.1f}, 4.0/2.0 = {4.0/2.0:.1f}, p = {p_norm(2):.4f} (0.046)")
for prior in (0.01, 0.10, 0.50):
    post = 0.80 * prior / (0.80 * prior + 0.05 * (1 - prior))
    log(f"prior {prior:.2f}: posterior = {post:.4f}")
assert [round(0.8*q/(0.8*q+0.05*(1-q)), 2) for q in (0.01, 0.10, 0.50)] == [0.14, 0.64, 0.94]
# cliff: invert normal p by bisection
def z_for_p(p):
    lo, hi = 0.0, 6.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if p_norm(mid) > p: lo = mid
        else: hi = mid
    return (lo + hi) / 2
log(f"cliff: p=0.049 -> |z|={z_for_p(0.049):.3f} (1.97); p=0.051 -> |z|={z_for_p(0.051):.3f} (1.95)")
assert round(z_for_p(0.049), 2) == 1.97 and round(z_for_p(0.051), 2) == 1.95
log(f"20 true nulls: P(at least one p<=0.05) = {1-0.95**20:.4f} (slide 0.64)")
assert round(1 - 0.95**20, 2) == 0.64

# ---------- 8.2.2 numbers ----------
def summarise(name, eff, se, worth):
    z, p = eff / se, p_norm(eff / se)
    lo, hi = eff - Z * se, eff + Z * se
    log(f"{name}: z={z:.3f} normal p={p:.6f} 95% normal CI=({lo:.3f},{hi:.3f}) worthwhile={worth}")
    return z, p, lo, hi
summarise("huge_n_platform", 0.4, 0.15, 3.0)
summarise("pilot", 6.0, 3.5, 3.0)
summarise("conversion", 0.20, 0.06, 0.5)
summarise("drug exercise", 0.9, 0.3, 2.0)
summarise("refusal exercise", 4.0, 2.5, 3.0)
summarise("transfer reminder", 1.2, 0.5, 2.0)
log(f"pilot t35 p = {p_t(6/3.5, 35):.4f}; transfer t63 p = {p_t(1.2/0.5, 63):.4f}")
assert round(p_norm(0.4/0.15), 4) == 0.0077
assert round(p_norm(6/3.5), 3) == 0.086
assert abs(p_norm(0.20/0.06) - 0.00086) < 5e-6
assert round(p_norm(3.0), 4) == 0.0027
assert round(p_norm(4/2.5), 2) == 0.11

# ---------- figure CSVs (plotted with addplot table, never hand-typed) ----------
curve = [[n, f"{p_norm(1.5/(9/math.sqrt(n))):.8f}"] for n in range(20, 601, 10)]
write_csv("data/fig_p_vs_n.csv", ["n", "p"], curve)
pts = [[n, f"{p_norm(1.5/(9/math.sqrt(n))):.8f}"] for n, _, _ in effect_rows]
write_csv("data/fig_p_vs_n_points.csv", ["n", "p"], pts)
post_curve = [[f"{q/1000:.3f}", f"{0.8*(q/1000)/(0.8*(q/1000)+0.05*(1-q/1000)):.6f}"]
              for q in range(1, 1000, 5)]
write_csv("data/fig_posterior.csv", ["prior", "posterior"], post_curve)
write_csv("data/fig_posterior_points.csv", ["prior", "posterior"],
          [[q, f"{0.8*q/(0.8*q+0.05*(1-q)):.6f}"] for q in (0.01, 0.10, 0.50)])
huge_lo, huge_hi = 0.4 - Z*0.15, 0.4 + Z*0.15
pilot_lo, pilot_hi = 6.0 - Z*3.5, 6.0 + Z*3.5
write_csv("data/fig_interval_huge.csv", ["x", "y"],
          [[f"{huge_lo:.4f}", 2], [f"{huge_hi:.4f}", 2]])
write_csv("data/fig_interval_pilot.csv", ["x", "y"],
          [[f"{pilot_lo:.4f}", 1], [f"{pilot_hi:.4f}", 1]])
write_csv("data/fig_interval_points.csv", ["x", "y"], [[0.4, 2], [6.0, 1]])

# ---------- automated figure checks ----------
ps = [float(r[1]) for r in curve]
check("fig p-vs-n curve strictly decreasing in n",
      all(a > b for a, b in zip(ps, ps[1:])), f"n=20 p={ps[0]:.4f} .. n=600 p={ps[-1]:.2e}")
check("fig p-vs-n points match slide table (0.317/0.046/0.000063)",
      [round(float(r[1]), 3) for r in pts[:2]] == [0.317, 0.046]
      and abs(float(pts[2][1]) - 0.000063) < 5e-7, str(pts))
check("fig posterior points match slide table (0.14/0.64/0.94)",
      all(abs(float(r[1]) - v) < 0.005 for r, v in
          zip([[q, 0.8*q/(0.8*q+0.05*(1-q))] for q in (0.01, 0.10, 0.50)],
              [0.14, 0.64, 0.94])))
check("fig interval endpoints match computed 95% normal CIs",
      abs(huge_lo - 0.106) < 0.001 and abs(huge_hi - 0.694) < 0.001
      and abs(pilot_lo + 0.860) < 0.001 and abs(pilot_hi - 12.860) < 0.001,
      f"huge=({huge_lo:.3f},{huge_hi:.3f}) pilot=({pilot_lo:.3f},{pilot_hi:.3f})")
check("no bar charts in this topic, so bar-shift check is not applicable", True)
check("no density curves in this topic, so density-integral check is not applicable", True)
log("All assertions passed.")
with open("data/expected_values.txt", "w") as f:
    f.write("\n".join(lines) + "\n")
with open("outputs/figure_checks.txt", "w") as f:
    f.write("\n".join(checks) + "\n")
print("\n".join(checks))
