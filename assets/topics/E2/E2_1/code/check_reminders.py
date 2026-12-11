# AI-generated code, checked by running (pandas, numpy, scipy).
# Run from the topic folder. No randomness, so no seed is needed.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/reminder_trial_synthetic.csv")
print("rows:", len(d), "missing:", int((d.missed == -999).sum()))
tab = pd.crosstab(d.group, d.missed).reindex(["reminder", "control"]).reindex(columns=[1, 0]).to_numpy()  # event first
print("table [[missed, attended]]:", tab.tolist())
p = tab[:, 0] / tab.sum(axis=1)
print("risks reminder/control:", [f"{x:.4f}" for x in p])
rd = p[0] - p[1]; se = np.sqrt(np.sum(p * (1 - p) / tab.sum(axis=1)))
print("RD Wald unpooled 95% CI:", [f"{v:.4f}" for v in rd + np.array([-1, 1]) * 1.96 * se])
rr = p[0] / p[1]; orr = (tab[0,0] * tab[1,1]) / (tab[0,1] * tab[1,0])
print(f"RR: {rr:.4f}  sample OR: {orr:.4f}")
selog = np.sqrt(1/tab[0,0] - 1/200 + 1/tab[1,0] - 1/200)
print("RR Wald log 95% CI:", [f"{v:.4f}" for v in np.exp(np.log(rr) + np.array([-1,1])*1.96*selog)])
print("OR Wald log 95% CI:", [f"{v:.4f}" for v in np.exp(np.log(orr) + np.array([-1,1])*1.96*np.sqrt(np.sum(1/tab)))])
print(f"NNT: {1/abs(rd):.4f} -> report 13")
print(f"chisq Yates p: {stats.chi2_contingency(tab).pvalue:.4f}",
      f"no Yates p: {stats.chi2_contingency(tab, correction=False).pvalue:.4f}")
ft = stats.fisher_exact(tab)  # sample odds ratio
print(f"Fisher exact p: {ft.pvalue:.4f}  sample OR: {ft.statistic:.4f}")
