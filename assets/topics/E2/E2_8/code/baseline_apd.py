# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python3 code/baseline_apd.py
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/pass_synthetic.csv")
print("rows read:", len(d), "columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("passed:", int(d["pass"].sum()),
      "attended tutorials:", int(d["tutorial"].sum()))
X = sm.add_constant(d[["hours", "tutorial"]].astype(float))
fit = sm.Logit(d["pass"], X).fit(disp=0)
print("coefficients:")
print(fit.params.round(3).to_string())
or_tut = float(np.exp(fit.params["tutorial"]))
print(f"OR tutorial = {or_tut:.2f}")
# Same odds ratio applied at six baseline probabilities.
p0 = np.array([0.02, 0.10, 0.20, 0.50, 0.80, 0.95])
odds1 = or_tut * p0 / (1 - p0)
p1 = odds1 / (1 + odds1)
tab = pd.DataFrame({"baseline": p0, "p1": p1,
                    "gain_pp": 100 * (p1 - p0),
                    "risk_ratio": p1 / p0})
print("baseline table: gain in percentage points")
print(tab.round(3).to_string(index=False))
# Average predicted difference: toggle tutorial for all
# 240 rows, holding hours at each row's observed value.
# Default predict() here returns probabilities.
X0 = X.copy(); X0["tutorial"] = 0.0
X1 = X.copy(); X1["tutorial"] = 1.0
m0 = float(fit.predict(X0).mean())
m1 = float(fit.predict(X1).mean())
print(f"mean p tutorial off = {m0:.3f}, on = {m1:.3f}")
print(f"average predicted difference = {m1-m0:.3f} "
      f"({100*(m1-m0):.1f} pp)")
print(f"1 / APD = {1/(m1-m0):.1f} (model-implied, not causal)")
o = or_tut * 0.35 / 0.65
print(f"baseline 0.35 -> p1 = {o/(1+o):.3f} "
      f"(+{100*(o/(1+o)-0.35):.1f} pp)")
for h in (2, 6, 10):
    g = pd.DataFrame({"const": 1.0, "hours": [h, h],
                      "tutorial": [0, 1]})
    p = fit.predict(g)
    print(f"hours={h} risk ratio = {p.iloc[1]/p.iloc[0]:.2f} "
          f"(OR stays {or_tut:.2f})")
