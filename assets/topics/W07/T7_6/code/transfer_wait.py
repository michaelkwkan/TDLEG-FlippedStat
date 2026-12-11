# AI-generated code, checked by running. Run from the T7_6 folder.
import platform
import pandas as pd
import scipy
from scipy import stats

d = pd.read_csv("data/transfer_wait_synthetic.csv")
x = d["wait_minutes"].to_numpy(dtype=float)
print("n:", len(x), "missing:", int(d.isna().sum().sum()))
print("mean:", round(x.mean(), 4), "sd ddof=1:", round(x.std(ddof=1), 4))
ci = stats.t.interval(0.95, len(x) - 1, loc=x.mean(), scale=stats.sem(x))
print("95% t interval:", tuple(round(v, 4) for v in ci))
print("df:", len(x) - 1, "t crit:", round(stats.t.ppf(0.975, 23), 4))
print("Python", platform.python_version(), "| scipy", scipy.__version__)
