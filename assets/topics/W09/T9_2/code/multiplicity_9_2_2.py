# AI-generated code, checked by running. No randomness: no seed needed.
# Holm by hand: a teaching choice, cross-checked against R p.adjust.
import pandas as pd
from scipy import stats
d = pd.read_csv("data/recovery_counts_synthetic.csv")
print("rows:", len(d), "patients:", d.n.sum(),
      "missing cells:", int(d.isna().sum().sum()))
tabs = {"young": (45,50,160,200), "old": (120,200,25,50),
        "crude": (165,250,185,250)}  # new rec/n, standard rec/n
def wald(v):  # two-proportion z, unpooled (Wald) SE
    p1, p2 = v[0]/v[1], v[2]/v[3]
    se = (p1*(1-p1)/v[1] + p2*(1-p2)/v[3]) ** 0.5
    z = (p1 - p2) / se
    return p1 - p2, se, z, 2 * stats.norm.sf(abs(z))
p = {}
for name, v in tabs.items():
    diff, se, z, pv = wald(v); p[name] = pv
    print(name, "diff", round(diff,4), "SE", round(se,4),
          "z", round(z,3), "p", round(pv,4))
print("Bonferroni", {k: round(min(1, 3*v), 4) for k, v in p.items()})
order = sorted(p, key=p.get); holm, run = {}, 0.0
for rank, k in enumerate(order):
    run = max(run, (3 - rank) * p[k]); holm[k] = min(1.0, run)
print("Holm (by hand)", {k: round(holm[k], 4) for k in p})
young = [[45, 5], [160, 40]]
print("young Fisher exact p", round(stats.fisher_exact(young)[1], 4),
      "sample OR", round(stats.fisher_exact(young)[0], 3))
print("young chi2 default correction=True (Yates) p",
      round(stats.chi2_contingency(young)[1], 4))
print("young chi2 correction=False (pooled score) p",
      round(stats.chi2_contingency(young, correction=False)[1], 4))
print("min p", round(min(p.values()), 4),
      "Bonferroni bound", round(3*min(p.values()), 4),
      "independence benchmark", round(1-(1-min(p.values()))**3, 4))
