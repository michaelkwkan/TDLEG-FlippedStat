import platform
import numpy as np, pandas as pd, statsmodels.api as sm
print("Python", platform.python_version(),
      "pandas", pd.__version__, "statsmodels", sm.__version__)
d = pd.read_csv("data/stations_synthetic.csv")
print("rows", len(d), "missing cells", int(d.isna().sum().sum()))
print("counts", list(d["count"]))
X = np.ones((len(d), 1))
off = np.log(d["exposure"].astype(float))
fit = sm.GLM(d["count"], X, family=sm.families.Poisson(),
             offset=off).fit()
print("mean", d["count"].mean(),
      "sample variance", round(d["count"].var(ddof=1), 4))
print("Pearson X2", round(float(fit.pearson_chi2), 4),
      "df", int(fit.df_resid),
      "phi", round(float(fit.pearson_chi2 / fit.df_resid), 4))
print("deviance", round(float(fit.deviance), 4),
      "deviance/df", round(float(fit.deviance / fit.df_resid), 4))
quasi = sm.GLM(d["count"], X, family=sm.families.Poisson(),
               offset=off).fit(scale="x2")
print("quasi-Poisson intercept", round(float(quasi.params.iloc[0]), 4),
      "SE", round(float(quasi.bse.iloc[0]), 4),
      "scale", round(float(quasi.scale), 4))
nb = sm.NegativeBinomial(d["count"], X, offset=off).fit(disp=0)
print("NB intercept", round(float(np.asarray(nb.params)[0]), 4),
      "SE", round(float(np.asarray(nb.bse)[0]), 4),
      "alpha", round(float(np.asarray(nb.params)[1]), 4))
