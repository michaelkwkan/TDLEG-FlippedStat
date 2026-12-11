# Choosing a test (paired commute): AI-generated, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/commute_paired_synthetic.csv")
print("rows (pairs):", len(d), "missing cells:", int(d.isna().sum().sum()))
diff = d["new_route_minutes"] - d["usual_minutes"]  # new minus usual
print(f"mean usual = {d['usual_minutes'].mean():.4f} "
      f"mean new = {d['new_route_minutes'].mean():.4f} "
      f"cor = {d['usual_minutes'].corr(d['new_route_minutes']):.4f}")
print(f"mean diff = {diff.mean():.4f} sd diff = {diff.std(ddof=1):.4f} "
      f"SE = {diff.std(ddof=1) / np.sqrt(len(d)):.4f}")
fit = stats.ttest_rel(d["new_route_minutes"], d["usual_minutes"])
ci = fit.confidence_interval()
print(f"Paired t: t = {fit.statistic:.4f} df = {fit.df:.0f} "
      f"p = {fit.pvalue:.4f} 95% CI = ({ci.low:.4f}, {ci.high:.4f})")
print(f"diff range = ({diff.min():.1f}, {diff.max():.1f}) "
      f"median diff = {diff.median():.1f}")
# Deliberately WRONG: unpaired. scipy pools by default (equal_var=True).
wrong = stats.ttest_ind(d["new_route_minutes"], d["usual_minutes"])
wci = wrong.confidence_interval()
print(f"Unpaired pooled (WRONG here): t = {wrong.statistic:.4f} "
      f"df = {wrong.df:.0f} p = {wrong.pvalue:.4f}")
print(f"wrong 95% CI = ({wci.low:.4f}, {wci.high:.4f})")
