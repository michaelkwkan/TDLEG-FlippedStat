# 4.3.2 When/why: zeros, added constants, doubling (pandas/numpy)
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__} | pandas {pd.__version__}")
d = pd.read_csv("data/returns_synthetic.csv")
x = d["returns_per_day"].to_numpy(dtype=float)
print(f"rows={len(d)} missing={int(np.isnan(x).sum())} valid n={int((~np.isnan(x)).sum())} "
      f"zeros={int((x==0).sum())} ({100*(x==0).mean():.1f}%)")
print(f"returns: mean={x.mean():.2f} median={np.median(x):.1f} max={x.max():.0f}")
print(f"sqrt: mean={np.sqrt(x).mean():.4f} median={np.median(np.sqrt(x)):.4f} (sqrt(0)=0, zeros allowed)")
for cc in (0.1, 1, 10):
    gap = np.log10(10+cc) - np.log10(0+cc)
    print(f"c={cc:g}: log10 gap 0 vs 10 = {gap:.3f}; mean log10(x+c)={np.log10(x+cc).mean():.4f}")
cells = np.array([3, 6, 12, 24, 48], dtype=float)  # synthetic colony, thousand cells
print("colony log2:", ",".join(f"{v:.3f}" for v in np.log2(cells)))
print("colony log2 steps:", ",".join(f"{v:.3f}" for v in np.diff(np.log2(cells))))
