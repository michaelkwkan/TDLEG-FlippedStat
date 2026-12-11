# Factorial revision study: two-factor ANOVA (pandas, statsmodels, scipy)
import sys
import pandas as pd
import statsmodels
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats

d = pd.read_csv("data/factorial_revision_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
g = d.groupby(["format", "feedback"])["score"]
cm = g.mean().unstack(); cs = g.std(ddof=1).unstack(); cn = g.size().unstack()
print("cell n: worked", list(cn.loc["worked"]),
      "practice", list(cn.loc["practice"]))
print(f"cell means: worked {cm.loc['worked','delayed']:.2f} "
      f"{cm.loc['worked','immediate']:.2f} | practice "
      f"{cm.loc['practice','delayed']:.2f} {cm.loc['practice','immediate']:.2f}")
print(f"cell SDs: worked {cs.loc['worked','delayed']:.2f} "
      f"{cs.loc['worked','immediate']:.2f} | practice "
      f"{cs.loc['practice','delayed']:.2f} {cs.loc['practice','immediate']:.2f}")
fit = smf.ols("score ~ C(format, Treatment(reference='worked')) * "
              "C(feedback, Treatment(reference='delayed'))", data=d).fit()
for typ in (1, 2):
    tab = sm.stats.anova_lm(fit, typ=typ)
    print(f"Type {typ} SS: format {tab['sum_sq'].iloc[0]:.2f} feedback "
          f"{tab['sum_sq'].iloc[1]:.2f} interaction {tab['sum_sq'].iloc[2]:.2f}")
tab = sm.stats.anova_lm(fit, typ=2)
print(f"F(1,36): {tab['F'].iloc[0]:.2f} {tab['F'].iloc[1]:.2f} "
      f"{tab['F'].iloc[2]:.2f} | p: {tab['PR(>F)'].iloc[0]:.4f} "
      f"{tab['PR(>F)'].iloc[1]:.4g} {tab['PR(>F)'].iloc[2]:.4f}")
fit_sum = smf.ols("score ~ C(format, Sum) * C(feedback, Sum)", data=d).fit()
tab3 = sm.stats.anova_lm(fit_sum, typ=3)
print(f"Type 3 (sum coding) SS: format {tab3['sum_sq'].iloc[1]:.2f} "
      f"feedback {tab3['sum_sq'].iloc[2]:.2f} "
      f"interaction {tab3['sum_sq'].iloc[3]:.2f}")
mse = fit.mse_resid
print(f"MSE {mse:.2f} on 36 df, residual SD {mse ** 0.5:.2f}")
print("coefficients (worked/delayed reference):",
      " ".join(f"{v:.2f}" for v in fit.params))
# Marginal (emmeans-style) means by hand from the cell means; under
# balance they equal the raw marginal means.
print(f"marginal means: worked {cm.loc['worked'].mean():.2f} "
      f"practice {cm.loc['practice'].mean():.2f} | delayed "
      f"{cm['delayed'].mean():.2f} immediate {cm['immediate'].mean():.2f}")
se_simple = (mse * 2 / 10) ** 0.5; tcrit = stats.t.ppf(0.975, 36)
for f in ("worked", "practice"):
    est = cm.loc[f, "immediate"] - cm.loc[f, "delayed"]
    print(f"feedback effect in {f}: {est:+.2f}, 95% CI "
          f"({est - tcrit * se_simple:.2f}, {est + tcrit * se_simple:.2f})")
est = ((cm.loc["practice", "immediate"] - cm.loc["practice", "delayed"]) -
       (cm.loc["worked", "immediate"] - cm.loc["worked", "delayed"]))
se_con = (mse * 4 / 10) ** 0.5
print(f"interaction contrast {est:.2f}, SE {se_con:.2f}, "
      f"t {est / se_con:.2f}, p {2 * stats.t.sf(abs(est / se_con), 36):.4f}, "
      f"95% CI ({est - tcrit * se_con:.2f}, {est + tcrit * se_con:.2f})")
fit_alpha = smf.ols("score ~ C(format) * C(feedback)", data=d).fit()
print("default alphabetical coefficients:",
      " ".join(f"{v:.2f}" for v in fit_alpha.params))
print("Python", sys.version.split()[0], "| statsmodels", statsmodels.__version__)
