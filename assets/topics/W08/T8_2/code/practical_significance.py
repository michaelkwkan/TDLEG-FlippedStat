# AI-generated code, checked by running. Topic 8.2.2 practical.
# Run: python3 code/practical_significance.py
import platform
import pandas as pd, scipy
from scipy import stats
print("Python", platform.python_version(),
      "| pandas", pd.__version__, "| scipy", scipy.__version__)
# No randomness in this calculation, so no seed is needed.
d = pd.read_csv("data/practical_significance_synthetic.csv")
print("rows in file:", len(d))  # n/missing first
print("missing values:", int(d.isna().sum().sum()))
for _, r in d.iterrows():
    z = r.effect / r.se
    # norm.sf is the upper tail; two-sided p doubles it.
    p_norm = 2 * stats.norm.sf(abs(z))  # normal method
    p_t = 2 * stats.t.sf(abs(z), df=r.n - 1)  # t method
    half = stats.norm.ppf(0.975) * r.se  # 95% normal CI
    lo, hi = r.effect - half, r.effect + half
    print(f"{r.study} n={int(r.n)} effect={r.effect:.2f} "
          f"se={r.se:.2f} worthwhile={r.worthwhile:.2f} {r.unit}")
    print(f"  z={z:.3f} p_normal={p_norm:.6f} p_t={p_t:.6f} "
          f"CI=({lo:.3f}, {hi:.3f})")
    vs0 = "entirely above 0" if lo > 0 else "includes 0"
    vsw = ("entirely below" if hi < r.worthwhile else
           "entirely above" if lo > r.worthwhile
           else "includes worthwhile")
    print(f"  CI vs 0: {vs0}; CI vs worthwhile: {vsw}")
