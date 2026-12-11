import sys
import numpy as np
import pandas as pd
import statsmodels
import statsmodels.api as sm

d = pd.read_csv("data/transfer_ontime_synthetic.csv")
print("rows", len(d), "missing cells", int(d.isna().sum().sum()))
print(pd.crosstab(d["reminder"], d["ontime"]))
X = sm.add_constant(d[["planning", "reminder"]].astype(float))
fit = sm.Logit(d["ontime"], X).fit(disp=0)
tab = pd.DataFrame({"coef": fit.params, "se": fit.bse,
                    "z": fit.tvalues, "p": fit.pvalues})
print(tab.round(3).to_string())
print("AIC", round(fit.aic, 2))
wald = np.exp(pd.concat([fit.params.rename("OR"), fit.conf_int()],
                        axis=1))
print("Wald OR 95% CI (statsmodels conf_int)")
print(wald.round(3).to_string())
grid = pd.DataFrame({"const": 1.0, "planning": [1, 3, 5, 1, 3, 5],
                     "reminder": [0, 0, 0, 1, 1, 1]})
grid["p"] = fit.predict(grid).round(3)
print(grid[["planning", "reminder", "p"]].to_string(index=False))
print("Python", sys.version.split()[0], "statsmodels", statsmodels.__version__)
