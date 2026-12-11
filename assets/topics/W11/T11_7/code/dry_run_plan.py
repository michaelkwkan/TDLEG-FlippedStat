# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python3 code/dry_run_plan.py
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/capstone_synthetic.csv")
print("rows:", len(d), "cols:", d.shape[1])
print("missing score/prior/hours:", d.isna().sum().tolist())
rep = d.hours.notna()
print("complete cases:", int(rep.sum()),
      "non-reporters:", int((~rep).sum()))
print("mean prior rep/non:",
      round(d.prior[rep].mean(), 2), round(d.prior[~rep].mean(), 2))
print("mean score rep/non:",
      round(d.score[rep].mean(), 2), round(d.score[~rep].mean(), 2))
print("sd prior pandas (ddof=1):", round(d.prior.std(), 4),
      "numpy (ddof=0):", round(np.std(d.prior), 4))
dc = d.dropna()  # explicit: statsmodels OLS refuses NaN rows
fit = sm.OLS(dc.score, sm.add_constant(dc[["hours", "prior"]])).fit()
fit0 = sm.OLS(dc.score, sm.add_constant(dc[["hours"]])).fit()
print("n in primary fit:", int(fit.nobs))
print("hours slope:", round(fit.params["hours"], 4),
      "SE:", round(fit.bse["hours"], 4))
ci = fit.conf_int().loc["hours"]
print("95% CI hours:", round(ci[0], 4), round(ci[1], 4),
      "R2:", round(fit.rsquared, 4))
print("residual SD:", round(np.sqrt(fit.mse_resid), 4),
      "max hat:", round(fit.get_influence().hat_matrix_diag.max(), 4))
print("AIC primary/hours-only:", round(fit.aic, 2),
      round(fit0.aic, 2), "delta:", round(fit0.aic - fit.aic, 2))
base = sm.OLS(dc.hours, sm.add_constant(dc[["prior"]])).fit()
pred = base.params["const"] + base.params["prior"] * d.prior
for delta in (-1, -0.5, 0, 0.5, 1):
    h = d.hours.copy()
    h[~rep] = np.maximum(pred[~rep] + delta, 0)
    X = sm.add_constant(pd.DataFrame({"h": h, "prior": d.prior}))
    print(f"delta {delta:+.1f} slope",
          round(sm.OLS(d.score, X).fit().params["h"], 4))
