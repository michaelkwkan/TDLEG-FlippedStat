#!/usr/bin/env python3
"""Verify every number on Topic E3.10 v1.4 slides and regenerate its data.

Main scenario is synthetic (no real students): a bagged ensemble of
200 depth-3 trees (numpy implementation below, no sklearn) trained on
n=800 synthetic students and evaluated on n=400 held-out synthetic
students, seed 310 -- exactly the construction behind the pre-v1.4
deck (topics/E3/data/verify_E3_10_E3_12.py), so all verified numbers
are preserved. The transfer file is a separate synthetic rainstorm /
street-flooding file (n=300 district-days, seed 7310).
Writes: both datasets, all figure CSVs, expected values, figure checks.
Run from the topic folder: python3 data/verify_E3_10_v14.py
"""
import csv
import math
import pathlib

import numpy as np
from scipy import stats
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT, CHECKS = [], []
NCHECK = 0


def log(s=""):
    OUT.append(str(s)); print(s)


def check(cond, label):
    global NCHECK
    NCHECK += 1
    assert cond, label
    CHECKS.append(f"PASS {label}")


def close(a, b, tol=5e-4, label=""):
    check(abs(float(a) - float(b)) <= tol, f"{label}: {a} vs {b}")


# ---------- synthetic early-alert ensemble (seed 310, as before) ----------
def gen(n, rng):
    att = np.clip(rng.normal(72, 16, n), 5, 100)
    prior = np.clip(rng.normal(62, 13, n), 10, 100)
    lms = np.clip(rng.poisson(9, n), 0, 30).astype(float)
    commute = np.clip(rng.normal(48, 22, n), 5, 120)
    sleep = np.clip(rng.normal(6.8, 1.1, n), 3.5, 10)
    pt = np.clip(rng.gamma(1.6, 3.2, n), 0, 25)
    tut = np.clip(att + rng.normal(0, 7, n), 0, 100)
    soc = rng.poisson(1.6, n).astype(float)
    eta = (-1.15 - 0.055 * (att - 72) - 0.065 * (prior - 62)
           - 0.06 * (lms - 9) + 0.008 * (commute - 48)
           - 0.55 * (sleep - 6.8) + 0.09 * (pt - 5))
    p = 1 / (1 + np.exp(-eta))
    y = (rng.random(n) < p).astype(int)
    X = np.column_stack([att, prior, lms, commute, sleep, pt, tut, soc])
    return X, y


class Node:
    __slots__ = ("f", "t", "l", "r", "p")

    def __init__(self, p):
        self.p = p; self.f = -1


def build(X, y, idx, depth, rng, maxf=4):
    node = Node(y[idx].mean())
    if depth == 0 or len(idx) < 25 or y[idx].std() == 0:
        return node
    feats = rng.choice(X.shape[1], size=maxf, replace=False)
    best, base = None, len(idx) * y[idx].var()
    for f in feats:
        for t in np.unique(np.quantile(X[idx, f], [.2, .35, .5, .65, .8])):
            L, R = idx[X[idx, f] <= t], idx[X[idx, f] > t]
            if len(L) < 12 or len(R) < 12:
                continue
            sse = len(L) * y[L].var() + len(R) * y[R].var()
            if best is None or sse < best[0]:
                best = (sse, f, t, L, R)
    if best is None or best[0] >= base - 1e-9:
        return node
    _, node.f, node.t, L, R = best
    node.l = build(X, y, L, depth - 1, rng, maxf)
    node.r = build(X, y, R, depth - 1, rng, maxf)
    return node


def pred_tree(node, X, out, idx):
    if node.f < 0:
        out[idx] = node.p; return
    pred_tree(node.l, X, out, idx[X[idx, node.f] <= node.t])
    pred_tree(node.r, X, out, idx[X[idx, node.f] > node.t])


def fit_forest(X, y, B=200, seed=1):
    r = np.random.default_rng(seed)
    return [build(X, y, r.integers(0, len(y), len(y)), 3, r)
            for _ in range(B)]


def predict(trees, X):
    out, idx = np.zeros(len(X)), np.arange(len(X))
    for tr in trees:
        o = np.zeros(len(X)); pred_tree(tr, X, o, idx); out += o
    return out / len(trees)


def auc(y, s):
    r = stats.rankdata(s); n1, n0 = y.sum(), len(y) - y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


rng = np.random.default_rng(310)
Xtr, ytr = gen(800, rng)
Xva, yva = gen(400, rng)
trees = fit_forest(Xtr, ytr)
pv = predict(trees, Xva)
log(f"train prevalence {ytr.mean():.4f}; validation {yva.mean():.4f} "
    f"({int(yva.sum())}/400)")
close(yva.mean(), 0.305, 1e-9, "validation prevalence")
log(f"validation AUC {auc(yva, pv):.4f}; Brier "
    f"{np.mean((pv-yva)**2):.4f}; prevalence baseline "
    f"{np.mean((yva.mean()-yva)**2):.4f}")
close(auc(yva, pv), 0.785, 5e-4, "AUC")
close(np.mean((pv - yva) ** 2), 0.168, 5e-4, "Brier")
close(np.mean((yva.mean() - yva) ** 2), 0.212, 5e-4, "baseline Brier")
check(len(np.unique(pv)) == 400, "all 400 validation scores distinct")
log(f"score range {pv.min():.4f} to {pv.max():.4f}; no score equals "
    f"0.2/0.3/0.45/0.5/0.6: "
    f"{[int((pv == e).sum()) for e in (0.2, 0.3, 0.45, 0.5, 0.6)]}")
check(all((pv != e).all() for e in (0.2, 0.3, 0.45, 0.5, 0.6)),
      "no score on a threshold or bin edge")

with open(HERE / "early_alert_validation_synthetic.csv", "w",
          newline="") as f:
    w = csv.writer(f)
    w.writerow(["student_id", "score", "need_support", "half"])
    for i, (s, y) in enumerate(zip(pv, yva), 1):
        w.writerow([f"S{i:03d}", f"{s:.10f}", int(y),
                    "fit" if i <= 200 else "eval"])

# ---------- thresholds, costs, capacity ----------
log("\nthreshold table (flag if score >= t; cost FP=1, FN=5)")
expect = {0.2: (110, 176, 12, 102), 0.3: (88, 91, 34, 187),
          0.4: (68, 32, 54, 246), 0.5: (39, 8, 83, 270)}
for t, exp in expect.items():
    pred = pv >= t
    got = (int((pred & (yva == 1)).sum()), int((pred & (yva == 0)).sum()),
           int((~pred & (yva == 1)).sum()), int((~pred & (yva == 0)).sum()))
    TP, FP, FN, TN = got
    log(f"t={t}: TP{TP} FP{FP} FN{FN} TN{TN} flagged {TP+FP} "
        f"sens {TP/(TP+FN):.3f} spec {TN/(TN+FP):.3f} "
        f"prec {TP/(TP+FP):.3f} acc {(TP+TN)/400:.3f} cost {FP+5*FN}")
    check(got == exp, f"confusion counts at t={t}")
    check(int((pv > t).sum()) == TP + FP,
          f">= and > agree at t={t} (no score equals t)")
for ratio in (1, 4, 5, 9):
    log(f"FN:FP={ratio}:1 -> t*={1/(1+ratio):.3f}")
close(1 / 6, 0.167, 5e-4, "t* at 5:1")
curve = []
for t in np.arange(0.10, 0.71, 0.05):
    pred = pv >= t
    curve.append((round(float(t), 2),
                  int((pred & (yva == 0)).sum()
                      + 5 * ((~pred) & (yva == 1)).sum())))
log("cost curve " + " ".join(f"({t},{c})" for t, c in curve))
check([c for _, c in curve] == [275, 255, 236, 258, 261, 275, 302,
                                361, 423, 465, 513, 571, 605],
      "cost curve values")
grid = np.arange(0.05, 0.91, 0.01)
costs = [int(((pv >= t) & (yva == 0)).sum()
             + 5 * ((pv < t) & (yva == 1)).sum()) for t in grid]
i = int(np.argmin(costs))
log(f"empirical best raw threshold {grid[i]:.2f} cost {costs[i]}")
close(grid[i], 0.22, 1e-9, "empirical best threshold")
check(costs[i] == 220, "empirical best cost")
order = np.sort(pv)[::-1]
log(f"120th largest score {order[119]:.4f}; flagged at t=0.38: "
    f"{int((pv >= 0.38).sum())}; >= 120th score flags "
    f"{int((pv >= order[119]).sum())}, > flags "
    f"{int((pv > order[119]).sum())}")
close(order[119], 0.381, 1.5e-3, "capacity threshold")
check(int((pv >= 0.38).sum()) == 121, "t=0.38 flags 121")
check(int((pv >= order[119]).sum()) == 120
      and int((pv > order[119]).sum()) == 119,
      "at-threshold convention decides the 120th student")
accs = {t: float(np.mean((pv >= t) == (yva == 1)))
        for t in (0.2, 0.3, 0.4, 0.5)}
check(max(accs, key=accs.get) == 0.4, "accuracy highest at t=0.40")
close(accs[0.4], 0.785, 5e-4, "accuracy at t=0.40")

# ---------- calibration ----------
log("\ncalibration bins [a,b), last bin closed at the top")
bins = [(0.0, 0.2), (0.2, 0.3), (0.3, 0.45), (0.45, 0.6), (0.6, 1.01)]
cal = []
for a, b in bins:
    m = (pv >= a) & (pv < b)
    cal.append((int(m.sum()), float(pv[m].mean()), float(yva[m].mean())))
    log(f"bin [{a},{b}): n={int(m.sum())} mean predicted "
        f"{pv[m].mean():.3f} observed {yva[m].mean():.3f}")
check([c[0] for c in cal] == [114, 107, 110, 46, 23], "bin counts sum 400")
check(sum(c[0] for c in cal) == 400, "bin counts total")
for (_, mp, ob), emp, eob in zip(
        cal, [0.159, 0.244, 0.371, 0.511, 0.643],
        [0.105, 0.206, 0.318, 0.717, 0.870]):
    close(mp, emp, 1.5e-3, "bin mean predicted")
    close(ob, eob, 1.5e-3, "bin observed")
for n_, ob in ((46, 0.717), (23, 0.870)):
    log(f"observed-rate SE n={n_}: {math.sqrt(ob*(1-ob)/n_):.3f}")
close(math.sqrt(0.717 * 0.283 / 46), 0.066, 1.5e-3, "bin SE n=46")
# follow-up: equal-count (quantile) bins instead of fixed bins
qs = np.quantile(pv, [0, .2, .4, .6, .8, 1])
qcounts = np.histogram(pv, bins=qs)[0]
log(f"quantile-bin edges {[round(float(q), 3) for q in qs]} "
    f"counts {list(qcounts)}")
check(list(qcounts) == [80] * 5, "quantile bins hold 80 each")
for k in range(5):
    m = (pv >= qs[k]) & (pv <= qs[k + 1] if k == 4 else pv < qs[k + 1])
    log(f"quantile bin {k+1}: n={int(m.sum())} mean predicted "
        f"{pv[m].mean():.3f} observed {yva[m].mean():.3f}")


def platt(p, y):
    pc = np.clip(p, 1e-6, 1 - 1e-6)
    lp = np.log(pc / (1 - pc))
    def nll(ab):
        z = ab[0] + ab[1] * lp
        return np.sum(np.logaddexp(0, z) - y * z)
    return minimize(nll, [0.0, 1.0]).x


def apply_platt(p, ab):
    pc = np.clip(p, 1e-6, 1 - 1e-6)
    lp = np.log(pc / (1 - pc))
    return 1 / (1 + np.exp(-(ab[0] + ab[1] * lp)))


ab = platt(pv, yva)
log(f"Platt all 400 (in-sample): intercept {ab[0]:.3f} slope {ab[1]:.3f}")
close(ab[0], 0.50, 3e-3, "Platt all-400 intercept")
close(ab[1], 1.74, 3e-3, "Platt all-400 slope")
ab1 = platt(pv[:200], yva[:200])
raw2 = float(np.mean((pv[200:] - yva[200:]) ** 2))
rec2 = float(np.mean((apply_platt(pv[200:], ab1) - yva[200:]) ** 2))
raw_eq1 = 1 / (1 + math.exp(-((math.log(1 / 5) - ab1[0]) / ab1[1])))
log(f"split-half Platt on first 200: intercept {ab1[0]:.3f} slope "
    f"{ab1[1]:.3f}; second-200 Brier raw {raw2:.4f} recalibrated "
    f"{rec2:.4f}; calibrated 1/6 = raw {raw_eq1:.3f}")
close(ab1[0], 0.38, 3e-3, "split-half intercept")
close(ab1[1], 1.64, 3e-3, "split-half slope")
close(raw_eq1, 0.229, 2e-3, "raw equivalent of calibrated 1/6")
close(raw2, 0.170, 1.5e-3, "second-half raw Brier")
close(rec2, 0.162, 1.5e-3, "second-half Platt Brier")
check(abs(auc(yva[200:], apply_platt(pv[200:], ab1))
          - auc(yva[200:], pv[200:])) < 1e-12,
      "Platt (strictly increasing) leaves AUC unchanged")


def pava(y):
    vals, wts, counts = [], [], []
    for yi in y:
        v, wt, c = float(yi), 1.0, 1
        while vals and vals[-1] > v:
            pv_, pw, pc = vals.pop(), wts.pop(), counts.pop()
            v = (v * wt + pv_ * pw) / (wt + pw); wt += pw; c += pc
        vals.append(v); wts.append(wt); counts.append(c)
    return np.repeat(vals, counts)


def iso_apply(xfit, yfit, xnew):
    o = np.argsort(xfit, kind="stable")
    xs, fitted = xfit[o], pava(yfit[o])
    idx = np.clip(np.searchsorted(xs, xnew, side="right") - 1,
                  0, len(xs) - 1)  # step rule, clipped at both ends
    return fitted[idx], fitted


iso2, iso_fitted = iso_apply(pv[:200], yva[:200], pv[200:])
iso_brier = float(np.mean((iso2 - yva[200:]) ** 2))
log(f"isotonic (PAVA on first 200, {len(np.unique(iso_fitted))} blocks): "
    f"second-200 Brier {iso_brier:.4f}; AUC raw "
    f"{auc(yva[200:], pv[200:]):.4f} isotonic {auc(yva[200:], iso2):.4f} "
    f"(ties move AUC slightly)")
close(iso_brier, 0.1589, 5e-4, "isotonic second-half Brier")
close(auc(yva[200:], pv[200:]), 0.7925, 5e-4, "second-half raw AUC")
close(auc(yva[200:], iso2), 0.7927, 5e-4, "second-half isotonic AUC")

# ---------- exercises (new numbers, separate from worked example) ----------
log("\nexercise arithmetic")
close(1 / 10, 0.10, 1e-12, "Ex1 clinic 9:1 threshold")
close(64 / 105, 0.610, 5e-4, "Ex2 precision 64/105")
check(41 + 2 * 18 == 77, "Ex2 cost at 2:1 is 77")
close(31 / 52, 0.596, 5e-4, "Ex4 observed rate 31/52")
close(math.sqrt(0.596 * 0.404 / 52), 0.068, 1.5e-3, "Ex4 SE")
close(100 * (31 / 52 - 0.438), 15.8, 0.05, "Ex4 gap in points")

# ---------- transfer file: rainstorm flooding (seed 7310) ----------
r2 = np.random.default_rng(7310)
risk = r2.beta(2.2, 4.0, 300)
tscore = np.clip(0.08 + 0.75 * risk + r2.normal(0, 0.045, 300),
                 0.01, 0.97)
ty = (r2.random(300) < risk).astype(int)
with open(HERE / "flood_warning_synthetic.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["district_day", "score", "flooded", "half"])
    for i, (s, y) in enumerate(zip(tscore, ty), 1):
        w.writerow([f"D{i:03d}", f"{s:.10f}", int(y),
                    "fit" if i <= 150 else "eval"])
log(f"\ntransfer: n=300 flooded {int(ty.sum())} "
    f"({ty.mean():.3f}); score range {tscore.min():.3f}-{tscore.max():.3f}")
check(int(ty.sum()) == 107, "transfer positives")
tcosts = {}
for t in (0.2, 0.25, 0.3, 0.5):
    pred = tscore >= t
    TP = int((pred & (ty == 1)).sum()); FP = int((pred & (ty == 0)).sum())
    FN = int((~pred & (ty == 1)).sum()); TN = int((~pred & (ty == 0)).sum())
    tcosts[t] = FP + 4 * FN
    log(f"transfer t={t}: TP{TP} FP{FP} FN{FN} TN{TN} flagged {TP+FP} "
        f"cost(FN=4) {FP+4*FN} acc {(TP+TN)/300:.3f}")
check(tcosts == {0.2: 180, 0.25: 172, 0.3: 203, 0.5: 326},
      "transfer costs at FN:FP=4:1")
torder = np.sort(tscore)[::-1]
log(f"transfer 60th largest score {torder[59]:.4f}; "
    f">= flags {int((tscore >= torder[59]).sum())}, "
    f"> flags {int((tscore > torder[59]).sum())}")
close(torder[59], 0.4487, 5e-4, "transfer capacity threshold")
tbins = []
for a, b in bins:
    m = (tscore >= a) & (tscore < b)
    tbins.append((int(m.sum()), float(tscore[m].mean()),
                  float(ty[m].mean())))
    log(f"transfer bin [{a},{b}): n={int(m.sum())} mean predicted "
        f"{tscore[m].mean():.3f} observed {ty[m].mean():.3f}")
check([c[0] for c in tbins] == [48, 77, 116, 44, 15],
      "transfer bin counts")
tab = platt(tscore[:150], ty[:150])
traw = float(np.mean((tscore[150:] - ty[150:]) ** 2))
trec = float(np.mean((apply_platt(tscore[150:], tab) - ty[150:]) ** 2))
log(f"transfer Platt first 150: intercept {tab[0]:.3f} slope "
    f"{tab[1]:.3f}; second-150 Brier raw {traw:.4f} recalibrated "
    f"{trec:.4f}")
log(f"transfer Brier all 300 {np.mean((tscore-ty)**2):.4f}")

# ---------- figure CSVs ----------
def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


write_csv("fig_cost_curve.csv", ["threshold", "cost"],
          [(f"{t:.2f}", c) for t, c in curve])
write_csv("fig_reliability.csv", ["mean_predicted", "observed", "n"],
          [(f"{mp:.3f}", f"{ob:.3f}", n_) for n_, mp, ob in cal])
ratios = [0.25, 0.5, 1, 2, 3, 4, 5, 6, 8, 9, 12, 16, 20]
write_csv("fig_cost_ratio.csv", ["ratio", "tstar"],
          [(r, f"{1/(1+r):.4f}") for r in ratios])
write_csv("fig_brier.csv", ["x", "brier"],
          [(1, f"{raw2:.4f}"), (2, f"{rec2:.4f}"), (3, f"{iso_brier:.4f}")])
write_csv("fig_transfer_cost.csv", ["x", "cost"],
          [(k + 1, tcosts[t]) for k, t in enumerate((0.2, 0.25, 0.3, 0.5))])
check(sum(c for _, c in curve) > 0 and len(curve) == 13,
      "cost-curve figure points")
check(all(abs(float(f"{1/(1+r):.4f}") - 1 / (1 + r)) < 5e-5
          for r in ratios), "cost-ratio figure values are 1/(1+r)")
CHECKS.append("figure CSVs written from the same arrays as slide numbers")

# cross-check shipped R/Python outputs when present
for name, needles in (
        ("threshold_check_R.txt", ["236", "261", "302", "423"]),
        ("threshold_check_python.txt", ["236", "261", "302", "423"]),
        ("transfer_check_R.txt", ["180", "172", "203", "326"]),
        ("transfer_check_python.txt", ["180", "172", "203", "326"])):
    p = TOPIC / "outputs" / name
    if p.exists():
        txt = p.read_text()
        check(all(n in txt for n in needles),
              f"outputs/{name} contains expected costs")

log(f"\nALL CHECKS PASSED ({NCHECK} assertions)")
(HERE / "E3_10_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text(
    "\n".join(CHECKS) + f"\nALL FIGURE CHECKS PASSED ({NCHECK} assertions)\n")
