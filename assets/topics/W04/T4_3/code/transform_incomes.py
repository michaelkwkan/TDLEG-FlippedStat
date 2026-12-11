# 4.3.1 Transform incomes: log10, sqrt, reciprocal (pandas/numpy)
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__} | pandas {pd.__version__}")
d = pd.read_csv("data/income_synthetic.csv")
x = d["monthly_income_hkd_thousand"].to_numpy(dtype=float)
print(f"rows={len(d)} missing={int(np.isnan(x).sum())} valid n={int((~np.isnan(x)).sum())}")
print(f"income HK$k: mean={x.mean():.2f} median={np.median(x):.2f} min={x.min():.1f} max={x.max():.1f}")
lg = np.log10(x)  # explicit base 10; np.log(x) alone is natural log
print(f"log10: mean={lg.mean():.4f} median={np.median(lg):.4f} min={lg.min():.4f} max={lg.max():.4f}")
print(f"ln mean={np.log(x).mean():.4f}  (np.log default base e; exp(mean ln)={np.exp(np.log(x).mean()):.2f})")
print(f"sqrt: mean={np.sqrt(x).mean():.4f} median={np.median(np.sqrt(x)):.4f}")
print(f"reciprocal: min={np.min(1/x):.4f} (from max {x.max():.1f}) max={np.max(1/x):.4f} (from min {x.min():.1f})")
h1, _ = np.histogram(x, bins=np.arange(0, 181, 20))
h2, _ = np.histogram(lg, bins=np.arange(0.8, 2.41, 0.2))
print("hist income width20 counts:", ",".join(map(str, h1)), "sum", h1.sum())
print("hist log10 width0.2 counts:", ",".join(map(str, h2)), "sum", h2.sum())
