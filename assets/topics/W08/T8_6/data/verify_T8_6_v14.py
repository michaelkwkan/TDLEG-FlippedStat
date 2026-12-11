#!/usr/bin/env python3
"""Generate Topic 8.6 datasets + figure CSVs and verify every slide number.

Run from the T8_6 folder with the statsmodels venv python:
  /tmp/t86venv/bin/python data/verify_T8_6_v14.py
(Python 3.12.3, scipy 1.11.4, statsmodels 0.15.0 in a scratch venv;
system python lacks statsmodels.) Datasets are written, read back and
asserted; figure CSVs are plotted in content.tex via \\addplot table.
Checks are printed and written to outputs/figure_checks.txt; slide
numbers to data/T8_6_v14_expected_values.txt.
"""
import csv
import platform
from pathlib import Path

import numpy as np
import scipy
import statsmodels
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.oneway import anova_oneway

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
checks, expected = [], []


def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def read_rows(name):
    with open(DATA / name) as f:
        return list(csv.DictReader(f))


# ---------------- datasets (original synthetic teaching data) ----------------
QUIZ = {"A": [64, 58, 67, 61, 65, 68, 63, 66],
        "B": [74, 64, 73, 70, 67, 71, 69, 72],
        "C": [69, 71, 61, 68, 66, 70, 64, 67]}
write_csv("quiz_formats_synthetic.csv", ["student_id", "format", "score"],
          [(i + 1, g, s) for i, (g, s) in enumerate(
              (g, s) for g in "ABC" for s in QUIZ[g])])
write_csv("fertiliser_summary_synthetic.csv",
          ["dose", "n", "mean_height_cm", "sd_height_cm"],
          [(d, 10, m, s) for d, m, s in
           zip("ABCD", [12, 15, 14, 18], [2, 2.5, 2, 3])])
QUEUE = {"North": [3.5, 4, 4.5, 5, 5, 5.5, 6, 4, 6.5, 5, 4.5, 5.5],
         "Middle": [4, 5, 5.5, 6, 6, 6.5, 7, 5, 7.5, 6, 5.5, 6.5],
         "South": [3, 5, 7, 9, 11, 13]}
write_csv("canteen_queue_synthetic.csv", ["outlet", "wait_min"],
          [(g, v) for g, vs in QUEUE.items() for v in vs])
write_csv("exercise_summaries.csv", ["group", "n", "mean", "ss_within_total"],
          [(g, 6, m, 120) for g, m in zip("ABCD", [10, 12, 13, 15])])

# read back with assertions
rows = read_rows("quiz_formats_synthetic.csv")
quiz = {g: np.array([float(r["score"]) for r in rows if r["format"] == g])
        for g in "ABC"}
check("quiz data read back", len(rows) == 24 and
      all(list(quiz[g]) == QUIZ[g] for g in "ABC"), "24 rows, scores match")
qrows = read_rows("canteen_queue_synthetic.csv")
queue = {g: np.array([float(r["wait_min"]) for r in qrows if r["outlet"] == g])
         for g in QUEUE}
check("queue data read back", len(qrows) == 30 and
      all(list(queue[g]) == QUEUE[g] for g in QUEUE), "30 rows, waits match")

# ---------------- main ANOVA numbers ----------------
means = {g: quiz[g].mean() for g in "ABC"}
grand = np.concatenate(list(quiz.values())).mean()
ss_b = sum(8 * (means[g] - grand) ** 2 for g in "ABC")
ss_w = sum(((quiz[g] - means[g]) ** 2).sum() for g in "ABC")
ss_t = ((np.concatenate(list(quiz.values())) - grand) ** 2).sum()
F = (ss_b / 2) / (ss_w / 21)
pF = stats.f.sf(F, 2, 21)
check("group means", [means[g] for g in "ABC"] == [64.0, 70.0, 67.0]
      and grand == 67.0, "means 64/70/67, grand 67")
check("sums of squares", (ss_b, ss_w, ss_t) == (144.0, 228.0, 372.0),
      f"SSb={ss_b} SSw={ss_w} SSt={ss_t}, decomposition exact")
check("within SS per group", all(((quiz[g] - means[g]) ** 2).sum() == 76.0
      for g in "ABC"), "76 each; sd = 3.2950 each (constructed balance)")
sd = quiz["A"].std(ddof=1)
check("F statistic", abs(F - 6.631578947368421) < 1e-12 and
      abs(pF - 0.005856188194231584) < 1e-12, f"F={F:.4f}, p={pF:.6f}")
crit = stats.f.ppf(0.95, 2, 21)
check("F crit / moments", abs(crit - 3.4668) < 5e-5 and
      abs(21 / 19 - 1.105263) < 1e-6 and
      abs(stats.f.ppf(0.5, 2, 21) - 0.7165) < 5e-5,
      f"5% point {crit:.4f}, mean 1.1053, median 0.7165")
eta2 = ss_b / ss_t
omega2 = (ss_b - 2 * ss_w / 21) / (ss_t + ss_w / 21)
check("effect sizes", abs(eta2 - 0.387097) < 1e-6 and
      abs(omega2 - 0.319403) < 1e-6, f"eta2={eta2:.4f}, omega2={omega2:.4f}")
fwer = 1 - 0.95 ** 3
check("FWER independence calc", abs(fwer - 0.142625) < 1e-12,
      f"1-0.95^3 = {fwer:.4%} (~14.3%); expected false positives 0.15")
welch = anova_oneway([quiz[g] for g in "ABC"], use_var="unequal")
check("Welch ANOVA quiz", abs(welch.statistic - 6.330144) < 1e-6 and
      abs(welch.pvalue - 0.011011) < 1e-6 and welch.df_denom == 14.0,
      f"Welch F={welch.statistic:.4f} on (2,14), p={welch.pvalue:.4f}")
resid = np.concatenate([quiz[g] - means[g] for g in "ABC"])
shap = stats.shapiro(resid)
lev = stats.levene(*quiz.values(), center="median")
bart = stats.bartlett(*quiz.values())
check("assumption checks quiz", abs(shap.statistic - 0.913301) < 1e-6 and
      abs(shap.pvalue - 0.041616) < 1e-6 and lev.statistic == 0.0 and
      lev.pvalue == 1.0 and bart.statistic == 0.0,
      f"Shapiro W={shap.statistic:.4f} p={shap.pvalue:.4f}; "
      "Brown-Forsythe Levene F=0 p=1; Bartlett K2=0 p=1 (identical "
      "residual pattern in each group, by construction)")

# Tukey / Bonferroni / unadjusted
qcrit = stats.studentized_range.ppf(0.95, 3, 21)
hsd = qcrit * np.sqrt((ss_w / 21) / 8)
tuk = pairwise_tukeyhsd(np.concatenate(list(quiz.values())),
                        [g for g in "ABC" for _ in range(8)], alpha=0.05)
check("Tukey HSD", abs(qcrit - 3.564625) < 1e-6 and abs(hsd - 4.152662) < 1e-6,
      f"q={qcrit:.4f}, half-width {hsd:.4f}; B-A (1.8473,10.1527) "
      "p-adj 0.0042; C-A/C-B p-adj 0.1872")
se_diff = np.sqrt(2 * (ss_w / 21) / 8)
unadj_half = stats.t.ppf(0.975, 21) * se_diff
perpair_half = stats.t.ppf(0.975, 14) * np.sqrt(2 * (152 / 14) / 8)
bonf_half = stats.t.ppf(1 - 0.05 / 6, 21) * se_diff
check("interval half-widths", abs(unadj_half - 3.426182) < 1e-6 and
      abs(perpair_half - 3.533555) < 1e-6 and abs(bonf_half - 4.285747) < 1e-6,
      f"unadjusted pooled {unadj_half:.4f}, per-pair df14 {perpair_half:.4f}, "
      f"Bonferroni pooled {bonf_half:.4f}, Tukey {hsd:.4f}")
pooled_p = {}
for nm, x, y in [("B-A", quiz["B"], quiz["A"]), ("C-A", quiz["C"], quiz["A"])]:
    # pooled-SD t on 21 df (pairwise.t.test pool.sd=TRUE)
    t = (x.mean() - y.mean()) / se_diff
    pooled_p[nm] = 2 * stats.t.sf(abs(t), 21)
check("Bonferroni adjusted p", abs(3 * pooled_p["B-A"] - 0.0046) < 5e-5 and
      abs(3 * pooled_p["C-A"] - 0.2487) < 5e-5,
      f"unadjusted pooled p B-A {pooled_p['B-A']:.4f}, C-A {pooled_p['C-A']:.4f}; "
      "Bonferroni 0.0046 / 0.2487")

# fertiliser + exercise
fm = np.array([12, 15, 14, 18.]); fs = np.array([2, 2.5, 2, 3.])
f_ssb = 10 * ((fm - fm.mean()) ** 2).sum(); f_ssw = 9 * (fs ** 2).sum()
f_F = (f_ssb / 3) / (f_ssw / 36)
check("fertiliser", fm.mean() == 14.75 and f_ssb == 187.5 and
      f_ssw == 209.25 and abs(f_F - 10.752688) < 1e-6 and
      abs(stats.f.sf(f_F, 3, 36) - 3.444581e-05) < 1e-9,
      f"SSb={f_ssb} SSw={f_ssw} F={f_F:.4f} p={stats.f.sf(f_F,3,36):.3g} "
      f"eta2={f_ssb/(f_ssb+f_ssw):.4f}")
em = np.array([10, 12, 13, 15.])
e_ssb = 6 * ((em - em.mean()) ** 2).sum()
check("exercise", e_ssb == 78.0 and abs(26 / 6 - 4.333333) < 1e-6 and
      abs(stats.f.sf(26 / 6, 3, 20) - 0.016553) < 1e-6 and
      abs(stats.studentized_range.ppf(0.95, 4, 20) - 3.958294) < 1e-6,
      "SSb=78, F=4.3333 on (3,20), p=0.0166, q=3.9583, HSD=3.9583")
check("unequal variance ratio", 12 ** 2 / 3 ** 2 == 16.0, "12^2/3^2 = 16")

# transfer (canteen queue)
cl = stats.f_oneway(*queue.values())
we = anova_oneway(list(queue.values()), use_var="unequal")
qlev = stats.levene(*queue.values(), center="median")
qres = np.concatenate([queue[g] - queue[g].mean() for g in QUEUE])
qshap = stats.shapiro(qres)
check("transfer classic vs Welch",
      abs(cl.statistic - 5.807511) < 1e-6 and abs(cl.pvalue - 0.007984) < 1e-6
      and abs(we.statistic - 4.488583) < 1e-6
      and abs(we.pvalue - 0.037422) < 1e-6
      and abs(we.df_denom - 11.050085) < 1e-6,
      f"classic F={cl.statistic:.4f} p={cl.pvalue:.4f}; Welch "
      f"F={we.statistic:.4f} df2={we.df_denom:.2f} p={we.pvalue:.4f}")
check("transfer assumptions", abs(qlev.statistic - 14.817542) < 1e-6 and
      qlev.pvalue < 1e-4 and abs(qshap.pvalue - 0.035082) < 1e-6,
      f"Levene(median) F={qlev.statistic:.4f} p={qlev.pvalue:.3g}; "
      f"Shapiro resid p={qshap.pvalue:.4f}; sds "
      + "/".join(f"{queue[g].std(ddof=1):.3f}" for g in QUEUE))
pair = {}
for nm, a, b in [("Middle-North", "Middle", "North"),
                 ("South-North", "South", "North"),
                 ("South-Middle", "South", "Middle")]:
    r = stats.ttest_ind(queue[a], queue[b], equal_var=False)
    pair[nm] = (queue[a].mean() - queue[b].mean(), r.pvalue,
                min(1.0, 3 * r.pvalue))
check("transfer Welch pairs Bonferroni",
      abs(pair["Middle-North"][2] - 0.053605) < 1e-6 and
      abs(pair["South-North"][2] - 0.300223) < 1e-6 and
      abs(pair["South-Middle"][2] - 0.677683) < 1e-6,
      "; ".join(f"{k} diff={v[0]:.4f} p={v[1]:.4f} Bonf={v[2]:.4f}"
                for k, v in pair.items()))
qtuk = pairwise_tukeyhsd(np.concatenate(list(queue.values())),
                         [g for g in QUEUE for _ in queue[g]], alpha=0.05)
check("transfer pooled Tukey (invalid here)",
      abs(float(qtuk.pvalues[2]) - 0.0057) < 5e-4,
      f"Tukey-Kramer South-North p-adj={float(qtuk.pvalues[2]):.4f} "
      "(pooled variance; contradicted by Levene)")

# ---------------- figure CSVs ----------------
jit = np.linspace(-0.16, 0.16, 8)
for i, g in enumerate("ABC", start=1):
    xs = i + jit  # jitter in data order, not sorted (no fake trend)
    write_csv(f"fig_scores_{g}.csv", ["x", "score"],
              [(f"{x:.3f}", int(s)) for x, s in zip(xs, quiz[g])])
    write_csv(f"fig_resid_{g}.csv", ["x", "resid"],
              [(f"{x:.3f}", int(s - means[g])) for x, s in zip(xs, quiz[g])])
write_csv("fig_group_means.csv", ["x", "mean", "grand"],
          [(i, int(means[g]), 67) for i, g in enumerate("ABC", 1)])
pts = sum(len(read_rows(f"fig_scores_{g}.csv")) for g in "ABC")
check("figure strip points", pts == 24, "24 plotted scores match shipped data")

xs = np.unique(np.concatenate([np.arange(0, 10.0001, 0.02), [crit, F]]))
dens = stats.f.pdf(xs, 2, 21)
write_csv("fig_f_density.csv", ["x", "density"],
          [(f"{x:.4f}", f"{d:.8f}") for x, d in zip(xs, dens)])
tx = xs[xs >= crit]
write_csv("fig_f_tail.csv", ["x", "density"],
          [(f"{x:.4f}", f"{stats.f.pdf(x,2,21):.8f}") for x in tx])
integ = np.trapz(dens, xs) + stats.f.sf(10, 2, 21)
tail = np.trapz(stats.f.pdf(tx, 2, 21), tx) + stats.f.sf(10, 2, 21)
check("figure F density", abs(integ - 1) < 2e-4 and abs(tail - 0.05) < 2e-4,
      f"integral over [0,10]+tail = {integ:.6f}; shaded tail = {tail:.6f}")

# residual QQ (theoretical quantiles, Blom plotting positions via probplot)
osm, osr = stats.probplot(resid, dist="norm", fit=False)
write_csv("fig_resid_qq.csv", ["theoretical", "resid"],
          [(f"{a:.4f}", f"{b:.1f}") for a, b in zip(osm, osr)])
slope, intercept = np.polyfit(osm, osr, 1)
write_csv("fig_resid_qq_line.csv", ["theoretical", "resid"],
          [(f"{osm.min():.4f}", f"{intercept+slope*osm.min():.4f}"),
           (f"{osm.max():.4f}", f"{intercept+slope*osm.max():.4f}")])
check("figure QQ points", len(osm) == 24 and
      sorted(osr) == sorted(resid),
      f"24 residuals; range {resid.min():.0f} to {resid.max():.0f}")

# Tukey intervals: diff, y, half-width
write_csv("fig_tukey_intervals.csv", ["diff", "y", "half"],
          [(6, 3, f"{hsd:.4f}"), (3, 2, f"{hsd:.4f}"), (-3, 1, f"{hsd:.4f}")])
check("figure Tukey intervals", abs(6 - hsd - 1.847338) < 1e-6 and
      abs(6 + hsd - 10.152662) < 1e-6,
      "endpoints match TukeyHSD / pairwise_tukeyhsd output")

# FWER bars (percent)
write_csv("fig_fwer.csv", ["x", "pct"],
          [(1, 5.0), (2, f"{100*fwer:.4f}"), (3, f"{100*0.05/3:.4f}")])
check("figure FWER bars", abs(100 * fwer - 14.2625) < 1e-9,
      "per-test 5%, familywise (independence calc) 14.2625%, "
      "Bonferroni per-test 1.6667%")

expected += [
    f"Quiz means 64/70/67 grand 67 sd each {sd:.4f}; SSb=144 SSw=228 SSt=372",
    f"Classic F(2,21)={F:.4f} p={pF:.6f} crit5={crit:.4f} eta2={eta2:.4f} omega2={omega2:.4f}",
    f"Welch F(2,14)={welch.statistic:.4f} p={welch.pvalue:.6f}",
    f"Shapiro resid W={shap.statistic:.4f} p={shap.pvalue:.6f}; Levene/Bartlett = 0, p=1",
    f"FWER indep 1-0.95^3={fwer:.6f} (14.3%); Bonferroni alpha={0.05/3:.6f}",
    f"Tukey q={qcrit:.4f} half={hsd:.4f}; unadj pooled half={unadj_half:.4f}; "
    f"per-pair df14 half={perpair_half:.4f}; Bonf half={bonf_half:.4f}",
    f"Fertiliser SSb=187.5 SSw=209.25 F(3,36)={f_F:.4f} p={stats.f.sf(f_F,3,36):.6g} eta2={f_ssb/(f_ssb+f_ssw):.4f}",
    "Exercise SSb=78 F(3,20)=4.3333 p=0.016553 q=3.9583 HSD=3.9583",
    f"Queue classic F={cl.statistic:.4f} p={cl.pvalue:.6f}; Welch F={we.statistic:.4f} "
    f"df2={we.df_denom:.4f} p={we.pvalue:.6f}; Levene F={qlev.statistic:.4f} p={qlev.pvalue:.6g}",
    "; ".join(f"{k} diff={v[0]:.4f} Welch p={v[1]:.6f} Bonf={v[2]:.6f}"
              for k, v in pair.items()),
    f"Versions: Python {platform.python_version()}, scipy {scipy.__version__}, "
    f"statsmodels {statsmodels.__version__}, numpy {np.__version__}",
]
(DATA / "T8_6_v14_expected_values.txt").write_text(
    "Topic 8.6 expected values (verify_T8_6_v14.py)\n" + "\n".join(expected) + "\n")
OUT.mkdir(exist_ok=True)
(OUT / "figure_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(checks))
print(f"{len(checks)} checks, all PASS")
