# Rank effect sizes: theta, rank-biserial, Hodges-Lehmann (scipy)
import numpy as np
import pandas as pd
from scipy import stats

t = pd.read_csv("data/tutorial_scores_synthetic.csv")
f = pd.read_csv("data/faculty_satisfaction_synthetic.csv")
print("rows:", len(t), len(f), "missing:",
      int(t.isna().sum().sum() + f.isna().sum().sum()))
A = t.loc[t.group == "A", "score"].to_numpy(dtype=float)
B = t.loc[t.group == "B", "score"].to_numpy(dtype=float)
U = stats.mannwhitneyu(A, B, method="asymptotic").statistic
theta = U / (len(A) * len(B))
print(f"U_A = {U:.0f}  theta = U/100 = {theta:.2f}")
print(f"rank-biserial r = 2*theta - 1 = {2*theta-1:.2f}")
hl = np.median([a - b for a in A for b in B])
print(f"Hodges-Lehmann shift (median of A-B) = {hl:.0f}")
groups = [f.loc[f.faculty == k, "satisfaction"]
          for k in ["F1", "F2", "F3"]]
H = stats.kruskal(*groups).statistic
print(f"Kruskal-Wallis H = {H:.2f}  "
      f"epsilon^2 = H/(N-1) = {H/(len(f)-1):.2f}")
# Welch needs equal_var=False in scipy; for contrast only
welch = stats.ttest_ind(A, B, equal_var=False)
print(f"Welch t-test p (contrast) = {welch.pvalue:.4f}")
import sys; print("Python", sys.version.split()[0])
