# AI-generated code, checked by running. Synthetic planning inputs only.
import math, platform
import pandas as pd
from scipy import stats
import scipy
print(f"Python {platform.python_version()} pandas {pd.__version__} "
      f"scipy {scipy.__version__}")
d = pd.read_csv("data/planning_inputs_synthetic.csv")
print(f"rows={len(d)} missing_cells={int(d.isna().sum().sum())}")
z = 1.96  # slide value; norm.ppf(0.975)=1.959964
def n_mean(sigma, E): return (z * sigma / E) ** 2
def n_prop(p, E): return z**2 * p * (1 - p) / E**2
def show(label, raw):
    print(f"{label} raw={raw:.4f} ceil={math.ceil(raw)} "
          f"round={round(raw)}")
show("mean commute sigma=12 E=2", n_mean(12, 2))
show("prop conservative p=0.50 E=0.03", n_prop(0.50, 0.03))
show("prop pilot p=0.30 E=0.03", n_prop(0.30, 0.03))
show("invitations 139/0.70", 139 / 0.70)
show("dropout inflation 139/0.85", 139 / 0.85)
print(f"margin at n=138: {z*12/math.sqrt(138):.4f} min (target 2)")
print(f"margin at n=896, p=0.30: "
      f"{100*z*math.sqrt(0.30*0.70/896):.4f} pp (target 3)")
print(f"margin at n=278 (doubled): {z*12/math.sqrt(278):.4f} min")
show("halved margin E=1", n_mean(12, 1))
# Small-sample mean: iterate t critical value with df = n - 1.
n = math.ceil(n_mean(4, 2))
while True:
    raw_t = (stats.t.ppf(0.975, df=n - 1) * 4 / 2) ** 2
    if math.ceil(raw_t) == n:
        break
    n = math.ceil(raw_t)
print(f"small mean sigma=4 E=2: z-plan={math.ceil(n_mean(4,2))} "
      f"t-plan={n} raw_t={raw_t:.4f}")
print(f"round half-to-even check: round(2.5)={round(2.5)} "
      f"round(3.5)={round(3.5)}")
print("statsmodels power classes: not a margin planner")
