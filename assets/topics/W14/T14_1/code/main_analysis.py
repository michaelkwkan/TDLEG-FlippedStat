"""Topic 14.1 main analysis -- AI-generated code, checked by running
(Python 3.12.3; pandas, numpy, scipy)."""
import platform
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/capstone_synthetic.csv")
print(f"rows read: {len(d)}  columns: {d.shape[1]}")
print("missing per column:", dict(d.isna().sum()))
cc = d.dropna(subset=["hours", "prior", "tutor", "score"])
print(f"complete cases: {len(cc)}; tutored {int(cc.tutor.sum())}, "
      f"not {int((1 - cc.tutor).sum())}")

# Block C: Welch -- scipy default is pooled, so equal_var=False is required
a = cc.loc[cc.tutor == 1, "score"]; b = cc.loc[cc.tutor == 0, "score"]
w = stats.ttest_ind(a, b, equal_var=False)
se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
tc = stats.t.ppf(0.975, w.df)
print(f"means: tutored {a.mean():.2f}, not {b.mean():.2f}")
print(f"Welch diff {a.mean()-b.mean():.2f}, t = {w.statistic:.2f}, "
      f"df = {w.df:.1f}, p = {w.pvalue:.3f}")
print(f"Welch 95% CI: {a.mean()-b.mean()-tc*se:.2f} to "
      f"{a.mean()-b.mean()+tc*se:.2f}")

def ols(X, y):
    X = np.column_stack([np.ones(len(y)), X])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ beta; dof = len(y) - X.shape[1]
    s2 = e @ e / dof
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - (e @ e) / (((y - y.mean()) ** 2).sum())
    return beta, se, r2, np.sqrt(s2), dof, stats.t.ppf(0.975, dof), e, X

beta, se, r2, s, dof, tc, e, X = ols(cc[["hours"]].values, cc.score.values)
print(f"crude hours slope {beta[1]:.2f} (SE {se[1]:.2f}), R2 = {r2:.3f}")
beta, se, r2, s, dof, tc, e, X = ols(
    cc[["hours", "prior", "tutor"]].values, cc.score.values)
for name, j in [("intercept", 0), ("hours", 1), ("prior", 2), ("tutor", 3)]:
    print(f"{name}: {beta[j]:.2f} (SE {se[j]:.2f}), "
          f"95% CI {beta[j]-tc*se[j]:.2f} to {beta[j]+tc*se[j]:.2f}")
print(f"adjusted R2 = {r2:.3f}, residual SD = {s:.2f}, df = {dof}")

H = np.sum(X @ np.linalg.inv(X.T @ X) * X, axis=1)
r = e / (s * np.sqrt(1 - H)); D = (r ** 2 / 4) * (H / (1 - H))
print(f"max |std resid| {np.abs(r).max():.2f} "
      f"({int((np.abs(r) > 3).sum())} above 3); max leverage {H.max():.3f}")
print(f"max Cook D {D.max():.2f}; flagged-row Cook D {D[np.argmax(np.abs(r))]:.2f}")

tr = cc[cc.holdout == "train"]; te = cc[cc.holdout == "test"]
bt, *_ = ols(tr[["hours", "prior", "tutor"]].values, tr.score.values)
pred = np.column_stack([np.ones(len(te)), te[["hours", "prior", "tutor"]]]) @ bt
print(f"holdout {len(tr)}/{len(te)}: model RMSE "
      f"{np.sqrt(np.mean((te.score - pred) ** 2)):.2f}, baseline "
      f"{np.sqrt(np.mean((te.score - tr.score.mean()) ** 2)):.2f}")

pool = stats.ttest_ind(a, b, equal_var=True)  # scipy default: pooled
print(f"follow-up pooled: t = {pool.statistic:.2f}, df = {pool.df:.0f}, "
      f"p = {pool.pvalue:.3f}")
keep = np.ones(len(cc), bool); keep[np.argmax(np.abs(r))] = False
b2, *_ = ols(cc[["hours", "prior", "tutor"]].values[keep], cc.score.values[keep])
print(f"follow-up drop flagged (n=204): hours {b2[1]:.2f}, tutor {b2[3]:.2f}")
bq, seq, *_ , dofq, tcq, eq, Xq = ols(
    np.column_stack([cc.hours, cc.hours ** 2, cc.prior, cc.tutor]),
    cc.score.values)
pq = 2 * stats.t.sf(abs(bq[2] / seq[2]), dofq)
print(f"follow-up quadratic: hours {bq[1]:.2f}, hours^2 {bq[2]:.3f} "
      f"(p = {pq:.3f})")
print("Python", platform.python_version())
