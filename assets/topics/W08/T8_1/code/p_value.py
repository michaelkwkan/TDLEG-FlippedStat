# AI-generated code, checked by running. Topic 8.1.4 p-value.
# Run from this topic folder: python3 code/p_value.py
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
x = d["score_points"]; n = len(x); mu0, alpha = 65, 0.05
z = (x.mean() - mu0) / (x.std() / np.sqrt(n))
print(f"z = {z:.4f}  alpha = {alpha:.2f} (pre-specified, two-sided)")
print(f"p two-sided (normal) = {2 * stats.norm.sf(z):.4f}")
# Default alternative="two-sided"; default nan_policy="propagate".
tt = stats.ttest_1samp(x, mu0)
print(f"t statistic = {tt.statistic:.4f}  df = {n - 1}")
print(f"p two-sided (t, df=35) = {tt.pvalue:.4f}")
lo, hi = stats.t.interval(0.95, n - 1, loc=x.mean(), scale=x.std() / np.sqrt(n))
print(f"95% t CI: ({lo:.2f}, {hi:.2f})")
print("decision at alpha:",
      "reject H0" if tt.pvalue <= alpha else "fail to reject H0")
