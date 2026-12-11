#!/usr/bin/env python3
"""Generate Topic 8.7 synthetic datasets + figure CSVs; assert every slide number.
Run from topic folder: python3 data/verify_T8_7_v14.py
Writes data/*.csv, data/T8_7_v14_expected_values.txt, outputs/figure_checks.txt.
"""
import csv, math, os, platform
import numpy as np, scipy
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
checks = []
def chk(name, cond, detail=""):
    checks.append(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")
    assert cond, f"{name} {detail}"
def close(a, b, tol=5e-4): return abs(a - b) <= tol
def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# ---------- main Part B dataset: paired commute times (synthetic, seed 3) ----------
rng = np.random.default_rng(3); n = 26
usual = np.round(rng.normal(44, 6, n), 1)
new = np.round(usual + np.round(rng.normal(-2.6, 3.4, n), 1), 1)
diff = new - usual
write_csv("commute_paired_synthetic.csv",
          ["commuter_id", "usual_minutes", "new_route_minutes"],
          [[i + 1, f"{usual[i]:.1f}", f"{new[i]:.1f}"] for i in range(n)])
# read back
rows = list(csv.DictReader(open(os.path.join(HERE, "commute_paired_synthetic.csv"))))
u = np.array([float(r["usual_minutes"]) for r in rows])
v = np.array([float(r["new_route_minutes"]) for r in rows]); d = v - u
chk("commute read-back n", len(rows) == 26)
paired = stats.ttest_rel(v, u); pci = paired.confidence_interval()
welch = stats.ttest_ind(v, u, equal_var=False); wci = welch.confidence_interval()
pooled = stats.ttest_ind(v, u)  # scipy default equal_var=True
se_paired = d.std(ddof=1) / math.sqrt(n)
se_welch = math.sqrt(u.var(ddof=1)/n + v.var(ddof=1)/n)
chk("paired mean diff", close(d.mean(), -2.4923), f"{d.mean():.4f}")
chk("paired t/p", close(paired.statistic, -3.6129) and close(paired.pvalue, 0.0013),
    f"t={paired.statistic:.4f} p={paired.pvalue:.4f}")
chk("paired CI", close(pci.low, -3.9131) and close(pci.high, -1.0716),
    f"({pci.low:.4f},{pci.high:.4f})")
chk("welch wrong p", close(welch.pvalue, 0.2465), f"p={welch.pvalue:.4f} df={welch.df:.2f}")
chk("pooled default p", close(pooled.pvalue, 0.2463) and pooled.df == 50,
    f"p={pooled.pvalue:.4f} df={pooled.df:.0f}")
chk("correlation", close(np.corrcoef(u, v)[0, 1], 0.9083), f"{np.corrcoef(u,v)[0,1]:.4f}")
chk("SE ratio wrong/correct > 3", se_welch / se_paired > 3,
    f"{se_paired:.4f} vs {se_welch:.4f} ratio {se_welch/se_paired:.2f}")
faster, slower = int((d < 0).sum()), int((d > 0).sum())
sign_p = stats.binomtest(faster, faster + slower, 0.5).pvalue
chk("sign counts", (faster, slower) == (20, 6) and close(sign_p, 0.0094),
    f"{faster}/{slower} sign p={sign_p:.4f}")
one_sided = stats.ttest_rel(v, u, alternative="less").pvalue
chk("one-sided p is half", close(one_sided, paired.pvalue / 2, 1e-9), f"{one_sided:.4f}")
shapiro = stats.shapiro(d)
chk("shapiro differences", close(shapiro.pvalue, 0.5410), f"p={shapiro.pvalue:.4f}")
chk("diff range", close(d.min(), -12.2, 1e-9) and close(d.max(), 4.0, 1e-9),
    f"[{d.min():.1f},{d.max():.1f}] median {np.median(d):.1f}")

# ---------- transfer dataset: independent binary completion (synthetic) ----------
# Online 38/60 completed; In-person 47/60 completed. Expanded rows.
trows = ([["Online", 1]] * 38 + [["Online", 0]] * 22 +
         [["In-person", 1]] * 47 + [["In-person", 0]] * 13)
write_csv("tutorial_completion_synthetic.csv", ["format", "completed"],
          [[f, c] for f, c in trows])
tab = np.array([[38, 22], [47, 13]])
yates = stats.chi2_contingency(tab, correction=True)   # R + scipy default for 2x2
noyates = stats.chi2_contingency(tab, correction=False)
p_on, p_in = 38/60, 47/60; rd = p_in - p_on
se_rd = math.sqrt(p_on*(1-p_on)/60 + p_in*(1-p_in)/60)
chk("transfer Yates", close(yates.statistic, 2.5815) and close(yates.pvalue, 0.1081),
    f"X2={yates.statistic:.4f} p={yates.pvalue:.4f}")
chk("transfer no Yates", close(noyates.statistic, 3.2672) and close(noyates.pvalue, 0.0707),
    f"X2={noyates.statistic:.4f} p={noyates.pvalue:.4f}")
chk("transfer expected", np.allclose(yates.expected_freq, [[42.5, 17.5]]*2))
chk("transfer RD Wald CI", close(rd, 0.15, 1e-9) and
    close(rd - 1.959964*se_rd, -0.0104) and close(rd + 1.959964*se_rd, 0.3104),
    f"RD={rd:.4f} CI=({rd-1.959964*se_rd:.4f},{rd+1.959964*se_rd:.4f})")
pooled_z = rd / math.sqrt((85/120)*(35/120)*(2/60))
chk("transfer pooled z = sqrt(no-Yates X2)", close(pooled_z**2, noyates.statistic, 1e-9),
    f"z={pooled_z:.4f}")

# ---------- worked-example summaries shipped as CSV ----------
write_csv("workshop_summary_synthetic.csv",
          ["scenario", "n", "mean_before", "mean_after", "sd_each", "correlation"],
          [["workshop", 25, 70, 73, 10, 0.8]])
s_d = math.sqrt(10**2 + 10**2 - 2*0.8*10*10); se_d = s_d/5; t_d = 3/se_d
p_d = 2*stats.t.sf(abs(t_d), 24)
se_ind = math.sqrt(100/25 + 100/25); t_ind = 3/se_ind
# Welch df with equal n, equal sd = 48
p_ind = 2*stats.t.sf(abs(t_ind), 48)
chk("workshop sD/SE/t/p", close(s_d, 6.3246) and close(se_d, 1.2649) and
    close(t_d, 2.3717) and close(p_d, 0.0261), f"sD={s_d:.4f} SE={se_d:.4f} t={t_d:.4f} p={p_d:.4f}")
chk("workshop wrong independent", close(se_ind, 2.8284) and close(t_ind, 1.0607) and
    close(p_ind, 0.2942), f"SE={se_ind:.4f} t={t_ind:.4f} p={p_ind:.4f}")

write_csv("passfail_summary_synthetic.csv",
          ["format", "pass", "fail"], [["A", 30, 30], ["B", 45, 15]])
pp = 75/120; se0 = math.sqrt(pp*(1-pp)*(2/60)); z = 0.25/se0
se_wald = math.sqrt(0.75*0.25/60 + 0.5*0.5/60)
chk("passfail pooled", close(se0, 0.0884) and close(z, 2.8284) and close(z*z, 8.0, 1e-9)
    and close(2*stats.norm.sf(z), 0.0047), f"SE0={se0:.4f} z={z:.4f} p={2*stats.norm.sf(z):.4f}")
chk("passfail Wald CI", close(se_wald, 0.0854) and close(0.25-1.96*se_wald, 0.0826)
    and close(0.25+1.96*se_wald, 0.4174) and close(0.25/se_wald, 2.9277),
    f"SE={se_wald:.4f} CI=({0.25-1.96*se_wald:.4f},{0.25+1.96*se_wald:.4f}) z={0.25/se_wald:.4f}")

write_csv("seedlings_summary_synthetic.csv",
          ["plots", "mean_diff_cm", "sd_diff_cm"], [[16, 2.4, 3.2]])
t_seed = 2.4/(3.2/4); p_seed = 2*stats.t.sf(t_seed, 15)
chk("seedlings", close(t_seed, 3.0, 1e-9) and close(p_seed, 0.0089),
    f"t={t_seed:.4f} p={p_seed:.4f}")

chk("family-wise 20 tests", close(1-0.95**20, 0.6415), f"{1-0.95**20:.4f}")
chk("ANOVA quoted F p", close(stats.f.sf(6.63, 2, 21), 0.0056),
    f"F(2,21)=6.63 p={stats.f.sf(6.63,2,21):.4f} (Topic 8.6 value)")
t_ex = 1.8/(4/math.sqrt(20)); p_ex = 2*stats.t.sf(t_ex, 19)
chk("exercise 1", close(t_ex, 2.0125) and close(p_ex, 0.0586),
    f"t={t_ex:.4f} p={p_ex:.4f}")
write_csv("exercise_summaries.csv", ["exercise", "n", "mean", "sd"],
          [["blood_pressure_fall", 20, 1.8, 4.0]])

# ---------- figure CSVs ----------
write_csv("fig_se_compare.csv", ["x", "se", "label"],
          [[1, f"{se_d:.4f}", "paired"], [2, f"{se_ind:.4f}", "independent"]])
write_csv("fig_se_paired.csv", ["x", "se"], [[1, f"{se_d:.4f}"]])
write_csv("fig_se_independent.csv", ["x", "se"], [[2, f"{se_ind:.4f}"]])
chk("fig SE bars", close(se_d, 1.2649) and close(se_ind, 2.8284))
write_csv("fig_commute_scatter.csv", ["usual", "new"],
          [[f"{u[i]:.1f}", f"{v[i]:.1f}"] for i in range(n)])
lo, hi = 24, 66  # Stage 6 F6-02: all 26 points inside axes
write_csv("fig_identity.csv", ["x", "y"], [[lo, lo], [hi, hi]])
chk("fig scatter points match data", len(rows) == 26 and
    close(float(rows[0]["usual_minutes"]), u[0], 1e-9))
write_csv("fig_commute_differences.csv", ["rank", "diff"],
          [[i+1, f"{x:.1f}"] for i, x in enumerate(sorted(d))])
chk("fig differences sum", close(float(np.sum(sorted(d))), float(d.sum()), 1e-9),
    f"sum={d.sum():.1f} mean={d.mean():.4f}")

expected = f"""Topic 8.7 v1.4 expected values (Python {platform.python_version()}, scipy {scipy.__version__})
commute paired: n=26 usual mean {u.mean():.4f} new mean {v.mean():.4f} cor {np.corrcoef(u,v)[0,1]:.4f}
mean diff {d.mean():.4f} sd diff {d.std(ddof=1):.4f} SE {se_paired:.4f} median diff {np.median(d):.4f}
paired t {paired.statistic:.4f} df 25 p {paired.pvalue:.4f} 95% CI ({pci.low:.4f}, {pci.high:.4f})
Welch unpaired (WRONG) t {welch.statistic:.4f} df {welch.df:.2f} p {welch.pvalue:.4f} SE {se_welch:.4f} CI ({wci.low:.4f}, {wci.high:.4f})
pooled unpaired (scipy default, WRONG) t {pooled.statistic:.4f} df 50 p {pooled.pvalue:.4f}
faster {faster} slower {slower} sign-test p {sign_p:.4f}; one-sided paired p {one_sided:.4f}; Shapiro-Wilk diffs p {shapiro.pvalue:.4f}
transfer: Online 38/60={p_on:.4f} In-person 47/60={p_in:.4f} RD {rd:.4f} unpooled Wald 95% CI ({rd-1.959964*se_rd:.4f}, {rd+1.959964*se_rd:.4f})
transfer chi2 Yates X2 {yates.statistic:.4f} p {yates.pvalue:.4f}; no Yates X2 {noyates.statistic:.4f} p {noyates.pvalue:.4f}; pooled z {pooled_z:.4f}; expected 42.5/17.5
workshop: sD {s_d:.4f} SE {se_d:.4f} t {t_d:.4f} df24 p {p_d:.4f}; wrong independent SE {se_ind:.4f} t {t_ind:.4f} p {p_ind:.4f}
passfail: pooled SE {se0:.4f} z {z:.4f} X2 8.0 p {2*stats.norm.sf(z):.4f}; Wald SE {se_wald:.4f} CI ({0.25-1.96*se_wald:.4f}, {0.25+1.96*se_wald:.4f})
seedlings t {t_seed:.4f} df15 p {p_seed:.4f}; family-wise 20 tests {1-0.95**20:.4f}; exercise1 t {t_ex:.4f} p {p_ex:.4f}
"""
open(os.path.join(HERE, "T8_7_v14_expected_values.txt"), "w").write(expected)
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w").write(
    "Topic 8.7 figure/data checks\n" + "\n".join(checks) +
    f"\n{len(checks)} checks, all PASS\n")
print(expected); print("\n".join(checks)); print(f"{len(checks)} checks PASS")
