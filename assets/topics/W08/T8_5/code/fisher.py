# AI-generated code, checked by running. Run from the T8_5 folder.
import platform
import numpy as np
import pandas as pd
import scipy
import statsmodels
from scipy.stats import chi2_contingency, fisher_exact
from statsmodels.stats.contingency_tables import Table2x2

d = pd.read_csv("data/pilot_trial_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
tab = d[["success", "failure"]].to_numpy()
print("total n:", int(tab.sum())); print(tab)
odds, p = fisher_exact(tab)  # two-sided; sample OR, no CI returned
print(f"Fisher exact: sample OR = {odds:.4f}, two-sided p = {p:.4f}")
t = Table2x2(tab)
print("statsmodels Table2x2 odds ratio:", round(t.oddsratio, 4))
print("Wald 95% CI for OR:", np.round(t.oddsratio_confint(), 3))
for corr in (True, False):
    c, pp, _, exp = chi2_contingency(tab, correction=corr)
    print(f"chi-square correction={corr}: X2 = {c:.4f}, p = {pp:.4f}")
print("expected counts:\n", exp)
print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| statsmodels", statsmodels.__version__)
