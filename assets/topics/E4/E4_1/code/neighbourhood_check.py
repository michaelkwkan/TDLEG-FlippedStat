# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4). Run from the topic folder.
import numpy as np, pandas as pd
d = pd.read_csv("data/neighbourhoods_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
print("means:", " ".join(f"{v:.4f}" for v in d.mean()))
# pandas std defaults to ddof=1 (n - 1), like R sd().
print("sds (ddof=1):", " ".join(f"{v:.4f}" for v in d.std(ddof=1)))
# numpy std defaults to ddof=0: printed so the default is never silent.
print("rent sd (ddof=0):", f"{np.std(d.rent, ddof=0):.4f}")
print("cov rent-density:", f"{d.cov().loc['rent', 'density']:.4f}")
print("cor rent-density:", f"{d.corr().loc['rent', 'density']:.4f}")
print("z for rent = 20:",
      f"{(20 - d.rent.mean()) / d.rent.std(ddof=1):.4f}")
# PCA on the correlation matrix via numpy eigen-decomposition.
vals, vecs = np.linalg.eigh(d.corr().to_numpy())
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
print("eigenvalues:", " ".join(f"{v:.4f}" for v in vals))
print("variance shares:", " ".join(f"{v:.4f}" for v in vals / vals.sum()))
load1 = vecs[:, 0]
if load1[0] < 0:
    load1 = -load1  # sign convention: rent loading positive
print("PC1 loadings:", " ".join(f"{v:.4f}" for v in load1))
print("PC1 share:", f"{vals[0] / vals.sum():.4f}")
