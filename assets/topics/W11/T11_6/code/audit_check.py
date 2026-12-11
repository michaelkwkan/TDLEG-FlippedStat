# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, numpy 1.26.4, scipy 1.11.4,
# statsmodels 0.15.0
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

d = pd.read_csv("data/study_hours_audit_synthetic.csv")
rep = d["hours"].notna()
print("rows", len(d), "reporters", int(rep.sum()),
      "non-reporters", int((~rep).sum()))
print("missing per column:")
print(d.isna().sum())
print(d.groupby(rep)[["prior", "score"]].mean().round(2))
welch = stats.ttest_ind(d.loc[rep, "prior"],
                        d.loc[~rep, "prior"],
                        equal_var=False)  # Welch, unpooled
print("Welch prior t", round(welch.statistic, 2),
      "p", round(welch.pvalue, 4))
fit1 = smf.ols("score ~ hours", data=d[rep]).fit()
fit2 = smf.ols("score ~ hours + prior", data=d[rep]).fit()
for name, fit in [("crude", fit1), ("adjusted", fit2)]:
    print(name, "n", int(fit.nobs), "slope",
          round(fit.params["hours"], 2), "SE",
          round(fit.bse["hours"], 2),
          "R2", round(fit.rsquared, 3))
print("adjusted OLS t 95% CI",
      fit2.conf_int().loc["hours"].round(2).tolist())
silent = smf.ols("score ~ hours + prior", data=d).fit()
print("no filter: nobs", int(silent.nobs), "slope",
      round(silent.params["hours"], 2),
      "(missing='drop' default)")
imp = smf.ols("hours ~ prior", data=d[rep]).fit()
for delta in [-1, -0.5, 0, 0.5, 1]:
    h = d["hours"].copy()
    h[~rep] = np.clip(imp.predict(d[~rep]) + delta, 0, None)
    dd = d.assign(h=h)
    f = smf.ols("score ~ h + prior", data=dd).fit()
    print("delta", delta, "adjusted slope",
          round(f.params["h"], 2))
