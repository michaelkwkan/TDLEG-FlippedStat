# Transfer: canteen queue waits, unequal n and variances (scipy, statsmodels)
import platform
import pandas as pd, scipy, statsmodels
from scipy import stats
from statsmodels.stats.oneway import anova_oneway
from statsmodels.stats.multicomp import pairwise_tukeyhsd
d = pd.read_csv("data/canteen_queue_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
print(d.groupby("outlet")["wait_min"].agg(["count", "mean", "std"]))
groups = [g["wait_min"].to_numpy() for _, g in
          d.groupby("outlet", sort=False)]
print("classic f_oneway:", stats.f_oneway(*groups))
print("Welch ANOVA:", anova_oneway(groups, use_var="unequal"))
print("Levene (median):", stats.levene(*groups, center="median"))
print(pairwise_tukeyhsd(d["wait_min"], d["outlet"], alpha=0.05))  # pooled: check!
print("Python", platform.python_version(), "scipy", scipy.__version__,
      "statsmodels", statsmodels.__version__)
