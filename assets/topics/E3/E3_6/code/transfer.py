# AI-generated code, checked by running. Manual ridge/lasso:
# scikit-learn is not installed in the pinned Python, so nothing
# here calls it; conversions to its alpha are algebra only.
import numpy as np, pandas as pd, scipy, sys
df = pd.read_csv("data/transfer_demand_synthetic.csv")
feats = [c for c in df.columns if c.startswith("w")]
print(f"rows={len(df)} cols={len(df.columns)} missing={int(df.isna().sum().sum())}")
tr = df[df.split == "train"]; te = df[df.split == "test"]
print(f"train={len(tr)} test={len(te)} p={len(feats)}")
Xtr, ytr = tr[feats].to_numpy(), tr.demand.to_numpy()
Xte, yte = te[feats].to_numpy(), te.demand.to_numpy()
print(f"w01 sd ddof0={Xtr[:,0].std(ddof=0):.4f} ddof1={Xtr[:,0].std(ddof=1):.4f} (numpy default ddof=0; R sd uses ddof=1)")

def ridge(Z, y, lam):  # closed form, intercept removed by centring
    return np.linalg.solve(Z.T @ Z + lam * np.eye(Z.shape[1]), Z.T @ y)
def lasso(Z, y, lam):  # coordinate descent, soft threshold each step
    b = np.zeros(Z.shape[1])
    for _ in range(2000):
        old = b.copy()
        for j in range(len(b)):
            r = y - Z @ b + Z[:, j] * b[j]; rho = Z[:, j] @ r
            b[j] = np.sign(rho) * max(abs(rho) - lam, 0) / (Z[:, j] @ Z[:, j])
        if np.max(np.abs(b - old)) < 1e-10: break
    return b
def fit(kind, Z, y, lam): return ridge(Z, y, lam) if kind == "ridge" else lasso(Z, y, lam)
def cv(kind, lam, leak=False):  # scaler inside folds unless leak=True
    folds = np.array_split(np.arange(len(ytr)), 5); fr = []
    for f in folds:
        t = np.setdiff1d(np.arange(len(ytr)), f)
        src = Xtr if leak else Xtr[t]
        mu, sd = src.mean(0), src.std(0)  # ddof=0, matching the slides
        b = fit(kind, (Xtr[t]-mu)/sd, ytr[t]-ytr[t].mean(), lam)
        pred = ytr[t].mean() + (Xtr[f]-mu)/sd @ b
        fr.append(np.sqrt(np.mean((ytr[f]-pred)**2)))
    fr = np.array(fr)
    return fr.mean(), fr.std(ddof=1)/np.sqrt(5), float(np.sqrt(np.mean(fr**2)))
mu, sd = Xtr.mean(0), Xtr.std(0); Z, Zte = (Xtr-mu)/sd, (Xte-mu)/sd
yc = ytr - ytr.mean()
for kind, grid in [("ridge", [1,3,10,30,100,300]), ("lasso", [1,3,10,25,40,60])]:
    rows = [(lam, *cv(kind, lam)) for lam in grid]
    for lam, mean, se, pooled in rows:
        print(f"{kind} lambda={lam:>6g} cv_mean_rmse={mean:.4f} se={se:.4f} pooled={pooled:.4f}")
    best = min(rows, key=lambda r: r[1]); thresh = best[1] + best[2]
    one_se = max(r[0] for r in rows if r[1] <= thresh)
    for lab, lam in [("lambda_min", best[0]), ("one_se", one_se)]:
        b = fit(kind, Z, yc, lam); nnz = int((abs(b) > 1e-6).sum())
        alpha = lam if kind == "ridge" else lam/len(ytr)
        rmse = np.sqrt(np.mean((yte-(ytr.mean()+Zte@b))**2))
        print(f"{kind} {lab}={lam:g} nnz={nnz} sklearn_alpha={alpha:.4f} oracle_test_rmse={rmse:.4f}")
b_ols, *_ = np.linalg.lstsq(Z, yc, rcond=None)
print(f"ols oracle_test_rmse={np.sqrt(np.mean((yte-(ytr.mean()+Zte@b_ols))**2)):.4f} nnz={len(feats)}")
b40 = lasso(Z, yc, 40)
kept = ", ".join(f"w{j+1:02d}={v:.2f}" for j, v in enumerate(b40) if abs(v) > 1e-6)
print(f"lasso lambda=40 kept: {kept}")
print(f"follow-up convention trap: lasso lambda=10/70 nnz={int((abs(lasso(Z,yc,10/70))>1e-6).sum())} (alpha used as lambda)")
print(f"follow-up leak check: ridge lambda=10 pooled cv honest={cv('ridge',10)[2]:.4f} scaler-outside={cv('ridge',10,leak=True)[2]:.4f}")
print(f"versions: python {sys.version.split()[0]} numpy {np.__version__} pandas {pd.__version__} scipy {scipy.__version__}")
