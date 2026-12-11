# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# statsmodels 0.15.0, scipy 1.11.4). Run from the topic folder.
import numpy as np, pandas as pd, statsmodels
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from scipy import stats
d = pd.read_csv("data/transfer_field_trial_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print(pd.crosstab(d.block, d.regime))
fit = smf.ols("yield_kg ~ C(block) + C(regime)", data=d).fit()
print(anova_lm(fit, typ=1).round(4))
m = d.groupby("regime").yield_kg.mean()[["control", "standard",
                                         "enhanced"]]
def contrast(c):
    c = np.array(c, float); est = c @ m.values
    se = np.sqrt(fit.mse_resid * np.sum(c**2 / 10)); t = est / se
    crit = stats.t.ppf(0.975, 23)
    return [round(v, 4) for v in
            (est, se, t, 2 * stats.t.sf(abs(t), 23),
             est - crit * se, est + crit * se)]
print("means:", m.round(2).to_dict(), "MSE:",
      round(fit.mse_resid, 3), "error df:", int(fit.df_resid))
print("enhanced vs avg:", contrast([-0.5, -0.5, 1]))
print("standard-control:", contrast([-1, 1, 0]))
print("statsmodels", statsmodels.__version__)
