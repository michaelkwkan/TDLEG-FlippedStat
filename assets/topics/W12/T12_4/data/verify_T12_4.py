#!/usr/bin/env python3
"""Generate + verify all Topic 12.4 synthetic data, figure CSVs and slide numbers.
Run from topic folder: python3 data/verify_T12_4.py
Generation seed 124 (amounts/hours/weights only); all confusion counts are exact
by construction and re-asserted after reading the shipped CSVs back.
"""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
rng = random.Random(124)
checks = []
def check(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    assert cond, f"FAIL {name} {detail}"

# ---- payments file: exact joint counts -------------------------------
# fraud rows: (flagged, flagged_low) blocks; non-fraud likewise.
rows = []
for (fl, low), k in [((1,1),20), ((0,1),50), ((0,0),30)]:
    rows += [(1, fl, low)] * k
for (fl, low), k in [((1,1),120), ((0,1),480), ((0,0),9300)]:
    rows += [(0, fl, low)] * k
# refund_issued: 98 of 100 fraud rows, 8 of 9900 genuine rows (leak column)
refund = [1]*98 + [0]*2 + [1]*8 + [0]*9892
rows = [r + (refund[i],) for i, r in enumerate(rows)]
rng.shuffle(rows)
with open(os.path.join(HERE, "payments_synthetic.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["transaction_id","amount_hkd","hour","actual_fraud",
                "flagged","flagged_low","refund_issued"])
    for i, (a, fl, low, ref) in enumerate(rows, 1):
        w.writerow([i, round(rng.lognormvariate(5.2, 0.9), 2),
                    rng.randrange(24), a, fl, low, ref])

# ---- transfer file: Hong Kong parcel screening -----------------------
trows = [(1,1,1)]*15 + [(1,0,1)]*33 + [(1,0,0)]*2      # damaged, flagged, claim_paid
trows += [(0,1,1)]*12 + [(0,1,0)]*73 + [(0,0,0)]*4865
rng.shuffle(trows)
with open(os.path.join(HERE, "hk_parcel_screening_synthetic.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["parcel_id","weight_kg","damaged","flagged","claim_paid"])
    for i, (a, fl, cl) in enumerate(trows, 1):
        w.writerow([i, round(rng.lognormvariate(0.4, 0.7), 2), a, fl, cl])

def read(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))

def metrics(data, actual, pred):
    tp = sum(1 for r in data if r[actual]=="1" and r[pred]=="1")
    fn = sum(1 for r in data if r[actual]=="1" and r[pred]=="0")
    fp = sum(1 for r in data if r[actual]=="0" and r[pred]=="1")
    tn = sum(1 for r in data if r[actual]=="0" and r[pred]=="0")
    n = tp+fn+fp+tn
    return dict(tp=tp, fn=fn, fp=fp, tn=tn, n=n,
                acc=(tp+tn)/n, rec=tp/(tp+fn) if tp+fn else float("nan"),
                prec=tp/(tp+fp) if tp+fp else float("nan"),
                spec=tn/(tn+fp), bal=(tp/(tp+fn)+tn/(tn+fp))/2,
                alerts=tp+fp, base=max(tp+fn, tn+fp)/n)

pay = read("payments_synthetic.csv")
check("payments n", len(pay) == 10000)
check("payments no missing", all(v != "" for r in pay for v in r.values()))
check("fraud count/prevalence", sum(r["actual_fraud"]=="1" for r in pay) == 100)
ven = metrics(pay, "actual_fraud", "flagged")
low = metrics(pay, "actual_fraud", "flagged_low")
leak = metrics(pay, "actual_fraud", "refund_issued")
none = dict(tp=0, fn=100, fp=0, tn=9900, acc=0.99, rec=0.0, bal=0.5, alerts=0)
exp = {}
def expect(key, val, tol=5e-5):
    exp[key] = val
for name, m, want in [
    ("vendor", ven, dict(tp=20,fn=80,fp=120,tn=9780,acc=.980,rec=.200,prec=20/140,spec=9780/9900,bal=(.2+9780/9900)/2,alerts=140,base=.990)),
    ("low", low, dict(tp=70,fn=30,fp=600,tn=9300,acc=.937,rec=.700,prec=70/670,alerts=670)),
    ("leak", leak, dict(tp=98,fn=2,fp=8,tn=9892,acc=.999,rec=.980,prec=98/106,alerts=106)),
]:
    for k, v in want.items():
        got = m[k]
        check(f"{name}.{k}", abs(got-v) < 1e-9, f"{got} vs {v}")
        expect(f"{name}_{k}", got)
# accuracy identity + qualifiers (slide proof / exercise 2)
pi, se, sp = 0.01, 0.20, 9780/9900
check("identity vendor", abs(pi*se+(1-pi)*sp - 0.980) < 1e-12)
check("flag-no-one limit", abs(0.01*0+0.99*1.0 - 0.99) < 1e-12)
check("Se=0 Sp fixed", abs(0.01*0+0.99*sp - 0.978) < 1e-9)   # 97.8%
check("ex2a", abs(0.01*0+0.99*0.98 - 0.9702) < 1e-12)
check("ex2b", abs(0.01*1+0.99*0.98 - 0.9802) < 1e-12)
# costs: missed fraud = 50 false-alarm units
for name, m, want in [("none", none, 5000), ("vendor", ven, 4120), ("low", low, 2100)]:
    c = 50*m["fn"] + m["fp"]
    check(f"cost {name}", c == want, str(c)); expect(f"cost_{name}", c)
# exercise 1 numbers
check("ex1", abs((4+1956)/2000-.98)<1e-12 and abs(4/20-.2)<1e-12
      and abs(4/28-1/7)<1e-12 and abs(1980/2000-.99)<1e-12)

par = read("hk_parcel_screening_synthetic.csv")
check("parcel n", len(par) == 5000)
check("parcel damaged", sum(r["damaged"]=="1" for r in par) == 50)
tven = metrics(par, "damaged", "flagged")
tleak = metrics(par, "damaged", "claim_paid")
for name, m, want in [
    ("transfer", tven, dict(tp=15,fn=35,fp=85,tn=4865,acc=.976,rec=.30,prec=.15,alerts=100,base=.990)),
    ("transfer_leak", tleak, dict(tp=48,fn=2,fp=12,tn=4938,acc=.9972,rec=.96,prec=.80)),
]:
    for k, v in want.items():
        check(f"{name}.{k}", abs(m[k]-v) < 1e-9, f"{m[k]} vs {v}")
        expect(f"{name}_{k}", m[k])

# ---- figure CSVs (plotted with \addplot table) -----------------------
def write_csv(name, header, data):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)

write_csv("fig_scores_baseline.csv", ["x","y"],
          [(1, 100*none["acc"]), (2, 100*none["bal"]), (3, 100*none["rec"])])
write_csv("fig_scores_vendor.csv", ["x","y"],
          [(1, 100*ven["acc"]), (2, 100*ven["bal"]), (3, 100*ven["rec"])])
write_csv("fig_cost.csv", ["x","cost"],
          [(1, 5000), (2, 4120), (3, 2100)])
prev = [i/100 for i in range(0, 51)]
write_csv("fig_prevalence_vendor.csv", ["pi","acc"],
          [(p, p*se+(1-p)*sp) for p in prev])
write_csv("fig_prevalence_baseline.csv", ["pi","acc"],
          [(p, 1-p) for p in prev])
write_csv("fig_prevalence_point.csv", ["pi","acc"], [(0.01, 0.980)])

# figure checks: plotted values recomputed from shipped raw data
sb = read("fig_scores_baseline.csv"); sv = read("fig_scores_vendor.csv")
check("fig scores one bar/category/series",
      [r["x"] for r in sb] == ["1","2","3"] and [r["x"] for r in sv] == ["1","2","3"])
check("fig scores match metrics",
      abs(float(sv[1]["y"]) - 100*ven["bal"]) < 1e-9 and abs(float(sb[0]["y"]) - 99.0) < 1e-9)
fc = read("fig_cost.csv")
check("fig cost bars match 50*FN+FP",
      [int(r["cost"]) for r in fc] == [5000, 4120, 2100])
pv = read("fig_prevalence_vendor.csv"); pb = read("fig_prevalence_baseline.csv")
check("fig prevalence endpoints",
      abs(float(pv[0]["acc"]) - sp) < 1e-9 and abs(float(pb[0]["acc"]) - 1) < 1e-9
      and abs(float(pv[-1]["acc"]) - (0.5*se+0.5*sp)) < 1e-9)
check("fig prevalence vendor below baseline at pi=0.01",
      float(pv[1]["acc"]) < float(pb[1]["acc"]))
check("fig prevalence point", abs(float(read("fig_prevalence_point.csv")[0]["acc"]) - 0.98) < 1e-12)

with open(os.path.join(HERE, "T12_4_expected_values.txt"), "w") as f:
    for k in sorted(exp):
        v = exp[k]
        f.write(f"{k} = {v:.6f}\n" if isinstance(v, float) else f"{k} = {v}\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    for name, ok, detail in checks:
        f.write(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}\n")
    f.write(f"TOTAL {sum(ok for _,ok,_ in checks)}/{len(checks)} PASS\n")
print(f"verify_T12_4: {sum(ok for _,ok,_ in checks)}/{len(checks)} checks PASS")
print(f"vendor acc={ven['acc']:.3f} rec={ven['rec']:.3f} prec={ven['prec']:.4f} "
      f"bal={ven['bal']:.4f} base={ven['base']:.3f}; leak acc={leak['acc']:.3f}; "
      f"low acc={low['acc']:.3f} prec={low['prec']:.4f}")
