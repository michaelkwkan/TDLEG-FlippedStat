# Memo check, post-submission debrief (pandas, numpy, statsmodels)
import numpy as np
import pandas as pd
import statsmodels.api as sm

d = pd.read_csv("data/completion_synthetic.csv")
print(f"rows: {len(d)}  columns: {d.shape[1]}")
print("missing per column:", d.isna().sum().tolist())
d = d.dropna()
print(f"analysed rows: {len(d)}")
assert set(d["complete"]) <= {0, 1} and set(d["reminder"]) <= {0, 1}
X = sm.add_constant(d[["prior", "hours", "reminder"]].astype(float))
fit = sm.Logit(d["complete"].astype(float), X).fit(disp=0)
for nm in ["hours", "reminder"]:
    b, se = fit.params[nm], fit.bse[nm]
    print(f"{nm} OR={np.exp(b):.4f} Wald 95% CI="
          f"({np.exp(b - 1.96 * se):.4f}, {np.exp(b + 1.96 * se):.4f})")
grid = pd.DataFrame({"const": 1.0, "prior": 65.0, "hours": 5.0,
                     "reminder": [0.0, 1.0]})
p = fit.predict(grid).tolist()
print(f"pred prior65 hours5 reminder0={p[0]:.4f} reminder1={p[1]:.4f}")
print(f"converted RR={p[1] / p[0]:.4f} RD={p[1] - p[0]:+.4f} "
      f"at baseline {p[0]:.4f}")
print(f"hours mean={d['hours'].mean():.4f} "
      f"sd pandas ddof=1={d['hours'].std():.4f} "
      f"sd numpy ddof=0={np.std(d['hours']):.4f}")
print(f"hours median (linear)={np.median(d['hours']):.4f}")
import platform
print("Python version:", platform.python_version())
