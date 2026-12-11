# Robust summaries for synthetic rents (pandas, numpy, scipy)
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/rents_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
rent = d["rent_hkd"].to_numpy(dtype=float)
print(f"n {len(rent)} mean {rent.mean():.0f} "
      f"sd {rent.std(ddof=1):.0f} median {np.median(rent):.0f}")
print(f"sd with ddof=0 (numpy default): {rent.std():.0f}")
# np.percentile defaults to linear interpolation (= R type 7)
q1, q3 = np.percentile(rent, [25, 75])
print(f"Q1 {q1:.0f} Q3 {q3:.0f} IQR {q3-q1:.0f} "
      f"trimmed mean {stats.trim_mean(rent, 0.1):.0f}")
rent2 = rent.copy(); rent2[rent2.argmax()] = 30000
q1b, q3b = np.percentile(rent2, [25, 75])
print(f"max->30000: mean {rent2.mean():.0f} "
      f"sd {rent2.std(ddof=1):.0f} median {np.median(rent2):.0f} "
      f"IQR {q3b-q1b:.0f}")
import sys; print("Python", sys.version.split()[0])
