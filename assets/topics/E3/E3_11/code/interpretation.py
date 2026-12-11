"""Interpretation (Topic E3.11): permutation importance and PDP.
AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
numpy 1.26.4). scikit-learn is NOT installed here, so the already
fitted ensemble is loaded from its shipped trees and traversed by
hand -- the model is not refitted. Run from the topic folder:
    python3 code/interpretation.py"""
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__,
      "| numpy", np.__version__, "| scikit-learn not used")
d = pd.read_csv("data/early_alert_validation_synthetic.csv")
NAMES = ["attendance", "prior", "lms", "commute", "sleep",
         "parttime", "tutorial_att", "societies"]
X, y = d[NAMES].to_numpy(float), d["need_support"].to_numpy(float)
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}  "
      f"need_support: {int(y.sum())}  rate: {y.mean():.3f}")
trees = pd.read_csv("data/early_alert_model_trees.csv")
print(f"fitted trees loaded: {trees['tree'].nunique()}  "
      f"nodes: {len(trees)}  (model not refitted)")
TREES = []
for _, g in trees.groupby("tree"):
    g = g.sort_values("node")
    feat = [NAMES.index(f) if f in NAMES else -1
            for f in g["feature"]]
    TREES.append((np.array(feat), g["threshold"].to_numpy(),
                  g["left"].to_numpy() - 1, g["right"].to_numpy() - 1,
                  g["prob"].to_numpy()))

def predict(X):
    total = np.zeros(len(X))
    rows = np.arange(len(X))
    for feat, thr, left, right, prob in TREES:
        node = np.zeros(len(X), dtype=int)  # root is node 1 -> index 0
        for _ in range(3):  # depth-3 trees: at most 3 splits
            f = feat[node]
            active = f >= 0
            if not active.any():
                break
            go_left = X[rows, np.maximum(f, 0)] <= thr[node]
            node = np.where(active,
                            np.where(go_left, left[node], right[node]),
                            node)
        total += prob[node]
    return total / len(TREES)

def auc(y, s):  # rank form; pandas rank averages ties
    r = pd.Series(s).rank().to_numpy()
    n1, n0 = y.sum(), len(y) - y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)

base_p = predict(X)
base_auc = auc(y, base_p)
base_brier = float(np.mean((base_p - y) ** 2))
print(f"base AUC: {base_auc:.3f}  base Brier: {base_brier:.3f}")
rng = np.random.default_rng(7)  # shuffling is random: seed fixed
results, drops = {}, {}
for j, name in enumerate(NAMES):  # fixed order, 20 repeats each
    da, db = [], []
    for _ in range(20):
        Xp = X.copy()
        Xp[:, j] = rng.permutation(Xp[:, j])
        pp = predict(Xp)
        da.append(base_auc - auc(y, pp))
        db.append(np.mean((pp - y) ** 2) - base_brier)
    drops[name] = np.array(da)
    results[name] = (np.mean(da), np.std(da), np.mean(db))
for name in sorted(results, key=lambda n: -results[n][0]):
    m, sd, db = results[name]  # sd uses denominator 20 (ddof=0)
    print(f"{name:15s} dAUC {m:+.3f}  sd20 {sd:.3f}  dBrier {db:+.4f}")
da = []
for _ in range(20):  # joint: same row order for both columns
    Xp = X.copy()
    idx = rng.permutation(len(X))
    Xp[:, [0, 6]] = Xp[idx][:, [0, 6]]
    da.append(base_auc - auc(y, predict(Xp)))
print(f"joint attendance+tutorial_att dAUC {np.mean(da):+.3f}  "
      f"(sum of singles "
      f"{results['attendance'][0] + results['tutorial_att'][0]:.3f})")
print(f"prior sd with denominator 19 (numpy ddof=1): "
      f"{np.std(drops['prior'], ddof=1):.3f}  "
      f"vs denominator 20: {np.std(drops['prior']):.3f}")
for name in ["prior", "societies"]:  # follow-up: only 5 repeats
    d5 = drops[name][:5]
    print(f"follow-up 5 repeats {name}: dAUC {d5.mean():+.3f}  "
          f"sd20 {d5.std():.3f}")
da = []
for _ in range(20):  # follow-up: independent orders, not joint
    Xp = X.copy()
    Xp[:, 0] = rng.permutation(Xp[:, 0])
    Xp[:, 6] = rng.permutation(Xp[:, 6])
    da.append(base_auc - auc(y, predict(Xp)))
print(f"follow-up independent pair shuffle dAUC {np.mean(da):+.3f}")

def pdp(j, grid):
    vals = []
    for v in grid:
        Xp = X.copy()
        Xp[:, j] = v
        vals.append(predict(Xp).mean())
    return vals

att = pdp(0, [30, 45, 60, 75, 90])
print("PDP attendance 30/45/60/75/90:",
      " ".join(f"{v:.3f}" for v in att))
for s in [0, 1, 5]:  # students 1, 2, 6 in 1-based counting
    ice = []
    for v in [30, 45, 60, 75, 90]:
        Xp = X[s:s + 1].copy()
        Xp[0, 0] = v
        ice.append(predict(Xp)[0])
    print(f"ICE student {s + 1}:", " ".join(f"{v:.3f}" for v in ice))
slp = pdp(4, [5, 6, 7, 8, 9])
print("PDP sleep 5/6/7/8/9:", " ".join(f"{v:.3f}" for v in slp))
