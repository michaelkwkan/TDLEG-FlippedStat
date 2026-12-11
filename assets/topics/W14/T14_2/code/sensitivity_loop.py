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
    return b, se, cov, e, dof, tc

def report(label, df, cols, j=1, scale=1.0, tutor_j=3):
    b, se, cov, e, dof, tc = ols(df[cols].to_numpy(float),
                                 df["score"].to_numpy(float))
    tut = f" tutor {b[tutor_j]:.2f}" if tutor_j else ""
    print(f"{label:<22} hours {b[j]*scale:5.2f} (95% CI "
          f"{(b[j]-tc*se[j])*scale:.2f} to {(b[j]+tc*se[j])*scale:.2f})"
          f"{tut} n={len(df)}")
    return b, se, cov, e, dof, tc

d = pd.read_csv("data/capstone_synthetic.csv")
print("rows:", len(d)); print(d.isna().sum().to_string())
cc = d.dropna(subset=["hours", "prior", "tutor", "score"]).reset_index(drop=True)
print("complete cases:", len(cc))
cols = ["hours", "prior", "tutor"]
b, se, cov, e, dof, tc = report("primary", cc, cols)
# 1: mean-impute missing hours (score-missing rows stay out).
imp = d[d["score"].notna()].copy()
imp["hours"] = imp["hours"].fillna(d["hours"].mean())
print(f"imputed hours value: {d['hours'].mean():.2f} "
      f"over {d['hours'].notna().sum()} observed")
report("mean-impute hours", imp, cols)
# 2: drop largest absolute standardised residual.
X = np.column_stack([np.ones(len(cc)), cc[cols].to_numpy(float)])
H = np.sum(X @ np.linalg.inv(X.T @ X) * X, axis=1)
s = np.sqrt(e @ e / dof); r = e / (s * np.sqrt(1 - H))
k = int(np.argmax(np.abs(r)))
cook = (r**2 / 4) * (H / (1 - H))
print(f"flagged row: score {cc['score'][k]:.1f}, Cook D {cook[k]:.2f}")
report("drop flagged row", cc.drop(index=k), cols)
# 3: functional form; convert to marginal effect at 6 hours.
lg = cc.assign(logh=np.log1p(cc["hours"]))
bl, *_ = report("log marginal at 6h", lg, ["logh", "prior", "tutor"],
                scale=1/7)
print(f"log(1+hours) coef {bl[1]:.2f} per log-unit, tutor {bl[3]:.2f}")
qd = cc.assign(hours2=cc["hours"]**2)
bq, seq, covq, eq, dofq, tcq = ols(
    qd[["hours", "hours2", "prior", "tutor"]].to_numpy(float),
    qd["score"].to_numpy(float))
pq = 2 * stats.t.sf(abs(bq[2] / seq[2]), dofq)
print(f"quadratic: hours {bq[1]:.2f}, hours^2 {bq[2]:.3f} (p = {pq:.3f})")
g = np.array([0, 1, 12, 0, 0]); marg = g @ bq
sem = float(np.sqrt(g @ covq @ g))
print(f"{'quadratic at 6h':<22} hours {marg:5.2f} (95% CI "
      f"{marg-tcq*sem:.2f} to {marg+tcq*sem:.2f}) n={len(cc)}")
# 4: drop tutor from the covariate set.
report("drop tutoring", cc, ["hours", "prior"], tutor_j=0)
# 5: subgroups split at prior 62 (near the median).
print(f"complete-case median prior: {cc['prior'].median():.1f}")
report("prior below 62", cc[cc["prior"] < 62], cols)
report("prior 62 or above", cc[cc["prior"] >= 62], cols)
for lab, sub in [("below", cc[cc["prior"] < 62]),
                 ("above", cc[cc["prior"] >= 62])]:
    bs, ses, covs, es, dofs, tcs = ols(sub[cols].to_numpy(float),
                                       sub["score"].to_numpy(float))
    print(f"tutoring prior {lab} 62: {bs[3]:.2f} (95% CI "
          f"{bs[3]-tcs*ses[3]:.2f} to {bs[3]+tcs*ses[3]:.2f}) n={len(sub)}")
