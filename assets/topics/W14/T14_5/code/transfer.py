# Transfer briefing check: AI-generated code, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/library_transfer_synthetic.csv")
print("rows:", len(d), "missing hours:", int(d.hours.isna().sum()),
      "missing prior:", int(d.prior.isna().sum()),
      "missing score:", int(d.score.isna().sum()))
cc = d.dropna()
print("complete cases analysed:", len(cc), "of", len(d))
X = np.c_[np.ones(len(cc)), cc.hours, cc.prior]; y = cc.score.to_numpy()
b = np.linalg.lstsq(X, y, rcond=None)[0]
e = y - X @ b; df = len(cc) - 3
se = np.sqrt(np.diag((e @ e / df) * np.linalg.inv(X.T @ X)))
tcrit = stats.t.ppf(0.975, df)
print(f"adjusted slope hours = {b[1]:.4f} points per hour")
print(f"SE = {se[1]:.4f}  t = {b[1]/se[1]:.4f}  df = {df}")
print(f"95% CI = ({b[1]-tcrit*se[1]:.4f}, {b[1]+tcrit*se[1]:.4f}); "
      f"prior coef = {b[2]:.4f}")
