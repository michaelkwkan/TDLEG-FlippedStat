# AI-generated code, checked by running. Topic 3.3 measures of centre.
# Run from this topic folder: python3 code/centre_measures.py
import platform, statistics
import numpy as np, pandas as pd
from scipy.stats import trim_mean
print("Python", platform.python_version())
d = pd.read_csv("data/commute_synthetic.csv")       # synthetic teaching data
print("rows in file:", len(d))
x = d.loc[d["commute_min"] != -99, "commute_min"]   # -99 = missing code
print("missing commute_min:", int((d["commute_min"] == -99).sum()))
print("valid n:", len(x))
print("mean:", x.mean())                            # total / n
print("median:", x.median())                        # middle of sorted x
print(d["transport_mode"].value_counts().to_string())
print("mode of transport_mode:", statistics.mode(d["transport_mode"]))
print("10% trimmed mean:", trim_mean(x, 0.1))       # drops floor(0.1*n)=1 each end
h = pd.read_csv("data/halls_synthetic.csv")
print("weighted mean sleep:", np.average(h["mean_sleep_h"], weights=h["residents"]))
print("unweighted mean of hall means:", h["mean_sleep_h"].mean())
# Assumption/context check: is the distribution skewed?
print("mean - median:", x.mean() - x.median(), "(positive: right skew)")
