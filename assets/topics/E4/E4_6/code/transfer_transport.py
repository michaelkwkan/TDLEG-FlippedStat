# EFA check in Python: scikit-learn FactorAnalysis is maximum
# likelihood extraction and offers varimax/quartimax only, so
# this is an orthogonal check, NOT the oblimin fit prompted.
# AI-generated code, checked by running (Python 3.12.3).
import numpy as np
import pandas as pd
import sklearn
from sklearn.decomposition import FactorAnalysis

d = pd.read_csv("data/transport_synthetic.csv")
print("rows:", len(d), "cols:", d.shape[1])
print("missing per item:", d.isna().sum().tolist())
R = d.corr().values
ev = np.linalg.eigvalsh(R)[::-1]
print("eigenvalues:", np.round(ev, 2))
rng = np.random.default_rng(20261210)
sims = np.array([np.linalg.eigvalsh(np.corrcoef(
    rng.standard_normal((300, 6)), rowvar=False))[::-1]
    for _ in range(2000)])
pa95 = np.percentile(sims, 95, axis=0)
print("parallel-analysis 95th pct:", np.round(pa95, 2))
print("factors retained by parallel analysis:",
      int((ev > pa95).sum()))
X = (d - d.mean()) / d.std(ddof=1)
fa = FactorAnalysis(n_components=2, rotation="varimax",
                    random_state=0).fit(X)
L = fa.components_.T
order = np.argsort(-(L**2).sum(0)); L = L[:, order]
for j in range(2):
    if L[np.argmax(np.abs(L[:, j])), j] < 0:
        L[:, j] = -L[:, j]
print("loadings (varimax, orthogonal check only):")
print(np.round(L, 2))
print("communalities:", np.round((L**2).sum(1), 2))
print("uniquenesses (noise_variance):",
      np.round(fa.noise_variance_, 2))
res = R - (L @ L.T + np.diag(fa.noise_variance_))
np.fill_diagonal(res, 0)
print("largest absolute residual correlation:",
      round(float(np.abs(res).max()), 3))
print("python packages: pandas", pd.__version__,
      "| numpy", np.__version__, "| scikit-learn",
      sklearn.__version__)
