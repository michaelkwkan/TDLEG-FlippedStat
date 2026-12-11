# 4.3.3 Back-transform: geometric mean, median, ratios (pandas/numpy)
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__} | pandas {pd.__version__}")
d = pd.read_csv("data/income_synthetic.csv")
x = d["monthly_income_hkd_thousand"].to_numpy(dtype=float)
print(f"rows={len(d)} missing={int(np.isnan(x).sum())} valid n={int((~np.isnan(x)).sum())}")
gm = 10**np.log10(x).mean()
print(f"mean log10={np.log10(x).mean():.4f} -> geometric mean={gm:.2f} HK$k")
print(f"arithmetic mean={x.mean():.2f} median={np.median(x):.2f} HK$k; AM/GM={x.mean()/gm:.3f}")
print(f"back-transformed median of logs={10**np.median(np.log10(x)):.3f}; "
      f"via sqrt={np.median(np.sqrt(x))**2:.3f} HK$k")
print(f"log10 diff 0.1 -> ratio {10**0.1:.4f} (+{100*(10**0.1-1):.1f}% geometric mean)")
s_ln = np.log(x).std(ddof=1)  # numpy default ddof=0; ddof=1 matches R sd()
sig = np.log(x).std(ddof=0)
print(f"sd(ln x) n-1={s_ln:.4f}, by n={sig:.4f}; exp(sigma^2/2)={np.exp(sig**2/2):.3f} (approx AM/GM)")
