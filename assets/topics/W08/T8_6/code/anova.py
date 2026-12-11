# Classic one-way ANOVA + assumption checks (pandas, scipy, statsmodels)
import platform
import pandas as pd, scipy, statsmodels
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import ols
from statsmodels.stats.oneway import anova_oneway
d = pd.read_csv("data/quiz_formats_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
print(d.groupby("format")["score"].agg(["count", "mean", "std"]))
groups = [g["score"].to_numpy() for _, g in d.groupby("format")]
print("scipy f_oneway (classic, pooled):", stats.f_oneway(*groups))
fit = ols("score ~ C(format)", data=d).fit()
print(sm.stats.anova_lm(fit, typ=1))           # Type I SS (one factor: typ irrelevant)
print("Welch ANOVA:", anova_oneway(groups, use_var="unequal"))
print("Shapiro-Wilk residuals:", stats.shapiro(fit.resid))
print("Levene (median):", stats.levene(*groups, center="median"))
print("Bartlett:", stats.bartlett(*groups))
print("Python", platform.python_version(), "scipy", scipy.__version__,
      "statsmodels", statsmodels.__version__)
