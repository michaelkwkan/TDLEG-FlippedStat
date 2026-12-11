# AI-generated code, checked by running. Run from the E2_4 folder.
import math, platform
import pandas as pd, scipy
from scipy import stats
d = pd.read_csv("data/transfer_shift_synthetic.csv")
print("rows:", len(d), "missing:", int(d.isna().sum().sum()))
t = pd.crosstab(d.night_shift, d.new_hypertension)
a, b = t.loc[1, 1], t.loc[1, 0]
c, e = t.loc[0, 1], t.loc[0, 0]
print("table [[a,b],[c,e]] =", [[a, b], [c, e]])
r1, r2 = a / (a + b), c / (c + e)
rd = r1 - r2
se_rd = math.sqrt(r1 * (1 - r1) / (a + b) +
                  r2 * (1 - r2) / (c + e))
print(f"risks {r1:.3f} {r2:.3f}; RD {rd:.3f}, "
      f"unpooled Wald CI {rd - 1.96 * se_rd:.3f} to "
      f"{rd + 1.96 * se_rd:.3f}")
or_ = a * e / (b * c)
se_or = math.sqrt(1 / a + 1 / b + 1 / c + 1 / e)
print(f"RR {r1 / r2:.3f}; OR {or_:.3f}, log-scale Wald CI "
      f"{math.exp(math.log(or_) - 1.96 * se_or):.3f} to "
      f"{math.exp(math.log(or_) + 1.96 * se_or):.3f}")
print("Pearson chi-square, no Yates: p =",
      stats.chi2_contingency([[a, b], [c, e]],
                             correction=False)[1])
print("Pearson chi-square, Yates default: p =",
      stats.chi2_contingency([[a, b], [c, e]])[1])
print("Python", platform.python_version(),
      "pandas", pd.__version__, "scipy", scipy.__version__)
