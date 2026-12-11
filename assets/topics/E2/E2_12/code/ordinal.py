# AI-generated code, checked by running.
# statsmodels OrderedModel, logit link: thresholds
# minus the linear predictor, as in MASS::polr, so a
# positive coefficient means higher replies.
import numpy as np
import pandas as pd
import statsmodels
from statsmodels.miscmodels.ordinal_model import (
    OrderedModel,
)

d = pd.read_csv("data/satisfaction_synthetic.csv")
print("rows", len(d), "missing",
      int(d.isna().sum().sum()))
print(pd.crosstab(d["group"], d["y"])
      [["SD", "D", "A", "SA"]].to_string())
d["y"] = d["y"].map({"SD": 0, "D": 1, "A": 2, "SA": 3})
d["B"] = (d["group"] == "B").astype(float)
res = OrderedModel(d["y"], d[["B"]],
                   distr="logit").fit(disp=0)
b, se = res.params["B"], res.bse["B"]
print(f"beta {b:.3f}  SE {se:.3f}  "
      f"common OR {np.exp(b):.3f}")
print(f"Wald 95% CI for OR: {np.exp(b - 1.96*se):.3f}"
      f" to {np.exp(b + 1.96*se):.3f}")
thr = res.model.transform_threshold_params(
    res.params[1:])[1:-1]
print("thresholds:",
      " ".join(f"{t:.3f}" for t in thr))
p = res.predict(exog=pd.DataFrame({"B": [0.0, 1.0]}))
print("predicted A shares SD D A SA:",
      " ".join(f"{v:.3f}" for v in p.iloc[0]))
print("predicted B shares SD D A SA:",
      " ".join(f"{v:.3f}" for v in p.iloc[1]))
print("Python statsmodels", statsmodels.__version__,
      "| pandas", pd.__version__)
