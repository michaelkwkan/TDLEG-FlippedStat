#!/usr/bin/env python3
"""Recompute every on-screen number for T7_7_video from deck schemes,
asserting against deck frames F1-F77 (content.tex order), shipped figure
CSVs, synthetic CSV and verbatim R/Python outputs. Read-only on the deck
(the week-level verify_T7_7_T7_9.py is RETIRED/stale; it is NOT run).
Writes ../values.json. Gated exercise answers (F62, F64, F66, F68, F71:
Ex I 99% CI, Ex II exact n=73, Ex III 90% mercury CI, Ex IV transfer)
are NOT computed or used; the mercury 90% CI lines present in the
verbatim outputs are withheld from the workflow console. B16 harder
variant is posed unanswered, NOT computed. Mercury setting adapts IMS
Ch.19 (CC BY-SA 3.0, deck F72); attribution + share-alike carried in
credits scene and description."""
import csv, json, math, pathlib, statistics

HERE = pathlib.Path(__file__).resolve()
VDIR = HERE.parents[1]
DECK = HERE.parents[4] / "fs_slides/topics/W07/T7_7"

def rows(p):
    with open(DECK / p) as f:
        return list(csv.DictReader(f))

def close(a, b, tol=5e-5):
    assert abs(a - b) <= tol, (a, b)

from scipy.stats import t as tdist

# --- t critical values (F9, F10, F12, F33, F37) ---
tcrit = {df: float(tdist.ppf(0.975, df)) for df in (4, 9, 15, 19, 24, 60, 99)}
close(tcrit[4], 2.7764, 5e-4); close(tcrit[9], 2.2622, 5e-4)
close(tcrit[24], 2.0639, 5e-4); close(tcrit[60], 2.0003, 5e-4)
close(tcrit[15], 2.1314, 5e-4); close(tcrit[19], 2.0930, 5e-4)
tcrit_r = {df: round(v, 3) for df, v in tcrit.items()}  # deck 3dp display

# --- commute worked example (F2, F3, F11-F14) ---
commute = dict(n=25, xbar=42.6, s=12.5)
commute["se"] = commute["s"] / math.sqrt(commute["n"])
close(commute["se"], 2.50, 1e-12)
commute["tstar"] = tcrit[24]
commute["margin"] = commute["tstar"] * commute["se"]
close(commute["margin"], 5.1597, 5e-4)
commute["lo"] = commute["xbar"] - commute["margin"]
commute["hi"] = commute["xbar"] + commute["margin"]
close(commute["lo"], 37.4403, 5e-4); close(commute["hi"], 47.7597, 5e-4)
commute["z_margin"] = 1.96 * commute["se"]
close(commute["z_margin"], 4.90, 1e-12)
# width law (F16, F17): margin ratio n=25 -> 100 at fixed s
se100 = commute["s"] / math.sqrt(100)
margin100 = tcrit[99] * se100
commute["margin_ratio_25_100"] = margin100 / commute["margin"]
close(commute["margin_ratio_25_100"], 0.4807, 5e-4)
close(se100, 1.25, 1e-12)
# width curve for B09: margin(n) = t*(n-1) * 12.5/sqrt(n), fixed s
width_ns = [5, 10, 15, 20, 25, 30, 40, 60, 80, 100, 150, 200, 300, 400]
width_curve = [[n, float(tdist.ppf(0.975, n - 1)) * 12.5 / math.sqrt(n)]
               for n in width_ns]
close(dict(width_curve)[25], commute["margin"], 5e-4)
close(dict(width_curve)[100], margin100, 5e-4)
commute["width_curve"] = width_curve
commute["margin100"] = margin100

# --- battery transfer (F33, F34) ---
battery = dict(n=16, xbar=8.42, s=0.96)
battery["se"] = battery["s"] / math.sqrt(battery["n"])
close(battery["se"], 0.24, 1e-12)
battery["tstar"] = tcrit[15]
battery["margin"] = battery["tstar"] * battery["se"]
close(battery["margin"], 0.5115, 5e-4)
battery["lo"] = battery["xbar"] - battery["margin"]
battery["hi"] = battery["xbar"] + battery["margin"]
close(battery["lo"], 7.9085, 5e-4); close(battery["hi"], 8.9315, 5e-4)

# --- t4 vs normal curves (F9): shipped figure CSV, true geometry ---
def trapz(ys, xs):
    return sum((ys[i] + ys[i+1]) / 2 * (xs[i+1] - xs[i]) for i in range(len(xs)-1))
fig = rows("data/fig_t4_normal.csv")
xs = [float(r["x"]) for r in fig]
norm = [float(r["normal"]) for r in fig]
t4 = [float(r["t4"]) for r in fig]
close(max(norm), 0.398942, 1e-5); close(max(t4), 0.375, 1e-5)
close(norm[xs.index(0.0)], 0.398942, 1e-5); close(t4[xs.index(0.0)], 0.375, 1e-5)
# tail areas: analytic (deck: 2.5% tails); shipped CSV covers [-4, 4] only,
# so its partial integral is checked against the analytic partial integral
tail_t4_right = 1 - float(tdist.cdf(2.7764, 4))
close(tail_t4_right, 0.025, 1.5e-3)
tail_n_right = 1 - 0.5 * (1 + math.erf(1.96 / math.sqrt(2)))
close(tail_n_right, 0.025, 1.5e-3)
csv_t4_partial = trapz([y for x, y in zip(xs, t4) if x >= 2.7764],
                       [x for x in xs if x >= 2.7764])
# trapezoid on the 0.025 grid underestimates the steep convex tail slightly
close(csv_t4_partial, float(tdist.cdf(4.0, 4) - tdist.cdf(2.7764, 4)), 1.2e-3)
csv_n_partial = trapz([y for x, y in zip(xs, norm) if x >= 1.96],
                      [x for x in xs if x >= 1.96])
close(csv_n_partial, 0.5 * (math.erf(4.0 / math.sqrt(2)) - math.erf(1.96 / math.sqrt(2))), 1.2e-3)
# pointwise: shipped densities match the analytic curves
from scipy.stats import norm as normdist
max_err_t4 = max(abs(y - float(tdist.pdf(x, 4))) for x, y in zip(xs, t4))
max_err_n = max(abs(y - float(normdist.pdf(x))) for x, y in zip(xs, norm))
assert max_err_t4 < 2e-4 and max_err_n < 2e-4, (max_err_t4, max_err_n)
curves = dict(xs=xs, normal=norm, t4=t4, t4_peak=0.375, normal_peak=0.398942,
              tail_t4_right=tail_t4_right, tail_n_right=tail_n_right)

# --- coverage simulation (F28, F29, F56): shipped figure CSVs + outputs ---
cov10 = {int(r["x"]): float(r["coverage"]) for r in rows("data/fig_coverage_n10.csv")}
cov40 = {int(r["x"]): float(r["coverage"]) for r in rows("data/fig_coverage_n40.csv")}
assert cov10 == {1: 95.10, 2: 90.25, 3: 84.16}
assert cov40 == {1: 94.80, 2: 93.35, 3: 89.23}
# deck displayed rounding (F29): 95.1/94.8, 90.3/93.4, 84.2/89.2
cov_disp = {"normal": (95.1, 94.8), "exp": (90.3, 93.4), "lognormal": (84.2, 89.2)}
skew = {"normal": 0.0, "exp": 2.0,
        "lognormal": (math.e + 2) * math.sqrt(math.e - 1)}
close(skew["lognormal"], 6.18, 5e-3)
mc_se_pp = math.sqrt(0.95 * 0.05 / 20000) * 100
close(mc_se_pp, 0.15, 0.01)
# R stream (same seed 7707, different RNG): robustness-R.txt
rob_r = (DECK / "outputs/robustness-R.txt").read_text()
assert "n = 10 normal 0.9512 exp 0.897 lognormal 0.8419" in rob_r
assert "n = 40 normal 0.951 exp 0.9326 lognormal 0.8972" in rob_r
coverage = dict(n10=cov10, n40=cov40, display=cov_disp, skew=skew,
                mc_se_pp=mc_se_pp, seed=7707, B=20000,
                r_exp_n10=0.897, r_lognormal_n40=0.8972)

# --- mercury worked example + workflow (F35-F37, F42-F44, F48-F50) ---
merc_rows = rows("data/fish_mercury_synthetic.csv")
vals = [float(r["mercury_ppm"]) for r in merc_rows]
assert len(vals) == 20
mean = statistics.mean(vals); sd = statistics.stdev(vals)  # ddof=1
median = statistics.median(vals)
close(mean, 0.3660, 5e-4); close(sd, 0.1119, 5e-4); close(median, 0.3550, 5e-4)
close(min(vals), 0.18, 1e-12); close(max(vals), 0.61, 1e-12)
qs = statistics.quantiles(vals, n=4, method="inclusive")
close(qs[0], 0.2875, 5e-4); close(qs[2], 0.4350, 5e-4)
# adjusted Fisher-Pearson skewness (deck F36/F50: 0.3961)
n = len(vals)
m3 = sum((x - mean) ** 3 for x in vals) / n
m2 = sum((x - mean) ** 2 for x in vals) / n
skew_adj = (math.sqrt(n * (n - 1)) / (n - 2)) * m3 / m2 ** 1.5
close(skew_adj, 0.3961, 5e-4)
max_sds = (max(vals) - mean) / sd
close(max_sds, 2.1807, 5e-4)
se = sd / math.sqrt(n)
close(se, 0.0250, 5e-4)
t19 = tcrit[19]
margin = t19 * se
close(margin, 0.0524, 5e-4)
lo, hi = mean - margin, mean + margin
close(lo, 0.3136, 5e-4); close(hi, 0.4184, 5e-4)
z_margin = 1.96 * se
close(z_margin, 0.0490, 5e-4)
# C.R.O.S.S. audit (F58): z interval and %-wider, exact-value basis
z_lo, z_hi = mean - z_margin, mean + z_margin
close(z_lo, 0.3170, 5e-4); close(z_hi, 0.4150, 5e-4)
pct_wider = (margin - z_margin) / z_margin * 100
close(pct_wider, 6.8, 0.1)
# ddof trap (F44): STDEV.P sd
sd_p = statistics.pstdev(vals)
close(sd_p, 0.1091, 5e-4)
# verbatim outputs: assert the lines the video shows, verbatim
mr = (DECK / "outputs/mercury-R.txt").read_text()
assert "rows 20 missing 0" in mr and "n=20 mean=0.3660 sd=0.1119 se=0.0250" in mr
assert "[1] 0.3136 0.4184" in mr and "t crit df=19: 2.093" in mr
mp = (DECK / "outputs/mercury-python.txt").read_text()
assert "95% CI (0.3136, 0.4184)" in mp
cr = (DECK / "outputs/conditions-R.txt").read_text()
assert "adjusted skewness: 0.3961" in cr and "max in SDs above mean: 2.1807" in cr
cp = (DECK / "outputs/conditions-python.txt").read_text()
assert "skew bias=True : 0.3658" in cp and "skew bias=False: 0.3961" in cp
mercury = dict(n=20, mean=mean, sd=sd, median=median, q1=qs[0], q3=qs[2],
               lo_v=min(vals), hi_v=max(vals), skew_adj=skew_adj,
               skew_bias_true=0.3658, max_sds=max_sds, se=se, tstar=t19,
               margin=margin, ci_lo=lo, ci_hi=hi, z_margin=z_margin,
               z_lo=z_lo, z_hi=z_hi, pct_wider=pct_wider, sd_p=sd_p,
               output_lines=[
                   "rows 20 missing 0",
                   "n=20 mean=0.3660 sd=0.1119 se=0.0250",
                   "95% CI (0.3136, 0.4184)",
                   "t crit df=19: 2.093",
                   "mean=0.3660 median=0.3550 sd=0.1119",
                   "skew bias=True : 0.3658",
                   "skew bias=False: 0.3961",
                   "max in SDs above mean: 2.1807",
               ])

# --- illustrative AI answer (F58): the hook claim, for audit only ---
ai_claim = dict(z_interval=(0.317, 0.415), wrong="95% of fillets in range",
                correct_interval=(lo, hi))

values = dict(commute=commute, battery=battery, tcrit=tcrit_r,
              curves=curves, coverage=coverage, mercury=mercury,
              ai_claim=ai_claim)
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
print(json.dumps({k: values[k] for k in ("commute", "battery", "tcrit")}, indent=1))
