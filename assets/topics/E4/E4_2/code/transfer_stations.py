"""Topic E4.2 method transfer: synthetic stations.
AI-generated code, checked by running (Python 3.12.3,
pandas 2.1.4, numpy 1.26.4, scipy 1.11.4)."""
import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist

d = pd.read_csv("data/stations_synthetic.csv")
print("rows", len(d), "missing:", d.isna().sum().tolist())
print("means:", d.mean().round(1).tolist())
print("SDs (ddof=1):", d.std(ddof=1).round(1).tolist())
print("correlation matrix:\n", d.corr().round(2).to_string())
prof = pd.DataFrame([[20000, 19000, 2, 80], [8000, 8200, 0, 45],
                     [21000, 15000, 3, 60]],
                    index=list("PQR"), columns=d.columns)
Zp = (prof - d.mean()) / d.std(ddof=1)
print("Euclidean P-Q, P-R, Q-R:", np.round(pdist(Zp), 2))
print("Manhattan P-Q, P-R, Q-R:",
      np.round(pdist(Zp, metric="cityblock"), 2))
print("raw Euclidean P-Q, P-R:", np.round(pdist(prof)[:2], 0))
