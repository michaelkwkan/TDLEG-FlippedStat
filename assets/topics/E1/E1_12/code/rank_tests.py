# Rank tests: signed-rank, Mann-Whitney, Kruskal-Wallis (scipy)
import itertools
import pandas as pd
from scipy import stats

g = pd.read_csv("data/paired_gains_synthetic.csv")
t = pd.read_csv("data/tutorial_scores_synthetic.csv")
f = pd.read_csv("data/faculty_satisfaction_synthetic.csv")
print("rows:", len(g), len(t), len(f), "missing:",
      int(g.isna().sum().sum() + t.isna().sum().sum()
          + f.isna().sum().sum()))
gain = g["gain"].to_numpy(dtype=float)
r = stats.rankdata(abs(gain))
print(f"signed-rank W+ = {r[gain > 0].sum():.0f} "
      f"W- = {r[gain < 0].sum():.0f}")
print("signed-rank exact p =",
      f"{stats.wilcoxon(gain, method='exact').pvalue:.4f}",
      " approx p =",
      f"{stats.wilcoxon(gain, method='approx').pvalue:.4f}")
A = t.loc[t.group == "A", "score"].to_numpy(dtype=float)
B = t.loc[t.group == "B", "score"].to_numpy(dtype=float)
print("ties across A/B:", int(sum(a in B for a in A)),
      "values of A also in B")
mw = stats.mannwhitneyu(A, B, method="asymptotic")
print(f"Mann-Whitney U_A = {mw.statistic:.0f}, "
      f"asymptotic p = {mw.pvalue:.4f}")
trap = stats.mannwhitneyu(A, B, method="exact")
print(f"scipy 'exact' p = {trap.pvalue:.4f} "
      "(assumes no ties: do not quote)")
rk = stats.rankdata(list(A) + list(B)); obs = rk[:10].sum()
ext = sum(1 for idx in itertools.combinations(range(20), 10)
          if abs(rk[list(idx)].sum() - 105) >= abs(obs - 105))
print(f"permutation p (ties respected) = {ext/184756:.4f}")
groups = [f.loc[f.faculty == k, "satisfaction"]
          for k in ["F1", "F2", "F3"]]
kw = stats.kruskal(*groups)
print(f"Kruskal-Wallis H = {kw.statistic:.2f}, df = 2, "
      f"p = {kw.pvalue:.4f}")
import sys; print("Python", sys.version.split()[0])
