# AI-generated code, checked by running. Topic 8.3.5 eta-squared.
# Run from this topic folder: python3 code/eta_squared.py
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| pandas", pd.__version__,
      "| numpy", np.__version__, "| scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/eta_groups_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                       # n/missing first
print("missing scores (coded -999):", int((d["score_marks"] == -999).sum()))
d = d[d["score_marks"] != -999]
groups = [d.loc[d["group"] == g, "score_marks"] for g in "ABC"]
print("analysed n per group:", [len(g) for g in groups])
for name, v in zip("ABC", groups):  # pandas std: ddof=1, like R
    print(f"group {name}: mean = {v.mean():.3f}  SD = {v.std():.3f}")
grand = d["score_marks"].mean()
ss_b = sum(len(v) * (v.mean() - grand) ** 2 for v in groups)
ss_w = sum(((v - v.mean()) ** 2).sum() for v in groups)
print(f"SS_between = {ss_b:.1f}  SS_within = {ss_w:.1f}  "
      f"SS_total = {ss_b+ss_w:.1f}")
eta2 = ss_b / (ss_b + ss_w)                          # ordinary eta-squared
ms_w = ss_w / 57
print(f"eta-squared = {eta2:.4f}  "
      f"omega-squared = {(ss_b - 2*ms_w)/(ss_b + ss_w + ms_w):.4f}")
f_stat, f_p = stats.f_oneway(*groups)  # gives F and p only, no eta-squared
print(f"F test: F(2,57) = {f_stat:.3f}  p = {f_p:.5f}")
