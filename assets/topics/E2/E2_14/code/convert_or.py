# AI-generated code, checked by running (Python 3.12.3)
import numpy as np
import pandas as pd

d = pd.read_csv("data/baseline_grid_synthetic.csv")
print("rows:", len(d), "missing baseline_risk:",
      int(d["baseline_risk"].isna().sum()),
      "missing odds_ratio:", int(d["odds_ratio"].isna().sum()))

def risk1(p0, OR):
    return OR * p0 / (1 - p0 + OR * p0)

d["p1"] = risk1(d["baseline_risk"], d["odds_ratio"])
d["rr"] = d["p1"] / d["baseline_risk"]
d["rd_pp"] = 100 * (d["p1"] - d["baseline_risk"])
print(d.round(4).to_string(index=False))
ci = risk1(0.35, np.array([0.85, 2.70]))  # Wald CI endpoints
print(f"at p0=0.35, Wald CI converts to p1 in ({ci[0]:.4f}, {ci[1]:.4f})")
print(f"risk difference in ({100*(ci[0]-0.35):.2f}, "
      f"{100*(ci[1]-0.35):+.2f}) percentage points")
rd = (d["p1"] - d["baseline_risk"]).to_numpy()
print(f"sd of RDs, numpy ddof=0 default: {rd.std():.4f}")
print(f"sd of RDs, pandas ddof=1 default: {pd.Series(rd).std():.4f}")
print(f"median RD (linear interpolation): {np.median(rd):.4f}")
