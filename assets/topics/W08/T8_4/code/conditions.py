# Conditions check: AI-generated code, checked by running (pandas, scipy).
import numpy as np, pandas as pd, scipy
from scipy import stats
print("scipy version:", scipy.__version__)
d = pd.read_csv("data/conditions_gains_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
g = d["gain_marks"].to_numpy(dtype=float)
print("gains:", ",".join(str(int(v)) for v in g))
print(f"n/mean/sd(ddof=1)/median: {len(g)} {g.mean():.4f} "
      f"{g.std(ddof=1):.4f} {np.median(g):.1f}")
w = stats.shapiro(g)  # Shapiro-Wilk normality check on differences
print(f"Shapiro-Wilk W = {w.statistic:.4f}, p = {w.pvalue:.4f}")
def show(name, x):
    se = x.std(ddof=1)/np.sqrt(len(x)); t = x.mean()/se
    print(f"{name} mean = {x.mean():.4f} t = {t:.4f} "
          f"df = {len(x)-1:.2f} p = {2*stats.t.sf(abs(t), len(x)-1):.4f}")
show("Paired t, all 12 gains:", g)
show("Sensitivity, without -15 (audit, not deletion):", g[g != -15])
print("median either way:", np.median(g), np.median(g[g != -15]))
