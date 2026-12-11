"""Method-transfer answer code -- checked by running (Python 3.12.3)."""
import numpy as np
import pandas as pd
from scipy import stats

d = pd.read_csv("data/transfer_workshop.csv")
print("missing per column:", dict(d.isna().sum()))
cc = d.dropna()
print(f"complete cases: {len(cc)}")
a = cc.loc[cc.workshop == 1, "quiz"]; b = cc.loc[cc.workshop == 0, "quiz"]
w = stats.ttest_ind(a, b, equal_var=False)  # scipy default is pooled
print(f"Welch gap {a.mean()-b.mean():.2f}, t = {w.statistic:.2f}, "
      f"df = {w.df:.1f}, p = {w.pvalue:.3f}")
X = np.column_stack([np.ones(len(cc)),
                     cc[["revision_hours", "prior", "workshop"]]])
beta = np.linalg.lstsq(X, cc.quiz, rcond=None)[0]
e = cc.quiz.values - X @ beta; dof = len(cc) - 4
s2 = e @ e / dof
se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
tc = stats.t.ppf(0.975, dof)
for name, j in [("intercept", 0), ("revision_hours", 1),
                ("prior", 2), ("workshop", 3)]:
    print(f"{name}: {beta[j]:.2f} (SE {se[j]:.2f}), "
          f"95% CI {beta[j]-tc*se[j]:.2f} to {beta[j]+tc*se[j]:.2f}")
r2 = 1 - (e @ e) / (((cc.quiz - cc.quiz.mean()) ** 2).sum())
print(f"R2 = {r2:.3f}, residual SD = {np.sqrt(s2):.2f}, df = {dof}")
