# AI-generated code, checked by running (Python 3.12.3).
import sys, math
import pandas as pd
from scipy import stats
def holm(p):
    order = sorted(range(len(p)), key=lambda i: p[i]); out = [0]*len(p); run = 0
    for rank, i in enumerate(order):
        run = max(run, (len(p)-rank)*p[i]); out[i] = min(1.0, run)
    return out
print("Python", sys.version.split()[0])
d = pd.read_csv("data/trial_synthetic.csv")
print("rows", len(d), "unique ids", d.participant_id.nunique(),
      "missing", int(d.isna().sum().sum()))
print(d.arm.value_counts().sort_index().to_string())
means, sds, n = [5.2, 7.1, 7.8], [4.0, 4.2, 4.5], 40
grand = sum(means) / 3
ssb = sum(n * (m - grand) ** 2 for m in means)
ssw = sum((n - 1) * s * s for s in sds)
f = (ssb / 2) / (ssw / 117)
print(f"SSB={ssb:.1f} SSW={ssw:.2f} F(2,117)={f:.3f} "
      f"p={stats.f.sf(f, 2, 117):.4f}")
tab = [[18, 22], [26, 14], [29, 11]]
chi2, p, dof, exp = stats.chi2_contingency(tab, correction=False)
print(f"chi2(2)={chi2:.3f} p={p:.4f} min expected={exp.min():.2f}")
score_p = [0.041594, 0.007822, 0.474161]
print("Holm score p:",
      [f"{x:.4f}" for x in holm(score_p)])
resp_p = [0.066457, 0.009274, 0.467834]  # unpooled Wald z, named
print("Holm responder p:",
      [f"{x:.4f}" for x in holm(resp_p)])
both = holm(score_p + resp_p)
print(f"one family of six, smallest Holm p: {min(both):.4f}")
print("paired test refused: no participant appears in two arms")
