# AI-generated code, checked by running (Python 3.12.3)
# Synthetic teaching data only. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__}")
d = pd.read_csv("data/study_hours_synthetic.csv")
print(f"rows read: {len(d)}")
print(f"missing (-99): {(d.hours == -99).sum()}")
d = d[(d.hours != -99) & (d.marks != -99)]
print(f"valid n: {len(d)}")
x = d.hours.to_numpy(float); y = d.marks.to_numpy(float)
# numpy polyfit: no formula interface; degree 1, intercept is coef[1]
b, a = np.polyfit(x, y, 1)
fit = a + b * x; e = y - fit; n = len(x)
sse = float((e ** 2).sum()); sst = float(((y - y.mean()) ** 2).sum())
print(f"intercept a: {a:.4f} marks")
print(f"slope b: {b:.4f} marks per hour")
print(f"s_e = sqrt(SSE/(n-2)): {np.sqrt(sse/(n-2)):.4f} marks")
print(f"sqrt(SSE/n) (wrong divisor): {np.sqrt(sse/n):.4f} marks")
print(f"R-squared 1-SSE/SST: {1-sse/sst:.4f}")
r = np.corrcoef(x, y)[0, 1]
print(f"correlation r: {r:.4f}  r^2: {r**2:.4f}")
print(f"|sum of residuals| < 1e-9: {abs(e.sum()) < 1e-9}")
i = int(np.argmax(np.abs(e)))
print(f"largest |residual|: {abs(e[i]):.2f} marks at hours = {x[i]:.0f}")
print(f"SSE: {sse:.2f}  SST: {sst:.2f}")
