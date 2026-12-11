#!/usr/bin/env python3
"""Verify Topic E3.7 v1.4 numbers and generate its figure CSVs.

Preserved statistics came from the shared verify_E3_7_E3_9.py (retired
stub redirecting here; synthetic
commute data, seed 37); this script re-asserts the E3.7 subset from the
shipped commute_synthetic.csv, writes fig_depth.csv and fig_leaves.csv
(plotted with addplot table), and generates/asserts the method-transfer
library-seats file. Run from the topic folder:
    python3 data/verify_E3_7_v14.py
"""
import csv
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
OUT = []


def log(s=""):
    OUT.append(str(s)); print(s)


def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)


d = pd.read_csv(HERE / "commute_synthetic.csv")
NAMES = ["rain", "peak", "walk"]
X, y = d[NAMES].to_numpy(float), d["late"].to_numpy(float)
n = len(d)
assert n == 240 and int(y.sum()) == 88 and int(d.isna().sum().sum()) == 0
log(f"n={n} late={int(y.sum())} rate={y.mean():.3f} "
    f"rain_mean={d.rain.mean():.2f} peak_share={d.peak.mean():.3f} "
    f"walk_mean={d.walk.mean():.2f}")


def gini(yy):
    p = yy.mean(); return 2 * p * (1 - p)


def best_split(idx, feats, minleaf):
    best = None
    for j in feats:
        vals = np.unique(X[idx, j])
        for t in (vals[:-1] + vals[1:]) / 2:
            L, R = idx[X[idx, j] <= t], idx[X[idx, j] > t]
            if len(L) < minleaf or len(R) < minleaf:
                continue
            s = (len(L) * gini(y[L]) + len(R) * gini(y[R])) / len(idx)
            if best is None or s < best[0] - 1e-12:
                best = (s, j, t, L, R)
    return best


def build(idx, depth, maxdepth, minleaf):
    node = {"n": len(idx), "p": y[idx].mean(), "leaf": True}
    if depth >= maxdepth or len(idx) < 2 * minleaf or y[idx].std() == 0:
        return node
    b = best_split(idx, range(3), minleaf)
    if b is None or b[0] >= gini(y[idx]) - 1e-9:
        return node
    node.update(leaf=False, j=b[1], t=b[2],
                L=build(b[3], depth + 1, maxdepth, minleaf),
                R=build(b[4], depth + 1, maxdepth, minleaf))
    return node


def predict(node, Xnew):
    out = []
    for x in Xnew:
        nd = node
        while not nd["leaf"]:
            nd = nd["L"] if x[nd["j"]] <= nd["t"] else nd["R"]
        out.append(nd["p"])
    return np.array(out)


def leaves(node):
    return 1 if node["leaf"] else leaves(node["L"]) + leaves(node["R"])


def leaf_list(node):
    if node["leaf"]:
        return [(node["n"], round(float(node["p"]), 3))]
    return leaf_list(node["L"]) + leaf_list(node["R"])


def impurity_R(node):
    if node["leaf"]:
        return node["n"] * node["p"] * (1 - node["p"])
    return impurity_R(node["L"]) + impurity_R(node["R"])


idx = np.arange(n)
close(gini(y), 0.4644, 1e-3); log(f"root Gini={gini(y):.4f}")
for j, v in enumerate(NAMES):
    s, _, t, L, R = best_split(idx, [j], 15)
    log(f"best {v} split <={t:.2f}: weighted Gini={s:.4f} "
        f"L n={len(L)} p={y[L].mean():.3f} R n={len(R)} p={y[R].mean():.3f}")
close(best_split(idx, [0], 15)[2], 6.95)
log(f"Gini gain rain split = {gini(y) - best_split(idx, [0], 15)[0]:.4f}")

tree3 = build(idx, 0, 3, 15)
assert leaf_list(tree3) == [(61, 0.066), (20, 0.300), (21, 0.095),
                            (65, 0.462), (36, 0.611), (16, 0.375),
                            (21, 0.857)]
log(f"depth-3 minleaf-15 tree: leaves={leaves(tree3)} "
    f"leaf (n,p)={leaf_list(tree3)}")
for xnew, want in [([2, 0, 6], 0.066), ([12, 1, 10], 0.611),
                   ([20, 1, 18], 0.857), ([9, 0, 14], 0.375)]:
    got = predict(tree3, np.array([xnew], float))[0]
    close(got, want, 1e-3); log(f"trace {xnew}: p={got:.3f}")

# XOR / greedy invisibility (exact, no data)
xor = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}
assert sum(xor.values()) / 4 == 0.5
for j in (0, 1):
    child = [[v for k, v in xor.items() if k[j] == s] for s in (0, 1)]
    assert all(sum(c) / len(c) == 0.5 for c in child)
log("XOR: root p=0.5, each first split gain 0, two-split tree pure")

# Depth scan (minleaf 5, 5-fold CV, folds seed 7) -> fig_depth.csv
folds = np.array_split(np.random.default_rng(7).permutation(n), 5)
rows = []
for dep in [1, 2, 3, 4, 6, 10]:
    tr = build(idx, 0, dep, 5); pr = predict(tr, X)
    cv = np.zeros(n)
    for f in folds:
        cv[f] = predict(build(np.setdiff1d(idx, f), 0, dep, 5), X[f])
    row = dict(depth=dep, leaves=leaves(tr),
               train_acc=float(np.mean((pr >= .5) == y)),
               train_brier=float(np.mean((pr - y) ** 2)),
               cv_brier=float(np.mean((cv - y) ** 2)),
               cv_acc=float(np.mean((cv >= .5) == y)),
               constant=float(y.mean() * (1 - y.mean())))
    rows.append(row)
    log(f"depth {dep}: leaves={row['leaves']} train_acc={row['train_acc']:.3f} "
        f"train_Brier={row['train_brier']:.3f} CV_Brier={row['cv_brier']:.3f} "
        f"CV_acc={row['cv_acc']:.3f}")
pd.DataFrame(rows).to_csv(HERE / "fig_depth.csv", index=False)
assert [round(r["cv_brier"], 3) for r in rows] == \
    [0.205, 0.201, 0.197, 0.213, 0.243, 0.244]
close(rows[0]["constant"], 0.232, 1e-3)

# Leaf rates -> fig_leaves.csv (bar chart; counts must sum to n)
leaf_rows = [dict(leaf=i + 1, n=nn, rate_pct=100 * p)
             for i, (nn, p) in enumerate(leaf_list(tree3))]
pd.DataFrame(leaf_rows).to_csv(HERE / "fig_leaves.csv", index=False)
assert sum(r["n"] for r in leaf_rows) == 240 and len(leaf_rows) == 7
log(f"fig_leaves: 7 bars, leaf n sum={sum(r['n'] for r in leaf_rows)}")

# Cost-complexity ingredients (minleaf 15)
for dep in range(5):
    t = build(idx, 0, dep, 15)
    log(f"pruning depth {dep}: leaves={leaves(t)} R={impurity_R(t):.2f}")
assert [leaves(build(idx, 0, dep, 15)) for dep in range(5)] == [1, 2, 4, 7, 10]
log("alpha=1 best depth 3 (47.8); alpha=2 best depth 2 (52.4); "
    "depth3 beats depth2 iff alpha<1.2")

# Exercises / leaf uncertainty
close(np.sqrt(0.857 * 0.143 / 21), 0.076, 1e-3)
close(np.sqrt(0.375 * 0.625 / 16), 0.121, 1e-3)
log("leaf 18/21 SE=0.076; exercise-5 leaf SE=0.121; "
    "exercise Gini root=0.375 weighted=0.279 gain=0.096")

# Method-transfer file: CUHK library seats (synthetic, seed 20261210).
# logit P(no seat) = -2.7 + 0.17*week + 0.11*(hour-8) - 0.22*floor.
rng = np.random.default_rng(20261210)
m = 200
hour = rng.integers(8, 23, m); week = rng.integers(1, 15, m)
floor = rng.integers(1, 6, m)
eta = -2.7 + 0.17 * week + 0.11 * (hour - 8) - 0.22 * floor
noseat = rng.binomial(1, 1 / (1 + np.exp(-eta)))
transfer = pd.DataFrame(dict(hour=hour, week=week, floor=floor, noseat=noseat))
transfer.to_csv(HERE / "transfer_library_synthetic.csv", index=False)
log(f"transfer library: n={m} noseat={int(noseat.sum())} "
    f"rate={noseat.mean():.3f} missing=0")

# Figure checks: CSVs read back match asserted values; bar shift guard.
fig = pd.read_csv(HERE / "fig_depth.csv")
assert np.allclose(fig.cv_brier, [r["cv_brier"] for r in rows])
assert np.allclose(fig.train_brier, [r["train_brier"] for r in rows])
content = (HERE.parent / "content.tex").read_text()
assert "bar shift=0pt" in content, "multi/single bar shift guard"
assert "table[x=" in content and "coordinates" not in content
log("figure checks PASS: fig_depth points match, leaf bars sum to 240, "
    "bar shift=0pt present, no hand-typed coordinates")
log("ALL CHECKS PASSED")
(HERE / "E3_7_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
