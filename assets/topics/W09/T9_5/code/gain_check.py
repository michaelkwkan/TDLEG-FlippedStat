# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, scipy 1.11.4). Run from the topic folder.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/postcheck_gains_synthetic.csv")
print("starters:", len(d))
g = d.loc[d.gain_points != -999, "gain_points"]  # -999 = missing
print("completers:", len(g), "missing:", int((d.gain_points == -999).sum()))
print("attrition %:", round(100 * (d.gain_points == -999).mean(), 1))
print("mean gain:", f"{g.mean():.4f}")
print("sd gain (ddof=1):", f"{g.std(ddof=1):.4f}")   # pandas default ddof=1
print("sd gain (ddof=0):", f"{np.std(g, ddof=0):.4f}")  # numpy default ddof=0
print("quartiles (linear):", [f"{q:.4f}" for q in g.quantile([.25, .5, .75])])
se = g.std(ddof=1) / np.sqrt(len(g))
ci = stats.t.interval(0.95, len(g) - 1, loc=g.mean(), scale=se)
print("95% t CI:", [f"{v:.4f}" for v in ci])
tab = [[30, 20], [20, 30]]  # Item 6 table
r1 = stats.chi2_contingency(tab)                    # correction=True default
r2 = stats.chi2_contingency(tab, correction=False)  # no Yates correction
print(f"chisq default (Yates): X2 = {r1.statistic:.4f}  p = {r1.pvalue:.4f}")
print(f"chisq no Yates:        X2 = {r2.statistic:.4f}  p = {r2.pvalue:.4f}")
