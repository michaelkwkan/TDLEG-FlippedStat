# AI-generated code, checked by running (Python 3.12.3)
# Synthetic teaching data only. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__}"
      f" | pandas {pd.__version__}")
d = pd.read_csv("data/revision_quiz_synthetic.csv")
print(f"rows read: {len(d)}  missing: {int(d.isna().sum().sum())}"
      f"  valid n: {len(d)}")
x = d.hours.to_numpy(float); y = d.score.to_numpy(float)
b, a = np.polyfit(x, y, 1)          # score ON hours; slope returned first
e = y - (a + b * x); n = len(x); sse = float((e ** 2).sum())
r2 = 1 - sse / float(((y - y.mean()) ** 2).sum())
rep = [("intercept", a, 45.0, .05), ("slope", b, 3.5, .005),
       ("R2", r2, 0.949, .001), ("residSD", np.sqrt(sse/(n-2)), 2.13, .01),
       ("pred6", a + 6*b, 66, .1)]
for name, val, cop, tol in rep:
    verdict = "within tolerance" if abs(val - cop) <= tol else "OUTSIDE"
    print(f"{name}: reproduced {val:.4f} vs Copilot {cop:g}, "
          f"diff {abs(val-cop):.4f}, {verdict}")
rev, _ = np.polyfit(y, x, 1)        # reversed regression: hours on score
print(f"reversed slope (hours on score): {rev:.4f} hours per mark")
print(f"product of slopes: {b*rev:.4f} (= R-squared, not 1)")
print(f"slope as percent of mean score: {100*b/y.mean():.2f}% (not the slope)")
print(f"|sum of residuals| < 1e-9: {abs(e.sum()) < 1e-9}  "
      f"|sum hours*residual| < 1e-9: {abs((x*e).sum()) < 1e-9}")
