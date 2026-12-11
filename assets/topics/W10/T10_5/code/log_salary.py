import numpy as np, pandas as pd
d = pd.read_csv("data/salary_experience_synthetic.csv", na_values=[-99])
print("n =", len(d), "missing =", int(d.isna().sum().sum()))
x = d["experience_years"].to_numpy(float); y = d["salary_hkd000"].to_numpy(float)
print("all salary > 0:", bool((y > 0).all()))
def ols(v):
    b, a = np.polyfit(x, v, 1); e = v - (a + b * x)
    r2 = 1 - (e**2).sum() / ((v - v.mean())**2).sum()
    return a, b, r2, np.sqrt((e**2).sum() / (len(x) - 2))
print(f"raw R2 = {ols(y)[2]:.3f} (different y scale: do not compare)")
a, b, r2, s = ols(np.log(y))   # np.log is natural log, like R log()
print(f"log-y: a = {a:.4f} b = {b:.4f} R2 = {r2:.3f} s = {s:.4f}")
print(f"exact pct per year = {100 * (np.exp(b) - 1):.2f}")
print(f"fitted median at x=0 (HK$000) = {np.exp(a):.2f}")
