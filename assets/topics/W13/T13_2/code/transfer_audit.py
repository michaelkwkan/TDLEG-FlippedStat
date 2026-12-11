# AI-generated code, checked by running (Python 3.12.3, pandas,
# numpy, scipy). Run from the topic folder:
# python3 code/transfer_audit.py
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/transfer_workshop_synthetic.csv")
print("rows read:", len(d))
d["outcome"] = d.outcome_score.replace(-9, np.nan)
for g in ["yes", "no"]:
    s = d[d.workshop == g]
    print("workshop", g, ": in file", len(s),
          "missing", int(s.outcome.isna().sum()),
          "analysed", int(s.outcome.notna().sum()))
    print("  mean", round(s.outcome.mean(), 4),
          "sd pandas (ddof=1)", round(s.outcome.std(), 4),
          "sd numpy (ddof=0)", round(np.nanstd(s.outcome), 4),
          "prior mean", round(s.prior_score.mean(), 4))
a = d[d.workshop == "yes"].outcome.dropna()
b = d[d.workshop == "no"].outcome.dropna()
welch = stats.ttest_ind(a, b, equal_var=False)
print("Welch t:", round(welch.statistic, 4),
      "df:", round(welch.df, 4), "two-sided p:", round(welch.pvalue, 4))
dd = d.dropna(subset=["outcome"]).copy()
dd["ws_yes"] = (dd.workshop == "yes").astype(float)
dd["prior_c"] = dd.prior_score - dd.prior_score.mean()
X = np.column_stack([np.ones(len(dd)), dd.ws_yes, dd.prior_c])
beta, *_ = np.linalg.lstsq(X, dd.outcome, rcond=None)
resid = dd.outcome - X @ beta
s2 = resid @ resid / (len(dd) - 3)
se = np.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
print("ANCOVA adjusted difference (yes - no):", round(beta[1], 4),
      "SE:", round(se, 4),
      "p:", round(2 * stats.t.sf(abs(beta[1] / se), len(dd) - 3), 4))
