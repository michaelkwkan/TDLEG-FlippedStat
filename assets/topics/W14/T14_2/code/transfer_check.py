# AI-generated code, checked by running (Python 3.12.3).
# Packages: pandas 2.1.4, numpy 1.26.4, scipy 1.11.4.
import numpy as np, pandas as pd
from scipy import stats

def ols(X, y):
    X = np.column_stack([np.ones(len(y)), X])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b; dof = len(y) - X.shape[1]
    cov = (e @ e / dof) * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov)); tc = stats.t.ppf(0.975, dof)
    return b, se, e, dof, tc

def report(label, df, cols, coach_j=3):
    b, se, e, dof, tc = ols(df[cols].to_numpy(float),
                            df["performance"].to_numpy(float))
    coach = f" coach {b[coach_j]:.2f}" if coach_j else ""
    print(f"{label:<24} hours {b[1]:5.2f} (95% CI {b[1]-tc*se[1]:.2f} "
          f"to {b[1]+tc*se[1]:.2f}){coach} n={len(df)}")
    return b, se, e, dof, tc

d = pd.read_csv("data/transfer_athletes_synthetic.csv")
print("rows:", len(d)); print(d.isna().sum().to_string())
cc = d.dropna().reset_index(drop=True)
print("complete cases:", len(cc))
cols = ["hours", "baseline", "coach"]
b, se, e, dof, tc = report("primary", cc, cols)
def resid(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
Z = cc[["baseline", "coach"]].to_numpy(float)
ry = resid(cc["performance"].to_numpy(float), Z)
rh = resid(cc["hours"].to_numpy(float), Z)
print(f"FWL residual-on-residual slope: {rh @ ry / (rh @ rh):.4f}")
imp = d[d["performance"].notna()].copy()
imp["hours"] = imp["hours"].fillna(d["hours"].mean())
report("mean-impute hours", imp, cols)
X = np.column_stack([np.ones(len(cc)), cc[cols].to_numpy(float)])
H = np.sum(X @ np.linalg.inv(X.T @ X) * X, axis=1)
r = e / (np.sqrt(e @ e / dof) * np.sqrt(1 - H))
report("drop flagged row", cc.drop(index=int(np.argmax(np.abs(r)))), cols)
report("drop coaching", cc, ["hours", "baseline"], coach_j=0)
med = cc["baseline"].median()
print(f"complete-case median baseline: {med:.1f}")
report("baseline below median", cc[cc["baseline"] < med], cols)
report("baseline at/above median", cc[cc["baseline"] >= med], cols)
