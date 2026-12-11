# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
# numpy 1.26.4, scipy 1.11.4, statsmodels 0.15.0). Run from topic folder.
import numpy as np, pandas as pd, statsmodels
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from scipy import stats
d = pd.read_csv("data/revision_trial_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
print(pd.crosstab(d.block, d.format))
summ = d.groupby("format").score.agg(
    count="count", mean="mean",
    sd_ddof1=lambda x: x.std(ddof=1),
    sd_ddof0=lambda x: np.std(x, ddof=0))
print(summ.round(2))
fit = smf.ols("score ~ C(block) + C(format)", data=d).fit()
print(anova_lm(fit, typ=1).round(4))   # typ=1 is the default
print("typ=2 format SS:", round(anova_lm(fit, typ=2)
      .loc["C(format)", "sum_sq"], 1), "(balanced: unchanged)")
print("MSE:", round(fit.mse_resid, 2), "error df:", int(fit.df_resid))
crd = smf.ols("score ~ C(format)", data=d).fit()  # blocks dropped
print("dropped-block fingerprint: error df", int(crd.df_resid),
      "MSE", round(crd.mse_resid, 1))
print("Shapiro-Wilk residuals:", [round(v, 3) for v in
      stats.shapiro(fit.resid)])
m = d.groupby("format").score.mean()[["worked", "peer", "ai_prompt"]]
def contrast(c):
    c = np.array(c, float); est = c @ m.values
    se = np.sqrt(fit.mse_resid * np.sum(c**2 / 8)); t = est / se
    crit = stats.t.ppf(0.975, 18)
    return [round(v, 4) for v in
            (est, se, t, 2 * stats.t.sf(abs(t), 18),
             est - crit * se, est + crit * se)]
print("psi1 ai vs avg:", contrast([-0.5, -0.5, 1]))
print("psi2 peer-worked:", contrast([-1, 1, 0]))
print("treatment coding (ref ai_prompt):",
      fit.params.round(2).to_dict())
fit_sum = smf.ols("score ~ C(block, Sum) + C(format, Sum)",
                  data=d).fit()
print("sum coding:", fit_sum.params.round(2).to_dict())
print("statsmodels", statsmodels.__version__)
