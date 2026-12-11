# AI-generated code, checked by running.
# statsmodels OrderedModel, logit link, as in the
# ordinal code: positive means higher sleep quality.
import numpy as np
import pandas as pd
import statsmodels
from statsmodels.miscmodels.ordinal_model import (
    OrderedModel,
)

d = pd.read_csv("data/transfer_sleep_synthetic.csv")
print("rows", len(d), "missing",
      int(d.isna().sum().sum()))
print(pd.crosstab(d["residence"], d["y"])
      [["poor", "fair", "good",
        "excellent"]].to_string())
d["y"] = d["y"].map({"poor": 0, "fair": 1, "good": 2,
                     "excellent": 3})
d["home"] = (d["residence"] == "home").astype(float)
res = OrderedModel(d["y"], d[["home"]],
                   distr="logit").fit(disp=0)
b, se = res.params["home"], res.bse["home"]
print(f"beta {b:.3f}  SE {se:.3f}  "
      f"common OR {np.exp(b):.3f}")
print(f"Wald 95% CI for OR: {np.exp(b - 1.96*se):.3f}"
      f" to {np.exp(b + 1.96*se):.3f}")
p = res.predict(exog=pd.DataFrame(
    {"home": [0.0, 1.0]}))
print("predicted hall poor fair good excellent:",
      " ".join(f"{v:.3f}" for v in p.iloc[0]))
print("predicted home poor fair good excellent:",
      " ".join(f"{v:.3f}" for v in p.iloc[1]))
print("Python statsmodels", statsmodels.__version__,
      "| pandas", pd.__version__)
