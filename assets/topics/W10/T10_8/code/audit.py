# AI-generated code, checked by running (Python 3.12.3, pandas, numpy)
# Synthetic teaching data only. No randomness, so no seed is needed.
import numpy as np
import pandas as pd
d = pd.read_csv("data/audit_synthetic.csv")
print(f"rows read: {len(d)}")
print(f"missing cells: {int(d.isna().sum().sum())}")
x = d["referrals"].to_numpy(dtype=float)
y = d["wait_10min"].to_numpy(dtype=float)
print(f"valid n: {len(d)}  referrals range: {x.min():.0f} to {x.max():.0f}")
b, a = np.polyfit(x, y, 1)  # slope first, intercept second
e = y - (a + b * x)
r2 = 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))
adj = 1 - (1 - r2) * (len(x) - 1) / (len(x) - 2)
print(f"intercept a: {a:.4f} (10-min units)")
print(f"slope b_yx: {b:.4f} 10-min units per referral")
print(f"R-squared: {r2:.4f}  adjusted R-squared: {adj:.4f}")
print(f"slope in minutes: {60*b:.4f} min per referral, R2 unchanged")
# numpy/pandas have no influence diagnostics: build them by formula
h = 1/len(x) + (x - x.mean())**2 / ((x - x.mean()) @ (x - x.mean()))
mse = (e @ e) / (len(x) - 2)
cook = (e**2 / (2 * mse)) * (h / (1 - h)**2)  # p = 2 parameters
i = int(np.argmax(cook))
print(f"most influential row: {i+1} (referrals={x[i]:.0f}, wait={y[i]:g})")
print(f"leverage h: {h[i]:.4f}  residual e: {e[i]:.4f}  Cook D: {cook[i]:.4f}")
keep = np.ones(len(x), dtype=bool); keep[i] = False
b2, a2 = np.polyfit(x[keep], y[keep], 1)
e2 = y[keep] - (a2 + b2 * x[keep])
r22 = 1 - (e2 @ e2) / ((y[keep]-y[keep].mean()) @ (y[keep]-y[keep].mean()))
print(f"without row {i+1}: a={a2:.4f} b={b2:.4f} R-squared={r22:.4f}")
bxy, axy = np.polyfit(y, x, 1)  # separate regression, roles swapped
print(f"reversed slope b_xy: {bxy:.4f} referrals per 10-min unit")
print(f"product b_yx*b_xy: {b*bxy:.4f}  R-squared: {r2:.4f}")
print(f"naive inverse 1/b_yx: {1/b:.4f} (do not use)")
