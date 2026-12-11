# AI-generated code, checked by running. Topic 8.3.3 Cohen's d.
# Run from this topic folder: python3 code/cohen_d.py
import math, platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| pandas", pd.__version__,
      "| numpy", np.__version__, "| scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/cohen_d_scores_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                           # n/missing first
print("missing scores (coded -999):", int((d["score_marks"] == -999).sum()))
d.loc[d["score_marks"] == -999, "score_marks"] = np.nan
a = d.loc[d["group"] == "A", "score_marks"].dropna()
b = d.loc[d["group"] == "B", "score_marks"].dropna()
print("analysed n: A =", len(a), " B =", len(b))
print(f"means: A = {a.mean():.3f}  B = {b.mean():.3f}  "
      f"raw difference = {a.mean()-b.mean():.3f} marks")
# Defaults compared: pandas std uses ddof=1 (like R); numpy std defaults ddof=0.
print(f"SDs pandas (ddof=1): A = {a.std():.3f}  B = {b.std():.3f}; "
      f"numpy default (ddof=0): A = {np.std(a):.3f}")
sp = math.sqrt(((len(a)-1)*a.var() + (len(b)-1)*b.var()) / (len(a)+len(b)-2))
dval = (a.mean() - b.mean()) / sp                        # pooled SD standardiser
print(f"pooled SD = {sp:.3f}  Cohen d = {dval:.4f}")
df = len(a) + len(b) - 2
print(f"Hedges g = {dval * (1 - 3/(4*df - 1)):.4f} (small-sample correction)")
se_d = math.sqrt(80/1600 + dval**2/(2*df))               # normal-approx SE for d
z = stats.norm.ppf(0.975)
print(f"approx 95% CI for d (normal approx): ({dval-z*se_d:.4f}, {dval+z*se_d:.4f})")
print(f"P(random A beats random B) = {stats.norm.cdf(dval/math.sqrt(2)):.4f} "
      "if normal, equal SD")
