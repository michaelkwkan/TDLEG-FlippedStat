# Influence diagnostics: leverage, standardised residuals, Cook's D.
# AI-generated code, checked by running (Python 3.12.3, numpy, pandas).
# No randomness, so no seed is needed.
import numpy as np
import pandas as pd

d = pd.read_csv("data/influence_synthetic.csv")
print("rows read:", len(d), "missing x/y:",
      int(d[["x", "y"]].isna().any(axis=1).sum()))

def diagnostics(x, y):
    n = len(x); xb = x.mean(); Sxx = ((x - xb) ** 2).sum()
    b = ((x - xb) * (y - y.mean())).sum() / Sxx
    a = y.mean() - b * xb; e = y - (a + b * x)
    s = np.sqrt((e ** 2).sum() / (n - 2))   # n-2 divisor, written out
    h = 1 / n + (x - xb) ** 2 / Sxx          # leverage, by formula
    r = e / (s * np.sqrt(1 - h))             # standardised residuals
    D = (r ** 2 / 2) * (h / (1 - h))         # Cook's D, p = 2
    R2 = 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return a, b, e, s, h, r, D, R2

a, b, e, s, h, r, D, R2 = diagnostics(d.x.values, d.y.values)
print("sum of leverages:", round(h.sum(), 6), "(should be p = 2)")
i = int(np.argmax(D))
print("most influential row id:", d.id[i], " x =", d.x[i])
print(f"h = {h[i]:.4f}  r = {r[i]:.4f}  D = {D[i]:.3f}")
print(f"residual e = {e[i]:.4f}  deletion residual = {e[i]/(1-h[i]):.4f}")
print(f"with point:    n = {len(d)} slope = {b:.4f} s = {s:.4f} R2 = {R2:.4f}")
keep = np.arange(len(d)) != i
a9, b9, e9, s9, *_ , R29 = diagnostics(d.x.values[keep], d.y.values[keep])
print(f"without point: n = {keep.sum()} slope = {b9:.4f} s = {s9:.4f} R2 = {R29:.4f}")
print("flag 2p/n =", 2 * 2 / len(d), " flag 4/(n-p) =", 4 / (len(d) - 2))
