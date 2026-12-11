# AI-generated follow-up code, checked by running.
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.discrete.discrete_model import MNLogit

d = pd.read_csv("data/commute_synthetic.csv")
# Recode so walk is the smallest code, hence baseline.
codes = {"walk": 0, "MTR": 1, "bus": 2, "taxi": 3}
d["y"] = d["mode"].map(codes)
X = sm.add_constant(d[["rainy"]].astype(float))
res = MNLogit(d["y"], X).fit(disp=0)
for j, m in enumerate(["MTR", "bus", "taxi"]):
    b = res.params.loc["rainy", j]
    print(f"{m} vs walk: rainy coef {b:.3f}  "
          f"RRR {np.exp(b):.3f}")
new = sm.add_constant(
    pd.DataFrame({"rainy": [0.0, 1.0]}),
    has_constant="add")
p = res.predict(new)  # columns walk, MTR, bus, taxi
print("predicted rainy walk MTR bus taxi:",
      " ".join(f"{v:.3f}" for v in p.iloc[1]))
tab = pd.crosstab(d["rainy"], d["mode"],
                  normalize="index")
print(f"bus share dry {tab.loc[0, 'bus']:.3f}  "
      f"rainy {tab.loc[1, 'bus']:.3f}")
print(f"MTR share dry {tab.loc[0, 'MTR']:.3f}  "
      f"rainy {tab.loc[1, 'MTR']:.3f}")
