# AI-generated code, checked by running. Run from T7_5 folder.
import platform
import numpy as np
import pandas as pd

d = pd.read_csv("data/commute_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
x = d["commute_min"].to_numpy(dtype=float); n = len(x)
print("n:", n, "variable: commute_min (minutes)")
print("mean:", x.mean(), " median:", np.median(x))
print("shrinkage 0.8*mean+8:", 0.8 * x.mean() + 8)
# NumPy var() divides by n unless ddof=1 is set explicitly
print("s2 divisor n-1 (ddof=1):", x.var(ddof=1),
      " s:", x.std(ddof=1))
print("s2 divisor n (ddof=0):", x.var(ddof=0))
for mu in (42, 55):
    bias = 0.8 * mu + 8 - mu; v = 0.8**2 * 12**2 / 25
    print("mu", mu, "shrink bias", round(bias, 2),
          "var", round(v, 2), "MSE", round(v + bias**2, 2),
          "mean MSE", 12**2 / 25)
print("Python", platform.python_version(),
      "| numpy", np.__version__, "| pandas", pd.__version__)
