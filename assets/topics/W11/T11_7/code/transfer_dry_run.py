# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python3 code/transfer_dry_run.py
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/transfer_library_synthetic.csv")
print("rows:", len(d), "cols:", d.shape[1])
print("missing reading_score/baseline/library_hours:", d.isna().sum().tolist())
rep = d.library_hours.notna()
print("complete cases:", int(rep.sum()),
      "non-reporters:", int((~rep).sum()))
print("mean baseline rep/non:",
      round(d.baseline[rep].mean(), 2), round(d.baseline[~rep].mean(), 2))
print("mean reading_score rep/non:",
      round(d.reading_score[rep].mean(), 2), round(d.reading_score[~rep].mean(), 2))
print("sd baseline pandas (ddof=1):", round(d.baseline.std(), 4),
      "numpy (ddof=0):", round(np.std(d.baseline), 4))
dc = d.dropna()  # explicit: statsmodels OLS refuses NaN rows
fit = sm.OLS(dc.reading_score, sm.add_constant(dc[["library_hours", "baseline"]])).fit()
fit0 = sm.OLS(dc.reading_score, sm.add_constant(dc[["library_hours"]])).fit()
print("n in primary fit:", int(fit.nobs))
print("library_hours slope:", round(fit.params["library_hours"], 4),
      "SE:", round(fit.bse["library_hours"], 4))
ci = fit.conf_int().loc["library_hours"]
print("95% CI library_hours:", round(ci[0], 4), round(ci[1], 4),
      "R2:", round(fit.rsquared, 4))
print("residual SD:", round(np.sqrt(fit.mse_resid), 4),
      "max hat:", round(fit.get_influence().hat_matrix_diag.max(), 4))
print("AIC primary/library-only:", round(fit.aic, 2),
      round(fit0.aic, 2), "delta:", round(fit0.aic - fit.aic, 2))
base = sm.OLS(dc.library_hours, sm.add_constant(dc[["baseline"]])).fit()
pred = base.params["const"] + base.params["baseline"] * d.baseline
for delta in (-1, -0.5, 0, 0.5, 1):
    h = d.library_hours.copy()
    h[~rep] = np.maximum(pred[~rep] + delta, 0)
    X = sm.add_constant(pd.DataFrame({"h": h, "baseline": d.baseline}))
    print(f"delta {delta:+.1f} slope",
          round(sm.OLS(d.reading_score, X).fit().params["h"], 4))
