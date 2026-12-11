import sys, scipy, pandas as pd
from scipy import stats
print("Python", sys.version.split()[0], "scipy", scipy.__version__)
d = pd.read_csv("data/fish_mercury_synthetic.csv")
x = d["mercury_ppm"]
print("rows", len(d), "missing", int(x.isna().sum()))
print(f"mean={x.mean():.4f} median={x.median():.4f} sd={x.std(ddof=1):.4f}")
print(f"min={x.min():.2f} max={x.max():.2f}")
print("quartiles", [round(v, 4) for v in x.quantile([0.25, 0.75])])
# scipy skew defaults to bias=True; bias=False matches R formula here
print("skew bias=True :", round(stats.skew(x), 4))
print("skew bias=False:", round(stats.skew(x, bias=False), 4))
print("max in SDs above mean:", round((x.max() - x.mean()) / x.std(ddof=1), 4))
