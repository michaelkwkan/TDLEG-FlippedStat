# AI-generated code, checked by running. Run from the T7_6 folder.
import platform
import numpy as np
import pandas as pd
import scipy
from scipy import stats

d = pd.read_csv("data/sleep_synthetic.csv")
x = d["sleep_hours"].to_numpy(dtype=float)
print("n:", len(x), "missing:", int(d.isna().sum().sum()))
print("mean:", round(x.mean(), 4),
      "sd ddof=1:", round(x.std(ddof=1), 4),
      "sd ddof=0:", round(x.std(ddof=0), 4))
print("min:", x.min(), "max:", x.max())
# df must be stated: len(x) - 1; sem defaults to ddof=1
ci = stats.t.interval(0.95, len(x) - 1, loc=x.mean(),
                      scale=stats.sem(x))
print("95% t interval:", tuple(round(v, 4) for v in ci))
print("df:", len(x) - 1, "t crit:", round(stats.t.ppf(0.975, 27), 4))
se = stats.sem(x)
print("wrong z interval:",
      tuple(round(v, 4) for v in x.mean() + np.array([-1, 1]) * 1.959964 * se))
rng = np.random.default_rng(7628)  # seed: randomness is used
B, n, mu, sigma = 10000, 28, 6.4, 1.0
y = rng.normal(mu, sigma, size=(B, n))
m, s = y.mean(axis=1), y.std(axis=1, ddof=1)
cov_t = int((np.abs(m - mu) <= stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)).sum())
cov_z = int((np.abs(m - mu) <= 1.959964 * s / np.sqrt(n)).sum())
print(f"t coverage: {cov_t} / {B} = {cov_t / B}")
print(f"z-with-s coverage: {cov_z} / {B} = {cov_z / B}")
print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
