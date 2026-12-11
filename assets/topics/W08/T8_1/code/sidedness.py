# AI-generated code, checked by running. Topic 8.1.5 sidedness.
# Run from this topic folder: python3 code/sidedness.py
import platform
import numpy as np
import pandas as pd
import scipy
from scipy import stats
print("Python", platform.python_version(), "pandas", pd.__version__,
      "numpy", np.__version__, "scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/app_scores_synthetic.csv")  # synthetic data
print("rows in file:", len(d))                    # n/missing first
print("missing score_points:", int(d["score_points"].isna().sum()))
z = (d["score_points"].mean() - 65) / (d["score_points"].std() / 6)
print(f"z = {z:.4f}")
print(f"p two-sided = {2 * stats.norm.sf(z):.4f}")
print(f"p upper = {stats.norm.sf(z):.4f}")
print(f"p lower = {stats.norm.cdf(z):.4f}")
e = pd.read_csv("data/defect_items_synthetic.csv")
x, n = int(e["defect"].sum()), len(e)
print("defect rows:", n, "missing:", int(e["defect"].isna().sum()),
      "defects x =", x)
# binomtest default is two-sided; the ceiling needs "greater".
bt = stats.binomtest(x, n, 0.02, alternative="greater")
print(f"exact binomial p = {bt.pvalue:.4f}")
se0 = np.sqrt(0.02 * 0.98 / 400)
print(f"normal shortcut p = {stats.norm.sf((0.01 - 0.02) / se0):.4f}")
