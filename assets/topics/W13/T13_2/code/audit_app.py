# AI-generated code, checked by running (Python 3.12.3, pandas,
# numpy, scipy). Run from the topic folder:
# python3 code/audit_app.py
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/app_lab_synthetic.csv")
print("rows read:", len(d))
# -99 means "not recorded"; pandas does NOT know this by default.
d["outcome"] = d.outcome_score.replace(-99, np.nan)
for g in ["yes", "no"]:
    s = d[d.app_use == g]
    print("app", g, ": in file", len(s),
          "missing", int(s.outcome.isna().sum()),
          "analysed", int(s.outcome.notna().sum()))
    print("  mean", round(s.outcome.mean(), 4),
          "sd pandas (ddof=1)", round(s.outcome.std(), 4),
          "sd numpy (ddof=0)", round(np.nanstd(s.outcome), 4),
          "prior mean", round(s.prior_score.mean(), 4))
    print("  naive mean keeping -99:", round(s.outcome_score.mean(), 4))
a = d[d.app_use == "yes"].outcome.dropna()
b = d[d.app_use == "no"].outcome.dropna()
# scipy default equal_var=True is the pooled test; ask for Welch.
welch = stats.ttest_ind(a, b, equal_var=False)
pooled = stats.ttest_ind(a, b)  # default, shown only to compare
print("Welch t:", round(welch.statistic, 4),
      "df:", round(welch.df, 4), "two-sided p:", round(welch.pvalue, 4))
print("pooled (scipy default) t:", round(pooled.statistic, 4),
      "df:", round(pooled.df, 4), "p:", round(pooled.pvalue, 4))
print("difference (yes - no) marks:", round(a.mean() - b.mean(), 4))
dd = d.dropna(subset=["outcome"]).copy()
dd["app_yes"] = (dd.app_use == "yes").astype(float)
dd["prior_c"] = dd.prior_score - dd.prior_score.mean()
X = np.column_stack([np.ones(len(dd)), dd.app_yes, dd.prior_c])
beta, *_ = np.linalg.lstsq(X, dd.outcome, rcond=None)
resid = dd.outcome - X @ beta
s2 = resid @ resid / (len(dd) - 3)
se = np.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
print("ANCOVA adjusted difference (yes - no):", round(beta[1], 4),
      "SE:", round(se, 4),
      "p:", round(2 * stats.t.sf(abs(beta[1] / se), len(dd) - 3), 4))
