import platform
import numpy as np, pandas as pd, statsmodels.api as sm
print("Python", platform.python_version(),
      "pandas", pd.__version__, "statsmodels", sm.__version__)
d = pd.read_csv("data/transfer_printers_synthetic.csv")
print("rows", len(d), "missing cells", int(d.isna().sum().sum()))
X = sm.add_constant(d[["new_printer"]].astype(float))
off = np.log(d["pages_k"].astype(float))
fit = sm.GLM(d["count"], X, family=sm.families.Poisson(),
             offset=off).fit()
print("params", np.round(fit.params.values, 4))
print("std errors", np.round(fit.bse.values, 4))
print("rate ratio new vs old",
      round(float(np.exp(fit.params.iloc[1])), 4))
print("Pearson X2", round(float(fit.pearson_chi2), 4),
      "df", int(fit.df_resid),
      "phi", round(float(fit.pearson_chi2 / fit.df_resid), 4))
quasi = sm.GLM(d["count"], X, family=sm.families.Poisson(),
               offset=off).fit(scale="x2")
print("quasi std errors", np.round(quasi.bse.values, 4))
print("quasi Wald CI for rate ratio",
      np.round(np.exp(quasi.conf_int().iloc[1].values), 4))
