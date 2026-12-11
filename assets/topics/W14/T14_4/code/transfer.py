# Method transfer: AI-generated, checked by running.
import sys, numpy, pandas, scipy
from scipy import stats
print("Python", sys.version.split()[0], "pandas",
      pandas.__version__, "scipy", scipy.__version__)
d = pandas.read_csv("data/transfer_workshop_synthetic.csv")
print("rows in file:", len(d),
      "missing sessions/baseline/outcome:",
      int(d.sessions.isna().sum()),
      int(d.baseline.isna().sum()),
      int(d.outcome.isna().sum()))
cc = d.dropna()
print("complete rows analysed:", len(cc))
X = numpy.column_stack([numpy.ones(len(cc)),
                        cc.sessions, cc.baseline])
y = cc.outcome.to_numpy()
b = numpy.linalg.lstsq(X, y, rcond=None)[0]
e = y - X @ b; dof = len(cc) - 3
se = numpy.sqrt(numpy.diag((e @ e / dof)
                * numpy.linalg.inv(X.T @ X)))
tcrit = stats.t.ppf(0.975, dof)
r2 = 1 - e @ e / ((y - y.mean()) ** 2).sum()
print(f"adjusted sessions coef = {b[1]:.4f} "
      f"SE = {se[1]:.4f} df = {dof}")
print(f"95% CI = ({b[1]-tcrit*se[1]:.4f},"
      f"{b[1]+tcrit*se[1]:.4f})  R-squared = {r2:.4f}")
