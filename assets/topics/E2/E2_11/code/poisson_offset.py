import platform
import numpy as np, pandas as pd, statsmodels.api as sm
print("Python", platform.python_version(),
      "pandas", pd.__version__, "statsmodels", sm.__version__)
d = pd.read_csv("data/shuttle_synthetic.csv")
print("rows", len(d), "missing cells", int(d.isna().sum().sum()))
print(d.to_string(index=False))
X = sm.add_constant(d[["rainy"]].astype(float))
fit = sm.GLM(d["count"], X, family=sm.families.Poisson(),
             offset=np.log(d["trips_k"])).fit()
print("params", np.round(fit.params.values, 4))
print("std errors", np.round(fit.bse.values, 4))
print("rate ratio", round(float(np.exp(fit.params.iloc[1])), 4))
print("Wald CI for rate ratio",
      np.round(np.exp(fit.conf_int().iloc[1].values), 4))
print("residual df", int(fit.df_resid),
      "deviance", round(float(fit.deviance), 4))
print("dispersion not estimable: residual df is 0")
