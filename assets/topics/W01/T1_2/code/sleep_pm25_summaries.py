# AI-generated code, checked by running. Topic 1.2 sleep and PM2.5.
# Run from this topic folder: python3 code/sleep_pm25_summaries.py
import platform
import numpy as np, pandas as pd
print("Python", platform.python_version(),
      "| numpy", np.__version__, "| pandas", pd.__version__)
s = pd.read_csv("data/sleep_synthetic.csv")  # synthetic teaching data
print("sleep rows in file:", len(s))
x = s.loc[s["sleep_h"] != -99, "sleep_h"]    # -99 = missing code
print("missing sleep_h:", int((s["sleep_h"] == -99).sum()), "valid n:", len(x))
print("sleep mean:", x.mean(), "median:", x.median())
print("sleep range:", x.max() - x.min(), "pandas std (ddof=1):", x.std())
print("sleep numpy std ddof=0:", np.std(x), "ddof=1:", np.std(x, ddof=1))
p = pd.read_csv("data/pm25_synthetic.csv")   # synthetic teaching data
print("PM2.5 rows in file:", len(p))
y = p.loc[p["pm25_ug_m3"] != -99, "pm25_ug_m3"]  # -99 = missing code
print("missing pm25:", int((p["pm25_ug_m3"] == -99).sum()), "valid n:", len(y))
print("PM2.5 mean:", y.mean(), "median:", y.median())
print("PM2.5 range:", y.max() - y.min(), "pandas std (ddof=1):", y.std())
print("PM2.5 numpy std ddof=0:", np.std(y), "ddof=1:", np.std(y, ddof=1))
print("PM2.5 above 35:", int((y > 35).sum()), "of", len(y))
# No randomness is used, so no seed is needed.
