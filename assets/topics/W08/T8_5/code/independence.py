# AI-generated code, checked by running. Run from the T8_5 folder.
import platform
import numpy as np
import pandas as pd
import scipy
from scipy.stats import chi2_contingency

d = pd.read_csv("data/study_mode_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
tab = d[["pass", "fail"]].to_numpy()
print("total n:", int(tab.sum())); print(tab)
chi2, p, dof, exp = chi2_contingency(tab, correction=False)
print(f"X2 = {chi2:.4f}, df = {dof}, p = {p:.4f}")
print("expected counts:\n", np.round(exp, 2))
print("Cramer's V (from uncorrected X2):", round(np.sqrt(chi2 / tab.sum()), 4))
# 2x2 transport table: correction=True (Yates) is the DEFAULT.
t2 = np.array([[68, 32], [44, 56]])
for corr in (True, False):
    c, pp, _, _ = chi2_contingency(t2, correction=corr)
    print(f"transport correction={corr}: X2 = {c:.4f}, p = {pp:.6f}")
print("Python", platform.python_version(), "| scipy", scipy.__version__)
