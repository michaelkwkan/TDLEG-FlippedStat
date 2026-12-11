# AI-generated follow-up code, checked by running.
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.miscmodels.ordinal_model import (
    OrderedModel,
)

d = pd.read_csv("data/satisfaction_synthetic.csv")
d["y"] = d["y"].map({"SD": 0, "D": 1, "A": 2, "SA": 3})
d["B"] = (d["group"] == "B").astype(float)
d["A"] = 1.0 - d["B"]
rev = OrderedModel(d["y"], d[["A"]],
                   distr="logit").fit(disp=0)
print(f"reversed A vs B: beta {rev.params['A']:.3f}  "
      f"OR {np.exp(rev.params['A']):.3f}")
for k, lab in [(0, "above SD"), (1, "above D"),
               (2, "above A")]:
    y = (d["y"] > k).astype(float)
    r = sm.Logit(y, sm.add_constant(d[["B"]])).fit(
        disp=0)
    print(f"cut {lab}: slope {r.params['B']:.3f}  "
          f"OR {np.exp(r.params['B']):.3f}")
res = OrderedModel(d["y"], d[["B"]],
                   distr="logit").fit(disp=0)
print(f"shared slope {res.params['B']:.3f}  "
      f"common OR {np.exp(res.params['B']):.3f}")
p = res.predict(exog=pd.DataFrame({"B": [0.0, 1.0]}))
print("predicted A:", " ".join(
    f"{v:.3f}" for v in p.iloc[0]))
print("predicted B:", " ".join(
    f"{v:.3f}" for v in p.iloc[1]))
