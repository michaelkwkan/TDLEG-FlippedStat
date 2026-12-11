# Simple linear model: AI-generated code, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| numpy",
      np.__version__, "| pandas", pd.__version__,
      "| scipy", scipy.__version__)
d = pd.read_csv("data/study_hours_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
x, y = d["study_hours"], d["quiz_score"]
print("study_hours range:", x.min(), x.max(), "mean:", x.mean())
print("quiz_score range:", y.min(), y.max(), "mean:", y.mean())
b, a = np.polyfit(x, y, 1)  # polyfit returns SLOPE first
print(f"a = {a:.4f} marks, b = {b:.4f} marks per hour")
print(f"fitted at mean x = 6.5: {a + b * x.mean():.4f} marks")
r = y - (a + b * x)
print(f"student 6: fitted = {a + b * 6:.4f}, "
      f"residual = {r.iloc[5]:.4f}")
print("residual signs in x order:",
      "".join("+" if v > 0 else "-" for v in r))
print(f"mean |residual| halves: {r.iloc[:6].abs().mean():.4f}"
      f" / {r.iloc[6:].abs().mean():.4f} marks")
print(f"residual SD (n-2) = "
      f"{np.sqrt((r**2).sum() / (len(d) - 2)):.4f} marks")
print(f"numpy std ddof=1 (wrong denominator) = "
      f"{np.std(r, ddof=1):.4f} marks")
lr = stats.linregress(x, y)
print(f"linregress check: slope = {lr.slope:.4f}, "
      f"intercept = {lr.intercept:.4f}")
