import sys
import numpy as np
import pandas as pd
import statsmodels
import statsmodels.api as sm

d = pd.read_csv("data/pass_synthetic.csv")
print("rows", len(d), "missing cells", int(d.isna().sum().sum()))
print(pd.crosstab(d["tutorial"], d["pass"]))
# statsmodels Logit has NO intercept unless we add one explicitly;
# tutorial reference level is 0, as coded in the file
X = sm.add_constant(d[["hours", "tutorial"]].astype(float))
fit = sm.Logit(d["pass"], X).fit(disp=0)
tab = pd.DataFrame({"coef": fit.params, "se": fit.bse,
                    "z": fit.tvalues, "p": fit.pvalues})
print(tab.round(3).to_string())
print("AIC", round(fit.aic, 2))
# statsmodels conf_int is Wald; profile-likelihood needs extra work
wald = np.exp(pd.concat([fit.params.rename("OR"), fit.conf_int()],
                        axis=1))
print("Wald OR 95% CI (statsmodels conf_int)")
print(wald.round(3).to_string())
grid = pd.DataFrame({"const": 1.0, "hours": [2, 6, 10, 2, 6, 10],
                     "tutorial": [0, 0, 0, 1, 1, 1]})
grid["p"] = fit.predict(grid).round(3)  # predict gives probabilities
print(grid[["hours", "tutorial", "p"]].to_string(index=False))
X6 = grid.iloc[[1, 4], :3].to_numpy(float)
eta = X6 @ fit.params.to_numpy()
se_eta = np.sqrt(np.diag(X6 @ fit.cov_params().to_numpy() @ X6.T))
sig = lambda e: 1 / (1 + np.exp(-e))
lo, hi = sig(eta - 1.96 * se_eta), sig(eta + 1.96 * se_eta)
print("Wald-on-eta 95% CI for p at hours=6: no tutorial "
      f"({lo[0]:.3f},{hi[0]:.3f}) tutorial ({lo[1]:.3f},{hi[1]:.3f})")
print("Python", sys.version.split()[0], "statsmodels", statsmodels.__version__)
