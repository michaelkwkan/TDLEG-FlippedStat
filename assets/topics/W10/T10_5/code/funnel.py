import numpy as np, pandas as pd
d = pd.read_csv("data/funnel_cafe_synthetic.csv", na_values=[-99])
print("n =", len(d), "missing =", int(d.isna().sum().sum()))
x = d["tables"].to_numpy(float); y = d["revenue_hkd000"].to_numpy(float)
b, a = np.polyfit(x, y, 1); e = y - (a + b * x)
r2 = 1 - (e**2).sum() / ((y - y.mean())**2).sum()
print(f"intercept = {a:.3f} slope = {b:.3f} R2 = {r2:.3f}")
print(f"resid SD first 7 = {e[:7].std(ddof=1):.3f} "
      f"last 7 = {e[8:].std(ddof=1):.3f} (ddof=1)")
print(f"spread ratio = {e[8:].std(ddof=1) / e[:7].std(ddof=1):.2f}")
print(f"default ddof=0 first 7 = {e[:7].std():.3f}  # not R's sd")
