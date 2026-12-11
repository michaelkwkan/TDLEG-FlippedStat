"""PCA of the synthetic student survey (correlation matrix)."""
import platform

import numpy as np
import pandas as pd

survey = pd.read_csv("data/pca_survey_synthetic.csv")
print("rows:", len(survey), " columns:", survey.shape[1])
print("missing per column:", survey.isna().sum().tolist())
# Standardise ourselves: ddof=1 matches R's sd (numpy defaults to ddof=0).
z = (survey - survey.mean()) / survey.std(ddof=1)
corr = np.corrcoef(z, rowvar=False)
eigenvalues, vectors = np.linalg.eigh(corr)  # ascending order!
order = np.argsort(eigenvalues)[::-1]
eigenvalues, vectors = eigenvalues[order], vectors[:, order]
print("eigenvalues:", np.round(eigenvalues, 3),
      " sum:", round(eigenvalues.sum(), 3))
shares = 100 * eigenvalues / eigenvalues.sum()
print("variance shares %:", np.round(shares, 1))
print("cumulative %:", np.round(np.cumsum(shares), 1))
# Sign convention: study positive on PC1, social positive on PC2.
if vectors[0, 0] < 0:
    vectors[:, 0] *= -1
if vectors[3, 1] < 0:
    vectors[:, 1] *= -1
loadings = vectors * np.sqrt(eigenvalues)
print("PC1 loadings:", np.round(loadings[:, 0], 2))
print("PC2 loadings:", np.round(loadings[:, 1], 2))
print("communalities k=2:",
      np.round((loadings[:, :2] ** 2).sum(axis=1), 2))
scores2 = z.to_numpy() @ vectors[:, 1]
print("PC2 scores: mean", round(scores2.mean(), 3),
      " variance", round(scores2.var(ddof=1), 3))
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
