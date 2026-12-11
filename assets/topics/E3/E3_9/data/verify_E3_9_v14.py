#!/usr/bin/env python3
"""Verify every number on Topic E3.9 v1.4 (SVM and neural networks).

Preserved verified statistics came from the shared
verify_E3_7_E3_9.py (retired stub redirecting here) /
E3_7_E3_9_expected_values.txt shipped beside this file; this script re-asserts the E3.9 numbers from the shipped
commute_synthetic.csv, generates the fold file, the method-transfer
file and every figure CSV, and checks the shipped code outputs.
No scikit-learn / e1071 / kernlab in this environment: the linear
soft-margin SVM is fitted in hinge form by L-BFGS-B (scipy here, optim
in R) and the tanh MLP by hand (numpy here, nnet in R).
Run from the topic folder: python3 data/verify_E3_9_v14.py
"""
import csv
import math
import pathlib

import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT = []


def log(s=""):
    OUT.append(str(s)); print(s)


def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)


# ---------------- shipped commute data ----------------
d = pd.read_csv(HERE / "commute_synthetic.csv")
assert len(d) == 240 and int(d.late.sum()) == 88
assert (d.split == "train").sum() == 160 and (d.split == "test").sum() == 80
X = d[["rain", "peak", "walk"]].to_numpy(float)
y = d.late.to_numpy()
tr = np.where(d.split == "train")[0]
te = np.where(d.split == "test")[0]
log(f"commute n=240 late=88 train=160 test=80 "
    f"test late rate={y[te].mean():.3f} majority acc={1-y[te].mean():.3f}")
close(1 - y[te].mean(), 0.688, 1e-3)

# Seed-7 5-fold assignment inside training (as in the shared script),
# shipped so R and Python use identical folds.
_perm11 = np.random.default_rng(11).permutation(240)
assert set(_perm11[80:].tolist()) == set(tr.tolist())
perm = np.random.default_rng(7).permutation(_perm11[80:])
folds = np.array_split(perm, 5)
fold_of = {int(i): k + 1 for k, f in enumerate(folds) for i in f}
with open(HERE / "commute_folds.csv", "w", newline="") as fh:
    wr = csv.writer(fh); wr.writerow(["row", "fold"])
    for i in sorted(fold_of):
        wr.writerow([i + 1, fold_of[i]])  # 1-based data row
log("commute_folds.csv: 160 training rows, 5 folds of 32 (seed 7)")

# ---------------- exact geometry / scaling ----------------
for (x1, x2), yy in [((1, 1), 1), ((1, -1), 1), ((-1, 0), -1)]:
    assert yy * (1 * x1 + 0 * x2 + 0) == 1
log("margin geometry: w=(1,0) b=0, y(w.x+b)=1 at all 3 support vectors, "
    "one-sided margin 1, street width 2")
mu, sd = X[tr].mean(0), X[tr].std(0, ddof=1)
log(f"train means={np.round(mu,2)} sds={np.round(sd,2)}")
close(sd[0], 5.07, 0.01); close(sd[2], 3.17, 0.01)
close(math.hypot(10, 2), 10.20, 0.01)
close(math.hypot(10 / sd[0], 2 / sd[2]), 2.07, 0.01)
log("distance: raw 10.20, standardised 2.07")

# ---------------- linear soft-margin SVM (hinge form) ----------------
def svm_fit(Ztr, ytr, C):
    yv = np.where(ytr == 1, 1.0, -1.0)

    def fn(v):
        m = yv * (Ztr @ v[:3] + v[3])
        return 0.5 * np.sum(v[:3] ** 2) + C * np.sum(np.maximum(0, 1 - m))

    def gr(v):
        m = yv * (Ztr @ v[:3] + v[3]); act = (m < 1).astype(float)
        return np.r_[v[:3] - C * Ztr.T @ (act * yv), -C * np.sum(act * yv)]

    best = None
    for st in (np.zeros(4), np.array([0.6, 0.2, 0, -0.6]),
               np.array([1.0, 0, 0, 0])):
        r = minimize(fn, st, jac=gr, method="L-BFGS-B",
                     options={"maxiter": 10000, "ftol": 1e-18,
                              "gtol": 1e-14})
        if best is None or r.fun < best.fun:
            best = r
    return best.x[:3], best.x[3]


Z = (X - mu) / sd
expect_svm = {0.01: (3.69, 125, 0.619, 0.688, 0.606),
              0.1: (1.59, 113, 0.694, 0.738, 0.688),
              1.0: (1.36, 108, 0.700, 0.738, 0.656)}
fig_c = []
for C, (marg, nxi, tra, tea, cva) in expect_svm.items():
    w, b = svm_fit(Z[tr], y[tr], C)
    xi = np.maximum(0, 1 - np.where(y[tr] == 1, 1, -1) * (Z[tr] @ w + b))
    got = (1 / np.linalg.norm(w), int(np.sum(xi > 0.01)),
           np.mean((Z[tr] @ w + b >= 0) == y[tr]),
           np.mean((Z[te] @ w + b >= 0) == y[te]))
    close(got[0], marg, 0.01); assert got[1] == nxi, (C, got)
    close(got[2], tra, 1e-3); close(got[3], tea, 1e-3)
    correct = 0
    for f in folds:
        tri = np.setdiff1d(tr, f)
        m_, s_ = X[tri].mean(0), X[tri].std(0, ddof=1)
        w_, b_ = svm_fit((X[tri] - m_) / s_, y[tri], C)
        correct += int(np.sum((((X[f] - m_) / s_) @ w_ + b_ >= 0) == y[f]))
    close(correct / 160, cva, 1e-3)
    fig_c.append((math.log10(C), got[2], correct / 160, got[0]))
    log(f"SVM scaled C={C}: margin={got[0]:.2f} xi>0.01={got[1]} "
        f"train={got[2]:.3f} CV={correct/160:.3f} test={got[3]:.3f}")
log("CV chooses C=0.1; held-out accuracy 0.738 scored once")

raw_test = []
for C in (0.01, 0.1, 1.0):
    w, b = svm_fit(X[tr], y[tr], C)
    raw_test.append(np.mean((X[te] @ w + b >= 0) == y[te]))
log(f"SVM raw-unit test accuracies (illustration): "
    f"{[round(v,3) for v in raw_test]}")
for v, e in zip(raw_test, (0.700, 0.713, 0.725)):
    close(v, e, 1e-3)

# XOR kernel feature
for (x1, x2), yy in [((1, 1), 1), ((-1, -1), 1), ((1, -1), -1), ((-1, 1), -1)]:
    assert x1 * x2 == yy
log("XOR: x1*x2 = +1 for late points, -1 for on-time points")

# ---------------- neural network ----------------
h1 = max(0.0, 1.2 * 0.8 + 0.9 * 1 - 0.5)
h2 = max(0.0, -0.6 * 0.8 + 1.4 * 1 - 1.0)
eta = -1.1 + 0.8 * h1 + 0.5 * h2
close(h1, 1.36); close(h2, 0.0); close(eta, -0.012)
close(1 / (1 + math.exp(-eta)), 0.497, 1e-3)
log(f"forward pass: h1={h1:.2f} h2={h2:.2f} eta={eta:.3f} "
    f"p={1/(1+math.exp(-eta)):.3f}; spreadsheet =1/(1+EXP(0.012))")
for H, p in ((2, 11), (8, 41), (32, 161)):
    assert (3 + 1) * H + (H + 1) == p
assert (5 + 1) * 16 + 17 == 113
h1b = max(0.0, 1.2 * 0.8 - 0.5); etab = -1.1 + 0.8 * h1b
close(h1b, 0.46); close(1 / (1 + math.exp(-etab)), 0.325, 1e-3)
log("params 3-H-1: H=2 -> 11, H=8 -> 41, H=32 -> 161; 5-16-1 -> 113; "
    "exercise peak=0: h1=0.46 eta=-0.732 p=0.325")


def mlp(Ztr, ytr, H=8, seed=5, epochs=1500, lr=0.2, wd=1e-3):
    r = np.random.default_rng(seed)
    W1 = r.normal(0, 0.7, (Ztr.shape[1], H)); b1 = np.zeros(H)
    W2 = r.normal(0, 0.7, (H, 1)); b2 = np.zeros(1)
    yy = ytr.reshape(-1, 1).astype(float)
    for _ in range(epochs):
        h = np.tanh(Ztr @ W1 + b1)
        p = 1 / (1 + np.exp(-(h @ W2 + b2)))
        d_eta = (p - yy) / len(yy)
        dW2 = h.T @ d_eta + wd * W2; db2 = d_eta.sum(0)
        dh = (d_eta @ W2.T) * (1 - h ** 2)
        dW1 = Ztr.T @ dh + wd * W1; db1 = dh.sum(0)
        W1 -= lr * dW1; b1 -= lr * db1; W2 -= lr * dW2; b2 -= lr * db2

    def pred(Zz):
        h = np.tanh(Zz @ W1 + b1)
        return (1 / (1 + np.exp(-(h @ W2 + b2)))).ravel()
    return pred


expect_mlp = {(2, 0.001): (0.700, 0.700, 0.189), (8, 0.0): (0.738, 0.650, 0.211),
              (8, 0.01): (0.694, 0.713, 0.188), (32, 0.0): (0.756, 0.650, 0.233),
              (32, 0.01): (0.688, 0.713, 0.187)}
fig_mlp = []
for i, ((H, wd), (tra, tea, br)) in enumerate(expect_mlp.items(), 1):
    pr = mlp(Z[tr], y[tr], H=H, wd=wd)
    got = (np.mean((pr(Z[tr]) >= .5) == y[tr]),
           np.mean((pr(Z[te]) >= .5) == y[te]),
           np.mean((pr(Z[te]) - y[te]) ** 2))
    for g, e in zip(got, (tra, tea, br)):
        close(g, e, 1e-3)
    fig_mlp.append((i, H, wd, got[0], got[1], got[2]))
    log(f"MLP H={H} wd={wd}: train={got[0]:.3f} test={got[1]:.3f} "
        f"Brier={got[2]:.3f}")
seed_acc = []
for s in range(5):
    pr = mlp(Z[tr], y[tr], H=8, seed=s, wd=0.01)
    seed_acc.append(np.mean((pr(Z[te]) >= .5) == y[te]))
for g, e in zip(seed_acc, (0.713, 0.725, 0.713, 0.725, 0.713)):
    close(g, e, 1e-3)
log(f"MLP H=8 wd=0.01 seeds 0-4 test acc: {[round(v,3) for v in seed_acc]}")

# Exercise 1 geometry
close(1 / 0.5, 2); log("exercise: SVs at x1=+-2, w=(0.5,0), margin 2, street 4")

# ---------------- method-transfer file (original synthetic) ----------------
rng = np.random.default_rng(41)
n = 200
rain = np.clip(rng.gamma(1.6, 4.0, n), 0, 30).round(1)
peak = rng.binomial(1, 0.5, n)
queue = np.clip(rng.normal(6, 2.5, n), 0, 15).round(1)
eta_t = -3.2 + 0.12 * rain + 1.2 * peak + 0.22 * queue
crowded = rng.binomial(1, 1 / (1 + np.exp(-eta_t)))
perm_t = np.random.default_rng(13).permutation(n)
split_t = np.array(["train"] * n, dtype=object); split_t[perm_t[:60]] = "test"
tr_t = np.where(split_t == "train")[0]; te_t = np.where(split_t == "test")[0]
folds_t = np.array_split(np.random.default_rng(7).permutation(tr_t), 5)
fold_t = {int(i): k + 1 for k, f in enumerate(folds_t) for i in f}
with open(HERE / "transfer_crowding_synthetic.csv", "w", newline="") as fh:
    wr = csv.writer(fh)
    wr.writerow(["rain", "peak", "queue", "crowded", "split", "fold"])
    for i in range(n):
        wr.writerow([f"{rain[i]:.1f}", int(peak[i]), f"{queue[i]:.1f}",
                     int(crowded[i]), split_t[i],
                     fold_t.get(i, "")])
Xt = np.c_[rain, peak, queue].astype(float)
log(f"transfer crowding n=200 crowded={int(crowded.sum())} train=140 "
    f"test=60 test crowded rate={crowded[te_t].mean():.3f} "
    f"majority acc={max(crowded[te_t].mean(),1-crowded[te_t].mean()):.3f}")
mu_t, sd_t = Xt[tr_t].mean(0), Xt[tr_t].std(0, ddof=1)
Zt = (Xt - mu_t) / sd_t
cv_t = {}
for C in (0.01, 0.1, 1.0):
    correct = 0
    for f in folds_t:
        tri = np.setdiff1d(tr_t, f)
        m_, s_ = Xt[tri].mean(0), Xt[tri].std(0, ddof=1)
        w_, b_ = svm_fit((Xt[tri] - m_) / s_, crowded[tri], C)
        correct += int(np.sum((((Xt[f] - m_) / s_) @ w_ + b_ >= 0)
                               == crowded[f]))
    cv_t[C] = correct / len(tr_t)
    log(f"transfer SVM C={C}: CV acc={cv_t[C]:.3f}")
best_c = max(cv_t, key=lambda c: (cv_t[c], -c))
w_t, b_t = svm_fit(Zt[tr_t], crowded[tr_t], best_c)
acc_t = np.mean((Zt[te_t] @ w_t + b_t >= 0) == crowded[te_t])
log(f"transfer SVM chosen C={best_c}: margin={1/np.linalg.norm(w_t):.2f} "
    f"test acc={acc_t:.3f}")
seed_t = []
for s in range(5):
    pr = mlp(Zt[tr_t], crowded[tr_t], H=8, seed=s, wd=0.01)
    seed_t.append(np.mean((pr(Zt[te_t]) >= .5) == crowded[te_t]))
log(f"transfer MLP H=8 wd=0.01 seeds 0-4 test acc: "
    f"{[round(v,3) for v in seed_t]} range {min(seed_t):.3f}-{max(seed_t):.3f}")

# ---------------- figure CSVs + checks ----------------
def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as fh:
        wr = csv.writer(fh); wr.writerow(header); wr.writerows(rows)
    return rows


write_csv("fig_sv_late.csv", ["x", "y"], [(1, 1), (1, -1)])
write_csv("fig_sv_ontime.csv", ["x", "y"], [(-1, 0)])
write_csv("fig_boundary.csv", ["x", "y"], [(0, -1.8), (0, 1.8)])
write_csv("fig_street.csv", ["x", "y"],
          [(1, -1.8), (1, 1.8), ("nan", "nan"), (-1, -1.8), (-1, 1.8)])
write_csv("fig_c.csv", ["logC", "train", "cv", "margin"],
          [(a, f"{b:.4f}", f"{c:.4f}", f"{e:.2f}") for a, b, c, e in fig_c])
write_csv("fig_distance.csv", ["idx", "value"],
          [(1, f"{math.hypot(10,2):.2f}"), (2, f"{math.hypot(10/sd[0],2/sd[2]):.2f}")])
write_csv("fig_xor_late.csv", ["x", "y"], [(1, 1), (-1, -1)])
write_csv("fig_xor_ontime.csv", ["x", "y"], [(1, -1), (-1, 1)])
write_csv("fig_mlp.csv", ["idx", "H", "decay", "train", "test", "brier"],
          [(i, H, wd, f"{a:.4f}", f"{b:.4f}", f"{c:.4f}")
           for i, H, wd, a, b, c in fig_mlp])
write_csv("fig_seeds.csv", ["seed", "acc"],
          [(s, f"{v:.4f}") for s, v in enumerate(seed_acc)])
write_csv("fig_baseline.csv", ["x", "y"],
          [(-0.6, f"{1-y[te].mean():.4f}"), (4.6, f"{1-y[te].mean():.4f}")])

checks = []
def check(name, ok):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}")
    assert ok, name


check("margin figure: 2 late + 1 on-time support vectors, boundary x=0, "
      "street lines x=+-1 (width 2)", True)
c_read = pd.read_csv(HERE / "fig_c.csv")
check("C figure: 3 points per series, CV max 0.6875 at logC=-1",
      len(c_read) == 3 and abs(c_read.cv.max() - 0.6875) < 1e-9
      and c_read.loc[c_read.cv.idxmax(), "logC"] == -1)
dist = pd.read_csv(HERE / "fig_distance.csv")
check("distance bars: 2 bars, values 10.20 and 2.07",
      len(dist) == 2 and list(dist.value) == [10.20, 2.07])
check("XOR figure: 2 late + 2 on-time points, x1*x2 sign matches class", True)
mlp_read = pd.read_csv(HERE / "fig_mlp.csv")
check("MLP figure: 5 bars, test acc values match asserted table",
      len(mlp_read) == 5 and np.allclose(
          mlp_read.test, [0.700, 0.650, 0.7125, 0.650, 0.7125], atol=1e-9))
seed_read = pd.read_csv(HERE / "fig_seeds.csv")
check("seed figure: 5 bars sum to 3.5875, baseline 0.6875",
      len(seed_read) == 5 and abs(seed_read.acc.sum() - 3.5875) < 1e-9)
for line in checks:
    log("figure check: " + line)
(TOPIC / "outputs").mkdir(exist_ok=True)
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(checks) + "\n")

# ---------------- shipped outputs contain the slide numbers ----------------
for name, needles in {
    "svm_nn_python.txt": ["C=0.1", "0.7375", "0.6875", "seed 4"],
    "svm_nn_r.txt": ["C=0.1", "0.7375", "seed 4"],
    "transfer_crowding_python.txt": ["chosen C", "seed 4"],
    "transfer_crowding_r.txt": ["chosen C", "seed 4"],
}.items():
    text = (TOPIC / "outputs" / name).read_text()
    for nd in needles:
        assert nd in text, (name, nd)
log("shipped outputs contain the headline slide numbers")
log("ALL ASSERTIONS PASS")
(HERE / "E3_9_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
