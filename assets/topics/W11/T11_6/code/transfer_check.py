# AI-generated code, checked by running
# Python 3.12.3, pandas 2.1.4, numpy 1.26.4, scipy 1.11.4,
# statsmodels 0.15.0
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

d = pd.read_csv("data/transfer_training_synthetic.csv")
rep = d["training_hours"].notna()
print("rows", len(d), "reporters", int(rep.sum()),
      "non-reporters", int((~rep).sum()))
print(d.groupby(rep)[["baseline", "productivity"]]
      .mean().round(2))
fit1 = smf.ols("productivity ~ training_hours",
               data=d[rep]).fit()
fit2 = smf.ols("productivity ~ training_hours + baseline",
               data=d[rep]).fit()
print("crude n", int(fit1.nobs), "slope",
      round(fit1.params["training_hours"], 2))
print("adjusted n", int(fit2.nobs), "slope",
      round(fit2.params["training_hours"], 2), "SE",
      round(fit2.bse["training_hours"], 2))
print("adjusted OLS t 95% CI",
      fit2.conf_int().loc["training_hours"]
      .round(2).tolist())
silent = smf.ols("productivity ~ training_hours + baseline",
                 data=d).fit()
print("no filter: nobs", int(silent.nobs),
      "(missing='drop' default)")
imp = smf.ols("training_hours ~ baseline",
              data=d[rep]).fit()
slopes = []
for delta in [-1, -0.5, 0, 0.5, 1]:
    h = d["training_hours"].copy()
    h[~rep] = np.clip(imp.predict(d[~rep]) + delta, 0, None)
    f = smf.ols("productivity ~ h + baseline",
                data=d.assign(h=h)).fit()
    slopes.append(round(f.params["h"], 2))
print("sensitivity slopes", slopes)
