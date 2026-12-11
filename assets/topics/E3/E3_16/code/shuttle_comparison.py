# AI-generated code, checked by running (Python 3.12.3, pandas/numpy).
# scikit-learn is not installed here, so the three models are written
# explicitly; no package default can silently change the method.
import sys
import numpy as np
import pandas as pd

np.random.seed(42)  # pinned; the split column already fixes the rows
path = sys.argv[1] if len(sys.argv) > 1 else "data/shuttle_synthetic.csv"
d = pd.read_csv(path)
feats = ["peak", "rain", "headway", "teaching", "event"]  # pre-departure only
print(f"rows={len(d)} cols={d.shape[1]} missing={int(d.isna().sum().sum())}")
for s in ["train", "validation", "test"]:
    g = d[d.split == s]
    print(f"{s}: n={len(g)} crowded={int(g.crowded.sum())} "
          f"prevalence={g.crowded.mean():.3f}")
assert "load_factor" not in feats  # leakage guard: measured after departure
tr, va, te = [d[d.split == s] for s in ["train", "validation", "test"]]
Xtr, Xva, Xte = [g[feats].to_numpy(float) for g in (tr, va, te)]
ytr, yva, yte = [g.crowded.to_numpy(float) for g in (tr, va, te)]
mu, sd = Xtr.mean(0), Xtr.std(0)  # train only; numpy std default ddof=0
Ztr, Zva, Zte = [(X - mu) / sd for X in (Xtr, Xva, Xte)]

def logistic(Z, y, Znew, lam=1.0):  # ridge penalty lam on slopes only
    A = np.column_stack([np.ones(len(Z)), Z])
    B = np.column_stack([np.ones(len(Znew)), Znew])
    w = np.zeros(A.shape[1])
    for _ in range(50):  # Newton steps for the penalised log-likelihood
        q = 1 / (1 + np.exp(-A @ w))
        W = q * (1 - q) + 1e-9
        g = A.T @ (q - y) + lam * np.r_[0, w[1:]]
        H = (A.T * W) @ A + lam * np.diag(np.r_[0, np.ones(len(w) - 1)])
        step = np.linalg.solve(H, g); w -= step
        if np.max(np.abs(step)) < 1e-10:
            break
    return 1 / (1 + np.exp(-B @ w))

def knn(Z, y, Znew, k=15):  # Euclidean distance on standardised features
    d2 = ((Znew[:, None, :] - Z[None, :, :]) ** 2).sum(2)
    return y[np.argsort(d2, axis=1)[:, :k]].mean(1)  # neighbour fraction

def build(X, y, depth=0):  # CART, Gini splits, depth <= 3, leaf >= 20
    node = {"p": y.mean()}
    if depth >= 3 or len(y) < 40 or y.sum() in (0, len(y)):
        return node
    best = None
    for j in range(X.shape[1]):
        for t in np.unique(np.quantile(X[:, j], np.linspace(.1, .9, 9))):
            L = X[:, j] <= t
            if L.sum() < 20 or (~L).sum() < 20:
                continue
            gini = lambda v: 2 * v.mean() * (1 - v.mean())
            score = (L.sum() * gini(y[L]) + (~L).sum() * gini(y[~L])) / len(y)
            if best is None or score < best[0]:
                best = (score, j, t)
    if best is None or best[0] >= 2 * y.mean() * (1 - y.mean()) - 1e-9:
        return node
    _, j, t = best; L = X[:, j] <= t
    node.update(j=j, t=t, left=build(X[L], y[L], depth + 1),
                right=build(X[~L], y[~L], depth + 1))
    return node

def tree_p(node, X):
    if "j" not in node:
        return np.full(len(X), node["p"])
    L = X[:, node["j"]] <= node["t"]
    out = np.empty(len(X))
    out[L], out[~L] = tree_p(node["left"], X[L]), tree_p(node["right"], X[~L])
    return out

def metrics(y, p, thr=0.5):  # positive class crowded=1; flag if p >= thr
    pred = (p >= thr).astype(int)
    tp=int(((pred==1)&(y==1)).sum()); fp=int(((pred==1)&(y==0)).sum())
    fn=int(((pred==0)&(y==1)).sum()); tn=int(((pred==0)&(y==0)).sum())
    vals, inv, cnt = np.unique(p, return_inverse=True, return_counts=True)
    ends = np.cumsum(cnt); ranks = ((ends - cnt + ends + 1) / 2)[inv]  # tied ranks
    npos, nneg = int((y == 1).sum()), int((y == 0).sum())
    auc = (ranks[y == 1].sum() - npos * (npos + 1) / 2) / (npos * nneg)
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, acc=(tp + tn) / len(y), auc=auc,
                brier=float(np.mean((p - y) ** 2)), sens=tp / (tp + fn),
                prec=tp / (tp + fp) if tp + fp else 0.0, cost=fp + 2 * fn)

tree = build(Xtr, ytr)  # tree uses raw features; splits are scale-free
probs = {"logistic": (logistic(Ztr, ytr, Zva), logistic(Ztr, ytr, Zte)),
         "knn": (knn(Ztr, ytr, Zva), knn(Ztr, ytr, Zte)),
         "tree": (tree_p(tree, Xva), tree_p(tree, Xte))}
for name, (_, p) in probs.items():  # sealed test scored exactly once
    m = metrics(yte, p)
    print(f"test {name}: acc={m['acc']:.3f} AUC={m['auc']:.3f} "
          f"Brier={m['brier']:.3f} sens={m['sens']:.3f} "
          f"prec={m['prec']:.3f} cost={m['cost']}")
base = np.full(len(yte), ytr.mean())  # prevalence baseline, train rate
mb = metrics(yte, base)
print(f"test baseline: acc={mb['acc']:.3f} Brier={mb['brier']:.3f} "
      f"sens={mb['sens']:.3f} cost={mb['cost']}")
a = probs["logistic"][1] >= 0.5; b = probs["tree"][1] >= 0.5
print(f"discordant logistic-only={int(((a == yte) & (b != yte)).sum())} "
      f"tree-only={int(((b == yte) & (a != yte)).sum())} of {len(yte)}")
grid = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50]  # threshold on validation only
costs = [metrics(yva, probs["logistic"][0], t)["cost"] for t in grid]
print("validation logistic cost FP+2FN:", dict(zip(grid, costs)))
thr = grid[int(np.argmin(costs))]
m = metrics(yte, probs["logistic"][1], thr)  # fixed thr, then report test
print(f"chosen thr={thr:.2f} test TP/FP/FN/TN={m['tp']}/{m['fp']}/"
      f"{m['fn']}/{m['tn']} sens={m['sens']:.3f} prec={m['prec']:.3f} "
      f"cost={m['cost']}")
print("Python", sys.version.split()[0], "pandas", pd.__version__,
      "numpy", np.__version__)
