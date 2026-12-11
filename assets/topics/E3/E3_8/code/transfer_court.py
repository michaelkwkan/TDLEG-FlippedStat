# Method transfer (Topic E3.8): bagging, random forests, AdaBoost.
# AI-generated code, checked by running (Python 3.12.3, numpy/pandas;
# scikit-learn is not installed, so CART is implemented by hand).
# Run from the topic folder: python3 code/transfer_court.py
import math, platform
import numpy as np, pandas as pd
print("Python", platform.python_version(), "| numpy", np.__version__,
      "| pandas", pd.__version__, "| scikit-learn: not installed")
d = pd.read_csv("data/court_noshow_synthetic.csv")
print("rows:", len(d), " missing cells:", int(d.isna().sum().sum()),
      " noshow:", int(d.noshow.sum()), " noshow rate:", round(d.noshow.mean(), 3))
NAMES = ["lead", "weekend", "group"]
X = d[NAMES].to_numpy(float); y = d.noshow.to_numpy()
# The split column was made with seed 13; rebuilding that permutation
# also fixes the row order the bootstrap draws see (order matters).
perm13 = np.random.default_rng(13).permutation(len(d))
te, trn = perm13[:80], perm13[80:]
assert set(te.tolist()) == set(np.where(d.split == "test")[0].tolist())
print("train:", len(trn), " test:", len(te),
      " test noshow rate:", round(y[te].mean(), 3))
def gini(yy):
    p = yy.mean(); return 2 * p * (1 - p)
def best_split(idx, feats, minleaf=5):
    best = None
    for j in feats:
        vals = np.unique(X[idx, j])
        for t in (vals[:-1] + vals[1:]) / 2:
            L = idx[X[idx, j] <= t]; R = idx[X[idx, j] > t]
            if len(L) < minleaf or len(R) < minleaf: continue
            s = (len(L) * gini(y[L]) + len(R) * gini(y[R])) / len(idx)
            if best is None or s < best[0] - 1e-12:
                best = (s, j, t, L, R)
    return best
class Node: pass
def build(idx, depth=0, mtry=None, rng=None):
    # Depth at most 4, minimum leaf 5; mtry predictors may compete
    # at each split (mtry = None means all 3: bagging / single tree).
    nd = Node(); nd.pred = y[idx].mean(); nd.leaf = True
    if depth >= 4 or len(idx) < 10 or y[idx].std() == 0: return nd
    feats = range(3) if mtry is None else rng.choice(3, size=mtry,
                                                     replace=False)
    b = best_split(idx, feats)
    if b is None or b[0] >= gini(y[idx]) - 1e-9: return nd
    nd.leaf = False; nd.j, nd.t = b[1], b[2]
    nd.L = build(b[3], depth + 1, mtry, rng)
    nd.R = build(b[4], depth + 1, mtry, rng)
    return nd
def predict(nd, Xnew):
    out = []
    for x in Xnew:
        cur = nd
        while not cur.leaf:
            cur = cur.L if x[cur.j] <= cur.t else cur.R
        out.append(cur.pred)
    return np.array(out)
def score(pr):  # held-out accuracy at 0.5 and Brier score
    return np.mean((pr >= .5) == y[te]), np.mean((pr - y[te]) ** 2)
a, b = score(np.zeros(len(te)))
print(f"always shows up: test_acc={a:.3f} test_Brier={b:.3f}")
a, b = score(predict(build(trn), X[te]))
print(f"single depth-4 tree: test_acc={a:.3f} test_Brier={b:.3f}")
def ensemble(label, mtry):
    rng = np.random.default_rng(123)  # same seed for each method
    pos = {v: i for i, v in enumerate(trn)}
    oob_sum = np.zeros(len(trn)); oob_cnt = np.zeros(len(trn))
    preds, trees = [], []
    for _ in range(200):
        boot = rng.choice(trn, size=len(trn), replace=True)
        tree = build(boot, mtry=mtry, rng=rng); trees.append(tree)
        preds.append(predict(tree, X[te]))
        oob = [v for v in trn if v not in set(boot.tolist())]
        for v, pv in zip(oob, predict(tree, X[oob])):
            oob_sum[pos[v]] += pv; oob_cnt[pos[v]] += 1
    pr = np.mean(preds, axis=0); oobp = oob_sum / np.maximum(oob_cnt, 1)
    a, b = score(pr)
    print(f"{label} B=200: test_acc={a:.3f} test_Brier={b:.3f} "
          f"OOB_acc={np.mean((oobp >= .5) == y[trn]):.3f} "
          f"OOB_Brier={np.mean((oobp - y[trn]) ** 2):.3f} "
          f"mean OOB trees/row={oob_cnt.mean():.1f}")
    return trees, pr
ensemble("bagging", None)
trees1, pr1 = ensemble("forest mtry=1", 1)
ensemble("forest mtry=2", 2)
base = np.mean((pr1 - y[te]) ** 2)
for j in range(3):  # permutation importance, held-out rows, seed 99
    Xp = X[te].copy()
    Xp[:, j] = np.random.default_rng(99).permutation(Xp[:, j])
    pp = np.mean([predict(t, Xp) for t in trees1], axis=0)
    print(f"perm importance {NAMES[j]}: Brier {base:.3f} -> "
          f"{np.mean((pp - y[te]) ** 2):.3f} "
          f"({np.mean((pp - y[te]) ** 2) - base:+.3f})")
print("P(row out of bag) =", round((1 - 1 / 160) ** 160, 3),
      " limit e^-1 =", round(math.exp(-1), 3))
for eps in (0.1, 0.3, 0.45, 0.5):
    al = 0.5 * math.log((1 - eps) / eps) if eps < 0.5 else 0.0
    print(f"alpha(eps={eps}) = {al:.3f}")
yy = np.where(y == 1, 1, -1)
def stump_fit(idx, w):
    best = None
    for j in range(3):
        vals = np.unique(X[idx, j])
        for t in (vals[:-1] + vals[1:]) / 2:
            for s in (1, -1):
                pred = np.where(s * (X[idx, j] - t) > 0, 1, -1)
                err = np.sum(w[pred != yy[idx]])
                if best is None or err < best[0]: best = (err, j, t, s)
    return best
def adaboost(idx, upto=100):
    # Returns (stump, alpha) list; weights renormalised each round.
    w = np.ones(len(idx)) / len(idx); out = []
    for _ in range(upto):
        err, j, t, s = stump_fit(idx, w)
        al = 0.5 * math.log((1 - err) / err)
        ptr = np.where(s * (X[idx, j] - t) > 0, 1, -1)
        w = w * np.exp(-al * yy[idx] * ptr); w /= w.sum()
        out.append((err, j, t, s, al))
    return out
def boost_score(stumps, idx, m):
    F = sum(al * np.where(s * (X[idx, j] - t) > 0, 1, -1)
            for _, j, t, s, al in stumps[:m])
    return np.mean(np.sign(F) == yy[idx])
stumps = adaboost(trn)
for m in (1, 2, 3):
    err, j, t, s, al = stumps[m - 1]
    print(f"stump {m}: {NAMES[j]}>{t:.2f} s={s} werr={err:.3f} "
          f"alpha={al:.3f}")
# Rounds chosen by 5-fold CV inside training (fold seed 7); the
# held-out column is reported once and never used as the selector.
folds = np.array_split(np.random.default_rng(7).permutation(trn), 5)
fold_stumps = [adaboost(np.setdiff1d(trn, f)) for f in folds]
for m in (1, 2, 3, 5, 10, 20, 50, 100):
    cv = np.mean([boost_score(st, f, m)
                  for st, f in zip(fold_stumps, folds)])
    print(f"AdaBoost m={m}: CV_acc={cv:.3f} "
          f"train_acc={boost_score(stumps, trn, m):.3f} "
          f"test_acc={boost_score(stumps, te, m):.3f}")
