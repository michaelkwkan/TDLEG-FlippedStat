# AI-generated code, checked by running (Python 3.12.3)
# pandas 2.1.4, numpy 1.26.4, scipy 1.11.4. No randomness, no seed.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/revision_hours_synthetic.csv")
print(f"rows read: {len(d)}")
print(f"missing (-99): {(d['hours'] == -99).sum()}")
d = d[(d["hours"] != -99) & (d["score"] != -99)]
x, y = d["hours"].to_numpy(float), d["score"].to_numpy(float)
n = len(d); print(f"valid n: {n}  hours range: {x.min():.0f} to {x.max():.0f}")
# linregress: two-sided p by default; no CI, PI or ANOVA supplied
r = stats.linregress(x, y)
b, a, se = r.slope, r.intercept, r.stderr
df = n - 2; tcrit = stats.t.ppf(0.975, df)
sxx = ((x - x.mean()) ** 2).sum()
sse = ((y - (a + b * x)) ** 2).sum(); s = np.sqrt(sse / df)
print(f"intercept a: {a:.4f} marks")
print(f"slope b: {b:.4f} marks per hour  SE(b): {se:.4f}")
print(f"t vs 0: {b / se:.4f}  df: {df}  p: {r.pvalue:.3e}")
t4 = (b - 4) / se
print(f"t vs 4: {t4:.4f}  p: {2 * stats.t.sf(abs(t4), df):.4f}")
print(f"95% CI for slope: ({b - tcrit * se:.4f}, "
      f"{b + tcrit * se:.4f}) marks per hour")
x0, mu = 6.0, a + b * 6
se_mean = s * np.sqrt(1 / n + (x0 - x.mean()) ** 2 / sxx)
se_pred = s * np.sqrt(1 + 1 / n + (x0 - x.mean()) ** 2 / sxx)
print(f"at 6 hours fitted mean: {mu:.4f} marks")
print(f"95% CI for mean at 6: ({mu - tcrit * se_mean:.4f}, "
      f"{mu + tcrit * se_mean:.4f})")
print(f"95% PI for one student at 6: ({mu - tcrit * se_pred:.4f}, "
      f"{mu + tcrit * se_pred:.4f})")
ssr = ((a + b * x - y.mean()) ** 2).sum()
print(f"ANOVA SSR: {ssr:.2f} (df 1)  SSE: {sse:.2f} (df {df})")
print(f"F: {ssr / (sse / df):.4f}  t^2: {(b / se) ** 2:.4f}  "
      f"R-squared: {r.rvalue ** 2:.4f}  s: {s:.4f}")
