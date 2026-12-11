# AI-generated code, checked by running. Topic 2.6 proportions and MOE.
# Run from this topic folder: python3 code/proportion_moe.py
import platform
import numpy as np, pandas as pd
from statsmodels.stats.proportion import proportion_confint
print("Python", platform.python_version())
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/commute_synthetic.csv")     # synthetic teaching data
print("rows in file:", len(d))                    # print n/missing first
print("missing long_commute (-99):", int((d["long_commute"] == -99).sum()))
y = d.loc[d["long_commute"] != -99, "long_commute"]  # drop -99 code
n, x = len(y), int(y.sum())                       # valid n; successes
print("valid n:", n, "successes:", x, "failures:", n - x)
phat = y.mean()                                   # pandas mean of 0/1
se = np.sqrt(phat * (1 - phat) / n)               # plug-in (Wald) SE
moe = 1.96 * se                                   # approx. 95% Wald MOE
print(f"p-hat: {phat:.4f}  SE: {se:.4f}  Wald MOE: {moe:.4f}")
print(f"Wald (normal approx.) 95% CI: ({phat-moe:.4f}, {phat+moe:.4f})")
print("success-failure check (>=10 each):", x >= 10 and (n - x) >= 10)
# statsmodels default method='normal' is the Wald interval:
lo, hi = proportion_confint(x, n)
print(f"proportion_confint default (normal/Wald): ({lo:.4f}, {hi:.4f})")
lo, hi = proportion_confint(x, n, method="wilson")
print(f"proportion_confint method='wilson': ({lo:.4f}, {hi:.4f})")
lo, hi = proportion_confint(x, n, method="beta")  # Clopper-Pearson exact
print(f"proportion_confint method='beta' (exact): ({lo:.4f}, {hi:.4f})")
print(f"worst-case approx. bound 0.98/sqrt(n): {0.98/np.sqrt(n):.4f}")
