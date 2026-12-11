# AI-generated code, checked by running. Run from the E2_4 folder.
import math, platform
import numpy as np, pandas as pd, scipy
from scipy import stats
d = pd.read_csv("data/drinks_cohort_synthetic.csv")
cc = pd.read_csv("data/drinks_casecontrol_synthetic.csv")
print("cohort rows:", len(d), "missing:", int(d.isna().sum().sum()))
print("case-control rows:", len(cc),
      "missing:", int(cc.isna().sum().sum()))
t = pd.crosstab(d.daily_sugary_drinks, d.new_diabetes)
a, b = t.loc[1, 1], t.loc[1, 0]   # exposed: case, non-case
c, e = t.loc[0, 1], t.loc[0, 0]   # unexposed: case, non-case
print("table [[a,b],[c,e]] =", [[a, b], [c, e]])
r1, r2 = a / (a + b), c / (c + e)
rd = r1 - r2
se_rd = math.sqrt(r1 * (1 - r1) / (a + b) +
                  r2 * (1 - r2) / (c + e))  # unpooled Wald
print(f"risks {r1:.3f} {r2:.3f}; RD {rd:.3f}, "
      f"unpooled Wald CI {rd - 1.96 * se_rd:.3f} to "
      f"{rd + 1.96 * se_rd:.3f}")
print(f"NNH {1 / rd:.1f}, reciprocal Wald CI "
      f"{1 / (rd + 1.96 * se_rd):.1f} to "
      f"{1 / (rd - 1.96 * se_rd):.1f}")
rr = r1 / r2
se_rr = math.sqrt(1 / a - 1 / (a + b) + 1 / c - 1 / (c + e))
print(f"RR {rr:.3f}, log-scale Wald CI "
      f"{math.exp(math.log(rr) - 1.96 * se_rr):.3f} to "
      f"{math.exp(math.log(rr) + 1.96 * se_rr):.3f}")
or_ = a * e / (b * c)
se_or = math.sqrt(1 / a + 1 / b + 1 / c + 1 / e)
print(f"OR {or_:.3f}, log-scale Wald CI "
      f"{math.exp(math.log(or_) - 1.96 * se_or):.3f} to "
      f"{math.exp(math.log(or_) + 1.96 * se_or):.3f}")
chi = stats.chi2_contingency([[a, b], [c, e]], correction=False)
print(f"Pearson chi-square, no Yates: X2 {chi[0]:.3f}, "
      f"p {chi[1]:.4f}")
chi_y = stats.chi2_contingency([[a, b], [c, e]])  # Yates default
print(f"Pearson chi-square, Yates default: X2 {chi_y[0]:.3f}, "
      f"p {chi_y[1]:.4f}")
fish = stats.fisher_exact([[a, b], [c, e]])
print(f"Fisher exact p {fish[1]:.4f}; sample OR {fish[0]:.3f} "
      "(scipy gives no CI)")
t2 = pd.crosstab(cc.daily_sugary_drinks, cc.case)
a2, b2 = t2.loc[1, 1], t2.loc[1, 0]
c2, e2 = t2.loc[0, 1], t2.loc[0, 0]
print(f"case-control naive risks {a2 / (a2 + b2):.3f} "
      f"{c2 / (c2 + e2):.3f} (artefacts); "
      f"OR {a2 * e2 / (b2 * c2):.3f}")
print("Python", platform.python_version(),
      "pandas", pd.__version__, "scipy", scipy.__version__)
