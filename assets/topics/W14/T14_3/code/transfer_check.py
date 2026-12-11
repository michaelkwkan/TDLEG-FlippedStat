# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, scipy 1.11.4). Method-transfer exercise, same workflow.
import numpy as np, pandas as pd
from scipy import stats
d = pd.read_csv("data/transfer_bridges_synthetic.csv")
print("rows in file:", len(d))
print("missing defects/inspections/age:", int(d.defects.isna().sum()),
      int(d.inspections.isna().sum()), int(d.age.isna().sum()))
cc = d.dropna()
print("complete rows analysed:", len(cc))
def ols(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    df = len(y) - X.shape[1]
    se = np.sqrt(np.diag((e @ e / df) * np.linalg.inv(X.T @ X)))
    return b, se, e, df
y = cc.defects.to_numpy(); one = np.ones(len(cc))
bc, sec, _, _ = ols(np.c_[one, cc.inspections], y)
b, se, e, df = ols(np.c_[one, cc.inspections, cc.age], y)
t = b[1] / se[1]; crit = stats.t.ppf(0.975, df)
print(f"crude slope: {bc[1]:.3f} (SE {sec[1]:.3f})")
print(f"adjusted slope: {b[1]:.3f} (SE {se[1]:.3f}) t = {t:.2f} df = {df}")
print(f"95% t CI: ({b[1]-crit*se[1]:.2f}, {b[1]+crit*se[1]:.2f})"
      f"  p = {2*stats.t.sf(abs(t), df):.2g}")
print(f"age coef: {b[2]:.3f}  R-squared: {1-e@e/((y-y.mean())**2).sum():.3f}")
