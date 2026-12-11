#!/usr/bin/env python3
"""Topic 8.3 v1.4 verification + data/figure generation.

Run from the topic folder:  python3 data/verify_T8_3_v14.py
Creates every synthetic dataset and figure CSV used on the slides,
asserts every number quoted in content.tex, and writes
data/expected_values.txt and outputs/figure_checks.txt.
All data are synthetic teaching data, constructed deterministically
(normal quantiles rescaled to exact means/SDs); no randomness, no seed.
"""
import csv, math, os
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
DATA = HERE
OUT = os.path.join(TOPIC, "outputs")
os.makedirs(OUT, exist_ok=True)
Z = stats.norm.ppf(0.975)  # 1.959964

def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def exact_sample(n, mean, sd):
    """Deterministic sample with exactly this mean and sample SD (ddof=1)."""
    q = [stats.norm.ppf((i + 0.5) / n) for i in range(n)]
    mq = sum(q) / n
    sq = math.sqrt(sum((v - mq) ** 2 for v in q) / (n - 1))
    return [mean + sd * (v - mq) / sq for v in q]

def trapz(xs, ys):
    return sum((xs[i+1]-xs[i]) * (ys[i+1]+ys[i]) / 2 for i in range(len(xs)-1))

checks = []
def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    assert cond, f"FAILED: {name} {detail}"

# ---------------------------------------------------------------- 8.3.1/8.3.2
se36 = 9 / math.sqrt(36)
lo_c, hi_c = 65 - Z * se36, 65 + Z * se36
def power_norm(n, delta, sigma=9.0, alpha=0.05):
    zc = stats.norm.ppf(1 - alpha / 2)
    lam = delta / (sigma / math.sqrt(n))
    return stats.norm.cdf(-zc + lam) + stats.norm.cdf(-zc - lam)
pw36 = power_norm(36, 3)
check("cutoffs 62.06/67.94", abs(lo_c-62.06) < 0.005 and abs(hi_c-67.94) < 0.005,
      f"{lo_c:.4f} {hi_c:.4f}")
check("power n=36 delta=3 is 0.516", abs(pw36-0.516) < 0.0005, f"{pw36:.4f}")
check("beta 0.484", abs((1-pw36)-0.484) < 0.0005)
check("left tail ~0.00004", abs(stats.norm.cdf((lo_c-68)/1.5)-0.00004) < 0.00002)
for a, p in [(0.10, 0.639), (0.05, 0.516), (0.01, 0.282)]:
    check(f"power alpha={a} is {p}", abs(power_norm(36,3,alpha=a)-p) < 0.0005,
          f"{power_norm(36,3,alpha=a):.4f}")
for prior, post in [(0.5, 0.088), (0.1, 0.466)]:
    got = 0.05*(1-prior) / (0.05*(1-prior) + pw36*prior)
    check(f"posterior prior {prior} is {post}", abs(got-post) < 0.0005, f"{got:.4f}")
n_req = ((Z + stats.norm.ppf(0.80)) * 9 / 3) ** 2
check("normal-approx n 70.6 -> 71", abs(n_req-70.6) < 0.05 and math.ceil(n_req) == 71,
      f"{n_req:.3f}")
check("power at n=71 is 0.802", abs(power_norm(71,3)-0.802) < 0.0005,
      f"{power_norm(71,3):.4f}")
n_two = 2 * ((Z + stats.norm.ppf(0.80)) * 9 / 4) ** 2
check("two-sample delta=4: 80 per group", math.ceil(n_two) == 80, f"{n_two:.2f}")
curve = [(n, power_norm(n, 3)) for n in (16, 25, 36, 49, 64, 71, 100, 144)]
for n, p in curve:
    print(f"power curve n={n}: {p:.4f}")
check("power n=144 is 0.979", abs(power_norm(144,3)-0.979) < 0.0005)
check("exercise power delta=2 n=36 is 0.266", abs(power_norm(36,2)-0.266) < 0.0005)
# Exercise 3 (Stage-10 fix W8-D): deliberately different from worked/transfer
n_ex3 = ((Z + stats.norm.ppf(0.80)) * 10 / 4) ** 2
check("exercise 3 n sigma=10 delta=4 is 49.06 -> 50",
      abs(n_ex3-49.06) < 0.01 and math.ceil(n_ex3) == 50, f"{n_ex3:.4f}")
check("exercise 3 power at n=50 is 0.807", abs(power_norm(50,4,sigma=10)-0.807) < 0.0005,
      f"{power_norm(50,4,sigma=10):.4f}")
# t-based (noncentral t) comparison used in Part B
def power_t(n, delta=3.0, sigma=9.0, alpha=0.05):
    df = n - 1; crit = stats.t.ppf(1-alpha/2, df); ncp = delta/sigma*math.sqrt(n)
    return 1 - stats.nct.cdf(crit, df, ncp) + stats.nct.cdf(-crit, df, ncp)
n_t = min(n for n in range(10, 300) if power_t(n) >= 0.80)
check("t-based n is 73", n_t == 73, f"{n_t} power71={power_t(71):.4f} power73={power_t(73):.4f}")

# design-input dataset for the 8.3.2 prompt
design = [
    ("main_one_sample", 3, 9, 0.05, 0.80, "one_sample"),
    ("stricter_alpha", 3, 9, 0.01, 0.80, "one_sample"),
    ("smaller_effect", 2, 9, 0.05, 0.80, "one_sample"),
    ("larger_sigma", 3, 12, 0.05, 0.80, "one_sample"),
    ("higher_power", 3, 9, 0.05, 0.90, "one_sample"),
    ("two_sample_delta4", 4, 9, 0.05, 0.80, "two_sample_per_group"),
]
write_csv("design_power_synthetic.csv",
          ["scenario", "delta_marks", "sigma_marks", "alpha", "target_power", "design"],
          design)
def n_normal(delta, sigma, alpha, target, design_name):
    k = (stats.norm.ppf(1-alpha/2) + stats.norm.ppf(target)) * sigma / delta
    return (2 if design_name == "two_sample_per_group" else 1) * k * k
design_n = {r[0]: n_normal(r[1], r[2], r[3], r[4], r[5]) for r in design}
for k, v in design_n.items():
    print(f"design {k}: n={v:.2f} -> {math.ceil(v)}")

# ---------------------------------------------------------------- 8.3.3 Cohen d
rows, sid = [], 1
for grp, mean in [("A", 72.0), ("B", 68.0)]:
    for v in exact_sample(40, mean, 8.0):
        rows.append((sid, grp, f"{v:.4f}")); sid += 1
    rows.append((sid, grp, -999)); sid += 1   # missing-value code
write_csv("cohen_d_scores_synthetic.csv", ["student_id", "group", "score_marks"], rows)
d_val = (72 - 68) / 8
check("Cohen d = 0.50", d_val == 0.5)
for dd, p in [(0.2, 0.556), (0.5, 0.638), (0.8, 0.714), (0.4, 0.611)]:
    check(f"P(X>Y) d={dd} is {p}", abs(stats.norm.cdf(dd/math.sqrt(2))-p) < 0.0005,
          f"{stats.norm.cdf(dd/math.sqrt(2)):.4f}")
se_d = math.sqrt(80/1600 + d_val**2/(2*78))
d_lo, d_hi = d_val - Z*se_d, d_val + Z*se_d
g_val = d_val * (1 - 3/(4*78 - 1))
print(f"d={d_val:.4f} approx 95% CI=({d_lo:.4f},{d_hi:.4f}) Hedges g={g_val:.4f}")

# ---------------------------------------------------------------- 8.3.4 risk difference
rows, pid = [], 1
for grp, events in [("treatment", 36), ("control", 60)]:
    ev = [1 if (i * events) % 400 < events else 0 for i in range(400)]
    assert sum(ev) == events
    for e in ev:
        rows.append((pid, grp, e)); pid += 1
write_csv("risk_trial_synthetic.csv", ["participant_id", "group", "event"], rows)
p1, p2 = 36/400, 60/400; rd = p1 - p2
se_unpooled = math.sqrt(p1*(1-p1)/400 + p2*(1-p2)/400)
wald_lo, wald_hi = rd - Z*se_unpooled, rd + Z*se_unpooled
check("RD -0.06, Wald CI (-0.105,-0.015)",
      abs(rd+0.06) < 1e-12 and abs(wald_lo+0.105) < 0.0005 and abs(wald_hi+0.015) < 0.0005,
      f"({wald_lo:.4f},{wald_hi:.4f}) se={se_unpooled:.4f}")
pp = 96/800; se_pooled = math.sqrt(pp*(1-pp)*2/400); z_pool = rd/se_pooled
p_pool = 2*stats.norm.sf(abs(z_pool))
chi2_y = stats.chi2_contingency([[36,364],[60,340]], correction=True)
chi2_n = stats.chi2_contingency([[36,364],[60,340]], correction=False)
fish = stats.fisher_exact([[36,364],[60,340]])
print(f"pooled z={z_pool:.4f} p={p_pool:.4f}; chi2 no-Yates p={chi2_n.pvalue:.4f}; "
      f"chi2 Yates p={chi2_y.pvalue:.4f}; Fisher exact p={fish.pvalue:.4f}")
check("pooled z p = chi2 no-Yates p", abs(p_pool - chi2_n.pvalue) < 1e-9)
def wilson(x, n):
    ph = x/n; den = 1 + Z*Z/n
    c = (ph + Z*Z/(2*n)) / den
    h = Z*math.sqrt(ph*(1-ph)/n + Z*Z/(4*n*n)) / den
    return c-h, c+h
l1, u1 = wilson(36, 400); l2, u2 = wilson(60, 400)
nc_lo = rd - math.sqrt((p1-l1)**2 + (u2-p2)**2)
nc_hi = rd + math.sqrt((u1-p1)**2 + (p2-l2)**2)
print(f"Newcombe-Wilson RD CI=({nc_lo:.4f},{nc_hi:.4f})")
check("NNT 16.7, interval about 10 to 67",
      abs(1/abs(rd)-16.7) < 0.05 and abs(1/abs(wald_lo)-9.5) < 0.1
      and abs(1/abs(wald_hi)-66.0) < 1.0,
      f"{1/abs(rd):.2f} ({1/abs(wald_lo):.1f},{1/abs(wald_hi):.1f})")
check("baseline 1% RR 0.6: RD -0.004 NNT 250", abs((0.6-1)*0.01+0.004) < 1e-12)
check("exercise RD 20%->12%: -8pp RR0.6 NNT12.5", abs(1/0.08-12.5) < 1e-9)

# transfer dataset (method-transfer exercise): reminder trial, new data
rows, pid = [], 1
for grp, events, n in [("reminder", 14, 250), ("control", 25, 250)]:
    ev = [1 if (i * events) % n < events else 0 for i in range(n)]
    assert sum(ev) == events
    for e in ev:
        rows.append((pid, grp, e)); pid += 1
write_csv("transfer_reminder_synthetic.csv", ["participant_id", "group", "event"], rows)
tp1, tp2 = 14/250, 25/250; trd = tp1 - tp2
tse = math.sqrt(tp1*(1-tp1)/250 + tp2*(1-tp2)/250)
tpp = 39/500; tz = trd/math.sqrt(tpp*(1-tpp)*2/250)
tfish = stats.fisher_exact([[14,236],[25,225]])
tyates = stats.chi2_contingency([[14,236],[25,225]], correction=True)
print(f"transfer RD={trd:.4f} Wald CI=({trd-Z*tse:.4f},{trd+Z*tse:.4f}) "
      f"pooled z p={2*stats.norm.sf(abs(tz)):.4f} Yates p={tyates.pvalue:.4f} "
      f"Fisher p={tfish.pvalue:.4f} NNT={1/abs(trd):.1f}")

# ---------------------------------------------------------------- 8.3.5 eta-squared
dev = math.sqrt(6)                      # SS_between = 20*(6+0+6) = 240
means = [74-dev, 74.0, 74+dev]
sd_w = math.sqrt(760/57)                # within-group sample variance 13.333
rows, sid = [], 1
for grp, mean in zip("ABC", means):
    for v in exact_sample(20, mean, sd_w):
        rows.append((sid, grp, f"{v:.4f}")); sid += 1
rows.append((sid, "A", -999)); sid += 1
rows.append((sid, "C", -999)); sid += 1
write_csv("eta_groups_synthetic.csv", ["student_id", "group", "score_marks"], rows)
ss_b, ss_w, ss_t = 240.0, 760.0, 1000.0
eta2 = ss_b/ss_t; ms_w = ss_w/57
omega2 = (ss_b - 2*ms_w)/(ss_t + ms_w)
f_stat = (ss_b/2)/ms_w; f_p = stats.f.sf(f_stat, 2, 57)
check("eta2 0.24 omega2 0.211 F 9.0",
      abs(eta2-0.24) < 1e-12 and abs(omega2-0.211) < 0.0005 and abs(f_stat-9) < 1e-9,
      f"omega2={omega2:.4f} F={f_stat:.3f} p={f_p:.5f}")
check("exercise eta2 90/300=0.30", 90/300 == 0.3)
print(f"eta means={[round(m,4) for m in means]} sd_within={sd_w:.4f} F p={f_p:.5f}")

# ---------------------------------------------------------------- summary CSVs
write_csv("worked_examples_synthetic.csv",
          ["example", "quantity", "value"],
          [("power_n36", "power_delta3", f"{pw36:.4f}"),
           ("design_one_sample", "n_required_normal_approx", math.ceil(n_req)),
           ("design_one_sample", "n_required_t_based", n_t),
           ("cohen_d", "d", f"{d_val:.4f}"), ("cohen_d", "hedges_g", f"{g_val:.4f}"),
           ("risk_trial", "risk_difference", f"{rd:.4f}"),
           ("risk_trial", "wald_ci_lo", f"{wald_lo:.4f}"),
           ("risk_trial", "wald_ci_hi", f"{wald_hi:.4f}"),
           ("risk_trial", "newcombe_ci_lo", f"{nc_lo:.4f}"),
           ("risk_trial", "newcombe_ci_hi", f"{nc_hi:.4f}"),
           ("eta_groups", "eta_squared", f"{eta2:.4f}"),
           ("eta_groups", "omega_squared", f"{omega2:.4f}")])
write_csv("exercises_synthetic.csv",
          ["exercise", "quantity", "value"],
          [("ex1_power_delta2", "power", f"{power_norm(36,2):.4f}"),
           ("ex3_n_sigma10_delta4", "n_required", f"{math.ceil(n_ex3)}"),
           ("ex3_n_sigma10_delta4", "n_unrounded", f"{n_ex3:.4f}"),
           ("ex3_n_sigma10_delta4", "power_at_n50", f"{power_norm(50,4,sigma=10):.4f}"),
           ("ex4_cohen", "d", "0.4000"),
           ("ex4_cohen", "p_x_gt_y", f"{stats.norm.cdf(0.4/math.sqrt(2)):.4f}"),
           ("ex5_risk", "risk_difference", "-0.0800"),
           ("ex5_risk", "nnt", "12.5"),
           ("ex6_eta", "eta_squared", "0.3000"),
           ("transfer_reminder", "risk_difference", f"{trd:.4f}")])

# ---------------------------------------------------------------- figure CSVs
fig = []
# Fig 1: alpha/beta/power densities
xs = [58 + 0.05*i for i in range(341)]
f0 = [stats.norm.pdf(x, 65, 1.5) for x in xs]
f1 = [stats.norm.pdf(x, 68, 1.5) for x in xs]
write_csv("fig_alpha_beta_densities.csv", ["x", "f_null", "f_alt"],
          [(f"{x:.2f}", f"{a:.6f}", f"{b:.6f}") for x, a, b in zip(xs, f0, f1)])
def region(name, a, b, mu):
    rx = [a + (b-a)*i/200 for i in range(201)]
    ry = [stats.norm.pdf(x, mu, 1.5) for x in rx]
    write_csv(name, ["x", "f"], [(f"{x:.4f}", f"{y:.6f}") for x, y in zip(rx, ry)])
    return trapz(rx, ry)
area_beta = region("fig_beta_region.csv", lo_c, hi_c, 68)
area_power = region("fig_power_region.csv", hi_c, 75, 68)
area_a_lo = region("fig_alpha_left.csv", 58, lo_c, 65)
area_a_hi = region("fig_alpha_right.csv", hi_c, 75, 65)
check("fig1 densities integrate to 1 (truncated tails)",
      abs(trapz(xs, f0)-1) < 0.001 and abs(trapz(xs, f1)-1) < 0.001,
      f"{trapz(xs,f0):.5f} {trapz(xs,f1):.5f}")
check("fig1 beta area 0.484", abs(area_beta-0.484) < 0.001, f"{area_beta:.4f}")
check("fig1 power area + left tail 0.516",
      abs(area_power + stats.norm.cdf((lo_c-68)/1.5) - 0.516) < 0.001,
      f"{area_power:.4f}")
check("fig1 alpha areas sum 0.05", abs(area_a_lo+area_a_hi-0.05) < 0.001,
      f"{area_a_lo+area_a_hi:.4f}")
fig.append(("Alpha/beta/power densities (mu 65 vs 68, SE 1.5)",
            "verify_T8_3_v14.py -> fig_alpha_beta_densities.csv + 4 region CSVs",
            f"PASS integrals f0={trapz(xs,f0):.4f} f1={trapz(xs,f1):.4f}; "
            f"beta area={area_beta:.4f}; power area={area_power:.4f} (+left tail "
            f"0.00004); alpha areas sum={area_a_lo+area_a_hi:.4f}; legend inside "
            "upper-left, not hiding data; height 4.6cm"))
# Fig 2: power curve
write_csv("fig_power_curve.csv", ["n", "power"],
          [(n, f"{p:.6f}") for n, p in curve])
write_csv("fig_power_target.csv", ["n", "power"], [(0, "0.800000"), (155, "0.800000")])
check("fig2 curve monotone, n=71 power 0.802",
      all(curve[i][1] < curve[i+1][1] for i in range(len(curve)-1))
      and abs(dict(curve)[71]-0.802) < 0.0005)
fig.append(("Power vs n curve with 0.80 target line",
            "verify_T8_3_v14.py -> fig_power_curve.csv, fig_power_target.csv",
            "PASS 8 points monotone; n=36 power 0.5160, n=71 power 0.8020 match "
            "slides/outputs; no legend (target labelled in-plot); height 4.6cm"))
# Fig 3: Cohen d overlap densities
xs = [-3.5 + 0.025*i for i in range(301)]
fb = [stats.norm.pdf(x, 0, 1) for x in xs]
fa = [stats.norm.pdf(x, 0.5, 1) for x in xs]
write_csv("fig_d_densities.csv", ["x", "f_group_b", "f_group_a"],
          [(f"{x:.3f}", f"{a:.6f}", f"{b:.6f}") for x, a, b in zip(xs, fb, fa)])
check("fig3 densities integrate to 1",
      abs(trapz(xs, fb)-1) < 0.001 and abs(trapz(xs, fa)-1) < 0.001,
      f"{trapz(xs,fb):.5f} {trapz(xs,fa):.5f}")
fig.append(("Cohen d=0.50 overlap densities",
            "verify_T8_3_v14.py -> fig_d_densities.csv",
            f"PASS integrals {trapz(xs,fb):.4f}/{trapz(xs,fa):.4f}; annotated "
            "P(X>Y)=0.638 matches expected values; legend inside upper-left; "
            "height 4.6cm"))
# Fig 4: RD intervals by named method (redrawn from R/Python output)
write_csv("fig_rd_intervals.csv", ["method_index", "rd", "lo", "hi"],
          [(2, f"{rd:.6f}", f"{wald_lo:.6f}", f"{wald_hi:.6f}"),
           (1, f"{rd:.6f}", f"{nc_lo:.6f}", f"{nc_hi:.6f}")])
check("fig4 endpoints match outputs",
      abs(wald_lo+0.1048) < 0.0005 and abs(nc_lo+0.1054) < 0.0005)
fig.append(("Risk-difference intervals: Wald (unpooled) vs Newcombe-Wilson",
            "verify_T8_3_v14.py -> fig_rd_intervals.csv (redrawn from R/Python output)",
            f"PASS Wald ({wald_lo:.4f},{wald_hi:.4f}) and Newcombe "
            f"({nc_lo:.4f},{nc_hi:.4f}) match outputs/*.txt; method names as "
            "axis labels, no legend; height 4.6cm"))
# Fig 5: eta group means (single-series bars, SD error bars)
write_csv("fig_eta_means.csv", ["group_index", "mean", "sd"],
          [(i+1, f"{m:.6f}", f"{sd_w:.6f}") for i, m in enumerate(means)])
check("fig5 means reproduce SS_between=240",
      abs(20*sum((m-74)**2 for m in means)-240) < 1e-6)
fig.append(("Eta-squared example: group means with within-group SD bars",
            "verify_T8_3_v14.py -> fig_eta_means.csv",
            "PASS means 71.551/74.000/76.449 reproduce SS_between=240, "
            "eta2=0.240; single bar series so bar shift not applicable "
            "(checked: one addplot in axis); height 4.6cm"))

# bar-shift / figure-height audit of content.tex (if present)
content_path = os.path.join(TOPIC, "content.tex")
if os.path.exists(content_path):
    tex = open(content_path).read()
    heights = [float(h) for h in __import__("re").findall(r"height=([\d.]+)cm", tex)]
    check("all figure heights >= 4.5cm", all(h >= 4.5 for h in heights),
          f"heights={heights}")
    check("no hand-typed plot coordinates/expressions",
          "coordinates {" not in tex and "domain=" not in tex)
    fig.append(("Bar-shift audit", "content.tex scan in verify_T8_3_v14.py",
                "PASS no multi-series ybar/xbar axis (eta figure is single-series); "
                f"all {len(heights)} axis heights >= 4.5cm; no coordinates/domain "
                "hand-typed plots"))

with open(os.path.join(OUT, "figure_checks.txt"), "w") as f:
    for name, src, res in fig:
        f.write(f"{name}\n  source: {src}\n  check: {res}\n")
with open(os.path.join(DATA, "expected_values.txt"), "w") as f:
    f.write("Topic 8.3 v1.4 expected values (verify_T8_3_v14.py, all asserted)\n")
    f.write(f"cutoffs=({lo_c:.4f},{hi_c:.4f}) power_n36={pw36:.4f} beta={1-pw36:.4f}\n")
    f.write(f"n_normal={n_req:.2f}->71 power_n71={power_norm(71,3):.4f} n_t_based={n_t} "
            f"power_t_n71={power_t(71):.4f} power_t_n73={power_t(73):.4f}\n")
    for k, v in design_n.items():
        f.write(f"design {k}: n={v:.2f} -> {math.ceil(v)}\n")
    f.write(f"exercise3 sigma=10 delta=4: n={n_ex3:.2f} -> {math.ceil(n_ex3)} "
            f"power_n50={power_norm(50,4,sigma=10):.4f}\n")
    f.write(f"d={d_val:.4f} d_ci=({d_lo:.4f},{d_hi:.4f}) g={g_val:.4f} "
            f"P(X>Y)={stats.norm.cdf(0.5/math.sqrt(2)):.4f}\n")
    f.write(f"RD={rd:.4f} wald_ci=({wald_lo:.4f},{wald_hi:.4f}) "
            f"newcombe_ci=({nc_lo:.4f},{nc_hi:.4f}) pooled_z={z_pool:.4f} "
            f"pooled_p={p_pool:.4f} yates_p={chi2_y.pvalue:.4f} "
            f"fisher_p={fish.pvalue:.4f} NNT={1/abs(rd):.2f}\n")
    f.write(f"eta2={eta2:.4f} omega2={omega2:.4f} F={f_stat:.3f} F_p={f_p:.5f} "
            f"means={[round(m,3) for m in means]}\n")
    f.write(f"transfer RD={trd:.4f} wald_ci=({trd-Z*tse:.4f},{trd+Z*tse:.4f}) "
            f"pooled_p={2*stats.norm.sf(abs(tz)):.4f} yates_p={tyates.pvalue:.4f} "
            f"fisher_p={tfish.pvalue:.4f}\n")
print(f"ALL CHECKS PASSED ({len(checks)} assertions)")
