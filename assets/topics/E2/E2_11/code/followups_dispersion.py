import numpy as np, pandas as pd, statsmodels.api as sm
from scipy.stats import poisson
d = pd.read_csv("data/stations_synthetic.csv")
small = d[d["count"] < d["count"].max()]
X = np.ones((len(small), 1))
fit = sm.GLM(small["count"], X, family=sm.families.Poisson(),
             offset=np.log(small["exposure"].astype(float))).fit()
print("without the count of 18: rows", len(small),
      "mean", round(float(small["count"].mean()), 4),
      "Pearson X2", round(float(fit.pearson_chi2), 4),
      "phi", round(float(fit.pearson_chi2 / fit.df_resid), 4))
print("expected stations of 10 at count 12 under Poisson(7):",
      round(10 * float(poisson.pmf(12, 7)), 4))
print("expected stations of 10 at count 18 under Poisson(7):",
      round(10 * float(poisson.pmf(18, 7)), 4))
print("P(Y >= 12) under Poisson(7):",
      round(float(1 - poisson.cdf(11, 7)), 4))
