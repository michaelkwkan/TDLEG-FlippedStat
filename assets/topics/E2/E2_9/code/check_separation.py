# AI-generated code, checked by running:
# Python 3.12.3, pandas 2.1.4, statsmodels 0.15.0,
# scipy 1.11.4.
# Run from the topic folder:
#   python3 code/check_separation.py
import importlib.util
import math
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

s = pd.read_csv("data/scholarship_synthetic.csv")
print("scholarship rows:", len(s), " offers:",
      int(s["offer"].sum()))
print("missing:", int(s.isna().sum().sum()))
print(pd.crosstab(s["score"] >= 70, s["offer"]).to_string())

X = sm.add_constant(s[["score"]].astype(float))
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    fit = sm.Logit(s["offer"], X).fit(disp=0, maxiter=100)
print("warnings, word for word:")
for w in caught:
    print(" -", str(w.message))
tab = pd.DataFrame({"coef": fit.params, "se": fit.bse,
                    "z": fit.tvalues,
                    "Wald p": fit.pvalues})
print(tab.round(3).to_string())
print("Wald p above is untrustworthy: separation.")
mu = np.asarray(fit.predict(X))
print(f"fitted probabilities {mu.min():.2g} to "
      f"{mu.max():.6f}")
x = (s["score"].values - 70) / 10.0
y = s["offer"].values
for slope in (1, 2, 4, 8, 16):
    m = 1.0 / (1.0 + np.exp(-slope * x))
    ll = float(np.sum(y * np.log(m)
                      + (1 - y) * np.log(1 - m)))
    print(f"slope {slope:2d} per 10 pts: logLik {ll:.2f}")
print("logLik still rising: no finite MLE.")
print("Firth package firthlogist installed:",
      importlib.util.find_spec("firthlogist") is not None)

p = pd.read_csv("data/programme_synthetic.csv")
print("programme rows:", len(p), " students:",
      int((p["pass"] + p["fail"]).sum()))
tabm = p[["pass", "fail"]].values
print(tabm)
expected = np.outer(tabm.sum(1), tabm.sum(0)) / tabm.sum()
print(f"smallest expected count {expected.min():.2f}")
x2, p_x2, df, _ = stats.chi2_contingency(
    tabm, correction=False)
print(f"Pearson X2 (no Yates) {x2:.2f} on {df} df, "
      f"p = {p_x2:.3f}")
try:
    print("Fisher exact (4x2) p =",
          stats.fisher_exact(tabm).pvalue)
except ValueError:
    print("Fisher exact 4x2: scipy fisher_exact is",
          "2x2 only here")

cd = np.array([[7, 3], [2, 8]])
or_cd = (7 * 8) / (3 * 2)
se = math.sqrt(1/7 + 1/3 + 1/2 + 1/8)
print(f"C vs D odds ratio {or_cd:.2f}")
print(f"Wald 95% CI ({math.exp(math.log(or_cd)-1.96*se):.2f},"
      f" {math.exp(math.log(or_cd)+1.96*se):.1f}), "
      f"Wald p = {2*stats.norm.sf(abs(math.log(or_cd)/se)):.3f}")
fish = stats.fisher_exact(cd)
print(f"Fisher exact p = {fish.pvalue:.3f} "
      f"(exact CI needs R fisher.test here)")
x2y, p_y, _, _ = stats.chi2_contingency(cd)  # Yates default
x2n, p_n, _, _ = stats.chi2_contingency(
    cd, correction=False)
print(f"C vs D X2 Yates (default) {x2y:.2f} p = {p_y:.3f};"
      f" no Yates {x2n:.2f} p = {p_n:.3f}")

tab2 = np.array([[46, 54], [38, 42], [9, 11]])
x2b, p_b, dfb, _ = stats.chi2_contingency(
    tab2, correction=False)
print(f"collapsed C+D: Pearson X2 {x2b:.2f} on {dfb} df, "
      f"p = {p_b:.3f}")
