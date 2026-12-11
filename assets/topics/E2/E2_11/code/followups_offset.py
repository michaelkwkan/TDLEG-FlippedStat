import numpy as np, pandas as pd, statsmodels.api as sm
d = pd.read_csv("data/shuttle_synthetic.csv")
X = sm.add_constant(d[["rainy"]].astype(float))
no_off = sm.GLM(d["count"], X, family=sm.families.Poisson()).fit()
print("no offset: exp(coef) =",
      round(float(np.exp(no_off.params.iloc[1])), 4),
      "(raw count ratio, the trap)")
in_trips = sm.GLM(d["count"], X, family=sm.families.Poisson(),
                  offset=np.log(d["trips_k"] * 1000)).fit()
print("exposure in trips: intercept",
      round(float(in_trips.params.iloc[0]), 4),
      "rate ratio", round(float(np.exp(in_trips.params.iloc[1])), 4))
fit = sm.GLM(d["count"], X, family=sm.families.Poisson(),
             offset=np.log(d["trips_k"])).fit()
print("expected incidents in 200k trips: dry",
      round(200 * float(np.exp(fit.params.iloc[0])), 1), "rainy",
      round(200 * float(np.exp(fit.params.sum())), 1))
