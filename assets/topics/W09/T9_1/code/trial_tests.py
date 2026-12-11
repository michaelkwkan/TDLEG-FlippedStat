# AI-generated code, checked by running (Python 3.12.3).
import sys, itertools
import numpy as np, pandas as pd
from scipy import stats
import scipy
def holm(p):
    order = sorted(range(len(p)), key=lambda i: p[i]); out = [0]*len(p); run = 0
    for rank, i in enumerate(order):
        run = max(run, (len(p)-rank)*p[i]); out[i] = min(1.0, run)
    return out
print("Python", sys.version.split()[0], "scipy", scipy.__version__)
d = pd.read_csv("data/trial_synthetic.csv")
print("rows", len(d), "missing", int(d.isna().sum().sum()))
g = [d.loc[d.arm == a, "improvement"] for a in "ABC"]
print("n", [len(x) for x in g])
print("means", [round(x.mean(), 3) for x in g])
print("sds ddof=1", [round(x.std(ddof=1), 3) for x in g])
print("numpy std default ddof=0 would give",
      [round(float(np.std(x)), 3) for x in g])
f, p = stats.f_oneway(*g)
ssb = sum(len(x) * (x.mean() - d.improvement.mean()) ** 2 for x in g)
sst = float(((d.improvement - d.improvement.mean()) ** 2).sum())
print(f"ANOVA F(2,117)={f:.3f} p={p:.4f} eta2={ssb/sst:.4f}")
raw = []
for a, b in [("B", "A"), ("C", "A"), ("C", "B")]:
    x = d.loc[d.arm == a, "improvement"]; y = d.loc[d.arm == b, "improvement"]
    # equal_var=False gives Welch; scipy default True is pooled.
    raw.append(stats.ttest_ind(x, y, equal_var=False).pvalue)
print("Welch raw p B-A C-A C-B:", [f"{x:.4f}" for x in raw])
print("Holm p:", [f"{x:.4f}" for x in holm(raw)])
tab = pd.crosstab(d.arm, d.responder); print(tab.to_string())
chi2, p, dof, exp = stats.chi2_contingency(tab, correction=False)
print(f"chi2(2)={chi2:.3f} p={p:.4f} min expected={exp.min():.2f}")
print("Shapiro p by arm:", [f"{stats.shapiro(x).pvalue:.3f}" for x in g])
print(f"Levene (median centre) p={stats.levene(*g).pvalue:.3f}")
