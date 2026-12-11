#!/usr/bin/env python3
"""Assert every number on Topic E3.15 slides (v1.4).

Shuttle data are regenerated from seed 20261210 exactly as in
topics/E3/data/verify_E3_13_E3_17.py and asserted equal to the shipped
data/shuttle_synthetic.csv. Transfer library data (seed 20261215) and
figure CSVs are generated here. Verbatim R/Python outputs in outputs/
are parsed and asserted. scikit-learn/tidymodels are NOT installed in
this environment; the shipped code is explicit numpy/pandas and base R
ridge logistic regression (lambda=1 on standardised slopes), actually
run with Python 3.12.3 / R 4.3.3. Lab protocol/rubric are PROPOSED.
"""
import csv, math, os, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def close(a, b, tol=5e-4): assert abs(a - b) <= tol, (a, b)

# ---- regenerate shuttle data (identical generator to E3.13-E3.17 verify)
rng = np.random.default_rng(20261210); n = 1200
hour = rng.choice(np.arange(7, 22), n,
                  p=np.array([.04,.10,.12,.08,.06,.07,.08,.06,
                              .05,.07,.10,.09,.05,.02,.01]))
peak = ((hour >= 8) & (hour <= 9)) | ((hour >= 17) & (hour <= 18))
rain = rng.gamma(1.2, 3.0, n); rain[rng.random(n) < 0.55] = 0
headway = np.clip(rng.normal(9, 2.5, n), 4, 18)
teaching = rng.random(n) < 0.8; event = rng.random(n) < 0.08
eta = (-2.7 + 1.9*peak + 0.17*rain + 0.24*(headway-9)
       + 0.9*teaching + 1.4*event)
y = (rng.random(n) < 1/(1+np.exp(-eta))).astype(int)
X = np.column_stack([peak, rain, headway, teaching, event]).astype(float)
leak = np.clip(0.38 + 0.34*y + rng.normal(0, 0.18, n), 0, 1.2)
assert y.sum() == 438; close(y.mean(), 0.365, 1e-12); close(peak.mean(), .410, 1e-12)

def split_idx(yy, seed):
    r = np.random.default_rng(seed); parts = [[], [], []]
    for c in (0, 1):
        ii = np.where(yy == c)[0]; r.shuffle(ii)
        a, b = int(.6*len(ii)), int(.75*len(ii))
        parts[0] += list(ii[:a]); parts[1] += list(ii[a:b]); parts[2] += list(ii[b:])
    return [np.array(sorted(x)) for x in parts]

tr, va, te = split_idx(y, 42)
assert (len(tr), len(va), len(te)) == (719, 180, 301) and y[te].sum() == 110
labels = np.empty(n, dtype=object)
for lab, idx in (("train", tr), ("validation", va), ("test", te)): labels[idx] = lab
with open(os.path.join(HERE, "shuttle_synthetic.csv")) as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 1200
assert all(int(rows[i]["peak"]) == int(peak[i]) and float(rows[i]["rain"]) == rain[i]
           and float(rows[i]["headway"]) == headway[i]
           and int(rows[i]["teaching"]) == int(teaching[i])
           and int(rows[i]["event"]) == int(event[i])
           and float(rows[i]["load_factor"]) == leak[i]
           and int(rows[i]["crowded"]) == int(y[i])
           and rows[i]["split"] == labels[i] for i in range(n))
p("shuttle n=1200 crowded=438 (36.5%) peak=41.0% split 719/180/301 test crowded=110; regenerated == shipped CSV")

def logistic(Xtr, ytr, Xte, lam=1.0):
    mu, sd = Xtr.mean(0), Xtr.std(0)  # ddof=0, as numpy/StandardScaler
    A = np.column_stack([np.ones(len(Xtr)), (Xtr-mu)/sd])
    B = np.column_stack([np.ones(len(Xte)), (Xte-mu)/sd])
    w = np.zeros(A.shape[1])
    for _ in range(50):
        q = 1/(1+np.exp(-A@w)); W = q*(1-q) + 1e-9
        g = A.T@(q-ytr) + lam*np.r_[0, w[1:]]
        H = (A.T*W)@A + lam*np.diag(np.r_[0, np.ones(len(w)-1)])
        step = np.linalg.solve(H, g); w -= step
        if np.max(np.abs(step)) < 1e-10: break
    return 1/(1+np.exp(-B@w))

def metrics(yy, pp, thr=0.5):
    pred = (pp >= thr).astype(int)
    tp=int(((pred==1)&(yy==1)).sum()); fp=int(((pred==1)&(yy==0)).sum())
    fn=int(((pred==0)&(yy==1)).sum()); tn=int(((pred==0)&(yy==0)).sum())
    vals, inv, cnt = np.unique(pp, return_inverse=True, return_counts=True)
    ends=np.cumsum(cnt); starts=ends-cnt; ranks=((starts+ends+1)/2)[inv]
    npos, nneg = int((yy==1).sum()), int((yy==0).sum())
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,acc=(tp+tn)/len(yy),
                sens=tp/(tp+fn),prec=tp/(tp+fp),flag=(tp+fp)/len(yy),
                auc=(ranks[yy==1].sum()-npos*(npos+1)/2)/(npos*nneg),
                brier=float(np.mean((pp-yy)**2)),cost=fp+2*fn)

pv, pt = logistic(X[tr], y[tr], X[va]), logistic(X[tr], y[tr], X[te])
grid = [0.25,0.30,0.35,0.40,0.45,0.50]
vc = [metrics(y[va], pv, t)["cost"] for t in grid]
assert vc == [72,71,67,74,79,81] and grid[int(np.argmin(vc))] == 0.35
close(1/3, 0.333, 5e-4)  # theory threshold FN:FP=2:1
m35, m50 = metrics(y[te], pt, .35), metrics(y[te], pt, .50)
assert (m35["tp"],m35["fp"],m35["fn"],m35["tn"]) == (85,58,25,133)
close(m35["sens"],.773); close(m35["prec"],.594); close(m35["flag"],.475)
assert m35["cost"] == 108 and m50["cost"] == 127
close(m50["acc"],.734); close(m50["auc"],.811); close(m50["brier"],.170)
close(85/110,.773); assert 58+2*25 == 108  # Excel count check
p("validation costs 72/71/67/74/79/81 -> thr 0.35; test Brier .170 AUC .811 acc@.50 .734; @.35 85/58/25/133 sens .773 prec .594 flag 47.5% cost 108 vs 127 @.50")

Xl = np.column_stack([X, leak])
ml = metrics(y[te], logistic(Xl[tr], y[tr], Xl[te]))
close(ml["acc"],.844); close(ml["auc"],.933); close(ml["brier"],.103)
p("leakage ablation (only load_factor added, train-only scaling): acc .844 AUC .933 Brier .103 vs honest .734/.811/.170")

seed_acc, seed_auc = [], []
for s in range(1, 9):
    a,b,c = split_idx(y, s); mm = metrics(y[c], logistic(X[a], y[a], X[c]))
    seed_acc.append(round(mm["acc"],3)); seed_auc.append(round(mm["auc"],3))
assert seed_acc == [.738,.728,.741,.724,.714,.724,.741,.731]
assert seed_auc == [.803,.774,.807,.789,.767,.814,.824,.806]
close(max(seed_acc)-min(seed_acc),.027); close(max(seed_auc)-min(seed_auc),.057)
p("Python seeds 1-8 acc", seed_acc, "range 2.7pp; AUC", seed_auc, "range .057")

# scaler ddof default: R sd (n-1) vs numpy std (n) on training rain
sd0, sd1 = X[tr,1].std(ddof=0), X[tr,1].std(ddof=1)
close(sd1/sd0, math.sqrt(719/718), 1e-12)
p(f"training rain SD ddof0={sd0:.4f} ddof1={sd1:.4f} ratio sqrt(719/718)={sd1/sd0:.5f}; headline metrics identical to 3dp in R and Python outputs")
assert 2+3+2+2+1 == 10  # proposed rubric

# ---- figure CSVs (plotted via addplot table only)
with open(os.path.join(HERE,"fig_seed.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["seed","accuracy","auc"])
    for i,(a,u) in enumerate(zip(seed_acc,seed_auc),1): w.writerow([i,a,u])
with open(os.path.join(HERE,"fig_leakage.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["x","leak","honest"])
    w.writerow([1,round(ml["acc"],3),round(m50["acc"],3)])
    w.writerow([2,round(ml["auc"],3),round(m50["auc"],3)])
with open(os.path.join(HERE,"fig_seed.csv")) as f: fr=list(csv.DictReader(f))
assert [float(r["accuracy"]) for r in fr]==seed_acc and len(fr)==8
with open(os.path.join(HERE,"fig_leakage.csv")) as f: fl=list(csv.DictReader(f))
assert [float(r["leak"]) for r in fl]==[.844,.933]
assert [float(r["honest"]) for r in fl]==[.734,.811]
p("fig_seed.csv 8 points == seed acc/AUC; fig_leakage.csv leak .844/.933 honest .734/.811 (grouped bars, shared categories)")

# ---- transfer dataset: library full (original synthetic, seed 20261215)
rng2 = np.random.default_rng(20261215); n2 = 900
t_peak = (rng2.random(n2) < .38).astype(int)
t_rain = rng2.gamma(1.2, 3.0, n2); t_rain[rng2.random(n2) < .55] = 0
t_exam = (rng2.random(n2) < .25).astype(int)
t_event = (rng2.random(n2) < .10).astype(int)
eta2 = -2.2 + 1.6*t_peak + .14*t_rain + 1.1*t_exam + 1.2*t_event
t_y = (rng2.random(n2) < 1/(1+np.exp(-eta2))).astype(int)
t_X = np.column_stack([t_peak,t_rain,t_exam,t_event]).astype(float)
t_leak = np.clip(.35 + .38*t_y + rng2.normal(0,.16,n2), 0, 1.2)
t_tr,t_va,t_te = split_idx(t_y, 7)
t_lab = np.empty(n2,dtype=object)
for lab,idx in (("train",t_tr),("validation",t_va),("test",t_te)): t_lab[idx]=lab
tpath = os.path.join(HERE,"transfer_library_synthetic.csv")
with open(tpath,"w",newline="") as f:
    w=csv.writer(f); w.writerow(["peak","rain","exam_week","event","seats_after","full","split"])
    for i in range(n2):
        w.writerow([int(t_peak[i]),repr(float(t_rain[i])),int(t_exam[i]),
                    int(t_event[i]),repr(float(t_leak[i])),int(t_y[i]),t_lab[i]])
with open(tpath) as f: trows=list(csv.DictReader(f))
assert len(trows)==900 and sum(int(r["full"]) for r in trows)==int(t_y.sum())
t_pv = logistic(t_X[t_tr],t_y[t_tr],t_X[t_va]); t_pt = logistic(t_X[t_tr],t_y[t_tr],t_X[t_te])
t_vc=[metrics(t_y[t_va],t_pv,t)["cost"] for t in grid]
t_thr=grid[int(np.argmin(t_vc))]; t_m=metrics(t_y[t_te],t_pt,t_thr); t_m50=metrics(t_y[t_te],t_pt)
t_ml=metrics(t_y[t_te],logistic(np.column_stack([t_X,t_leak])[t_tr],t_y[t_tr],
                                np.column_stack([t_X,t_leak])[t_te]))
p(f"transfer library n=900 full={int(t_y.sum())} ({t_y.mean():.3f}) split {len(t_tr)}/{len(t_va)}/{len(t_te)} test full={int(t_y[t_te].sum())}")
p(f"transfer validation costs {t_vc} -> thr {t_thr}; test Brier {t_m50['brier']:.3f} AUC {t_m50['auc']:.3f} acc@.50 {t_m50['acc']:.3f}; @thr TP/FP/FN/TN={t_m['tp']}/{t_m['fp']}/{t_m['fn']}/{t_m['tn']} sens {t_m['sens']:.3f} cost {t_m['cost']}")
p(f"transfer leakage ablation acc {t_ml['acc']:.3f} AUC {t_ml['auc']:.3f} Brier {t_ml['brier']:.3f}")

# ---- parse verbatim outputs (actually run; never hand-typed)
def read_out(name):
    with open(os.path.join(TOPIC,"outputs",name)) as f: return f.read()
py, rr = read_out("shuttle_python.txt"), read_out("shuttle_r.txt")
for txt in (py, rr):
    for needle in ("rows: 1200","missing cells: 0","threshold 0.35",
                   "Brier=0.170 AUC=0.811","85/58/25/133","sensitivity=0.773",
                   "leakage ablation acc@0.50=0.844 AUC=0.933 Brier=0.103"):
        assert needle in txt, needle
assert "accuracy range 0.714-0.741; AUC range 0.767-0.824" in py
assert "Python 3.12.3" in py and "numpy 1.26.4" in py and "pandas 2.1.4" in py
# R seed reruns differ: same seed numbers, different RNG stream/splits
assert "accuracy range 0.714-0.744; AUC range 0.756-0.802" in rr
assert "R version 4.3.3" in rr
p("outputs parsed: R+Python headline identical; Python seed acc range .714-.741 AUC .767-.824; R seed acc range .714-.744 AUC .756-.802 (RNG streams differ)")
for name in ("transfer_python.txt","transfer_r.txt"):
    txt = read_out(name)
    assert "rows: 900" in txt and "missing cells: 0" in txt, name
    p(name, "parsed:", " | ".join(txt.strip().splitlines()[2:5]))

p("ALL CHECKS PASSED")
with open(os.path.join(HERE,"E3_15_v14_expected_values.txt"),"w") as f:
    f.write("\n".join(out)+"\n")
