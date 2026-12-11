#!/usr/bin/env python3
"""Assert every number on Topic E3.16 v1.4 slides; generate figure CSVs
and the method-transfer dataset. All data are synthetic teaching
constructions (fictional CUHK campus shuttle; no real statistics).
Project protocol/rubric/timing are PROPOSED, not approved policy.
scikit-learn is not installed in this environment, so models are the
explicit numpy implementations in ../code/ (mirrored in base R)."""
import csv
import math
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s); out.append(s)


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


d = pd.read_csv(os.path.join(HERE, "shuttle_synthetic.csv"))
feats = ["peak", "rain", "headway", "teaching", "event"]
assert d.shape == (1200, 8) and int(d.isna().sum().sum()) == 0
assert int(d.crowded.sum()) == 438
close(d.crowded.mean(), 0.365, 1e-12); close(d.peak.mean(), 0.410, 1e-12)
parts = {s: d[d.split == s] for s in ["train", "validation", "test"]}
assert [len(parts[s]) for s in parts] == [719, 180, 301]
assert [int(parts[s].crowded.sum()) for s in parts] == [262, 66, 110]
for s, prev in zip(parts, [0.364, 0.367, 0.365]):
    close(parts[s].crowded.mean(), prev)
p("data n=1200 crowded=438 (36.5%) peak=41.0% missing=0; split seed42 "
  "719/180/301 prevalence .364/.367/.365 test crowded=110")


def logistic(Xtr, ytr, Xnew, lam=1.0):
    mu, sd = Xtr.mean(0), Xtr.std(0)  # population sd, ddof=0
    A = np.column_stack([np.ones(len(Xtr)), (Xtr - mu) / sd])
    B = np.column_stack([np.ones(len(Xnew)), (Xnew - mu) / sd])
    w = np.zeros(A.shape[1])
    for _ in range(50):
        q = 1 / (1 + np.exp(-A @ w)); W = q * (1 - q) + 1e-9
        g = A.T @ (q - ytr) + lam * np.r_[0, w[1:]]
        H = (A.T * W) @ A + lam * np.diag(np.r_[0, np.ones(len(w) - 1)])
        step = np.linalg.solve(H, g); w -= step
        if np.max(np.abs(step)) < 1e-10:
            break
    return 1 / (1 + np.exp(-B @ w))


def knn(Xtr, ytr, Xnew, k=15):
    mu, sd = Xtr.mean(0), Xtr.std(0)
    A, B = (Xtr - mu) / sd, (Xnew - mu) / sd
    d2 = ((B[:, None, :] - A[None, :, :]) ** 2).sum(2)
    return ytr[np.argsort(d2, axis=1)[:, :k]].mean(1)


def build(X, y, depth=0):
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
    L = X[:, node["j"]] <= node["t"]; o = np.empty(len(X))
    o[L], o[~L] = tree_p(node["left"], X[L]), tree_p(node["right"], X[~L])
    return o


def metrics(y, pp, thr=0.5):
    pred = (pp >= thr).astype(int)
    tp = int(((pred == 1) & (y == 1)).sum()); fp = int(((pred == 1) & (y == 0)).sum())
    fn = int(((pred == 0) & (y == 1)).sum()); tn = int(((pred == 0) & (y == 0)).sum())
    vals, inv, cnt = np.unique(pp, return_inverse=True, return_counts=True)
    ends = np.cumsum(cnt); ranks = ((ends - cnt + ends + 1) / 2)[inv]
    npos, nneg = int((y == 1).sum()), int((y == 0).sum())
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, acc=(tp + tn) / len(y),
                auc=(ranks[y == 1].sum() - npos * (npos + 1) / 2) / (npos * nneg),
                brier=float(np.mean((pp - y) ** 2)), sens=tp / (tp + fn),
                prec=tp / (tp + fp) if tp + fp else 0.0,
                cost=fp + 2 * fn, flag=(tp + fp) / len(y))


X = {s: parts[s][feats].to_numpy(float) for s in parts}
y = {s: parts[s].crowded.to_numpy(float) for s in parts}
tree = build(X["train"], y["train"])
probs = {"logistic": (logistic(X["train"], y["train"], X["validation"]),
                      logistic(X["train"], y["train"], X["test"])),
         "knn": (knn(X["train"], y["train"], X["validation"]),
                 knn(X["train"], y["train"], X["test"])),
         "tree": (tree_p(tree, X["validation"]), tree_p(tree, X["test"]))}
exp = {"logistic": (0.734, 0.811, 0.170, 0.573, 0.656, 127),
       "knn": (0.738, 0.781, 0.182, 0.609, 0.650, 122),
       "tree": (0.751, 0.745, 0.189, 0.727, 0.640, 105)}
test_m = {}
for name, (_, pp) in probs.items():
    m = test_m[name] = metrics(y["test"], pp)
    for got, want in zip([m["acc"], m["auc"], m["brier"], m["sens"],
                          m["prec"]], exp[name][:5]):
        close(got, want)
    assert m["cost"] == exp[name][5]
    p(f"test {name}: acc={m['acc']:.3f} AUC={m['auc']:.3f} "
      f"Brier={m['brier']:.3f} sens={m['sens']:.3f} prec={m['prec']:.3f} "
      f"cost={m['cost']} TP/FP/FN/TN={m['tp']}/{m['fp']}/{m['fn']}/{m['tn']}")
assert test_m["tree"]["acc"] > test_m["logistic"]["acc"]
assert test_m["logistic"]["brier"] < test_m["knn"]["brier"] < test_m["tree"]["brier"]

mb = metrics(y["test"], np.full(len(y["test"]), y["train"].mean()))
close(mb["acc"], 0.635); close(mb["brier"], 0.232)
assert mb["sens"] == 0 and mb["cost"] == 220
close(float(np.mean((0.0 - y["test"]) ** 2)), 0.365)
p("prevalence baseline (train rate .364): acc=.635 Brier=.232 sens=0 "
  "cost=220; never-flag p=0 Brier=.365 (different forecast)")

a = probs["logistic"][1] >= .5; b = probs["tree"][1] >= .5
d1 = int(((a == y["test"]) & (b != y["test"])).sum())
d2 = int(((b == y["test"]) & (a != y["test"])).sum())
assert (d1, d2) == (19, 24)
close((d2 - d1) / 301, 0.017); close(math.sqrt(43) / 301, 0.022)
p("discordant logistic-only/tree-only=19/24; gap=1.7pp paired SE~2.2pp")

grid = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50]
val_cost = [metrics(y["validation"], probs["logistic"][0], t)["cost"]
            for t in grid]
assert val_cost == [72, 71, 67, 74, 79, 81]
close(1 / (1 + 2), 0.333)
m35 = metrics(y["test"], probs["logistic"][1], 0.35)
assert (m35["tp"], m35["fp"], m35["fn"], m35["tn"]) == (85, 58, 25, 133)
close(m35["sens"], 0.773); close(m35["prec"], 0.594)
close(m35["flag"], 0.475); assert m35["cost"] == 108
p("validation cost grid .25-.50=72/71/67/74/79/81 -> thr .35 (theory "
  "1/3); test@.35 TP/FP/FN/TN=85/58/25/133 sens=.773 prec=.594 "
  "flag=47.5% cost=108 vs 127 at .50")

pp = probs["logistic"][1]
for label, mask, nn, prev, sens in [
        ("peak", parts["test"].peak.to_numpy() == 1, 123, 0.626, 0.740),
        ("off-peak", parts["test"].peak.to_numpy() == 0, 178, 0.185, 0.182)]:
    m = metrics(y["test"][mask], pp[mask])
    assert mask.sum() == nn
    close(y["test"][mask].mean(), prev); close(m["sens"], sens)
    p(f"subgroup {label}: n={nn} prevalence={prev:.3f} sens@.50={sens:.3f}")
cal = []
for lo, hi in [(0, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1.01)]:
    m = (pp >= lo) & (pp < hi)
    cal.append((int(m.sum()), round(float(pp[m].mean()), 3),
                round(float(y["test"][m].mean()), 3)))
assert cal == [(115, 0.125, 0.087), (56, 0.303, 0.357), (68, 0.511, 0.515),
               (44, 0.697, 0.727), (18, 0.867, 0.722)], cal
assert sum(c[0] for c in cal) == 301
p("calibration bins (n, mean predicted, observed):", cal)

# seed spread quoted on model card: logistic accuracy, split seeds 1-8
yall = d.crowded.to_numpy(float); Xall = d[feats].to_numpy(float)
seed_acc = []
for s in range(1, 9):
    r = np.random.default_rng(s); idx = [[], [], []]
    for c in (0, 1):
        ii = np.where(yall == c)[0]; r.shuffle(ii)
        idx[0] += list(ii[:int(.6 * len(ii))])
        idx[1] += list(ii[int(.6 * len(ii)):int(.75 * len(ii))])
        idx[2] += list(ii[int(.75 * len(ii)):])
    tr_i, te_i = sorted(idx[0]), sorted(idx[2])
    seed_acc.append(round(metrics(yall[te_i],
                      logistic(Xall[tr_i], yall[tr_i], Xall[te_i]))["acc"], 3))
assert seed_acc == [0.738, 0.728, 0.741, 0.724, 0.714, 0.724, 0.741, 0.731]
p("logistic accuracy across split seeds 1-8:", seed_acc, "range .714-.741")

# exercises + rubric
close(12 / 300, 0.040); close(math.sqrt(72) / 300, 0.028)
assert 30 + 25 + 20 + 15 + 10 == 100
p("exercise discordant 30/42 n=300: gap=4.0pp SE~2.8pp; rubric sums 100")

# ---- figure CSVs (plotted with addplot table; checks asserted here)
def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

write_csv("fig_metrics.csv", ["x", "acc", "auc"],
          [[i + 1, round(test_m[n]["acc"], 3), round(test_m[n]["auc"], 3)]
           for i, n in enumerate(["logistic", "knn", "tree"])])
write_csv("fig_brier.csv", ["x", "brier"],
          [[i + 1, round(test_m[n]["brier"], 3)]
           for i, n in enumerate(["logistic", "knn", "tree"])]
          + [[4, round(mb["brier"], 3)]])
write_csv("fig_valcost.csv", ["thr", "cost"], list(zip(grid, val_cost)))
write_csv("fig_valcost_min.csv", ["thr", "cost"], [[0.35, 67]])
write_csv("fig_cal.csv", ["pred", "obs", "n"],
          [[c[1], c[2], c[0]] for c in cal])
# figure checks: bar values match outputs, one bar per category,
# calibration counts sum to test n, valcost minimum is the chosen thr
fm = pd.read_csv(os.path.join(HERE, "fig_metrics.csv"))
assert list(fm.x) == [1, 2, 3] and len(fm) == 3
fb = pd.read_csv(os.path.join(HERE, "fig_brier.csv"))
assert list(fb.brier) == [0.170, 0.182, 0.189, 0.232] and len(fb) == 4
fv = pd.read_csv(os.path.join(HERE, "fig_valcost.csv"))
assert fv.loc[fv.cost.idxmin(), "thr"] == 0.35 and len(fv) == 6
fc = pd.read_csv(os.path.join(HERE, "fig_cal.csv"))
assert fc.n.sum() == 301 and len(fc) == 5
p("figure CSVs written; bar/calibration/valcost checks PASS")

# ---- method-transfer dataset: a second synthetic shuttle route/term
rng = np.random.default_rng(20261211); n = 900
hour = rng.choice(np.arange(7, 22), n)
peak = (((hour >= 8) & (hour <= 9)) | ((hour >= 17) & (hour <= 18))).astype(int)
rain = rng.gamma(1.2, 3.0, n); rain[rng.random(n) < 0.55] = 0
headway = np.clip(rng.normal(11, 3.0, n), 4, 20)
teaching = (rng.random(n) < 0.75).astype(int)
event = (rng.random(n) < 0.06).astype(int)
eta = -3.1 + 1.7 * peak + 0.15 * rain + 0.22 * (headway - 11) \
    + 0.8 * teaching + 1.2 * event
prob = 1 / (1 + np.exp(-eta))
yy = (rng.random(n) < prob).astype(int)
leak = np.clip(0.38 + 0.34 * yy + rng.normal(0, 0.18, n), 0, 1.2)
r = np.random.default_rng(7); labels = np.empty(n, dtype=object)
for c in (0, 1):  # stratified 60/15/25, seed 7
    ii = np.where(yy == c)[0]; r.shuffle(ii)
    a_, b_ = int(.6 * len(ii)), int(.75 * len(ii))
    labels[ii[:a_]] = "train"; labels[ii[a_:b_]] = "validation"
    labels[ii[b_:]] = "test"
td = pd.DataFrame({"peak": peak, "rain": rain, "headway": headway,
                   "teaching": teaching, "event": event,
                   "load_factor": leak, "crowded": yy, "split": labels})
td.to_csv(os.path.join(HERE, "transfer_shuttle_synthetic.csv"), index=False)
back = pd.read_csv(os.path.join(HERE, "transfer_shuttle_synthetic.csv"))
assert back.shape == (900, 8) and int(back.isna().sum().sum()) == 0
sizes = [int((back.split == s).sum()) for s in ["train", "validation", "test"]]
assert sizes == [539, 135, 226], sizes
p(f"transfer data n=900 crowded={int(back.crowded.sum())} "
  f"({back.crowded.mean():.3f}) split seed7 {sizes[0]}/{sizes[1]}/{sizes[2]} "
  f"test crowded={int(back[back.split == 'test'].crowded.sum())}")

# verbatim outputs on disk must carry the asserted headline lines
for fname, needle in [("shuttle_r.txt", "test logistic: acc=0.734"),
                      ("shuttle_python.txt", "test logistic: acc=0.734"),
                      ("shuttle_r.txt", "chosen thr=0.35"),
                      ("shuttle_python.txt", "chosen thr=0.35")]:
    txt = open(os.path.join(HERE, "..", "outputs", fname)).read()
    assert needle in txt, (fname, needle)
p("outputs/*.txt headline lines match asserted values")
p("ALL CHECKS PASSED")
with open(os.path.join(HERE, "E3_16_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
