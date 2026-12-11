# AI-generated code, checked by running. Topic 8.2.1 effect vs n.
# Run: python3 code/effect_vs_n.py
import math, platform
import pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/effect_vs_n_synthetic.csv")
b = pd.read_csv("data/prior_posterior_synthetic.csv")
print("rows file1:", len(d),
      " missing:", int(d.isna().sum().sum()))
print("rows file2:", len(b),
      " missing:", int(b.isna().sum().sum()))
for _, r in d.iterrows():
    se = r.sigma_points / math.sqrt(r.n)  # sigma/sqrt(n)
    z = r.effect_points / se
    # norm.sf is the upper tail; two-sided p doubles it.
    p_norm = 2 * stats.norm.sf(abs(z))  # normal method
    p_t = 2 * stats.t.sf(abs(z), df=r.n - 1)  # t method
    half = stats.norm.ppf(0.975) * se  # 95% normal CI
    print(f"n={int(r.n)} SE={se:.3f} z={z:.2f} p_normal={p_norm:.6f} "
          f"p_t={p_t:.6f} CI=({r.effect_points-half:.3f}, "
          f"{r.effect_points+half:.3f})")
for _, r in b.iterrows():
    post = r.power * r.prior_ha / (r.power * r.prior_ha
                                   + r.alpha * (1 - r.prior_ha))
    print(f"prior={r.prior_ha:.2f} "
          f"posterior={post:.4f}")  # Bayes
