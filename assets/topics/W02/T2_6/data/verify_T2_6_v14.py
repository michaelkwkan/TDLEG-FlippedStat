"""Assert every number in Topic 2.6 v1.4 (run from topic folder).

Intervals named by method: Wald = normal approximation with plug-in SE
(phat +/- 1.96*sqrt(phat(1-phat)/n)); Wilson = Wilson score;
exact = Clopper-Pearson. The 1/sqrt(n) rule is the worst-case
approximation 0.98/sqrt(n) to the Wald MOE, sampling error only.

One-sided 95% bounds (Stage 4 defect-rate fix): a claim of the form
p < threshold is judged by a one-sided upper bound, which puts the
whole 5% in the upper tail (z = 1.6449), not the two-sided interval
(2.5% per tail, z = 1.96). Wilson/exact one-sided bounds are the
corresponding endpoint of the Wilson score / Clopper-Pearson
construction at the one-sided 95% level (equivalently the endpoint
of the two-sided 90% interval). Implemented directly with scipy
(beta quantiles for Clopper-Pearson) so this script runs in the
pinned environment without statsmodels; the two-sided values it
asserts are identical to the statsmodels values in outputs/*.txt.
"""
import csv, math
from scipy.stats import beta as beta_dist, binom, norm

Z95_ONE = norm.ppf(0.95)    # 1.6449: one-sided 95% bound
Z975 = norm.ppf(0.975)      # 1.9600: two-sided 95% interval

def proportion_confint(x, n, method="normal"):
    """Two-sided 95% interval; same values as statsmodels defaults."""
    phat = x / n
    if method == "normal":                      # Wald, plug-in SE
        half = Z975 * math.sqrt(phat * (1 - phat) / n)
        return phat - half, phat + half
    if method == "wilson":                      # Wilson score
        return wilson_interval(x, n, Z975)
    if method == "beta":                        # Clopper-Pearson exact
        lo = 0.0 if x == 0 else beta_dist.ppf(0.025, x, n - x + 1)
        hi = 1.0 if x == n else beta_dist.ppf(0.975, x + 1, n - x)
        return lo, hi
    raise ValueError(method)

def wilson_interval(x, n, z):
    phat = x / n
    denom = 1 + z * z / n
    centre = (phat + z * z / (2 * n)) / denom
    half = z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half

def one_sided_bounds(x, n):
    """One-sided 95% (lower, upper) bound by each named method."""
    phat = x / n
    se = math.sqrt(phat * (1 - phat) / n)
    wald = (phat - Z95_ONE * se, phat + Z95_ONE * se)
    wilson = wilson_interval(x, n, Z95_ONE)
    exact = (beta_dist.ppf(0.05, x, n - x + 1),
             beta_dist.ppf(0.95, x + 1, n - x))
    return {"wald": wald, "wilson": wilson, "exact": exact}

def wald(phat, n):
    se = math.sqrt(phat * (1 - phat) / n); moe = 1.96 * se
    return se, moe, phat - moe, phat + moe

def close(a, b, tol=5e-4): assert abs(a - b) < tol, (a, b)

# raw synthetic commute file: 612 rows, 12 missing (-99), valid 600, x=252
rows = list(csv.DictReader(open("data/commute_synthetic.csv")))
assert len(rows) == 612
valid = [r for r in rows if int(r["long_commute"]) != -99]
assert len(valid) == 600 and sum(int(r["long_commute"]) for r in valid) == 252
for r in valid:  # indicator consistent with minutes; >45 is "long"
    assert int(r["long_commute"]) == (1 if int(r["commute_min"]) > 45 else 0)
se, moe, lo, hi = wald(252/600, 600)
close(se, 0.0201); close(moe, 0.0395); close(lo, 0.3805); close(hi, 0.4595)
# method comparison on the same counts (R values cross-checked by running)
close(proportion_confint(252, 600)[0], 0.3805)                 # default normal=Wald
w = proportion_confint(252, 600, method="wilson"); close(w[0], 0.3811); close(w[1], 0.4599)
b = proportion_confint(252, 600, method="beta");   close(b[0], 0.3802); close(b[1], 0.4606)
# R prop.test default (Wilson + Yates) = (0.3803, 0.4607): in outputs file

# worked examples (all Wald intervals unless stated)
se, moe, lo, hi = wald(0.66, 1018)   # Marist, reported rounded phat
close(se, 0.0148); close(moe, 0.0291); close(lo, 0.631); close(hi, 0.689)
close(0.66 * 1018, 672, 1); close(1/math.sqrt(1018), 0.0313)
se, moe, lo, hi = wald(24/800, 800)  # vaccine fever
close(se, 0.0060); close(moe, 0.0118); close(lo, 0.018); close(hi, 0.042)
se, moe, lo, hi = wald(18/500, 500)  # factory QC
close(se, 0.0083); close(moe, 0.0163); close(lo, 0.020); close(hi, 0.052)
se, moe, lo, hi = wald(744/1200, 1200)  # HK transport
close(se, 0.0140); close(moe, 0.0275); close(lo, 0.593); close(hi, 0.647)

# ---- One-sided vs two-sided (Stage 4 defect-rate item) ----
close(Z95_ONE, 1.6449); close(Z975, 1.9600)
# Defect claim "p below 0.05" is one-sided: judge by an upper bound.
# Two-sided 95% Wald interval (0.0197, 0.0523) contains 0.05, but the
# one-sided 95% Wald upper bound 0.0497 is (barely) below 0.05, while
# the one-sided Wilson (0.0524) and exact Clopper-Pearson (0.0529)
# upper bounds are above 0.05: verdict depends on sidedness AND method.
db = one_sided_bounds(18, 500)
close(db["wald"][1], 0.0497); assert db["wald"][1] < 0.05
close(0.05 - db["wald"][1], 0.0003)            # barely: margin 0.0003
close(db["wilson"][1], 0.0524); assert db["wilson"][1] > 0.05
close(db["exact"][1], 0.0529); assert db["exact"][1] > 0.05
# exact binomial check agrees with the exact bound: P(X<=18 | p=0.05)
close(binom.cdf(18, 500, 0.05), 0.0865); assert binom.cdf(18, 500, 0.05) > 0.05
# Transport claim "majority" (p above 0.50) is also one-sided, but the
# two-sided Wald interval already clears 0.50, and every one-sided 95%
# lower bound clears it by a wide margin: sidedness changes nothing.
tb = one_sided_bounds(744, 1200)
close(tb["wald"][0], 0.5970); close(tb["wilson"][0], 0.5967)
close(tb["exact"][0], 0.5963)
assert all(tb[m][0] > 0.59 for m in tb)
# Exercise follow-up (library, claim "more than 35%"): one-sided bounds
# still do not reach 0.35, so sidedness does not always rescue a claim.
lb = one_sided_bounds(296, 800)
close(lb["wald"][0], 0.3419); close(lb["exact"][0], 0.3417)
assert lb["wald"][0] < 0.35 and lb["exact"][0] < 0.35
# rare event: Wald nearly touches 0; Wilson shifted up (check fails: x=4)
se, moe, lo, hi = wald(4/200, 200); close(lo, 0.0006); close(hi, 0.0394)
w = proportion_confint(4, 200, method="wilson"); close(w[0], 0.0078); close(w[1], 0.0503)
# scatter picture: if p=0.42, true SE sqrt(p(1-p)/600)=0.0201, central 95%
close(0.42 - 1.96*math.sqrt(0.42*0.58/600), 0.381); close(0.42 + 1.96*math.sqrt(0.42*0.58/600), 0.459)
# SE hill (n=600) and MOE-vs-n worst case 0.98/sqrt(n)
close(math.sqrt(0.5*0.5/600), 0.0204); close(math.sqrt(0.05*0.95/600), 0.0089)
for n, m in [(100,0.098),(400,0.049),(1000,0.031),(2500,0.0196),(10000,0.0098)]:
    close(0.98/math.sqrt(n), m)
close(0.42*0.96, 0.403); close(0.42*1.04, 0.437)  # +/-4% relative, not points
# sample-size planning (Wald formula solved for n)
assert math.ceil((0.98/0.03)**2) == 1068
assert math.ceil((1.96*math.sqrt(0.42*0.58)/0.03)**2) == 1040
assert math.ceil((0.98/0.015)**2) == 4269 and (0.98/0.02)**2 == 2401
close(1068/0.30, 3560, 1)
# exercises (separate data): cycling 90/250; library 296/800
se, moe, lo, hi = wald(90/250, 250)
close(se, 0.0304); close(moe, 0.0595); close(lo, 0.300); close(hi, 0.420)
se, moe, lo, hi = wald(296/800, 800)
close(se, 0.0171); close(moe, 0.0335); close(lo, 0.337); close(hi, 0.403)
close(0.05*0.95, 0.0475)  # exercise: p(1-p) at 0.05 vs 0.25 at 0.5
# summary CSV agrees with the counts used on slides
summ = list(csv.DictReader(open("data/examples_summary.csv")))
assert len(summ) == 11
# verbatim outputs contain the headline numbers and versions
r = open("outputs/proportion_moe_r.txt").read()
p = open("outputs/proportion_moe_python.txt").read()
for needle in ["R version 4.3.3", "0.4200", "(0.3805, 0.4595)", "(0.3803, 0.4607)"]:
    assert needle in r, needle
for needle in ["Python 3.12.3", "0.4200", "(0.3805, 0.4595)", "(0.3811, 0.4599)"]:
    assert needle in p, needle

# ---- Figure protocol: every statistical figure plotted from CSVs ----
# generated here, by the same script that asserts the slide numbers.
# content.tex uses \addplot table only; no hand-typed coordinates.
import re
def write_csv(name, header, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return rows
def fmt(v): return "nan" if v is None else f"{v:.6f}"
# 1. commute bar counts (from raw file): one bar per category, sum = n
write_csv("fig_commute_counts.csv", ["x", "count_long", "count_short"],
          [[1, 252, "nan"], [2, "nan", 348]])
assert 252 + 348 == 600
# 2. indicator strip: nine 1s in 20
strip = [1,0,1,1,0,0,1,0,1,0,1,1,0,0,1,0,0,1,0,0]
assert sum(strip) == 9 and len(strip) == 20
write_csv("fig_indicator_strip.csv", ["index", "y_one", "y_zero"],
          [[i+1, 1 if v else "nan", "nan" if v else 0] for i, v in enumerate(strip)])
# 3. sampling-distribution density if p=0.42, n=600 (normal approx.)
mu, sd = 0.42, math.sqrt(0.42*0.58/600)
lo95, hi95 = mu - 1.96*sd, mu + 1.96*sd
xs = sorted([mu + sd*t/30 for t in range(-120, 121)] + [lo95, hi95])
dens = [math.exp(-0.5*((x-mu)/sd)**2)/(sd*math.sqrt(2*math.pi)) for x in xs]
area = sum((xs[i+1]-xs[i])*(dens[i]+dens[i+1])/2 for i in range(len(xs)-1))
assert 0.999 < area <= 1.0, area  # truncated at +/-4 sd, tail allowed
central = [d if lo95 <= x <= hi95 else None for x, d in zip(xs, dens)]
carea = sum((xs[i+1]-xs[i])*((central[i] or 0)+(central[i+1] or 0))/2
            for i in range(len(xs)-1))
assert abs(carea - 0.95) < 0.002, carea
write_csv("fig_scatter_density.csv", ["x", "density", "central"],
          [[fmt(x), fmt(d), fmt(c)] for x, d, c in zip(xs, dens, central)])
# 4. interval number lines: endpoints computed, never hand-typed
def interval_csv(name, phat, n, threshold=None, y=1):
    _, _, lo, hi = wald(phat, n)
    rows = [[fmt(lo), y, fmt(phat), y,
             fmt(threshold) if threshold is not None else "nan", 0.62],
            [fmt(hi), y, "nan", "nan",
             fmt(threshold) if threshold is not None else "nan", 1.32]]
    write_csv(name, ["x", "y", "phat_x", "phat_y", "thr_x", "thr_y"], rows)
    return lo, hi
interval_csv("fig_interval_commute.csv", 252/600, 600, 0.40)
interval_csv("fig_interval_vaccine.csv", 24/800, 800, 24/800)
interval_csv("fig_interval_qc.csv", 18/500, 500, 0.05)
interval_csv("fig_interval_transport.csv", 744/1200, 1200, 0.50)
interval_csv("fig_interval_marist.csv", 0.66, 1018, 2/3)
# 5. percentage points vs relative percent (phat=0.42, +/-0.04 vs +/-4%)
write_csv("fig_points_vs_percent.csv",
          ["x_points", "y_points", "x_rel", "y_rel", "phat_x", "phat_y"],
          [[fmt(0.42-0.04), 2, fmt(0.42*0.96), 1, fmt(0.42), 2],
           [fmt(0.42+0.04), 2, fmt(0.42*1.04), 1, fmt(0.42), 1]])
# 6. biased vs random centre (true p=0.50, n=10000)
_, _, rlo, rhi = wald(0.50, 10000); _, _, blo, bhi = wald(0.58, 10000)
write_csv("fig_biased_vs_random.csv",
          ["x_random", "y_random", "x_biased", "y_biased", "phat_x", "phat_y", "true_x", "true_y"],
          [[fmt(rlo), 2, fmt(blo), 1, fmt(0.50), 2, fmt(0.50), 0.55],
           [fmt(rhi), 2, fmt(bhi), 1, fmt(0.58), 1, fmt(0.50), 2.42]])
# 7. SE hill and MOE-vs-n curves with marked points, all computed
ps = [0.01 + 0.98*i/199 for i in range(200)]
marks_p = [0.05, 0.42, 0.50, 0.95]
write_csv("fig_se_hill.csv", ["p", "se", "mark_p", "mark_se"],
          [[fmt(p), fmt(math.sqrt(p*(1-p)/600)),
            fmt(marks_p[i]) if i < len(marks_p) else "nan",
            fmt(math.sqrt(marks_p[i]*(1-marks_p[i])/600)) if i < len(marks_p) else "nan"]
           for i, p in enumerate(ps)])
ns = [100 + 9900*i/199 for i in range(200)]
marks_n = [100, 400, 1000, 2500, 10000]
write_csv("fig_moe_vs_n.csv", ["n", "moe", "mark_n", "mark_moe"],
          [[fmt(n), fmt(0.98/math.sqrt(n)),
            marks_n[i] if i < len(marks_n) else "nan",
            fmt(0.98/math.sqrt(marks_n[i])) if i < len(marks_n) else "nan"]
           for i, n in enumerate(ns)])
# 8. four intervals: Wald/Wilson/exact computed; Yates parsed from R output
yates = [float(v) for v in re.search(
    r"Wilson \+ Yates\): \(([0-9.]+), ([0-9.]+)\)", r).groups()]
wald_ci = proportion_confint(252, 600)
wilson_ci = proportion_confint(252, 600, method="wilson")
exact_ci = proportion_confint(252, 600, method="beta")
for ci, txt in [(wald_ci, "(0.3805, 0.4595)"), (wilson_ci, "(0.3811, 0.4599)"),
                (exact_ci, "(0.3802, 0.4606)")]:
    assert f"({ci[0]:.4f}, {ci[1]:.4f})" == txt  # annotated = outputs/*.txt
write_csv("fig_four_intervals.csv",
          ["x_wald", "y_wald", "x_yates", "y_yates", "x_wilson", "y_wilson",
           "x_exact", "y_exact", "phat_x", "phat_y", "thr_x", "thr_y"],
          [[fmt(wald_ci[0]), 4, fmt(yates[0]), 3, fmt(wilson_ci[0]), 2,
            fmt(exact_ci[0]), 1, fmt(0.42), 4, fmt(0.40), 0.45],
           [fmt(wald_ci[1]), 4, fmt(yates[1]), 3, fmt(wilson_ci[1]), 2,
            fmt(exact_ci[1]), 1, fmt(0.42), 3, fmt(0.40), 4.55],
           ["nan"]*8 + [fmt(0.42), 2, "nan", "nan"],
           ["nan"]*8 + [fmt(0.42), 1, "nan", "nan"]])
# 9. defect-rate sidedness figure: two-sided Wald segment plus the
# three one-sided 95% upper bounds, all computed above (db).
_, _, dlo, dhi = wald(18/500, 500)
write_csv("fig_sidedness_qc.csv",
          ["two_x", "two_y", "wald1_x", "wald1_y", "wilson1_x", "wilson1_y",
           "exact1_x", "exact1_y", "phat_x", "phat_y", "thr_x", "thr_y"],
          [[fmt(dlo), 4, fmt(db["wald"][1]), 3, fmt(db["wilson"][1]), 2,
            fmt(db["exact"][1]), 1, fmt(18/500), 4, fmt(0.05), 0.55],
           [fmt(dhi), 4, "nan", "nan", "nan", "nan",
            "nan", "nan", "nan", "nan", fmt(0.05), 4.45]])
print("SIDEDNESS CHECKS PASSED: defect one-sided upper bounds Wald",
      round(db["wald"][1], 4), "Wilson", round(db["wilson"][1], 4),
      "exact", round(db["exact"][1], 4),
      "| transport one-sided lower bounds Wald", round(tb["wald"][0], 4),
      "Wilson", round(tb["wilson"][0], 4), "exact", round(tb["exact"][0], 4))
print("FIGURE CHECKS PASSED: density area", round(area, 5),
      "central area", round(carea, 4), "bars sum 600, strip 9/20")

print("ALL CHECKS PASSED: Topic 2.6 v1.4")
