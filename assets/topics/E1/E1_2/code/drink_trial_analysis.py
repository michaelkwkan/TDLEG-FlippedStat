# Drink trial: two-sample comparison (pandas, scipy)
import pandas as pd
from scipy import stats

d = pd.read_csv("data/drink_trial_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
drink = d.loc[d.group == "drink", "improvement"]
placebo = d.loc[d.group == "placebo", "improvement"]
for name, x in [("drink", drink), ("placebo", placebo)]:
    print(name, "n", len(x), "mean", round(x.mean(), 2),
          "sd", round(x.std(ddof=1), 2),
          "median", round(x.median(), 2))
# Welch: scipy needs equal_var=False explicitly
welch = stats.ttest_ind(drink, placebo, equal_var=False)
ci = welch.confidence_interval()
print(f"Welch: diff {drink.mean()-placebo.mean():.2f}, "
      f"95% CI ({ci.low:.2f}, {ci.high:.2f})")
print(f"Welch t = {welch.statistic:.2f}, "
      f"df = {welch.df:.2f}, p = {welch.pvalue:.4f}")
# Pooled: this is the scipy default (equal_var=True)
pooled = stats.ttest_ind(drink, placebo)
pci = pooled.confidence_interval()
print(f"Pooled: 95% CI ({pci.low:.2f}, {pci.high:.2f}), "
      f"df = {pooled.df:.0f}, p = {pooled.pvalue:.4f}")
import sys; print("Python", sys.version.split()[0])
