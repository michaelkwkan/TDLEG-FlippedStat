"""Topic E4.2: matrices, standardisation, distances.
AI-generated code, checked by running (Python 3.12.3,
pandas 2.1.4, numpy 1.26.4, scipy 1.11.4)."""
import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist

d = pd.read_csv("data/neighbourhoods_synthetic.csv")
print("rows", len(d), "cols", d.shape[1])
print("missing per column:", d.isna().sum().tolist())
print("means:", d.mean().round(2).tolist())
print("SDs (ddof=1):", d.std(ddof=1).round(3).tolist())
print("covariance matrix:\n", d.cov().round(2).to_string())
print("correlation matrix:\n", d.corr().round(2).to_string())
print("numpy corrcoef rent-density:",
      round(np.corrcoef(d["rent"], d["density"])[0, 1], 2))
print("z for rent = 20:",
      round((20 - d["rent"].mean()) / d["rent"].std(ddof=1), 2))
prof = pd.DataFrame([[18, 30, 20, 15], [15, 45, 12, 25],
                     [17, 32, 9, 30]],
                    index=list("ABC"), columns=d.columns)
Zp = (prof - d.mean()) / d.std(ddof=1)  # file means/SDs, not profile SDs
print("standardised profiles:\n", Zp.round(2).to_string())
print("Euclidean A-B, A-C, B-C:", np.round(pdist(Zp), 2))
print("Manhattan A-B, A-C, B-C:",
      np.round(pdist(Zp, metric="cityblock"), 2))
print("raw Euclidean A-B, A-C:", np.round(pdist(prof)[:2], 2))
diff = (Zp.loc["A"] - Zp.loc["B"]).to_numpy()
print("Mahalanobis A-B:",
      round(float(np.sqrt(diff @ np.linalg.inv(d.corr()) @ diff)), 2))
za, zb = Zp.loc["A"].to_numpy(), Zp.loc["B"].to_numpy()
print("cosine(zA, zB):",
      round(float(za @ zb / (np.linalg.norm(za) * np.linalg.norm(zb))), 3))
# Default check: pandas std ddof=1; numpy std defaults to ddof=0,
# the same denominator sklearn StandardScaler uses (not run here).
print("rent SD ddof=1 vs ddof=0:",
      round(d["rent"].std(ddof=1), 3), round(float(np.std(d["rent"])), 3))
