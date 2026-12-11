"""Figure CSVs for Topic E3.6, computed from the shipped dataset
with the same manual ridge/lasso as code/regularised.py.
Every plotted point comes from these files via addplot table."""
import pathlib
import numpy as np, pandas as pd
here = pathlib.Path(__file__).resolve().parent.parent
df = pd.read_csv(here / "data/sparse_score_synthetic.csv")
feats = [c for c in df.columns if c.startswith("x")]
tr, te = df[df.split == "train"], df[df.split == "test"]
Xtr, ytr = tr[feats].to_numpy(), tr.score.to_numpy()
Xte, yte = te[feats].to_numpy(), te.score.to_numpy()
def ridge(Z, y, lam): return np.linalg.solve(Z.T @ Z + lam*np.eye(Z.shape[1]), Z.T @ y)
def lasso(Z, y, lam):
    b = np.zeros(Z.shape[1])
    for _ in range(2000):
        old = b.copy()
        for j in range(len(b)):
            r = y - Z @ b + Z[:, j]*b[j]; rho = Z[:, j] @ r
            b[j] = np.sign(rho)*max(abs(rho)-lam, 0)/(Z[:, j] @ Z[:, j])
        if np.max(np.abs(b-old)) < 1e-10: break
    return b
mu, sd = Xtr.mean(0), Xtr.std(0)
Z, Zte, yc = (Xtr-mu)/sd, (Xte-mu)/sd, ytr-ytr.mean()
def rmse(b): return float(np.sqrt(np.mean((yte-(ytr.mean()+Zte@b))**2)))
pd.DataFrame({"lambda": [0.1,10,20,50,100],
              "rmse": [rmse(ridge(Z,yc,l)) for l in [0.1,10,20,50,100]]}
             ).to_csv(here/"data/fig_oracle_ridge.csv", index=False)
pd.DataFrame({"lambda": [1,10,25,40],
              "rmse": [rmse(lasso(Z,yc,l)) for l in [1,10,25,40]]}
             ).to_csv(here/"data/fig_oracle_lasso.csv", index=False)
def cv_mean(kind, lam):
    fr = []
    for f in np.array_split(np.arange(len(ytr)), 5):
        t = np.setdiff1d(np.arange(len(ytr)), f)
        m, s = Xtr[t].mean(0), Xtr[t].std(0)
        fit = ridge if kind == "ridge" else lasso
        b = fit((Xtr[t]-m)/s, ytr[t]-ytr[t].mean(), lam)
        fr.append(np.sqrt(np.mean((ytr[f]-(ytr[t].mean()+(Xtr[f]-m)/s@b))**2)))
    return float(np.mean(fr))
for kind, grid in [("ridge",[1,3,10,30,100,300]), ("lasso",[1,3,10,25,40,60])]:
    pd.DataFrame({"lambda": grid, "cv_rmse": [cv_mean(kind,l) for l in grid]}
                 ).to_csv(here/f"data/fig_cv_{kind}.csv", index=False)
# orthonormal toy: OLS (3,0.4); ridge lambda=1 halves; lasso lambda=0.5 thresholds
pd.DataFrame({"x": [1,2], "ols": [3.0,0.4], "ridge": [1.5,0.2], "lasso": [2.5,0.0]}
             ).to_csv(here/"data/fig_toy_shrinkage.csv", index=False)
# stipulated 1-SE teaching table (synthetic scenario inputs)
pd.DataFrame({"lambda": [1,3,10,30,100,300],
              "rmse": [7.9,7.1,6.6,6.45,6.55,7.0]}
             ).to_csv(here/"data/fig_one_se.csv", index=False)
print("figure CSVs written")
