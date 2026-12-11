# Method transfer (cycling): AI-generated, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy",
      scipy.__version__, "| pandas", pd.__version__,
      "| numpy", np.__version__)
d = pd.read_csv("data/cycling_transfer_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
print(d.groupby("route")["minutes"]
        .agg(["count", "mean", "std"]).round(4))
a = d.loc[d.route == "riverside", "minutes"]
b = d.loc[d.route == "road", "minutes"]
# equal_var=False selects Welch; omitting it pools (default).
fit = stats.ttest_ind(a, b, equal_var=False)
ci = fit.confidence_interval()
print(f"Welch riverside - road: diff = {a.mean()-b.mean():.4f} "
      f"t = {fit.statistic:.4f} df = {fit.df:.2f} "
      f"p = {fit.pvalue:.4f} "
      f"95% CI = ({ci.low:.4f}, {ci.high:.4f})")
