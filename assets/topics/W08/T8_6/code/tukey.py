# Tukey HSD follow-up + Bonferroni comparison (statsmodels, scipy)
import platform
import numpy as np, pandas as pd, scipy, statsmodels
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
d = pd.read_csv("data/quiz_formats_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
print(pairwise_tukeyhsd(d["score"], d["format"], alpha=0.05))
# Bonferroni: pooled-SD t on 21 df, p multiplied by 3 (capped at 1)
msw = 228 / 21; se = np.sqrt(2 * msw / 8)
means = d.groupby("format")["score"].mean()
for a, b in [("B", "A"), ("C", "A"), ("C", "B")]:
    t = (means[a] - means[b]) / se
    p = 2 * stats.t.sf(abs(t), 21)
    print(f"{a}-{b}: diff={means[a]-means[b]:.1f} unadjusted p={p:.4f} "
          f"Bonferroni p={min(1, 3*p):.4f}")
print("Python", platform.python_version(), "scipy", scipy.__version__,
      "statsmodels", statsmodels.__version__)
