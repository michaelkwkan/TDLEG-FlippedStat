"""Method transfer (Topic E3.11): MTR severe-delay interpretation.
AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
numpy 1.26.4). scikit-learn is NOT installed, so logistic regression
is fitted by hand (IRLS) on the train rows and audited on the
validation rows. Run from the topic folder:
    python3 code/transfer_mtr.py"""
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__,
      "| numpy", np.__version__, "| scikit-learn not used")
d = pd.read_csv("data/transfer_mtr_synthetic.csv")
NAMES = ["rain_mm", "wet_platform", "passenger_load", "headway_min",
         "signal_faults", "adverts"]
tr = d[d["split"] == "train"]
va = d[d["split"] == "validation"]
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}  "
      f"train: {len(tr)}  validation: {len(va)}  "
      f"severe_delay validation: {int(va['severe_delay'].sum())}")
Xtr = np.column_stack([np.ones(len(tr)), tr[NAMES].to_numpy(float)])
Xva = np.column_stack([np.ones(len(va)), va[NAMES].to_numpy(float)])
ytr = tr["severe_delay"].to_numpy(float)
yva = va["severe_delay"].to_numpy(float)
beta = np.zeros(Xtr.shape[1])
for _ in range(50):  # IRLS for logistic regression, no penalty
    p = 1 / (1 + np.exp(-Xtr @ beta))
    W = p * (1 - p)
    step = np.linalg.solve(Xtr.T @ (Xtr * W[:, None]),
                           Xtr.T @ (ytr - p))
    beta = beta + step
    if np.max(np.abs(step)) < 1e-10:
        break
print("coefficients:", " ".join(f"{b:+.3f}" for b in beta))

def auc(y, s):
    r = pd.Series(s).rank().to_numpy()
    n1, n0 = y.sum(), len(y) - y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

def scores(X):
    return 1 / (1 + np.exp(-X @ beta))

base = auc(yva, scores(Xva))
print(f"validation AUC: {base:.3f}")
rng = np.random.default_rng(7)
results = {}
for j, name in enumerate(NAMES):
    da = []
    for _ in range(20):
        Xp = Xva.copy()
        Xp[:, j + 1] = rng.permutation(Xp[:, j + 1])
        da.append(base - auc(yva, scores(Xp)))
    results[name] = (np.mean(da), np.std(da, ddof=1))
for name in sorted(results, key=lambda n: -results[n][0]):
    m, sd = results[name]  # sd here uses denominator 19 (ddof=1)
    print(f"{name:15s} dAUC {m:+.3f}  sd19 {sd:.3f}")
da = []
for _ in range(20):  # joint rain + wet_platform, same row order
    Xp = Xva.copy()
    idx = rng.permutation(len(Xva))
    Xp[:, [1, 2]] = Xp[idx][:, [1, 2]]
    da.append(base - auc(yva, scores(Xp)))
print(f"joint rain_mm+wet_platform dAUC {np.mean(da):+.3f}  "
      f"(sum of singles "
      f"{results['rain_mm'][0] + results['wet_platform'][0]:.3f})")
vals = []
for v in [0, 5, 10, 15, 20]:
    Xp = Xva.copy()
    Xp[:, 1] = v
    vals.append(scores(Xp).mean())
print("PDP rain_mm 0/5/10/15/20:",
      " ".join(f"{v:.3f}" for v in vals))
