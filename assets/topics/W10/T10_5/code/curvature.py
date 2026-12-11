import numpy as np, pandas as pd
d = pd.read_csv("data/curvature_sessions_synthetic.csv", na_values=[-99])
print("n =", len(d), "missing =", int(d.isna().sum().sum()))
x = d["sessions"].to_numpy(float); y = d["score_gain"].to_numpy(float)
def ols(u):
    b, a = np.polyfit(u, y, 1); e = y - (a + b * u)
    r2 = 1 - (e**2).sum() / ((y - y.mean())**2).sum()
    return a, b, r2, np.sqrt((e**2).sum() / (len(y) - 2)), e
a, b, r2, s, e = ols(x)
print(f"linear: a = {a:.3f} b = {b:.3f} R2 = {r2:.3f} s = {s:.3f}")
a, b, r2, s, _ = ols(np.sqrt(x))
print(f"sqrt-x: a = {a:.3f} b = {b:.3f} R2 = {r2:.3f} s = {s:.3f}")
print("resid means by thirds:",
      " ".join(f"{e[i:i+4].mean():.3f}" for i in (0, 4, 8)))
