import platform
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/gain_summary_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
row = d.iloc[0]
enrolled = int(row["enrolled"]); n = int(row["completers"])
gain = float(row["mean_gain_pp"]); sd_gain = float(row["sd_gain_pp"])
print("enrolled:", enrolled, "completers:", n)
print("attrition percent:", round(100 * (enrolled - n) / enrolled, 1))
se = sd_gain / np.sqrt(n)
tcrit = stats.t.ppf(0.975, df=n - 1)
print("mean gain pp:", gain, "sd pp:", sd_gain)
print(f"standard error pp: {se:.2f}")
print("t critical (df 37):", round(tcrit, 2))
print("95 percent t interval pp:", round(gain - tcrit * se, 1),
      "to", round(gain + tcrit * se, 1))
print("item 1 correlation:", 18.0 / (4.0 * 6.0))
print("item 3 z-score:", (58 - 42) / 8)
print("Python", platform.python_version(),
      "pandas", pd.__version__, "numpy", np.__version__,
      "scipy", __import__("scipy").__version__)
