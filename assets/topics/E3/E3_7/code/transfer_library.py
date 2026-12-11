"""Method transfer (Topic E3.7): library seats. Checked by running.
Python 3.12.3; manual CART (scikit-learn not installed), as in the
main code. Run from the topic folder."""
import platform
import numpy as np
import pandas as pd

print("Python", platform.python_version(), "| manual CART")
d = pd.read_csv("data/transfer_library_synthetic.csv")
NAMES = ["hour", "week", "floor"]
X, y = d[NAMES].to_numpy(float), d["noseat"].to_numpy(float)
print(f"rows: {len(d)}  missing: {int(d.isna().sum().sum())}  "
      f"noseat: {int(y.sum())}  rate: {y.mean():.3f}")

def gini(yy):
    p = yy.mean(); return 2 * p * (1 - p)

def best_split(idx, minleaf):
    best = None
    for j in range(3):
        vals = np.unique(X[idx, j])
        for t in (vals[:-1] + vals[1:]) / 2:
            L, R = idx[X[idx, j] <= t], idx[X[idx, j] > t]
            if len(L) < minleaf or len(R) < minleaf:
                continue
            s = (len(L) * gini(y[L]) + len(R) * gini(y[R])) / len(idx)
            if best is None or s < best[0] - 1e-12:
                best = (s, j, t, L, R)
    return best

def build(rows, depth, maxdepth, minleaf=20):
    node = {"n": len(rows), "p": y[rows].mean(), "leaf": True}
    if depth >= maxdepth or len(rows) < 2 * minleaf or y[rows].std() == 0:
        return node
    b = best_split(rows, minleaf)
    if b is None or b[0] >= gini(y[rows]) - 1e-9:
        return node
    node.update(leaf=False, j=b[1], t=b[2],
                L=build(b[3], depth + 1, maxdepth),
                R=build(b[4], depth + 1, maxdepth))
    return node

def predict(node, rows_x):
    out = []
    for x in rows_x:
        nd = node
        while not nd["leaf"]:
            nd = nd["L"] if x[nd["j"]] <= nd["t"] else nd["R"]
        out.append(nd["p"])
    return np.array(out)

def show(node, ind=""):
    if node["leaf"]:
        print(f"{ind}leaf n={node['n']} p={node['p']:.3f}"); return
    print(f"{ind}{NAMES[node['j']]}<={node['t']:.2f} n={node['n']} p={node['p']:.3f}")
    show(node["L"], ind + " L "); show(node["R"], ind + " R ")

idx = np.arange(len(y))
show(build(idx, 0, 2))  # depth 2, minimum leaf 20, Gini
folds = np.array_split(np.random.default_rng(7).permutation(len(y)), 5)
for dep in [1, 2, 3]:
    cv = np.zeros(len(y))
    for f in folds:
        cv[f] = predict(build(np.setdiff1d(idx, f), 0, dep), X[f])
    print(f"depth {dep}: CV_Brier={np.mean((cv-y)**2):.3f} "
          f"CV_acc={np.mean((cv>=.5)==y):.3f}")
print(f"constant-rate Brier: {y.mean()*(1-y.mean()):.3f}")
