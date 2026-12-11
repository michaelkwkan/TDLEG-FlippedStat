# AI-generated code, checked by running (Python 3.12.3)
# Synthetic teaching data only. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__}")
d = pd.read_csv("data/shuttle_errors_synthetic.csv")
print(f"rows read: {len(d)}")
print(f"missing (-99): {(d.err_a_min == -99).sum()}")
d = d[(d.err_a_min != -99) & (d.err_b_min != -99)]
print(f"valid n: {len(d)}")
for nm in ["err_a_min", "err_b_min"]:
    e = d[nm].to_numpy(float)
    print(f"{nm} RMSE {np.sqrt(np.mean(e**2)):.4f} "
          f"MAE {np.mean(np.abs(e)):.4f} minutes")
    print(f"  std ddof=0 {e.std(ddof=0):.4f}  "
          f"std ddof=1 {e.std(ddof=1):.4f}")
print("RMSE >= MAE check:",
      np.sqrt(np.mean(d.err_a_min**2)) >= np.mean(np.abs(d.err_a_min)))
