"""Generate the synthetic datasets shipped with Topic E3.6 (v1.4).
Main data reproduce the verified seed-3603 simulation exactly:
n=80, p=20, true coefficients (3,-2,1.5,1,0,...,0), noise sd 2,
first 60 rows train, last 20 rows test. Transfer data are a new
correlated-feature construction (seed 3611). No real data are used."""
import pathlib
import numpy as np
import pandas as pd

here = pathlib.Path(__file__).resolve().parent.parent
rng = np.random.default_rng(3603)
n, p = 80, 20
X = rng.normal(size=(n, p))
beta = np.zeros(p); beta[:4] = [3, -2, 1.5, 1]
y = X @ beta + rng.normal(0, 2, n)
cols = [f"x{j:02d}" for j in range(1, p + 1)]
df = pd.DataFrame(X, columns=cols)
df.insert(0, "score", y)
df.insert(0, "split", ["train"] * 60 + ["test"] * 20)
df.insert(0, "row_id", np.arange(1, n + 1))
df.to_csv(here / "data/sparse_score_synthetic.csv", index=False, float_format="%.12g")

rng = np.random.default_rng(3611)
n, p = 90, 12
A = rng.normal(size=(n, p)); X2 = A.copy()
for j in range(1, p):
    X2[:, j] = 0.6 * A[:, j - 1] + 0.8 * A[:, j]
beta2 = np.zeros(p); beta2[:3] = [2.5, -1.8, 1.2]
y2 = 50 + X2 @ beta2 + rng.normal(0, 2.5, n)
cols2 = [f"w{j:02d}" for j in range(1, p + 1)]
df2 = pd.DataFrame(X2, columns=cols2)
df2.insert(0, "demand", y2)
df2.insert(0, "split", ["train"] * 70 + ["test"] * 20)
df2.insert(0, "row_id", np.arange(1, n + 1))
df2.to_csv(here / "data/transfer_demand_synthetic.csv", index=False, float_format="%.12g")
print("wrote", len(df), "main rows and", len(df2), "transfer rows")
