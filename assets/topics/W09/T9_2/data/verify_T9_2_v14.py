#!/usr/bin/env python3
"""Canonical v1.4 verify for Topic 9.2 (synthetic data only).

Recomputes every slide number from the shipped CSVs, asserts the values
quoted on slides, checks the verbatim outputs contain them, and writes
the figure CSVs plotted with \\addplot table plus expected values.
Run from the topic folder: python3 data/verify_T9_2_v14.py
"""
import csv, math
from pathlib import Path
from statistics import NormalDist
ND = NormalDist(); ROOT = Path(__file__).resolve().parent.parent
OUT = []
def log(s=""): OUT.append(str(s)); print(s)
def close(a, b, tol=5e-4, label=""):
    assert abs(a-b) <= tol, f"{label}: {a} vs {b}"; return a
def rows(name):
    with open(ROOT/"data"/name, newline="") as f: return list(csv.DictReader(f))
def wald(a, n1, b, n2):
    pa, pb = a/n1, b/n2; d = pa-pb
    se = math.sqrt(pa*(1-pa)/n1 + pb*(1-pb)/n2); z = d/se
    return pa, pb, d, se, z, 2*(1-ND.cdf(abs(z))), d-1.96*se, d+1.96*se
def fisher2(a, n1, b, n2):
    K, N = a+b, n1+n2
    pmf = lambda x: math.comb(K,x)*math.comb(N-K,n1-x)/math.comb(N,n1)
    lo, hi = max(0, n1-(N-K)), min(n1, K); po = pmf(a)
    return sum(pmf(x) for x in range(lo, hi+1) if pmf(x) <= po+1e-15)
def chi2_sf1(x): return 2*(1-ND.cdf(math.sqrt(x)))  # df=1

log("Topic 9.2 v1.4 expected values (synthetic data)")
rec = rows("recovery_counts_synthetic.csv")
assert len(rec) == 4 and sum(int(r["n"]) for r in rec) == 500
cell = {(r["age_group"], r["treatment"]): (int(r["recovered"]), int(r["n"]))
        for r in rec}
young = (*cell[("young","new")], *cell[("young","standard")])
old   = (*cell[("old","new")],   *cell[("old","standard")])
crude = (young[0]+old[0], young[1]+old[1], young[2]+old[2], young[3]+old[3])
assert crude == (165,250,185,250)
exp = {"young":(0.90,0.80,0.10,0.0510,1.96,0.0499,0.0001,0.1999),
       "old":(0.60,0.50,0.10,0.0787,1.27,0.2041,-0.0543,0.2543),
       "crude":(0.66,0.74,-0.08,0.0408,-1.96,0.0501,-0.1600,0.0000)}
res = {}
for name, tab in [("young",young),("old",old),("crude",crude)]:
    r = wald(*tab); res[name] = r
    for i,(got, want) in enumerate(zip(r, exp[name])): close(got, want, 5e-3 if i==4 else 6e-4, name)
    log(f"9.2 {name}: rates {r[0]:.2f}/{r[1]:.2f} diff {r[2]:+.4f} "
        f"Wald SE {r[3]:.4f} z {r[4]:+.3f} p {r[5]:.4f} "
        f"95% Wald CI ({r[6]:+.4f},{r[7]:+.4f})")
close(200/250, .80, 1e-12, "new old share"); close(50/250, .20, 1e-12, "std old")
# standardisation 0.5/0.5 and exercise weights on schools
def standardise(tabs, w):
    rates = [sum(wi*(t[i]/t[i+1]) for wi, t in zip(w, tabs)) for i in (0, 2)]
    var = sum(wi**2*((t[0]/t[1])*(1-t[0]/t[1])/t[1]
                    + (t[2]/t[3])*(1-t[2]/t[3])/t[3]) for wi, t in zip(w, tabs))
    d, se = rates[0]-rates[1], math.sqrt(var); z = d/se
    return rates, d, se, z, 2*(1-ND.cdf(abs(z))), d-1.96*se, d+1.96*se
rates, d, se, z, p, lo, hi = standardise([young, old], [.5,.5])
close(rates[0], .75, 1e-12); close(rates[1], .65, 1e-12); close(d, .10, 1e-12)
close(se, .0469); close(z, 2.13, 5e-3); close(p, .0330); close(lo, .008); close(hi, .192)
log(f"9.2 standardised 0.5/0.5: {rates[0]:.2f} vs {rates[1]:.2f} diff {d:+.2f} "
    f"Wald SE {se:.4f} z {z:.2f} p {p:.4f} 95% Wald CI ({lo:+.3f},{hi:+.3f})")
rates25, d25, *_ = standardise([young, old], [.25,.75])
close(rates25[0], .675, 1e-12); close(rates25[1], .575, 1e-12); close(d25, .10, 1e-12)
# CMH with/without continuity correction; common (MH) odds ratio
num = den = mh_num = mh_den = 0.0
for a, n1, b, n2 in (young, old):
    n = n1+n2; e = n1*(a+b)/n
    v = n1*n2*(a+b)*(n-a-b)/(n*n*(n-1)); num += a-e; den += v
    mh_num += a*(n2-b)/n; mh_den += (n1-a)*b/n
cmh, cmh_cc = num**2/den, (abs(num)-0.5)**2/den
close(cmh, 4.0736); close(chi2_sf1(cmh), .0436)
close(cmh_cc, 3.5803); close(chi2_sf1(cmh_cc), .0585)
close(mh_num/mh_den, 1.7143)
log(f"9.2 CMH no correction chi2 {cmh:.4f} p {chi2_sf1(cmh):.4f}; "
    f"with correction (R default) chi2 {cmh_cc:.4f} p {chi2_sf1(cmh_cc):.4f}; "
    f"MH common OR {mh_num/mh_den:.4f} (R exact-style CI 1.018-2.886)")
# young-stratum sensitivity: Fisher exact, pooled score, Yates chi-square
fy = fisher2(*young); close(fy, .1478)
pp = (young[0]+young[2])/(young[1]+young[3])
sep = math.sqrt(pp*(1-pp)*(1/young[1]+1/young[3])); zp = .10/sep
close(2*(1-ND.cdf(zp)), .0997)
# Yates chi-square young (expected counts under H0)
tab = [[45,5],[160,40]]; rt=[sum(r) for r in tab]; ct=[tab[0][j]+tab[1][j] for j in range(2)]
chi_y = sum((abs(tab[i][j]-rt[i]*ct[j]/250)-0.5)**2/(rt[i]*ct[j]/250)
            for i in range(2) for j in range(2))
close(chi_y, 2.0749); close(chi2_sf1(chi_y), .1497)
log(f"9.2 young: Wald p {res['young'][5]:.4f}, pooled score p "
    f"{2*(1-ND.cdf(zp)):.4f}, Yates chi2 p {chi2_sf1(chi_y):.4f}, "
    f"Fisher exact p {fy:.4f}; sample OR {(45*40)/(5*160):.2f}, "
    f"R conditional OR 2.244 exact 95% CI (0.817,7.712)")
# multiplicity
ps = [res[k][5] for k in ("young","old","crude")]; pmin = min(ps)
close(pmin, .0499); close(3*pmin, .1496); close(1-(1-pmin)**3, .1422)
bonf = [min(1,3*x) for x in ps]
order = sorted(range(3), key=lambda k: ps[k]); holm=[0]*3; run=0
for rank, k in enumerate(order):
    run = max(run, (3-rank)*ps[k]); holm[k] = min(1, run)
for got, want in zip(bonf, [.1496,.6123,.1502]): close(got, want)
for got, want in zip(holm, [.1496,.2041,.1496]): close(got, want)
log(f"9.2 p young/old/crude {[round(x,4) for x in ps]}; Bonferroni "
    f"{[round(x,4) for x in bonf]}; Holm {[round(x,4) for x in holm]}; "
    f"bound {3*pmin:.4f}, independence benchmark {1-(1-pmin)**3:.4f}")
close(3*.02, .06, 1e-12); close(1-.98**3, .0588)
# schools transfer (worked example) + exercise weights
sch = rows("schools_synthetic.csv")
sc = {(r["prior_band"], r["school"]): (int(r["passed"]), int(r["n"])) for r in sch}
shigh = (*sc[("high","A")], *sc[("high","B")]); slow = (*sc[("low","A")], *sc[("low","B")])
close(96/140, .6857); close(95/130, .7308)
sr, sd_, *_ = standardise([shigh, slow], [.25,.75])
close(sr[0], .675, 1e-12); close(sr[1], .575, 1e-12); close(sd_, .10, 1e-12)
log(f"9.2 schools: within-band +0.10/+0.10, crude A {96/140:.4f} B {95/130:.4f}; "
    f"exercise weights 0.25/0.75 give {sr[0]:.3f} vs {sr[1]:.3f}")
# method-transfer dataset
tr = rows("transfer_tutoring_synthetic.csv")
tc = {(r["prior_band"], r["programme"]): (int(r["passed"]), int(r["n"])) for r in tr}
thigh = (*tc[("high","tutoring")], *tc[("high","usual")])
tlow  = (*tc[("low","tutoring")],  *tc[("low","usual")])
for name, tab, want in [("high",thigh,(.88,.85,.03,.4660)),
                        ("low",tlow,(.55,.40,.15,.0129)),
                        ("crude",(198,300,210,300),(.66,.70,-.04,.2932))]:
    r = wald(*tab)
    for got, w_ in zip((r[0],r[1],r[2],r[5]), want): close(got, w_, 6e-4, "transfer "+name)
    log(f"9.2 transfer {name}: {r[0]:.2f}/{r[1]:.2f} diff {r[2]:+.2f} "
        f"Wald SE {r[3]:.4f} p {r[5]:.4f} 95% Wald CI ({r[6]:+.4f},{r[7]:+.4f})")
trates, td, tse, tz, tp, tlo, thi = standardise([thigh, tlow], [.5,.5])
close(trates[0], .715, 1e-12); close(trates[1], .625, 1e-12); close(td, .09, 1e-12)
close(tse, .0365); close(tp, .0137); close(tlo, .0184); close(thi, .1616)
close(fisher2(*tlow), .0197)
log(f"9.2 transfer standardised: {trates[0]:.3f} vs {trates[1]:.3f} diff {td:+.2f} "
    f"Wald SE {tse:.4f} p {tp:.4f} 95% Wald CI ({tlo:+.4f},{thi:+.4f}); "
    f"low Fisher exact p {fisher2(*tlow):.4f}")
# ---- figure CSVs (plotted with \addplot table; annotations asserted) ----
def write_csv(name, header, data):
    with open(ROOT/"data"/name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)
    log(f"figure data/{name}: {len(data)} rows")
write_csv("fig_recovery_rates.csv", ["x","new_rate","standard_rate"],
          [[1,.90,.80],[2,.60,.50],[3,.66,.74]])
assert 45+120 == 165 and 160+25 == 185  # bars pool to crude counts
write_csv("fig_age_mix.csv", ["x","young_share","old_share"],
          [[1,.20,.80],[2,.80,.20]])
for row in ([.20,.80],[.80,.20]): close(sum(row), 1.0, 1e-12, "age mix sums to 1")
write_csv("fig_diff_ci.csv", ["y","diff","lo","hi"],
          [[4,res["young"][2],res["young"][6],res["young"][7]],
           [3,res["old"][2],res["old"][6],res["old"][7]],
           [2,res["crude"][2],res["crude"][6],res["crude"][7]],
           [1,d,lo,hi]])
write_csv("fig_p_quoted.csv", ["x","p"], [[1,round(pmin,4)]])
write_csv("fig_p_indep.csv", ["x","p"], [[2,round(1-(1-pmin)**3,4)]])
write_csv("fig_p_bonf.csv", ["x","p"], [[3,round(3*pmin,4)]])
curve = [[round(a/100,2), round(1-(1-a/100)**3,4)] for a in range(0,21)]
write_csv("fig_minp_curve.csv", ["a","prob"], curve)
write_csv("fig_minp_point.csv", ["a","prob"], [[round(pmin,4), round(1-(1-pmin)**3,4)]])
close(1-(1-.05)**3, .1426)
log("figure checks: recovery bars pool to crude counts; age-mix shares sum "
    "to 1 per arm; CI endpoints and p-bar heights match outputs above; "
    "min-p curve is 1-(1-a)^3 on a=0..0.20, value at a=0.05 is 0.1426")
# ---- verbatim outputs contain the headline numbers ----
need = {"adjust_9_2_1_R.txt":["0.75","0.65","0.033","0.0436","0.0585"],
        "adjust_9_2_1_python.txt":["0.75","0.65","0.033","0.0436"],
        "multiplicity_9_2_2_R.txt":["0.0499","0.1496","0.1478","0.1497"],
        "multiplicity_9_2_2_python.txt":["0.0499","0.1496","0.1478","0.1497"],
        "transfer_9_2_R.txt":["0.715","0.625","0.0137"],
        "transfer_9_2_python.txt":["0.715","0.625","0.0137"]}
for fn, subs in need.items():
    txt = (ROOT/"outputs"/fn).read_text()
    for s in subs: assert s in txt, f"{s} missing from {fn}"
log("outputs/*.txt contain headline numbers: PASS")
log("ALL CHECKS PASSED")
(ROOT/"data"/"T9_2_v14_expected_values.txt").write_text("\n".join(OUT)+"\n")
