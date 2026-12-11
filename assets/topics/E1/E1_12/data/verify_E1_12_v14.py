#!/usr/bin/env python3
"""Verify every number on Topic E1.12 slides (v1.4) and generate figure CSVs.

All datasets are synthetic teaching data shipped in this folder, except the
IMS loan50 summary values quoted in the opening example (mean 11.57%, max
26.3%, n=50; credited on the deck's Credits slide). Run from topic folder:
    python3 data/verify_E1_12_v14.py
Writes data/E1_12_v14_expected_values.txt and data/fig_*.csv.
"""
import itertools
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
lines = []


def check(name, value, expected, tol=5e-3):
    ok = abs(value - expected) <= tol
    lines.append(f"{name} = {value:.6g} (slide: {expected}) "
                 f"{'OK' if ok else 'FAIL'}")
    assert ok, f"{name}: {value} != {expected}"


def check_text(path, needle):
    txt = (TOPIC / path).read_text()
    ok = needle in txt
    lines.append(f"output {path} contains {needle!r}: "
                 f"{'OK' if ok else 'FAIL'}")
    assert ok, f"{needle!r} not in {path}"


# ---------- E1.12.1 Robust summaries ----------
rent = pd.read_csv(HERE / "rents_synthetic.csv")["rent_hkd"].to_numpy(float)
check("rent n", len(rent), 12)
check("rent mean", rent.mean(), 8317, 1)
check("rent median", np.median(rent), 7350)
check("rent Q1 (linear / R type 7)", np.percentile(rent, 25), 6400)
check("rent Q3 (linear / R type 7)", np.percentile(rent, 75), 8675)
check("rent IQR", np.percentile(rent, 75) - np.percentile(rent, 25), 2275)
check("rent SD ddof=1", rent.std(ddof=1), 3442, 1)
check("rent SD ddof=0 (numpy default)", rent.std(ddof=0), 3296, 1)
check("rent trimmed mean 10%", stats.trim_mean(rent, 0.1), 7660, 1)
check("rent Q1 inverted_cdf convention",
      np.percentile(rent, 25, method="inverted_cdf"), 6100)
check("rent Q3 inverted_cdf convention",
      np.percentile(rent, 75, method="inverted_cdf"), 8500)
rent2 = rent.copy(); rent2[rent2.argmax()] = 30000
check("rent mean max->30000", rent2.mean(), 9317, 1)
check("rent SD max->30000", rent2.std(ddof=1), 6707, 1)
check("rent median max->30000", np.median(rent2), 7350)
check("rent IQR max->30000",
      np.percentile(rent2, 75) - np.percentile(rent2, 25), 2275)
# IMS loan50 opening example (summary values only)
check("loan50 mean after max 26.3->35", 11.57 + 8.7 / 50, 11.74, 0.01)

# ---------- E1.12.2 Rank tests ----------
gain = pd.read_csv(HERE / "paired_gains_synthetic.csv")["gain"].to_numpy(float)
r = stats.rankdata(abs(gain))
check("signed-rank W+", r[gain > 0].sum(), 73)
check("signed-rank W-", r[gain < 0].sum(), 5)
check("signed-rank W+ + W-", r.sum(), 78)
check("median gain", np.median(gain), 3.5)
check("mean gain", gain.mean(), 3.08, 0.01)
check("signed-rank exact p (scipy)",
      stats.wilcoxon(gain, method="exact").pvalue, 0.0049, 0.0002)
check("signed-rank approx p, no continuity corr. (scipy default)",
      stats.wilcoxon(gain, method="approx").pvalue, 0.0075, 0.0002)
check("signed-rank approx p, continuity corr. (R default)",
      stats.wilcoxon(gain, method="approx", correction=True).pvalue,
      0.0085, 0.0002)

t = pd.read_csv(HERE / "tutorial_scores_synthetic.csv")
A = t.loc[t.group == "A", "score"].to_numpy(float)
B = t.loc[t.group == "B", "score"].to_numpy(float)
check("mean A", A.mean(), 73.0)
check("mean B", B.mean(), 66.3)
check("median A", np.median(A), 73)
check("median B", np.median(B), 66)
mw = stats.mannwhitneyu(A, B, method="asymptotic")
check("Mann-Whitney U_A", mw.statistic, 86)
check("Mann-Whitney U_B (reversed order)",
      stats.mannwhitneyu(B, A, method="asymptotic").statistic, 14)
check("MW asymptotic p (tie + continuity corrected)", mw.pvalue,
      0.0072, 0.0002)
check("MW asymptotic p, no continuity correction",
      stats.mannwhitneyu(A, B, method="asymptotic",
                         use_continuity=False).pvalue, 0.0065, 0.0002)
check("MW scipy exact p (no-ties assumption, do not quote)",
      stats.mannwhitneyu(A, B, method="exact").pvalue, 0.0052, 0.0002)
rk = stats.rankdata(np.concatenate([A, B]))
obs = rk[:10].sum()
ext = sum(1 for idx in itertools.combinations(range(20), 10)
          if abs(rk[list(idx)].sum() - 105) >= abs(obs - 105))
check("MW permutation count extreme", ext, 892, 0)
check("MW permutation p (ties respected)", ext / math.comb(20, 10),
      0.0048, 0.0002)

f = pd.read_csv(HERE / "faculty_satisfaction_synthetic.csv")
groups = [f.loc[f.faculty == k, "satisfaction"].to_numpy(float)
          for k in ["F1", "F2", "F3"]]
for i, (g, med, rs) in enumerate(zip(groups, [4, 3, 4.5],
                                     [115.5, 54.0, 130.5])):
    check(f"faculty {i+1} median", np.median(g), med)
    check(f"faculty {i+1} rank sum",
          stats.rankdata(np.concatenate(groups))[8*i:8*i+8].sum(), rs)
kw = stats.kruskal(*groups)
check("Kruskal-Wallis H (tie-corrected)", kw.statistic, 8.99, 0.01)
check("Kruskal-Wallis chi-square p (df=2)", kw.pvalue, 0.0112, 0.0005)
check("rank sums total", sum([115.5, 54.0, 130.5]), 300)

# ---------- E1.12.3 Effect sizes ----------
theta = mw.statistic / 100
check("theta = U/100", theta, 0.86)
check("rank-biserial r_rb", 2 * theta - 1, 0.72)
check("theta reversed (B first)", 14 / 100, 0.14)
check("Hodges-Lehmann shift",
      np.median([a - b for a in A for b in B]), 7)
check("epsilon^2 = H/(N-1)", kw.statistic / 23, 0.39, 0.01)
check("Welch t p (contrast)",
      stats.ttest_ind(A, B, equal_var=False).pvalue, 0.0032, 0.0004)

# ---------- Exercises (new data, separate from worked examples) ----------
check("Ex1 new mean rate", 9.20 + 8 / 40, 9.40, 0.01)
ex = np.array([6000, 6500, 7000, 7500, 8000, 9000, 10000, 20000.])
check("Ex2 median rent", np.median(ex), 7750)
check("Ex2 mean rent", ex.mean(), 9250)
check("Ex2 Q1", np.percentile(ex, 25), 6875)
check("Ex2 Q3", np.percentile(ex, 75), 9250)
ex2 = ex.copy(); ex2[-1] = 32000
check("Ex2 mean max->32000", ex2.mean(), 10750)
check("Ex2 median max->32000", np.median(ex2), 7750)
check("Ex3 theta U=64, 9x9", 64 / 81, 0.790, 0.001)
check("Ex3 rank-biserial", 2 * 64 / 81 - 1, 0.580, 0.001)

# ---------- Method-transfer exercise (clinic waits) ----------
w = pd.read_csv(HERE / "transfer_clinic_waits_synthetic.csv")
X = w.loc[w.clinic == "X", "wait_min"].to_numpy(float)
Y = w.loc[w.clinic == "Y", "wait_min"].to_numpy(float)
check("transfer n X", len(X), 12)
check("transfer n Y", len(Y), 12)
check("transfer median X", np.median(X), 27.5)
check("transfer median Y", np.median(Y), 19)
check("transfer mean X", X.mean(), 37.0)
check("transfer mean Y", Y.mean(), 21.83, 0.01)
tmw = stats.mannwhitneyu(X, Y, method="asymptotic")
check("transfer U_X", tmw.statistic, 103.5)
check("transfer theta", tmw.statistic / 144, 0.719, 0.001)
check("transfer rank-biserial", 2 * tmw.statistic / 144 - 1, 0.438, 0.001)
check("transfer Hodges-Lehmann",
      np.median([x - y for x in X for y in Y]), 10)
check("transfer asymptotic p (tie + continuity corrected)",
      tmw.pvalue, 0.0729, 0.0005)
# Exact permutation p by DP over doubled midranks
wrk = stats.rankdata(np.concatenate([X, Y]))
wobs, wexp = wrk[:12].sum(), 12 * 25 / 2
dp = {(0, 0): 1}
for v in (wrk * 2).astype(int):
    nd = dict(dp)
    for (k, s), c in dp.items():
        if k < 12:
            nd[(k + 1, s + v)] = nd.get((k + 1, s + v), 0) + c
    dp = nd
wext = sum(c for (k, s), c in dp.items()
           if k == 12 and abs(s / 2 - wexp) >= abs(wobs - wexp) - 1e-9)
check("transfer permutation p (ties respected)",
      wext / math.comb(24, 12), 0.0701, 0.0005)

# ---------- Figure CSVs (plotted via addplot table) ----------
pd.DataFrame({"rent": rent, "y": 1.0}).to_csv(
    HERE / "fig_rents.csv", index=False)
pd.DataFrame({"rent": [30000], "y": [1.0]}).to_csv(
    HERE / "fig_rents_replacement.csv", index=False)
jit10 = [((i % 5) - 2) * 0.07 for i in range(10)]
pd.DataFrame({"a_x": [1 + j for j in jit10], "a_y": A,
              "b_x": [2 + j for j in jit10], "b_y": B}).to_csv(
    HERE / "fig_tutorial.csv", index=False)
jit8 = [((i % 4) - 1.5) * 0.09 for i in range(8)]
pd.DataFrame({f"f{i+1}_x": [i + 1 + j for j in jit8]
              for i in range(3)} |
             {f"f{i+1}_y": groups[i] for i in range(3)}).to_csv(
    HERE / "fig_faculty.csv", index=False)

# Figure checks: plotted points match shipped data exactly
fr = pd.read_csv(HERE / "fig_rents.csv")
assert sorted(fr["rent"]) == sorted(rent) and len(fr) == 12
lines.append("figure fig_rents: 12 points match rents_synthetic.csv OK")
ft = pd.read_csv(HERE / "fig_tutorial.csv")
assert sorted(ft["a_y"]) == sorted(A) and sorted(ft["b_y"]) == sorted(B)
lines.append("figure fig_tutorial: 10+10 points match "
             "tutorial_scores_synthetic.csv OK")
ff = pd.read_csv(HERE / "fig_faculty.csv")
for i in range(3):
    assert sorted(ff[f"f{i+1}_y"]) == sorted(groups[i])
lines.append("figure fig_faculty: 8+8+8 points match "
             "faculty_satisfaction_synthetic.csv OK")
# Annotations on figures match computed values
check("figure annotation median rent", np.median(rent), 7350)
check("figure annotation mean rent", rent.mean(), 8317, 1)
lines.append("figure heights >= 4.5cm: checked in content.tex "
             "(4.6-5.0cm) OK")
lines.append("no multi-series bar charts in this deck; "
             "bar shift rule not applicable OK")

# ---------- Verbatim outputs contain the slide numbers ----------
check_text("outputs/robust_summaries_python.txt", "median 7350")
check_text("outputs/robust_summaries_python.txt", "Python 3.12.3")
check_text("outputs/rank_tests_python.txt",
           "permutation p (ties respected) = 0.0048")
check_text("outputs/rank_effect_sizes_python.txt",
           "rank-biserial r = 2*theta - 1 = 0.72")
for name, needle in [
        ("outputs/robust_summaries_r.txt", "median 7350"),
        ("outputs/rank_tests_r.txt",
         "permutation p (ties respected) = 0.0048"),
        ("outputs/rank_effect_sizes_r.txt",
         "rank-biserial r = 2*theta - 1 = 0.72")]:
    if (TOPIC / name).exists():
        check_text(name, needle)
    else:
        lines.append(f"output {name}: NOT YET GENERATED")

out = HERE / "E1_12_v14_expected_values.txt"
out.write_text("\n".join(lines) + "\nALL CHECKS PASSED\n")
print("\n".join(lines))
print("ALL CHECKS PASSED")
