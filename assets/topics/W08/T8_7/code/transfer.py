# Method transfer (independent binary): AI-generated, checked by running.
import platform
import numpy as np, pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(), "| scipy", scipy.__version__,
      "| pandas", pd.__version__, "| numpy", np.__version__)
d = pd.read_csv("data/tutorial_completion_synthetic.csv")
print("rows:", len(d), "missing cells:", int(d.isna().sum().sum()))
tab = pd.crosstab(d["format"], d["completed"]).loc[
    ["Online", "In-person"], [1, 0]].to_numpy()
print("table [[Online done, not], [In-person done, not]]:\n", tab)
p_on, p_in = tab[0, 0] / tab[0].sum(), tab[1, 0] / tab[1].sum()
rd = p_in - p_on
se = np.sqrt(p_on * (1 - p_on) / 60 + p_in * (1 - p_in) / 60)
print(f"completion: Online = {p_on:.4f}  In-person = {p_in:.4f}  "
      f"diff = {rd:.4f}")
print(f"unpooled Wald 95% CI for diff = ({rd - 1.959964 * se:.4f}, "
      f"{rd + 1.959964 * se:.4f})")
# scipy applies Yates correction by default when dof = 1.
yates = stats.chi2_contingency(tab)
print(f"Chi-square Yates (scipy default): X2 = {yates.statistic:.4f} "
      f"df = {yates.dof:.0f} p = {yates.pvalue:.4f}")
print("expected counts:", np.round(yates.expected_freq, 1).ravel())
plain = stats.chi2_contingency(tab, correction=False)
print(f"Chi-square no Yates: X2 = {plain.statistic:.4f} "
      f"df = {plain.dof:.0f} p = {plain.pvalue:.4f}")
