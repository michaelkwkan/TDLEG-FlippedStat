# Paired differences: AI-generated, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy",
      scipy.__version__, "| pandas", pd.__version__,
      "| numpy", np.__version__)
d = pd.read_csv("data/paired_scores_synthetic.csv")
print("rows (pairs):", len(d), "missing cells:",
      int(d.isna().sum().sum()))
diff = d["after"] - d["before"]  # subtraction order fixed
print(f"mean before = {d['before'].mean():.4f} "
      f"mean after = {d['after'].mean():.4f}")
print(f"mean diff = {diff.mean():.4f} "
      f"sd diff = {diff.std(ddof=1):.4f} "
      f"SE = {diff.std(ddof=1)/np.sqrt(len(d)):.4f} "
      f"cor = {d['before'].corr(d['after']):.4f}")
fit = stats.ttest_rel(d["after"], d["before"])
ci = fit.confidence_interval()
print(f"Paired t: t = {fit.statistic:.4f} df = {fit.df:.0f} "
      f"p = {fit.pvalue:.4f} "
      f"95% CI = ({ci.low:.4f}, {ci.high:.4f})")
# Wrong analysis: unpaired, and scipy pools by default.
wrong = stats.ttest_ind(d["after"], d["before"])
wci = wrong.confidence_interval()
print(f"Unpaired pooled (WRONG here): "
      f"t = {wrong.statistic:.4f} df = {wrong.df:.0f} "
      f"p = {wrong.pvalue:.4f} "
      f"95% CI = ({wci.low:.4f}, {wci.high:.4f})")
