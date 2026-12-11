"""Verify Topic E3.12 v1.4 numbers; generate figure CSVs.
Preserved statistics from shared topics/E3/data/verify_E3_10_E3_12.py
(seed 312 simulation, seed 99 bootstrap), re-asserted here.
Run from topic dir: python3 data/verify_E3_12_v14.py
"""
import csv, math, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
OUT = []
def log(s=""): OUT.append(s); print(s)
def close(got, exp, tol=1.5e-3):
    assert abs(got-exp) <= tol, (got, exp)
def read_p(name):
    rows = list(csv.DictReader(open(HERE/name)))
    return [r[list(r)[0]] for r in rows], np.array([float(r["p_value"]) for r in rows])
def bh_adj(p):
    p = np.sort(p); m = len(p)
    return np.minimum.accumulate((m/np.arange(1, m+1)*p)[::-1])[::-1]
def holm_rej(p, alpha=0.05):
    p = np.sort(p); m = len(p); k = 0
    for i, v in enumerate(p):
        if v <= alpha/(m-i): k += 1
        else: break
    return k
def bh_rej(p, q=0.10): return int((bh_adj(p) <= q).sum())

# FWER curve figure CSV (script-generated, plotted via addplot table)
ms = list(range(0, 51))
with open(HERE/"fig_fwer.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["m", "fwer", "marked"])
    for m in ms:
        w.writerow([m, f"{1-0.95**m:.6f}", f"{1-0.95**m:.6f}" if m in (1,5,10,20,50) else "nan"])
for m, exp in [(1,.050),(5,.226),(10,.401),(20,.642),(50,.923)]:
    close(1-0.95**m, exp, 5e-4); log(f"FWER m={m}: {1-0.95**m:.3f} expected FP {0.05*m:.2f}")
assert all(0 <= 1-0.95**m <= 1 for m in ms)
log("fig_fwer.csv: 51 curve points, 5 marked, values in [0,1] PASS")

# Screen family (stipulated worked example, shipped CSV)
names, p = read_p("screen_synthetic.csv")
assert len(p) == 20 and (p < 0.05).sum() == 7
close(0.05/20, 0.0025, 1e-9)
assert int((p <= 0.05/20).sum()) == 2 and holm_rej(p) == 2
for got, exp in zip([0.05/(20-i) for i in range(3)], [0.00250, 0.00263, 0.00278]):
    close(got, exp, 5e-6)
adj = bh_adj(p)
assert bh_rej(p) == 6
for got, exp in zip(adj[:8], [.008,.018,.027,.045,.064,.093,.117,.168]): close(got, exp)
for i in range(8): close((i+1)/20*0.10, [.005,.010,.015,.020,.025,.030,.035,.040][i], 1e-9)
log(f"screen: Bonferroni 2, Holm 2, BH q=0.10 rejects 6, adj8 {[round(x,3) for x in adj[:8]]}")
# BY and winners-only (follow-up output changes)
c = sum(1/i for i in range(1, 21))
assert int((np.minimum(adj*c, 1) <= 0.10).sum()) == 3
w = p[p < 0.05]; assert len(w) == 7 and bh_rej(w) == 7
for got, exp in zip(bh_adj(w), [.003,.006,.009,.016,.022,.033,.041]): close(got, exp)
log("BY q=0.10 rejects 3; INVALID winners-only BH rejects 7 of 7")

# Instability simulation (preserved: seed 312, bootstrap seed 99)
rng2 = np.random.default_rng(312); n, pp = 200, 12
Z = rng2.normal(size=(n, 3)); X = np.zeros((n, pp)); X[:, :3] = Z
X[:, 3] = 0.9*Z[:, 0] + math.sqrt(1-0.81)*rng2.normal(size=n)
X[:, 4] = 0.9*Z[:, 1] + math.sqrt(1-0.81)*rng2.normal(size=n)
X[:, 5:] = rng2.normal(size=(n, pp-5))
y = Z[:, 0] + 0.8*Z[:, 1] + 0.6*Z[:, 2] + rng2.normal(scale=1.5, size=n)
FN = ["prior","attend","sleep","prior_copy","attend_copy"] + [f"noise{i}" for i in range(1, 8)]
def topk(Xa, ya, k=5):
    Xd = np.column_stack([np.ones(len(ya)), Xa])
    beta, *_ = np.linalg.lstsq(Xd, ya, rcond=None)
    r = ya - Xd@beta; s2 = r@r/(len(ya)-Xd.shape[1])
    t = beta[1:]/np.sqrt(np.diag(s2*np.linalg.inv(Xd.T@Xd))[1:])
    return np.argsort(-np.abs(t))[:k], t
top, tvals = topk(X, y)
assert [FN[i] for i in top] == ["sleep","prior","attend","noise6","noise3"]
close(tvals[3], 0.12, 1.5e-2); close(tvals[4], -0.22, 1.5e-2)
log(f"full-sample top5 {[FN[i] for i in top]} copy t {tvals[3]:.2f}, {tvals[4]:.2f}")
r2 = np.random.default_rng(99); B = 200
incl = np.zeros(pp); jac = []; tops = []
for _ in range(B):
    idx = r2.integers(0, n, n); tb, _ = topk(X[idx], y[idx])
    tops.append(set(tb.tolist())); incl[list(tb)] += 1
    jac.append(len(set(tb) & set(top.tolist()))/len(set(tb) | set(top.tolist())))
freq = incl/B
for i, exp in [(0,.955),(1,.81),(2,1.00),(3,.155),(4,.155)]: close(freq[i], exp, 5e-3)
close(np.mean(jac), 0.551); close(np.mean([s == set(top.tolist()) for s in tops]), 0.045, 1e-9)
assert int(incl.sum()) == B*5  # bar counts: 5 slots per list
log(f"bootstrap inclusion {[(FN[i], round(float(freq[i]),3)) for i in range(pp)]}")
log(f"mean Jaccard {np.mean(jac):.3f}; exact same top5 {np.mean([s==set(top.tolist()) for s in tops]):.3f}")
# Figure CSV: 7 displayed features, rank order bottom-to-top as plotted
order = [("attend copy",4),("prior copy",3),("noise6",10),("noise3",7),
         ("attendance",1),("prior",0),("sleep",2)]
with open(HERE/"fig_bootstrap.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["rank", "freq"])
    for rank, (label, i) in enumerate(order, 1):
        w.writerow([rank, f"{freq[i]:.3f}"])
log("fig_bootstrap.csv: 7 bars, one per displayed feature, freqs match simulation PASS")

# Exercises (separate numbers)
close(1-0.95**50, 0.923, 5e-4)
ex = np.array([.001,.008,.02,.04])
assert holm_rej(np.concatenate([ex, np.full(6, .9)])) == 1
assert all(ex[i] <= (i+1)/10*0.10 for i in range(4))
log("exercise: m=50 E[FP]=2.5 FWER 0.923; Holm 1, BH at least 4")

# Transfer sensors
tn, tp = read_p("transfer_sensors_synthetic.csv")
assert len(tp) == 30 and (tp < 0.05).sum() == 8
assert int((tp <= 0.05/30).sum()) == 2 and holm_rej(tp) == 2 and bh_rej(tp) == 6
for got, exp in zip(bh_adj(tp)[:8], [.006,.017,.030,.052,.072,.095,.141,.176]):
    close(got, exp, 1.5e-3)
log(f"transfer: Bonferroni 2, Holm 2, BH 6, adj8 {[round(x,3) for x in bh_adj(tp)[:8]]}")

log("\nALL CHECKS PASSED")
(HERE/"E3_12_v14_expected_values.txt").write_text("\n".join(OUT)+"\n")
