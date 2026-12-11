"""Decision trees (Topic E3.7): splits, depth, pruning, tracing.
AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4,
numpy 1.26.4). scikit-learn is NOT installed in this environment, so a
small CART tree is implemented by hand below -- every control is ours.
Run from the topic folder: python3 code/decision_trees.py"""
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__,
      "| numpy", np.__version__, "| scikit-learn not used (not installed)")
d = pd.read_csv("data/commute_synthetic.csv")  # ignore its split column
NAMES = ["rain", "peak", "walk"]
X, y = d[NAMES].to_numpy(float), d["late"].to_numpy(float)
print(f"rows: {len(d)}  missing cells: {int(d.isna().sum().sum())}  "
      f"late: {int(y.sum())}  late rate: {y.mean():.3f}")

def gini(yy):
    p = yy.mean(); return 2 * p * (1 - p)

def entropy(yy):
    p = yy.mean()
    return 0.0 if p in (0.0, 1.0) else -(p * np.log2(p) + (1 - p) * np.log2(1 - p))

print(f"root Gini: {gini(y):.4f}")
def best_split(idx, feats, minleaf, score=gini):
    best = None
    for j in feats:
        vals = np.unique(X[idx, j])
        for t in (vals[:-1] + vals[1:]) / 2:  # midpoint thresholds
            L, R = idx[X[idx, j] <= t], idx[X[idx, j] > t]
            if len(L) < minleaf or len(R) < minleaf:
                continue
            s = (len(L) * score(y[L]) + len(R) * score(y[R])) / len(idx)
            if best is None or s < best[0] - 1e-12:
                best = (s, j, t, L, R)
    return best

idx = np.arange(len(y))
for j, v in enumerate(NAMES):  # best first split per predictor, min child 15
    s, _, t, L, R = best_split(idx, [j], 15)
    print(f"best {v} split <= {t:.2f}: weighted Gini {s:.4f}  "
          f"L n={len(L)} p={y[L].mean():.3f}  R n={len(R)} p={y[R].mean():.3f}")

def build(rows, depth, maxdepth, minleaf):
    node = {"n": len(rows), "p": y[rows].mean(), "leaf": True}
    if depth >= maxdepth or len(rows) < 2 * minleaf or y[rows].std() == 0:
        return node
    b = best_split(rows, range(3), minleaf)
    if b is None or b[0] >= gini(y[rows]) - 1e-9:  # no gain, no split
        return node
    node.update(leaf=False, j=b[1], t=b[2],
                L=build(b[3], depth + 1, maxdepth, minleaf),
                R=build(b[4], depth + 1, maxdepth, minleaf))
    return node

def predict(node, rows_x):
    out = []
    for x in rows_x:
        nd = node
        while not nd["leaf"]:
            nd = nd["L"] if x[nd["j"]] <= nd["t"] else nd["R"]
        out.append(nd["p"])
    return np.array(out)

def leaves(node):
    return 1 if node["leaf"] else leaves(node["L"]) + leaves(node["R"])

def show(node, ind=""):
    if node["leaf"]:
        print(f"{ind}leaf n={node['n']} p={node['p']:.3f}"); return
    print(f"{ind}{NAMES[node['j']]}<={node['t']:.2f} n={node['n']} p={node['p']:.3f}")
    show(node["L"], ind + " L "); show(node["R"], ind + " R ")

tree3 = build(idx, 0, 3, 15)  # depth 3, minimum leaf 15, Gini
show(tree3); print("leaves:", leaves(tree3))
new = np.array([[2, 0, 6], [12, 1, 10], [20, 1, 18]], float)
print("traced late probabilities:", np.round(predict(tree3, new), 3))
# Depth scan, minimum leaf 5, 5-fold CV Brier (seed 7 for the fold draw).
folds = np.array_split(np.random.default_rng(7).permutation(len(y)), 5)
for dep in [1, 2, 3, 4, 6, 10]:
    tr = build(idx, 0, dep, 5); pr = predict(tr, X)
    cv = np.zeros(len(y))
    for f in folds:
        cv[f] = predict(build(np.setdiff1d(idx, f), 0, dep, 5), X[f])
    print(f"depth {dep}: leaves={leaves(tr)} train_Brier={np.mean((pr-y)**2):.3f} "
          f"CV_Brier={np.mean((cv-y)**2):.3f} CV_acc={np.mean((cv>=.5)==y):.3f}")
def impurity_R(node):  # sum over leaves of n * p * (1-p)
    if node["leaf"]:
        return node["n"] * node["p"] * (1 - node["p"])
    return impurity_R(node["L"]) + impurity_R(node["R"])

for dep in range(5):  # cost-complexity ingredients, minimum leaf 15
    t = build(idx, 0, dep, 15)
    print(f"depth {dep}: leaves={leaves(t)} R={impurity_R(t):.2f}")
s, j, t, L, R = best_split(idx, range(3), 15, score=entropy)
print(f"entropy first split: {NAMES[j]} <= {t:.2f}")
print("manual CART has no default pruning and no surrogate splits:")
print("missing values must be handled before fitting, not silently routed")
