# AI-generated code, checked by running.
# statsmodels MNLogit: the smallest outcome code is
# the baseline; no intercept is added for you.
import numpy as np
import pandas as pd
import statsmodels
import statsmodels.api as sm
from statsmodels.discrete.discrete_model import MNLogit

d = pd.read_csv("data/commute_synthetic.csv")
print("rows", len(d), "missing",
      int(d.isna().sum().sum()))
print(pd.crosstab(d["rainy"], d["mode"])
      [["MTR", "bus", "walk", "taxi"]].to_string())
codes = {"MTR": 0, "bus": 1, "walk": 2, "taxi": 3}
d["y"] = d["mode"].map(codes)
X = sm.add_constant(d[["rainy"]].astype(float))
res = MNLogit(d["y"], X).fit(disp=0)
for j, m in enumerate(["bus", "walk", "taxi"]):
    b = res.params.loc["rainy", j]
    print(f"{m} vs MTR: rainy coef {b:.3f}  "
          f"RRR {np.exp(b):.3f}")
new = sm.add_constant(
    pd.DataFrame({"rainy": [0.0, 1.0]}),
    has_constant="add")
p = res.predict(new)
print("predicted dry shares MTR bus walk taxi:",
      " ".join(f"{v:.3f}" for v in p.iloc[0]))
print("predicted rainy shares MTR bus walk taxi:",
      " ".join(f"{v:.3f}" for v in p.iloc[1]))
print("Python statsmodels", statsmodels.__version__,
      "| pandas", pd.__version__)
