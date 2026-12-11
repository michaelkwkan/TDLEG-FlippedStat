# Difference of proportions: AI-generated, checked by running.
import platform
import numpy as np, pandas as pd, scipy, statsmodels
from scipy.stats import chi2_contingency
from statsmodels.stats.proportion import (
    confint_proportions_2indep, proportions_ztest)
print("Python", platform.python_version(), "| scipy",
      scipy.__version__, "| pandas", pd.__version__,
      "| numpy", np.__version__,
      "| statsmodels", statsmodels.__version__)
d = pd.read_csv("data/completion_counts_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()), "total n:",
      int(d["total"].sum()))
print(d.to_string(index=False))
x, n = d["completed"].to_numpy(), d["total"].to_numpy()
p = x / n; diff = p[0] - p[1]
se_unpooled = np.sqrt(np.sum(p * (1 - p) / n))
print(f"p1 = {p[0]:.4f} p2 = {p[1]:.4f} diff = {diff:.4f}")
print(f"Unpooled Wald SE = {se_unpooled:.6f} 95% CI = "
      f"({diff-1.96*se_unpooled:.6f}, "
      f"{diff+1.96*se_unpooled:.6f})")
# statsmodels z-test pools the SE under H0 by default.
z, pz = proportions_ztest(x, n)
print(f"Pooled z-test (statsmodels default): z = {z:.4f} "
      f"p = {pz:.4f}")
# Default CI method is Newcombe, not Wald: name it.
for method in ["wald", "newcombe"]:
    lo, hi = confint_proportions_2indep(
        x[0], n[0], x[1], n[1], method=method)
    print(f"statsmodels {method} 95% CI = ({lo:.6f}, {hi:.6f})")
table = d[["completed", "not_completed"]].to_numpy()
for corr in [True, False]:  # scipy default: Yates on (2x2)
    x2, pc, _, _ = chi2_contingency(table, correction=corr)
    print(f"chi2_contingency correction={corr}: "
          f"X2 = {x2:.4f} p = {pc:.4f}")
