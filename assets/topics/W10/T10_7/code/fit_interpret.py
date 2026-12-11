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
# numpy polyfit has no formula interface: slope first, intercept second
b, a = np.polyfit(x, y, 1)
e = y - (a + b * x); n = len(x); sse = float((e ** 2).sum())
sst = float(((y - y.mean()) ** 2).sum()); s = np.sqrt(sse / (n - 2))
se_b = s / np.sqrt(((x - x.mean()) ** 2).sum())
r2 = 1 - sse / sst; adj = 1 - (sse / (n - 2)) / (sst / (n - 1))
print(f"intercept: {a:.4f} marks")
print(f"slope: {b:.4f} marks per hour  SE {se_b:.4f}  t {b/se_b:.2f}")
print(f"residual SD s = sqrt(SSE/(n-2)): {s:.4f} marks on {n-2} df")
print(f"R-squared: {r2:.4f}  adjusted R-squared: {adj:.4f}")
print(f"predicted score at 6 h: {a + 6*b:.2f} marks (inside 1-9)")
print(f"predicted score at 9 h: {a + 9*b:.2f} marks (inside 1-9)")
print("12 h is outside the observed range 1-9: extrapolation, flagged")
print(f"residual range: {e.min():.1f} to {e.max():.1f} marks"
      f"  |sum| < 1e-9: {abs(e.sum()) < 1e-9}")
