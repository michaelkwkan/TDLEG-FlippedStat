import sys, scipy, pandas as pd
from scipy import stats
print("Python", sys.version.split()[0], "scipy", scipy.__version__)
d = pd.read_csv("data/fish_mercury_synthetic.csv")
x = d["mercury_ppm"]
print("rows", len(d), "missing", int(x.isna().sum()))
n, m = len(x), x.mean()
s, se = x.std(ddof=1), stats.sem(x)  # both default ddof=1
print(f"n={n} mean={m:.4f} sd={s:.4f} se={se:.4f}")
ci = stats.t.interval(0.95, n - 1, loc=m, scale=se)
print("95% CI", tuple(round(v, 4) for v in ci))
print("t crit df=19:", round(stats.t.ppf(0.975, 19), 4))
print("90% CI", tuple(round(v, 4) for v in stats.t.interval(0.90, n - 1, loc=m, scale=se)))
