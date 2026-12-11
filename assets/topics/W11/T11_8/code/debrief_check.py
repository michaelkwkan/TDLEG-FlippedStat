# AI-generated code, checked by running (Python 3.12.3).
# No randomness, so no seed is needed. Run from the topic folder.
import platform
import numpy as np, pandas as pd
from scipy import stats
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/exam_practice_synthetic.csv")
print(f"rows read: {len(d)}")
d.loc[d["score"] == -999, "score"] = np.nan  # -999 codes missing
cc = d.dropna()  # pandas does not drop rows unless asked
print(f"missing score: {d['score'].isna().sum()}; complete rows: {len(cc)}")

def ols(X, y):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    n, p = X.shape
    s2 = resid @ resid / (n - p)              # denominator n - p, stated
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - resid @ resid / ((y - y.mean()) ** 2).sum()
    return beta, se, resid, r2, np.sqrt(s2), n - p

y = cc["score"].to_numpy()
X1 = np.column_stack([np.ones(len(cc)), cc["hours"]])
X2 = np.column_stack([X1, cc["prior"]])
b1, se1, *_ = ols(X1, y)
b2, se2, resid, r2, s, df = ols(X2, y)
print(f"crude hours slope: {b1[1]:.4f} (SE {se1[1]:.4f})")
print(f"adjusted hours slope: {b2[1]:.4f} (SE {se2[1]:.4f})")
print(f"prior coefficient: {b2[2]:.4f} (SE {se2[2]:.4f})")
tcrit = stats.t.ppf(0.975, df)
print(f"95% t interval (df {df}): {b2[1]-tcrit*se2[1]:.4f} to {b2[1]+tcrit*se2[1]:.4f}")
adj_r2 = 1 - (1 - r2) * (len(cc) - 1) / df
print(f"R2 {r2:.4f}; adjusted R2 {adj_r2:.4f}; residual SD {s:.4f} (n-p = {df})")
r = np.corrcoef(cc["hours"], cc["prior"])[0, 1]
print(f"corr(hours, prior) {r:.4f}; VIF(hours) {1/(1-r**2):.4f}")
H = X2 @ np.linalg.inv(X2.T @ X2) @ X2.T
lev = np.diag(H)
std = resid / (s * np.sqrt(1 - lev))
print(f"max |std resid| {np.abs(std).max():.4f}; max leverage {lev.max():.4f}; guide 2p/n {2*3/len(cc):.4f}")
print(f"numpy std(resid) ddof=0 default: {resid.std():.4f} (not the residual SD)")
