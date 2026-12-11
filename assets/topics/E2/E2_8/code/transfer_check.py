# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run: python3 code/transfer_check.py (from topic folder)
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/transfer_workshop_synthetic.csv")
print("rows read:", len(d), "columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("completed:", int(d["completed"].sum()),
      "with mentor:", int(d["mentor"].sum()))
X = sm.add_constant(
    d[["practice_hours", "mentor"]].astype(float))
fit = sm.Logit(d["completed"], X).fit(disp=0)
print(pd.DataFrame({"coef": fit.params, "se": fit.bse})
      .round(3).to_string())
b, se = fit.params, fit.bse
print(f"OR mentor = {np.exp(b['mentor']):.2f}, Wald 95% CI "
      f"({np.exp(b['mentor'] - 1.96*se['mentor']):.2f}, "
      f"{np.exp(b['mentor'] + 1.96*se['mentor']):.2f})")
grid = pd.DataFrame({"const": 1.0,
                     "practice_hours": [1, 1, 5, 5, 9, 9],
                     "mentor": [0, 1, 0, 1, 0, 1]})
grid["p"] = fit.predict(grid)  # default: probability
grid["eta"] = (grid[["const", "practice_hours", "mentor"]]
               @ b.values)  # no linear option in Logit
print(grid[["practice_hours", "mentor", "eta", "p"]]
      .round(3).to_string(index=False))
X0 = X.copy(); X0["mentor"] = 0.0
X1 = X.copy(); X1["mentor"] = 1.0
m0 = float(fit.predict(X0).mean())
m1 = float(fit.predict(X1).mean())
print(f"mean p mentor off = {m0:.3f}, on = {m1:.3f}")
print(f"average predicted difference = {m1-m0:.3f} "
      f"({100*(m1-m0):.1f} pp)")
