# AI-generated code, checked by running (Python 3.12.3,
# pandas 2.1.4, numpy 1.26.4, statsmodels 0.15.0).
# Run from the topic folder: python3 code/predict_grid.py
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/pass_synthetic.csv")
print("rows read:", len(d), "columns:", len(d.columns))
print("missing per column:")
print(d.isna().sum().to_string())
print("passed:", int(d["pass"].sum()),
      "attended tutorials:", int(d["tutorial"].sum()))
# tutorial is numeric 0/1, so 0 (no tutorial) is reference.
# statsmodels adds no intercept unless we add one ourselves.
X = sm.add_constant(d[["hours", "tutorial"]].astype(float))
fit = sm.Logit(d["pass"], X).fit(disp=0)
print("coefficients and standard errors:")
print(pd.DataFrame({"coef": fit.params, "se": fit.bse})
      .round(3).to_string())
b, se = fit.params, fit.bse
print(f"OR tutorial = {np.exp(b['tutorial']):.2f}, Wald 95% "
      f"CI ({np.exp(b['tutorial'] - 1.96*se['tutorial']):.2f}, "
      f"{np.exp(b['tutorial'] + 1.96*se['tutorial']):.2f})")
grid = pd.DataFrame({"const": 1.0,
                     "hours": [2, 2, 6, 6, 10, 10],
                     "tutorial": [0, 1, 0, 1, 0, 1]})
# Default predict() here is a probability, not log-odds.
grid["p"] = fit.predict(grid)
# Logit predict has no linear option: eta is X times b.
grid["eta"] = grid[["const", "hours", "tutorial"]] @ b.values
print("grid: eta is log-odds, p is probability")
print(grid[["hours", "tutorial", "eta", "p"]]
      .round(3).to_string(index=False))
print("check p = 1/(1+exp(-eta)), max error:",
      float(abs(grid["p"] - 1/(1+np.exp(-grid["eta"]))).max()))
g2 = pd.DataFrame({"const": 1.0, "hours": [4, 4, 8, 8],
                   "tutorial": [0, 1, 0, 1]})
g2["p"] = fit.predict(g2)
print("follow-up grid p at hours 4, 8:")
print(g2[["hours", "tutorial", "p"]].round(3)
      .to_string(index=False))
for t in (0, 1):
    x = np.array([1.0, 6.0, float(t)])
    eta = float(x @ b.values)
    s = float(np.sqrt(x @ fit.cov_params().values @ x))
    lo = 1/(1+np.exp(-(eta - 1.96*s)))
    hi = 1/(1+np.exp(-(eta + 1.96*s)))
    print(f"Wald CI p hours=6 tutorial={t}: ({lo:.3f}, "
          f"{hi:.3f}), se(eta)={s:.3f}")
d["no_tutorial"] = 1 - d["tutorial"]
X2 = sm.add_constant(d[["hours", "no_tutorial"]].astype(float))
fit2 = sm.Logit(d["pass"], X2).fit(disp=0)
print("flipped reference coefficients:")
print(fit2.params.round(3).to_string())
