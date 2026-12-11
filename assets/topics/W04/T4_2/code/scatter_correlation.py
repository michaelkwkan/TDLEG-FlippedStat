# AI-generated code, checked by running. Synthetic data only.
# Run from the topic folder: python3 code/scatter_correlation.py
import platform
import numpy as np
import pandas as pd
print("Python", platform.python_version(),
      "numpy", np.__version__, "pandas", pd.__version__)
d = pd.read_csv("data/study_hours_synthetic.csv")
print("rows", len(d), "missing hours", d.study_hours.isna().sum(),
      "missing score", d.score.isna().sum())
print("groups", d.group.value_counts().sort_index().to_dict())
h, s = d.study_hours, d.score
print(f"means hours {h.mean():.2f} score {s.mean():.2f}")
print(f"sd ddof=1 hours {h.std(ddof=1):.4f} score {s.std(ddof=1):.4f}")
print(f"sd ddof=0 hours {h.std(ddof=0):.4f} score {s.std(ddof=0):.4f}")
print("quartiles hours (linear)", np.quantile(h, [.25, .5, .75]))
print("quartiles score (linear)", np.quantile(s, [.25, .5, .75]))
print(f"Pearson r pooled {h.corr(s):.4f}  r^2 {h.corr(s)**2:.4f}")
print(f"Spearman rho pooled {h.corr(s, method='spearman'):.4f}")
for g, sub in d.groupby("group"):
    print(f"group {g} n {len(sub)} mean hours {sub.study_hours.mean():.2f} "
          f"mean score {sub.score.mean():.2f} "
          f"r {sub.study_hours.corr(sub.score):.4f}")
print("quadrants ++ -- +- -+ :",
      int(((h > h.mean()) & (s > s.mean())).sum()),
      int(((h < h.mean()) & (s < s.mean())).sum()),
      int(((h > h.mean()) & (s < s.mean())).sum()),
      int(((h < h.mean()) & (s > s.mean())).sum()))
keep = ~(((h == 1.2) & (s == 43)) | ((h == 7.2) & (s == 85)))
print(f"r without both extreme points {h[keep].corr(s[keep]):.4f} "
      f"(n {keep.sum()})")
x = np.arange(0, 10.5, 0.5); y = 25 - (x - 5) ** 2
print(f"parabola n {len(x)} Pearson r {np.corrcoef(x, y)[0,1]:.4f} "
      f"Spearman {pd.Series(x).corr(pd.Series(y), method='spearman'):.4f}")
u = np.arange(1, 11)
print(f"y=x^2, x=1..10 Pearson r {np.corrcoef(u, u**2)[0,1]:.4f} "
      f"Spearman {pd.Series(u).corr(pd.Series(u**2), method='spearman'):.4f}")
# No randomness, so no seed is needed.
