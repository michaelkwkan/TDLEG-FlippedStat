# AI-generated code, checked by running (Python 3.12.3)
# Synthetic data, generated with seed 121; fitting is deterministic.
import platform
import numpy as np, pandas as pd
print(f"Python {platform.python_version()} | numpy {np.__version__}")
tr = pd.read_csv("data/complexity_train_synthetic.csv")
te = pd.read_csv("data/complexity_test_synthetic.csv")
print(f"train rows: {len(tr)}  test rows: {len(te)}")
print(f"missing train: {tr.isna().sum().sum()}  "
      f"missing test: {te.isna().sum().sum()}")
def rmse(y, p): return float(np.sqrt(np.mean((y - p) ** 2)))
for deg in [0, 1, 2, 3, 5, 8, 12, 20]:
    c = np.polyfit(tr.x, tr.y, deg)  # highest power first
    r_tr = rmse(tr.y, np.polyval(c, tr.x))
    r_te = rmse(te.y, np.polyval(c, te.x))
    print(f"degree {deg:2d} train RMSE {r_tr:.4f} "
          f"test RMSE {r_te:.4f}")
