# A/B/k sign-up experiment (pandas, scipy)
import math
import pandas as pd
from scipy import stats

d = pd.read_csv("data/ab_test_synthetic.csv")
print("rows:", len(d), "missing cells:",
      int(d.isna().sum().sum()))
print(d.to_string(index=False))
rates = d.conversions / d.users
print(f"rates A {100*rates[0]:.1f}% B {100*rates[1]:.1f}% "
      f"C {100*rates[2]:.1f}%")
# Omnibus chi-square test of equal rates (3 x 2 table)
tab = [[480, 3520], [560, 3440], [520, 3480]]
omni = stats.chi2_contingency(tab, correction=False)
print(f"Omnibus chi2 = {omni.statistic:.2f}, "
      f"df = {omni.dof}, p = {omni.pvalue:.3f}")
# Planned pair B vs A: pooled two-proportion z test
p_b, p_a = 560 / 4000, 480 / 4000
pp = (560 + 480) / 8000
se_pool = math.sqrt(pp * (1 - pp) * (2 / 4000))
z = (p_b - p_a) / se_pool
print(f"B-A pooled z = {z:.2f}, "
      f"p = {2 * stats.norm.sf(z):.4f}")
# scipy default correction=True is Yates, 2 x 2 tables only
yates = stats.chi2_contingency([[480, 3520], [560, 3440]])
print(f"With Yates (scipy default): chi2 = "
      f"{yates.statistic:.2f}, p = {yates.pvalue:.4f}")
# Unpooled Wald 95% CI for the risk difference, in pp
se = math.sqrt(p_b * (1 - p_b) / 4000
               + p_a * (1 - p_a) / 4000)
print(f"B-A {100*(p_b-p_a):.1f} pp, Wald 95% CI "
      f"({100*(p_b-p_a-1.96*se):.2f}, "
      f"{100*(p_b-p_a+1.96*se):.2f}) pp")
import sys; print("Python", sys.version.split()[0])
