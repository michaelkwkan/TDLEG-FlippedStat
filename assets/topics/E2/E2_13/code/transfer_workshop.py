# AI-generated code, checked by running.
# pandas, numpy, statsmodels. No randomness in fitting.
import numpy as np, pandas as pd
import statsmodels.api as sm
d0 = pd.read_csv("data/transfer_workshop_synthetic.csv")
print("rows:", len(d0), "missing baseline:",
      int(d0.baseline.isna().sum()), "practice:",
      int(d0.practice.isna().sum()))
d = d0.dropna()  # complete cases only
print("analysed:", len(d), "attendance:",
      f"{d.attend.mean():.4f}")
print("crude no-sms/sms:",
      [f"{v:.4f}" for v in
       d.groupby("sms").attend.mean()])
X = sm.add_constant(d[["baseline", "practice", "sms"]])
fit = sm.Logit(d["attend"], X).fit(disp=0)
tab = pd.DataFrame({"b": fit.params, "se": fit.bse,
                    "z": fit.tvalues})
print(tab.round(4).to_string())
ci = np.exp(fit.conf_int())  # Wald interval
ci.columns = ["2.5 %", "97.5 %"]
ci.insert(0, "OR", np.exp(fit.params))
print("OR and Wald 95% CI:")
print(ci.round(4).to_string())
g = pd.DataFrame({"const": 1.0, "baseline": 60,
                  "practice": [2, 5, 2, 5],
                  "sms": [0, 0, 1, 1]})
g["p"] = fit.predict(g)
print(g.round(4).to_string(index=False))
