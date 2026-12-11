# AI-generated code, checked by running.
# pandas, numpy, statsmodels. No randomness in fitting.
import numpy as np, pandas as pd
import statsmodels.api as sm
d0 = pd.read_csv("data/completion_synthetic.csv")
print("rows:", len(d0), "missing prior:",
      int(d0.prior.isna().sum()), "hours:",
      int(d0.hours.isna().sum()))
d = d0.dropna()  # complete cases only
print("analysed:", len(d), "completion:",
      f"{d.complete.mean():.4f}")
print("crude no/reminder:",
      [f"{v:.4f}" for v in
       d.groupby("reminder").complete.mean()])
X = sm.add_constant(d[["prior", "hours", "reminder"]])
fit = sm.Logit(d["complete"], X).fit(disp=0)
tab = pd.DataFrame({"b": fit.params, "se": fit.bse,
                    "z": fit.tvalues})
print(tab.round(4).to_string())
ci = np.exp(fit.conf_int())  # Wald interval
ci.columns = ["2.5 %", "97.5 %"]
ci.insert(0, "OR", np.exp(fit.params))
print("OR and Wald 95% CI:")
print(ci.round(4).to_string())
g = pd.DataFrame({"const": 1.0, "prior": 65,
                  "hours": [2, 5, 8, 2, 5, 8],
                  "reminder": [0, 0, 0, 1, 1, 1]})
g["p"] = fit.predict(g)
print(g.round(4).to_string(index=False))
