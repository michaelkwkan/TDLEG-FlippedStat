"""Correlation PCA of synthetic neighbourhoods (Topic E4.3)."""
import platform
import numpy as np
import pandas as pd

d = pd.read_csv("data/neighbourhoods_synthetic.csv")
print("rows:", len(d), " cols:", d.shape[1],
      " missing cells:", int(d.isna().sum().sum()))
print("means:", np.round(d.mean().to_numpy(), 2))
print("SDs (ddof=1):", np.round(d.std(ddof=1).to_numpy(), 2))
Z = ((d - d.mean()) / d.std(ddof=1)).to_numpy()
cor = np.corrcoef(Z, rowvar=False)
w, V = np.linalg.eigh(cor)
order = np.argsort(w)[::-1]
w, V = w[order], V[:, order]
scores = Z @ V
# sign convention: density on PC1 +, commute on PC2 +
if V[2, 0] < 0:
    V[:, 0] *= -1; scores[:, 0] *= -1
if V[1, 1] < 0:
    V[:, 1] *= -1; scores[:, 1] *= -1
print("eigenvalues:", np.round(w, 3))
print("variance proportions:", np.round(w / 4, 3))
print("cumulative proportions:", np.round(np.cumsum(w / 4), 3))
print("eigenvector loadings PC1:", np.round(V[:, 0], 2))
print("eigenvector loadings PC2:", np.round(V[:, 1], 2))
print("correlation loadings PC1:", np.round(V[:, 0] * np.sqrt(w[0]), 2))
print("score SDs:", np.round(scores.std(axis=0, ddof=1), 2))
print("PC1 score range:", np.round([scores[:, 0].min(),
                                    scores[:, 0].max()], 2))
recon = scores[:, :2] @ V[:, :2].T
print("k=2 reconstruction RMSE (z-units):",
      round(float(np.sqrt(np.mean((Z - recon) ** 2))), 2))
print("Python", platform.python_version(),
      "| numpy", np.__version__, "| pandas", pd.__version__)
