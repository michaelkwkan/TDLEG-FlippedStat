#!/usr/bin/env python3
"""Recompute every number shown in T7_4_video from deck 7.4 inputs.
Asserts against shipped synthetic waits CSV, figure CSVs, expected-values
file and verbatim R/Python outputs (read-only; deck verify not run, as it
rewrites figure CSVs). Gated exercise/transfer answers F70-F77 NOT used;
B18 reciprocal-swap variant is an unanswered EXTENSION, not computed here.
IMS2-adapted waiting-time structure credited in description + B20."""
import csv, json, math, pathlib, statistics
from scipy import stats
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W07/T7_4"
VDIR = pathlib.Path(__file__).resolve().parent.parent

def close(a, b, tol=1e-6): assert abs(a - b) < tol, (a, b)

# --- synthetic waits from shipped CSV ---
rows = list(csv.DictReader(open(DECK / "data/waits_synthetic.csv")))
assert len(rows) == 32
peak = [float(r["wait_min"]) for r in rows if r["period"] == "peak"]
off = [float(r["wait_min"]) for r in rows if r["period"] == "off_peak"]
assert len(peak) == len(off) == 16
pm, ps = statistics.mean(peak), statistics.stdev(peak)   # n-1 divisor
om, osd = statistics.mean(off), statistics.stdev(off)
close(pm, 4.8); close(ps, 1.6); close(om, 3.2); close(osd, 0.8)
residuals = [round(x - pm, 4) for x in peak]
assert abs(sum(residuals)) < 1e-9  # residuals cancel; last is forced
close(statistics.pstdev(peak), 1.54919, 1e-5)  # numpy ddof=0 trap

# --- t tails beyond |2| and quantiles (deck F8-F9, F21) ---
tails = {str(nu): float(2 * stats.t.sf(2, nu)) for nu in (1, 3, 10)}
assert [round(tails[str(nu)], 3) for nu in (1, 3, 10)] == [0.295, 0.139, 0.073]
normal_tail = float(2 * stats.norm.sf(2)); assert round(normal_tail, 3) == 0.046
quants = {str(nu): float(stats.t.ppf(0.975, nu)) for nu in (1, 5, 10, 15, 24, 30)}
assert [round(quants[str(nu)], 2) for nu in (1, 5, 10, 30)] == [12.71, 2.57, 2.23, 2.04]
z975 = float(stats.norm.ppf(0.975)); assert round(z975, 2) == 1.96
assert round((quants["30"] / z975 - 1) * 100) == 4       # nu=30 still ~4% high
assert round((quants["15"] / z975 - 1) * 100, 1) == 8.7  # price at n=16
# t variances (deck F17); t1 mean does not exist (asserted qualitatively)
tvar = {str(nu): nu / (nu - 2) for nu in (3, 5, 10)}
assert [round(tvar[str(nu)], 2) for nu in (3, 5, 10)] == [3.0, 1.67, 1.25]

# --- chi-square / F landmarks (deck F11, F14-F15, F30-F31) ---
chi10 = [float(stats.chi2.ppf(p, 10)) for p in (0.025, 0.975)]
assert [round(x, 2) for x in chi10] == [3.25, 20.48]
assert round(chi10[1] / chi10[0], 1) == 6.3
chi15 = [float(stats.chi2.ppf(p, 15)) for p in (0.025, 0.975)]
assert [round(x, 5) for x in chi15] == [6.26214, 27.48839]
f_means = {"5_10": 10 / 8, "10_30": 30 / 28}
assert round(f_means["5_10"], 2) == 1.25 and round(f_means["10_30"], 2) == 1.07
# symmetric chi-square trap (deck F68): 10 +- 2*sqrt(20), and nu=5 goes negative
trap = [10 - 2 * math.sqrt(20), 10 + 2 * math.sqrt(20)]
assert [round(x, 2) for x in trap] == [1.06, 18.94]
assert round(5 - 2 * math.sqrt(10), 2) == -1.32

# --- Hong Kong waits: t, chi-square, F (deck F37-F42, synthetic) ---
se = ps / math.sqrt(16); close(se, 0.40)
t_stat = (pm - 4.0) / se; close(t_stat, 2.0)
p_two = float(2 * stats.t.sf(abs(t_stat), 15)); assert round(p_two, 3) == 0.064
half = quants["15"] * se
ci_mu = [pm - half, pm + half]
assert [round(x, 2) for x in ci_mu] == [3.95, 5.65] and ci_mu[0] < 4.0 < ci_mu[1]
sigma_ci = [math.sqrt(15 * ps**2 / chi15[1]), math.sqrt(15 * ps**2 / chi15[0])]
assert [round(x, 2) for x in sigma_ci] == [1.18, 2.48]
assert round(ps - sigma_ci[0], 2) == 0.42 and round(sigma_ci[1] - ps, 2) == 0.88
f_stat = ps**2 / osd**2; close(f_stat, 4.0)
f_crit = float(stats.f.ppf(0.975, 15, 15)); assert round(f_crit, 2) == 2.86
f_upper = float(stats.f.sf(f_stat, 15, 15))
assert round(f_upper, 4) == 0.0054 and round(2 * f_upper, 3) == 0.011
# one-sided / normal traps (deck F62)
t_one = float(stats.t.ppf(0.95, 15)); assert round(t_one, 3) == 1.753
p_one = float(stats.t.sf(t_stat, 15)); assert round(p_one, 3) == 0.032
assert round(normal_tail, 3) == 0.046  # z shortcut p for statistic 2.00

# --- density curve arrays for true-geometry plotting + area checks ---
def curve(xs, ys): return [[round(float(x), 4), round(float(y), 6)] for x, y in zip(xs, ys)]
tx = [(-40 + i) / 10 for i in range(81)]            # -4..4
t_curves = {"x": tx,
            "normal": curve(tx, stats.norm.pdf(tx)),
            "t1": curve(tx, stats.t.pdf(tx, 1)),
            "t3": curve(tx, stats.t.pdf(tx, 3)),
            "t10": curve(tx, stats.t.pdf(tx, 10))}
cx = [i / 10 for i in range(0, 241)]                # 0..24
chi_curves = {"x": cx,
              "chi2_2": curve(cx, stats.chi2.pdf(cx, 2)),
              "chi2_5": curve(cx, stats.chi2.pdf(cx, 5)),
              "chi2_10": curve(cx, stats.chi2.pdf(cx, 10))}
fx = [i / 20 for i in range(0, 101)]                # 0..5
f_curves = {"x": fx,
            "f_5_10": curve(fx, stats.f.pdf(fx, 5, 10)),
            "f_10_30": curve(fx, stats.f.pdf(fx, 10, 30))}
# shaded tail area (trapezoid on plotted points, |x|>2) vs exact tail:
# truncated at |x|=4, so integral must sit below exact and close for t10/normal
for key, exact in (("t3", tails["3"]), ("t10", tails["10"]), ("normal", normal_tail)):
    pts = [(x, y) for x, y in t_curves[key] if abs(x) >= 2]
    area = sum((pts[i+1][0] - pts[i][0]) * (pts[i][1] + pts[i+1][1]) / 2
               for i in range(len(pts) - 1) if pts[i][0] * pts[i+1][0] > 0)
    assert 0 < area and abs(exact - area) < 0.03, (key, area, exact)  # truncated at |x|=4
# figure CSV spot checks (deck figure data, read-only)
fig_t = list(csv.DictReader(open(DECK / "data/fig_t_densities.csv")))
row0 = min(fig_t, key=lambda r: abs(float(r["x"])))
close(float(row0["normal"]), float(stats.norm.pdf(0)), 1e-5)
close(float(row0["t3"]), float(stats.t.pdf(0, 3)), 1e-5)
fig_c = list(csv.DictReader(open(DECK / "data/fig_chisq_densities.csv")))
assert max(float(r["chi2_10"]) for r in fig_c) < 0.15
fig_f = list(csv.DictReader(open(DECK / "data/fig_f_densities.csv")))
assert max(float(r["f_10_30"]) for r in fig_f) > max(float(r["f_5_10"]) for r in fig_f)

# --- verbatim outputs + expected values (read-only assertions) ---
py_out = (DECK / "outputs/critical_values_python.txt").read_text()
r_out = (DECK / "outputs/critical_values_r.txt").read_text()
out_lines = ["rows: 32  missing wait_min: 0",
             "peak: n = 16  mean = 4.8000  sd = 1.6000",
             "t statistic (df = 15): 2.0000",
             "t_15,0.975: 2.13145  two-sided p: 0.06394",
             "95% CI for sigma: 1.1819 2.4763",
             "F upper tail: 0.00544  two-sided p: 0.01089"]
for s in out_lines: assert s in py_out, s
for s in ("t_15,0.975: 2.13145  two-sided p: 0.06394",
          "F upper tail: 0.00544  two-sided p: 0.01089"):
    assert s in r_out, s
exp_txt = (DECK / "data/T7_4_v14_expected_values.txt").read_text()
for s in ("P(|t_3|>2) = 0.139326", "MTR two-sided p = 0.063945",
          "ALL CHECKS PASSED"):
    assert s in exp_txt, s

values = {
    "tails_beyond_2": {**{k: round(v, 6) for k, v in tails.items()},
                       "normal": round(normal_tail, 6)},
    "quantiles_975": {**{k: round(v, 6) for k, v in quants.items()},
                      "z": round(z975, 6), "t15_one_sided_95": round(t_one, 6)},
    "t_variances": {k: round(v, 6) for k, v in tvar.items()},
    "chi2": {"chi10_range": [round(x, 6) for x in chi10],
             "chi15_range": [round(x, 6) for x in chi15],
             "trap_range": [round(x, 6) for x in trap]},
    "f": {"means": {k: round(v, 6) for k, v in f_means.items()},
          "crit_15_15": round(f_crit, 6)},
    "waits": {"n_peak": 16, "n_off": 16, "peak_mean": pm, "peak_sd": ps,
              "off_mean": om, "off_sd": osd, "residuals": residuals,
              "sd_ddof0": round(statistics.pstdev(peak), 6),
              "se": se, "t_stat": t_stat, "p_two": round(p_two, 6),
              "p_one": round(p_one, 6), "ci_mu": [round(x, 6) for x in ci_mu],
              "sigma_ci": [round(x, 6) for x in sigma_ci],
              "f_stat": f_stat, "f_upper": round(f_upper, 6),
              "f_two": round(2 * f_upper, 6)},
    "curves": {"t": t_curves, "chi2": chi_curves, "f": f_curves},
    "output_lines": out_lines,
    "source": "deck T7_4 synthetic waits CSV + figure CSVs + expected values + "
              "verbatim R/Python outputs; gated F70-F77 not used; "
              "IMS2-adapted structure credited (CC BY-SA 3.0)",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
