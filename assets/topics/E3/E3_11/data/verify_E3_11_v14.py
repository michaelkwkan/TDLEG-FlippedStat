#!/usr/bin/env python3
"""Verify Topic E3.11 v1.4 numbers and generate its shipped data.

The early-alert ensemble is the same synthetic construction as the
shared topics/E3/data/verify_E3_10_E3_12.py (seed 310 data, bagged
depth-3 trees, forest seed 1, permutation seed 7): this script
re-derives it, re-asserts every preserved slide number, and writes
the validation file, the fitted trees as a CSV (so R and Python can
predict with the already-fitted model without refitting), the figure
CSVs, and the method-transfer file. Run from the topic folder:
    python3 data/verify_E3_11_v14.py
Writes data/E3_11_v14_expected_values.txt beside itself.
Runtime: about 5 minutes (ensemble refit); this is expected, not a hang.
"""
import csv
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
OUT = []


def log(s=""):
    OUT.append(str(s))
    print(s)


def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)


NAMES = ["attendance", "prior", "lms", "commute", "sleep",
         "parttime", "tutorial_att", "societies"]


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
        self.p = p
        self.f = -1


def build(X, y, idx, depth, rng, maxf=4):
    node = Node(y[idx].mean())
    if depth == 0 or len(idx) < 25 or y[idx].std() == 0:
        return node
    feats = rng.choice(X.shape[1], size=maxf, replace=False)
    best = None
    base = len(idx) * y[idx].var()
    for f in feats:
        for t in np.unique(np.quantile(X[idx, f], [.2, .35, .5, .65, .8])):
            L = idx[X[idx, f] <= t]
            R = idx[X[idx, f] > t]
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
        out[idx] = node.p
        return
    pred_tree(node.l, X, out, idx[X[idx, node.f] <= node.t])
    pred_tree(node.r, X, out, idx[X[idx, node.f] > node.t])


def fit_forest(X, y, B=200, seed=1):
    r = np.random.default_rng(seed)
    return [build(X, y, r.integers(0, len(y), len(y)), 3, r)
            for _ in range(B)]


def predict(trees, X):
    out = np.zeros(len(X))
    idx = np.arange(len(X))
    for tr in trees:
        o = np.zeros(len(X))
        pred_tree(tr, X, o, idx)
        out += o
    return out / len(trees)


def auc(y, s):
    r = pd.Series(s).rank().to_numpy()  # average ranks for ties
    n1, n0 = y.sum(), len(y) - y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


rng = np.random.default_rng(310)
Xtr, ytr = gen(800, rng)
Xva, yva = gen(400, rng)
trees = fit_forest(Xtr, ytr)
pv = predict(trees, Xva)
base_auc = auc(yva, pv)
brier = float(np.mean((pv - yva) ** 2))
log(f"validation rows 400 need_support {int(yva.sum())} "
    f"rate {yva.mean():.3f}")
close(yva.mean(), 0.305, 1e-9)
log(f"base AUC {base_auc:.4f} Brier {brier:.4f}")
close(base_auc, 0.785, 5e-4)
close(brier, 0.168, 5e-4)

# --- permutation importance: 20 repeats, seed 7, feature order NAMES ---
r = np.random.default_rng(7)
imp = {}
drops = {}
for j, name in enumerate(NAMES):
    da, db = [], []
    for _ in range(20):
        Xp = Xva.copy()
        Xp[:, j] = r.permutation(Xp[:, j])
        pp = predict(trees, Xp)
        da.append(base_auc - auc(yva, pp))
        db.append(np.mean((pp - yva) ** 2) - brier)
    drops[name] = np.array(da)
    # Slide SDs are the population SD (ddof=0), as in the shared script.
    imp[name] = (float(np.mean(da)), float(np.std(da)),
                 float(np.std(da, ddof=1)), float(np.mean(db)))
    log(f"{name}: dAUC {imp[name][0]:.4f} sd0 {imp[name][1]:.4f} "
        f"sd1 {imp[name][2]:.4f} dBrier {imp[name][3]:.4f}")
for name, v in [("prior", 0.158), ("attendance", 0.057),
                ("sleep", 0.030), ("tutorial_att", 0.013),
                ("lms", 0.008), ("commute", 0.003),
                ("parttime", 0.002), ("societies", -0.001)]:
    close(imp[name][0], v, 1.5e-3)
for name, v in [("prior", 0.026), ("attendance", 0.012),
                ("sleep", 0.006), ("tutorial_att", 0.005),
                ("lms", 0.002), ("commute", 0.002),
                ("parttime", 0.002), ("societies", 0.001)]:
    close(imp[name][1], v, 1.5e-3)
for name, v in [("prior", 0.038), ("attendance", 0.016),
                ("sleep", 0.006), ("tutorial_att", 0.005),
                ("lms", 0.001), ("commute", 0.0004),
                ("parttime", 0.0002), ("societies", -0.0001)]:
    close(imp[name][3], v, 6e-4 if abs(v) >= 0.001 else 1.5e-4)

da = []
for _ in range(20):
    Xp = Xva.copy()
    idx = r.permutation(len(Xva))
    Xp[:, [0, 6]] = Xp[idx][:, [0, 6]]  # same row order: joint shuffle
    da.append(base_auc - auc(yva, predict(trees, Xp)))
joint = float(np.mean(da))
singles = imp["attendance"][0] + imp["tutorial_att"][0]
log(f"joint attendance+tutorial dAUC {joint:.4f} "
    f"sum of singles {singles:.4f}")
close(joint, 0.089, 1.5e-3)
close(singles, 0.070, 1.5e-3)
assert joint > singles

# Follow-up checks shipped in the code (same RNG stream, after joint):
# (a) only the first 5 repeats of prior and societies;
for name in ["prior", "societies"]:
    d5 = drops[name][:5]
    log(f"follow-up 5 repeats {name}: mean {d5.mean():.4f} "
        f"sd0 {d5.std():.4f}")
# (b) attendance and tutorial shuffled independently (different orders).
da = []
for _ in range(20):
    Xp = Xva.copy()
    Xp[:, 0] = r.permutation(Xp[:, 0])
    Xp[:, 6] = r.permutation(Xp[:, 6])
    da.append(base_auc - auc(yva, predict(trees, Xp)))
log(f"follow-up independent pair shuffle dAUC {np.mean(da):.4f} "
    f"(joint same-order {joint:.4f})")

# --- partial dependence and ICE ---
pdp = {}
for j, gridv in [(0, [30, 45, 60, 75, 90]), (4, [5, 6, 7, 8, 9])]:
    vals = []
    for v in gridv:
        Xp = Xva.copy()
        Xp[:, j] = v
        vals.append(float(predict(trees, Xp).mean()))
    pdp[NAMES[j]] = vals
    log(f"PDP {NAMES[j]} {gridv} -> {[round(x, 3) for x in vals]}")
for got, exp in zip(pdp["attendance"],
                    [0.408, 0.402, 0.360, 0.291, 0.250]):
    close(got, exp, 1.5e-3)
for got, exp in zip(pdp["sleep"], [0.361, 0.334, 0.288, 0.258, 0.255]):
    close(got, exp, 1.5e-3)
ice = {}
for s in [0, 1, 5]:  # students 1, 2, 6 (1-based)
    row = []
    for v in [30, 45, 60, 75, 90]:
        Xp = Xva[s:s + 1].copy()
        Xp[0, 0] = v
        row.append(float(predict(trees, Xp)[0]))
    ice[s + 1] = row
    log(f"ICE student {s + 1}: {[round(x, 3) for x in row]}")
for s, exp in [(1, [0.342, 0.330, 0.261, 0.232, 0.199]),
               (2, [0.264, 0.257, 0.209, 0.195, 0.175]),
               (6, [0.511, 0.506, 0.492, 0.400, 0.340])]:
    for got, e in zip(ice[s], exp):
        close(got, e, 1.5e-3)

# Exercise arithmetic (new numbers, separate from the worked example).
close(0.812 - 0.779, 0.033, 1e-9)
close(0.041 + 0.009, 0.050, 1e-9)
assert 0.068 > 0.050
close(0.447 - 0.322, 0.125, 1e-9)
log("exercise arithmetic: 0.812-0.779=0.033; 0.041+0.009=0.050<0.068; "
    "0.447-0.322=0.125")

# --- ship validation data, fitted trees, figure CSVs; read back ---
val = pd.DataFrame(Xva, columns=NAMES)
val["need_support"] = yva
val.to_csv(HERE / "early_alert_validation_synthetic.csv", index=False)
back = pd.read_csv(HERE / "early_alert_validation_synthetic.csv")
assert back.shape == (400, 9) and int(back.isna().sum().sum()) == 0
assert np.allclose(back[NAMES].to_numpy(), Xva)
assert int(back["need_support"].sum()) == 122
log("early_alert_validation_synthetic.csv shipped (400x9), read back: "
    "values match, 122 need_support, no missing")

rows = []


def emit(tree_id, node, node_id, counter):
    left = right = 0
    feat = "leaf"
    thr = 0.0
    if node.f >= 0:
        feat, thr = NAMES[node.f], node.t
        counter[0] += 1
        left = counter[0]
        emit(tree_id, node.l, left, counter)
        counter[0] += 1
        right = counter[0]
        emit(tree_id, node.r, right, counter)
    rows.append([tree_id, node_id, feat, thr, left, right, node.p])


for tid, tr in enumerate(trees, start=1):
    emit(tid, tr, 1, [1])
with open(HERE / "early_alert_model_trees.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["tree", "node", "feature", "threshold",
                "left", "right", "prob"])
    w.writerows(rows)
back = pd.read_csv(HERE / "early_alert_model_trees.csv")
assert back["tree"].nunique() == 200 and len(back) == len(rows)
log(f"early_alert_model_trees.csv shipped ({len(rows)} nodes, "
    f"200 trees), read back: tree count matches")

order = ["societies", "parttime", "commute", "lms", "tutorial_att",
         "sleep", "attendance", "prior"]  # bottom to top in the chart
fig = pd.DataFrame({
    "y": range(1, 9),
    "feature": order,
    "mean": [imp[n][0] for n in order],
    "sd": [imp[n][1] for n in order],
})
fig.to_csv(HERE / "fig_importance.csv", index=False)
back = pd.read_csv(HERE / "fig_importance.csv")
assert len(back) == 8
assert np.allclose(back["mean"], fig["mean"])
assert np.allclose(back["sd"], fig["sd"])
assert back.loc[back["feature"] == "prior", "mean"].iloc[0] == \
    back["mean"].max()
log("fig_importance.csv: 8 bars, one per feature; means/SDs match "
    "asserted importances; prior is the maximum")

figp = pd.DataFrame({"attendance": [30, 45, 60, 75, 90],
                     "pdp": pdp["attendance"], "ice1": ice[1],
                     "ice2": ice[2], "ice6": ice[6]})
figp.to_csv(HERE / "fig_pdp_attendance.csv", index=False)
backs = pd.read_csv(HERE / "fig_pdp_attendance.csv")
assert np.allclose(backs["pdp"], pdp["attendance"])
# PDP is the average over all 400 rows, not of the 3 ICE rows shown.
assert not np.allclose(backs["pdp"],
                       backs[["ice1", "ice2", "ice6"]].mean(axis=1))
log("fig_pdp_attendance.csv: 5 grid points; PDP/ICE values match "
    "asserted curves")
figs = pd.DataFrame({"sleep": [5, 6, 7, 8, 9], "pdp": pdp["sleep"]})
figs.to_csv(HERE / "fig_pdp_sleep.csv", index=False)
assert np.allclose(pd.read_csv(HERE / "fig_pdp_sleep.csv")["pdp"],
                   pdp["sleep"])
log("fig_pdp_sleep.csv: 5 grid points; values match asserted curve")

# --- method-transfer file: MTR severe delay, train 240 / validation 120 ---
trng = np.random.default_rng(312)
n = 360
rain = np.clip(trng.gamma(1.4, 4.0, n), 0, 30)
wet = np.clip(2.2 * rain + trng.normal(0, 6, n), 0, 100)
load = np.clip(trng.normal(72, 18, n), 20, 120)
headway = np.clip(trng.normal(6, 1.8, n), 2, 14)
signal = trng.poisson(0.7, n).astype(float)
adverts = trng.poisson(8, n).astype(float)
eta = (-2.3 + 0.10 * rain + 0.028 * (load - 72)
       + 0.22 * (headway - 6) + 0.75 * signal)
y = (trng.random(n) < 1 / (1 + np.exp(-eta))).astype(int)
transfer = pd.DataFrame({
    "rain_mm": rain, "wet_platform": wet, "passenger_load": load,
    "headway_min": headway, "signal_faults": signal,
    "adverts": adverts, "severe_delay": y,
    "split": ["train"] * 240 + ["validation"] * 120})
transfer.to_csv(HERE / "transfer_mtr_synthetic.csv", index=False)
back = pd.read_csv(HERE / "transfer_mtr_synthetic.csv")
assert back.shape == (360, 8) and int(back.isna().sum().sum()) == 0
assert (back["split"] == "train").sum() == 240
log(f"transfer_mtr_synthetic.csv shipped (360x8), read back: "
    f"severe_delay {int(y.sum())} overall, "
    f"train {int(y[:240].sum())}/240, "
    f"validation {int(y[240:].sum())}/120, no missing")

# Transfer expected values: logistic fit on train (manual IRLS, as in
# the shipped Python transfer code), importance on validation.
TNAMES = ["rain_mm", "wet_platform", "passenger_load", "headway_min",
          "signal_faults", "adverts"]
Xall = transfer[TNAMES].to_numpy(float)
Xtrn = np.column_stack([np.ones(240), Xall[:240]])
Xval = np.column_stack([np.ones(120), Xall[240:]])
beta = np.zeros(Xtrn.shape[1])
for _ in range(50):
    p = 1 / (1 + np.exp(-Xtrn @ beta))
    W = p * (1 - p)
    step = np.linalg.solve(Xtrn.T @ (Xtrn * W[:, None]),
                           Xtrn.T @ (y[:240] - p))
    beta = beta + step
    if np.max(np.abs(step)) < 1e-10:
        break
log("transfer logistic coefficients: " +
    " ".join(f"{b:.4f}" for b in beta))
pval = 1 / (1 + np.exp(-Xval @ beta))
tbase = auc(y[240:], pval)
log(f"transfer validation AUC {tbase:.4f}")
rr = np.random.default_rng(7)
timp = {}
for j, name in enumerate(TNAMES):
    da = []
    for _ in range(20):
        Xp = Xval.copy()
        Xp[:, j + 1] = rr.permutation(Xp[:, j + 1])
        da.append(tbase - auc(y[240:],
                              1 / (1 + np.exp(-Xp @ beta))))
    timp[name] = (float(np.mean(da)), float(np.std(da, ddof=1)))
    log(f"transfer {name}: dAUC {timp[name][0]:.4f} "
        f"sd1 {timp[name][1]:.4f}")
da = []
for _ in range(20):
    Xp = Xval.copy()
    idx = rr.permutation(120)
    Xp[:, [1, 2]] = Xp[idx][:, [1, 2]]
    da.append(tbase - auc(y[240:], 1 / (1 + np.exp(-Xp @ beta))))
log(f"transfer joint rain+wet dAUC {np.mean(da):.4f} "
    f"sum of singles {timp['rain_mm'][0] + timp['wet_platform'][0]:.4f}")
tpdp = []
for v in [0, 5, 10, 15, 20]:
    Xp = Xval.copy()
    Xp[:, 1] = v
    tpdp.append(float((1 / (1 + np.exp(-Xp @ beta))).mean()))
log(f"transfer PDP rain_mm [0, 5, 10, 15, 20] -> "
    f"{[round(x, 3) for x in tpdp]}")

log("ALL CHECKS PASSED")
(HERE / "E3_11_v14_expected_values.txt").write_text(
    "\n".join(OUT) + "\n")
