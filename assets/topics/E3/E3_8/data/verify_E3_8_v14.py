#!/usr/bin/env python3
"""Verify every number on Topic E3.8 (Ensembles) v1.4 slides.

Recomputes bagging / random forests / AdaBoost from the shipped
synthetic commute file (seed-11 split, ensemble seed 123, importance
seed 99, CV fold seed 7), asserts the preserved slide values, checks
the R and transfer outputs, writes the figure CSVs plotted with
\\addplot table, and writes E3_8_v14_expected_values.txt.
Run from the topic folder: python3 data/verify_E3_8_v14.py
"""
import csv, math, pathlib
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).parent
TOPIC = HERE.parent
OUT = []
def log(s=""):
    OUT.append(str(s)); print(s)
def close(a, b, tol=6e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)

d = pd.read_csv(HERE / "commute_synthetic.csv")
assert len(d) == 240 and int(d.isna().sum().sum()) == 0
assert int(d.late.sum()) == 88
NAMES = ["rain", "peak", "walk"]
X = d[NAMES].to_numpy(float); y = d.late.to_numpy()
perm11 = np.random.default_rng(11).permutation(len(d))
te, trn = perm11[:80], perm11[80:]
assert set(te.tolist()) == set(np.where(d.split == "test")[0].tolist())
assert len(trn) == 160 and len(te) == 80 and y[te].sum() == 25
log("commute file: 240 rows, 0 missing, 88 late; 160 train / 80 test, "
    "25 test late (31.2%), seed-11 split read-back matches")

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
def score(pr):
    return np.mean((pr >= .5) == y[te]), np.mean((pr - y[te]) ** 2)

a, b = score(np.zeros(len(te))); close(a, 0.688); close(b, 0.312)
log(f"always on time: test_acc={a:.3f} (55/80) test_Brier={b:.3f}")
a, b = score(predict(build(trn), X[te])); close(a, 0.625); close(b, 0.281)
log(f"single depth-4 minleaf-5 tree: test_acc={a:.3f} test_Brier={b:.3f}")

EXPECTED = {  # label: (test_acc, test_Brier, OOB_acc, OOB_Brier)
    "bagging": (0.700, 0.214, 0.656, 0.213),
    "forest mtry=1": (0.713, 0.196, 0.681, 0.204),
    "forest mtry=2": (0.700, 0.206, 0.656, 0.211),
}
def ensemble(label, mtry):
    rng = np.random.default_rng(123)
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
    oa = np.mean((oobp >= .5) == y[trn]); ob = np.mean((oobp - y[trn]) ** 2)
    for got, want in zip((a, b, oa, ob), EXPECTED[label]):
        close(got, want)
    assert 72.5 < oob_cnt.mean() < 73.5  # slide: about 73 OOB trees/row
    log(f"{label} B=200 seed123: test_acc={a:.3f} test_Brier={b:.3f} "
        f"OOB_acc={oa:.3f} OOB_Brier={ob:.3f} "
        f"mean OOB trees/row={oob_cnt.mean():.1f}")
    return trees, pr

ensemble("bagging", None)
trees1, pr1 = ensemble("forest mtry=1", 1)
ensemble("forest mtry=2", 2)
# Slide arithmetic: bagging lifts accuracy 62.5 -> 70.0 (+7.5 pp);
# forest mtry=1 held-out 71.3% = 57/80; one test row = 1.25 pp.
assert round(100 * (0.700 - 0.625), 1) == 7.5
assert 57 / 80 == 0.7125 and 100 / 80 == 1.25
log("slide arithmetic: +7.5 pp bagging lift; 57/80 = 71.3%; "
    "one held-out row = 1.25 pp")

base = np.mean((pr1 - y[te]) ** 2); imp = []
for j, want in enumerate((0.031, 0.022, 0.010)):
    Xp = X[te].copy()
    Xp[:, j] = np.random.default_rng(99).permutation(Xp[:, j])
    pp = np.mean([predict(t, Xp) for t in trees1], axis=0)
    inc = np.mean((pp - y[te]) ** 2) - base
    close(inc, want); imp.append(inc)
    log(f"perm importance {NAMES[j]}: Brier {base:.3f} -> "
        f"{np.mean((pp - y[te]) ** 2):.3f} ({inc:+.3f})")

close((1 - 1 / 160) ** 160, 0.367); close(math.exp(-1), 0.368)
log(f"P(out of bag) = (1-1/160)^160 = {(1 - 1/160)**160:.3f}, "
    f"limit e^-1 = {math.exp(-1):.3f}; 36.7% left out per bootstrap")
for rho, b10, b200 in [(0.6, 0.64, 0.602), (0.45, 0.505, 0.45275)]:
    close(rho + (1 - rho) / 10, b10); close(rho + (1 - rho) / 200, b200)
# Exercise 1: rho=0.45, B=5 -> 0.56, B=500 -> 0.451, floor 0.45.
close(0.45 + 0.55 / 5, 0.56); close(0.45 + 0.55 / 500, 0.451)
log("variance factor rho=0.6: B=10 0.640, B=200 0.602; "
    "exercise rho=0.45: B=5 0.560, B=500 0.451, floor 0.45")
for eps, want in [(0.1, 1.099), (0.3, 0.424), (0.45, 0.100), (0.2, 0.693)]:
    al = 0.5 * math.log((1 - eps) / eps); close(al, want)
    log(f"alpha(eps={eps}) = {al:.3f}")
close(math.exp(0.5 * math.log(4)), 2.0)  # exercise: e^alpha = 2
log("exercise alpha(eps=0.2): e^alpha = 2, e^-alpha = 0.5, "
    "fourfold relative upweighting")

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
    w = np.ones(len(idx)) / len(idx); out = []
    for _ in range(upto):
        err, j, t, s = stump_fit(idx, w)
        al = 0.5 * math.log((1 - err) / err)
        ptr = np.where(s * (X[idx, j] - t) > 0, 1, -1)
        w = w * np.exp(-al * yy[idx] * ptr); w /= w.sum()
        out.append((err, j, t, s, al))
    return out
def boost_acc(stumps, idx, m):
    F = sum(al * np.where(s * (X[idx, j] - t) > 0, 1, -1)
            for _, j, t, s, al in stumps[:m])
    return np.mean(np.sign(F) == yy[idx])

stumps = adaboost(trn)
for m, (j, t, err, al) in enumerate(
        [(0, 7.05, 0.2875, 0.454), (1, 0.50, 0.371, 0.263),
         (2, 12.50, 0.390, 0.223)], start=1):
    e, jj, tt, s, aa = stumps[m - 1]
    assert jj == j and s == 1; close(tt, t); close(e, err); close(aa, al)
    log(f"stump {m}: {NAMES[jj]}>{tt:.2f} werr={e:.4f} alpha={aa:.3f}")
log("stump 1 werr is exactly 0.2875: Python prints 0.287, "
    "R prints 0.288 (rounding of the same number)")
folds = np.array_split(np.random.default_rng(7).permutation(trn), 5)
fold_stumps = [adaboost(np.setdiff1d(trn, f)) for f in folds]
MS = (1, 2, 3, 5, 10, 20, 50, 100)
CV = (0.700, 0.700, 0.656, 0.662, 0.656, 0.669, 0.688, 0.694)
TR = (0.713, 0.713, 0.688, 0.706, 0.731, 0.731, 0.787, 0.787)
TE = (0.713, 0.713, 0.775, 0.750, 0.725, 0.700, 0.688, 0.688)
rows = []
for m, cv_w, tr_w, te_w in zip(MS, CV, TR, TE):
    cv = np.mean([boost_acc(st, f, m) for st, f in zip(fold_stumps, folds)])
    tra, tea = boost_acc(stumps, trn, m), boost_acc(stumps, te, m)
    close(cv, cv_w); close(tra, tr_w); close(tea, te_w)
    rows.append((m, cv, tra, tea))
    log(f"AdaBoost m={m}: CV_acc={cv:.3f} train_acc={tra:.3f} "
        f"test_acc={tea:.3f}")
assert max(rows, key=lambda r: r[1])[0] in (1, 2)  # CV picks 1-2 rounds
assert max(rows, key=lambda r: r[3])[0] == 3       # held-out peaks at 3
log("CV-inside-training best at m=1-2 (0.700); held-out peak m=3 "
    "(0.775) must not be the selector; train_acc m=100 is 0.787 (78.8%)")

# ---- figure CSVs + automated figure checks ----
with open(HERE / "fig_variance.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["rho", "b10", "b200"])
    for i in range(96):
        rho = i / 100
        w.writerow([f"{rho:.2f}", f"{rho + (1-rho)/10:.4f}",
                    f"{rho + (1-rho)/200:.4f}"])
fig = pd.read_csv(HERE / "fig_variance.csv")
r6 = fig.iloc[60]; close(r6.b10, 0.64); close(r6.b200, 0.602)
assert (fig.b10 >= fig.b200).all() and fig.rho.max() == 0.95
log("FIGURE fig_variance.csv: 96 rho points 0-0.95; at rho=0.6 "
    "B=10 0.640, B=200 0.602 (annotated points); B=10 curve above B=200")
with open(HERE / "fig_adaboost.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["m", "cv", "train", "test"])
    for m, cv, tra, tea in rows:
        w.writerow([m, f"{cv:.3f}", f"{tra:.3f}", f"{tea:.3f}"])
fig = pd.read_csv(HERE / "fig_adaboost.csv")
assert list(fig.m) == list(MS)
assert fig.cv.max() == 0.700 and fig.test.max() == 0.775
log("FIGURE fig_adaboost.csv: 8 rounds points match asserted CV/train/"
    "test accuracies; CV max 0.700 at m=1-2, test max 0.775 at m=3")
with open(HERE / "fig_importance.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["x", "increase"])
    for i, v in enumerate(imp, start=1):
        w.writerow([i, f"{v:.3f}"])
fig = pd.read_csv(HERE / "fig_importance.csv")
assert len(fig) == 3 and list(fig.increase) == [0.031, 0.022, 0.010]
log("FIGURE fig_importance.csv: 3 bars (rain/peak/walk), one per "
    "predictor, heights 0.031/0.022/0.010 match permutation importance")

# ---- shipped outputs / transfer / content checks ----
py_out = (TOPIC / "outputs/ensembles_python.txt").read_text()
r_out = (TOPIC / "outputs/ensembles_r.txt").read_text()
for s in ["Python 3.12.3", "bagging B=200: test_acc=0.700 "
          "test_Brier=0.214 OOB_acc=0.656 OOB_Brier=0.213",
          "forest mtry=1 B=200: test_acc=0.713 test_Brier=0.196 "
          "OOB_acc=0.681 OOB_Brier=0.204",
          "AdaBoost m=100: CV_acc=0.694 train_acc=0.787 test_acc=0.688"]:
    assert s in py_out, s
for s in ["R version 4.3.3", "bagging B=200: test_acc=0.700 "
          "test_Brier=0.213 OOB_acc=0.644 OOB_Brier=0.212",
          "forest mtry=1 B=200: test_acc=0.700 test_Brier=0.199 "
          "OOB_acc=0.669 OOB_Brier=0.202",
          "forest mtry=2 B=200: test_acc=0.688 test_Brier=0.210 "
          "OOB_acc=0.694 OOB_Brier=0.209",
          "perm importance rain: Brier 0.199 -> 0.203 (+0.005)",
          "perm importance peak: Brier 0.199 -> 0.222 (+0.024)",
          "AdaBoost m=1: CV_acc=0.669", "AdaBoost m=100: CV_acc=0.625"]:
    assert s in r_out, s
log("outputs match: Python table = slide table; R same seed 123 gives "
    "forest mtry=1 test 0.700/0.199, OOB Brier 0.202 vs mtry=2 0.209 "
    "(still selects mtry=1); R importance ordering flips (peak +0.024 "
    "> rain +0.005); R CV best still m=1-2 (0.669)")

court = pd.read_csv(HERE / "court_noshow_synthetic.csv")
assert len(court) == 240 and int(court.noshow.sum()) == 69
assert (court.split == "train").sum() == 160
tpy = (TOPIC / "outputs/transfer_court_python.txt").read_text()
tr_ = (TOPIC / "outputs/transfer_court_r.txt").read_text()
for s in ["noshow: 69", "bagging B=200: test_acc=0.725 test_Brier=0.209",
          "forest mtry=1 B=200: test_acc=0.688 test_Brier=0.208 "
          "OOB_acc=0.719 OOB_Brier=0.185",
          "perm importance group: Brier 0.208 -> 0.207 (-0.002)",
          "AdaBoost m=1: CV_acc=0.744"]:
    assert s in tpy, s
for s in ["forest mtry=1 B=200: test_acc=0.675 test_Brier=0.208 "
          "OOB_acc=0.713 OOB_Brier=0.186",
          "perm importance group: Brier 0.208 -> 0.232 (+0.024)",
          "AdaBoost m=20: CV_acc=0.750"]:
    assert s in tr_, s
log("transfer court file: 240 rows, 69 no-shows (28.8%), 160/80 split; "
    "OOB Brier selects mtry=1 in both languages (0.185 Python, 0.186 R); "
    "group importance -0.002 (Python) vs +0.024 (R); AdaBoost CV "
    "smallest-best m=1 (Python 0.744) vs m=20 (R 0.750)")

content = (TOPIC / "content.tex").read_text()
for bad in ["Read:", "Source:", "SYNTHETIC", "P.1", "P.5", "P.8",
            "P.13", "P.14", "P.20", "jamovi", "BRU", "planned"]:
    assert bad not in content, bad
assert "bar shift=0pt" in content
assert content.count("table[x=") >= 5
log("content checks: no Read:/Source:/SYNTHETIC caps/P.xx/jamovi/BRU/"
    "planned-hours; bar shift=0pt present; statistical figures use "
    "addplot table from script CSVs")
log("ALL E3.8 v1.4 CHECKS PASS")
(HERE / "E3_8_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
