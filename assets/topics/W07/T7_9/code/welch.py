# Welch difference of means: AI-generated, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy",
      scipy.__version__, "| pandas", pd.__version__,
      "| numpy", np.__version__)
d = pd.read_csv("data/tutorial_scores_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
print(d.groupby("tutorial_group")["score"]
        .agg(["count", "mean", "std"]).round(4))
a = d.loc[d.tutorial_group == "A", "score"]
b = d.loc[d.tutorial_group == "B", "score"]
# scipy default is POOLED (equal_var=True); switch it off.
welch = stats.ttest_ind(a, b, equal_var=False)
pooled = stats.ttest_ind(a, b)  # default, comparison only
for name, r in [("Welch (equal_var=False)", welch),
                ("Pooled (scipy default)", pooled)]:
    ci = r.confidence_interval()
    print(f"{name}: diff = {a.mean()-b.mean():.4f} "
          f"t = {r.statistic:.4f} df = {r.df:.2f} "
          f"p = {r.pvalue:.4f} "
          f"95% CI = ({ci.low:.4f}, {ci.high:.4f})")
se = np.sqrt(a.var(ddof=1)/30 + b.var(ddof=1)/24)
print(f"SE Welch = {se:.4f} marks; order A - B")
