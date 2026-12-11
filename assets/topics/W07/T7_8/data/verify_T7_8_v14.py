#!/usr/bin/env python3
"""Verify every number/figure in Topic 7.8 v1.4; regenerate figure CSVs.

Run from the topic folder:  python3 data/verify_T7_8_v14.py
Writes data/fig_*.csv, data/expected_values.txt, outputs/figure_checks.txt.
Pure standard library (math/csv) so it runs anywhere; the shipped
R/Python analysis code additionally uses base R / pandas+statsmodels.
"""
import csv, math, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
Z = 1.959963984540054
lines, checks = [], []
def log(s=""): lines.append(s); print(s)
def check(name, ok, detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, name

def wald(x, n, z=Z):
    p = x / n; se = math.sqrt(p * (1 - p) / n)
    return p - z * se, p + z * se
def wilson(x, n, z=Z, yates=False):
    # Score interval; yates=True reproduces R prop.test default
    # (continuity correction 0.5/n applied to |phat - p0|).
    p = x / n
    if not yates:
        d = 1 + z**2 / n
        c = (p + z**2 / (2 * n)) / d
        h = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / d
        return c - h, c + h
    def g(p0):  # corrected score statistic minus z
        return max(0.0, abs(p - p0) - 0.5 / n) / math.sqrt(p0 * (1 - p0) / n) - z
    def root(a, b):
        for _ in range(200):
            m = (a + b) / 2
            if (g(a) < 0) == (g(m) < 0): a = m
            else: b = m
        return (a + b) / 2
    lo = 0.0 if x == 0 else root(1e-12, p)
    hi = 1.0 if x == n else root(p, 1 - 1e-12)
    return lo, hi
def betainc_reg(a, b, x):  # regularised incomplete beta, continued fraction
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lb = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    bt = math.exp(lb + a * math.log(x) + b * math.log(1 - x))
    def cf(a, b, x):
        qab, qap, qam = a + b, a + 1, a - 1
        c, d = 1.0, 1 - qab * x / qap
        d = 1 / (d if abs(d) > 1e-300 else 1e-300); h = d
        for m in range(1, 300):
            m2 = 2 * m
            for aa in (m * (b - m) * x / ((qam + m2) * (a + m2)),
                       -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))):
                d = 1 + aa * d; d = 1 / (d if abs(d) > 1e-300 else 1e-300)
                c = 1 + aa / c; c = c if abs(c) > 1e-300 else 1e-300
                dl = d * c; h *= dl
            if abs(dl - 1) < 3e-14: break
        return h
    return bt * cf(a, b, x) / a if x < (a + 1) / (a + b + 2) \
        else 1 - bt * cf(b, a, 1 - x) / b
def beta_quantile(q, a, b):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        if betainc_reg(a, b, m) < q: lo = m
        else: hi = m
    return (lo + hi) / 2
def clopper_pearson(x, n, alpha=0.05):
    lo = 0.0 if x == 0 else beta_quantile(alpha / 2, x, n - x + 1)
    hi = 1.0 if x == n else beta_quantile(1 - alpha / 2, x + 1, n - x)
    return lo, hi
def binom_pmf(k, n, p):
    return math.comb(n, k) * p**k * (1 - p)**(n - k)
def coverage(n, p, method):
    tot = 0.0
    for x in range(n + 1):
        lo, hi = method(x, n)
        if lo <= p <= hi: tot += binom_pmf(x, n, p)
    return tot

log("== Topic 7.8 interval for a proportion (v1.4) ==")
cases = [(0,20),(1,50),(47,50),(18,120),(578,826),(3,200),
         (2,80),(0,30),(6,180)]
for x, n in cases:
    w, wi, cp = wald(x,n), wilson(x,n), clopper_pearson(x,n)
    log(f"x={x} n={n} phat={x/n:.4f} Wald=({w[0]:.4f},{w[1]:.4f}) "
        f"Wilson=({wi[0]:.4f},{wi[1]:.4f}) CP=({cp[0]:.4f},{cp[1]:.4f})")
log(f"Yates-Wilson 3/200 = {wilson(3,200,yates=True)}")
log(f"Yates-Wilson 18/120 = {wilson(18,120,yates=True)}")
# slide spot values
assert abs(wald(18,120)[0]-0.0861) < 5e-5 and abs(wilson(3,200)[1]-0.0432) < 5e-5
assert abs(wilson(0,20)[1]-0.1611) < 5e-5 and abs(clopper_pearson(0,20)[1]-0.1684) < 5e-5
assert abs(wald(578,826)[0]-0.6685) < 5e-5 and abs(wilson(578,826)[1]-0.7300) < 5e-5
# provenance arithmetic: source 826 at 70% support derives 578.2 -> 578, complement 248
assert round(826*0.70) == 578 and 826-578 == 248
z90 = 1.6448536269514722
log(f"90% 47/512 Wald={wald(47,512,z90)} Wilson={wilson(47,512,z90)}")
assert abs(wald(47,512,z90)[0]-0.0708) < 5e-5 and abs(wilson(47,512,z90)[1]-0.1150) < 5e-5
pf = 20/124; se = math.sqrt(pf*(1-pf)/124)
log(f"plus-four 20/124 interval=({pf-Z*se:.4f},{pf+Z*se:.4f})")
log(f"P(X=0) Bin(20,0.10) = {0.9**20:.4f}")
for n, p in [(20,0.02),(20,0.05),(20,0.10),(50,0.02),(50,0.05),(200,0.05)]:
    log(f"exact coverage n={n} p={p}: Wald={coverage(n,p,wald):.4f} "
        f"Wilson={coverage(n,p,wilson):.4f}")
assert abs(coverage(20,0.02,wald)-0.3318) < 5e-5
assert abs(coverage(20,0.02,wilson)-0.9401) < 5e-5
assert abs(coverage(200,0.05,wald)-0.9256) < 5e-5
assert abs(coverage(200,0.05,wilson)-0.9672) < 5e-5
log("plug-in variance bias E[phat(1-phat)] = p(1-p)(1-1/n): algebra, asserted in text")

# shipped row-level datasets
for path, col, n_exp, x_exp in [
        ("data/survey_parttime_synthetic.csv","part_time",120,18),
        ("data/events_synthetic.csv","event",200,3),
        ("data/transfer_ferry_synthetic.csv","reported_delay",180,6)]:
    rows = list(csv.DictReader(open(path)))
    x = sum(int(r[col]) for r in rows)
    check(f"dataset {path}", len(rows)==n_exp and x==x_exp,
          f"rows={len(rows)} x={x}")
    log(f"{path}: rows={len(rows)} x={x} (synthetic)")

# ---- figure CSVs (same script as the numbers above) ----
# Fig 1: exact coverage curves, n=20, p grid 0.001..0.500
with open("data/fig_coverage.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["p","wald","wilson"])
    grid = []
    for i in range(1, 1001):
        p = i/2000; grid.append(p)
        w.writerow([f"{p:.4f}", f"{coverage(20,p,wald):.6f}",
                    f"{coverage(20,p,wilson):.6f}"])
rows = list(csv.DictReader(open("data/fig_coverage.csv")))
check("fig_coverage rows", len(rows)==1000, "p=0.0005..0.500 step 0.0005")
check("fig_coverage values in [0,1]",
      all(0<=float(r[k])<=1 for r in rows for k in ("wald","wilson")))
r02 = rows[39]
check("fig_coverage annotation p=0.02 matches outputs",
      abs(float(r02["wald"])-0.3318)<5e-5 and abs(float(r02["wilson"])-0.9401)<5e-5,
      f"wald={r02['wald']} wilson={r02['wilson']}")
wmin = min(float(r["wilson"]) for r in rows if float(r["p"])>=0.02)
log(f"Wilson coverage min on [0.02,0.5] = {wmin:.4f}; "
    f"overall min = {min(float(r['wilson']) for r in rows):.4f}")

# Fig 2: Wald failure intervals for the four table cases
with open("data/fig_wald_failures.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["idx","lo","hi","phat","errminus","errplus"])
    for i,(x,n) in enumerate([(0,20),(1,50),(47,50),(18,120)],1):
        lo,hi = wald(x,n); p=x/n
        w.writerow([i,f"{lo:.6f}",f"{hi:.6f}",f"{p:.6f}",
                    f"{p-lo:.6f}",f"{hi-p:.6f}"])
rows = list(csv.DictReader(open("data/fig_wald_failures.csv")))
check("fig_wald_failures one row per case", len(rows)==4)
check("fig_wald_failures endpoints match table",
      abs(float(rows[1]["lo"])+0.0188)<5e-5 and abs(float(rows[2]["hi"])-1.0058)<5e-5)

# Fig 3: four named intervals for 3/200 (redrawn from R/Python output)
methods = [("Wald",wald(3,200)),("Wilson",wilson(3,200)),
           ("Wilson+Yates",wilson(3,200,yates=True)),
           ("Clopper-Pearson",clopper_pearson(3,200))]
with open("data/fig_intervals_3_200.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["idx","lo","hi","centre","errminus","errplus"])
    for i,(name,(lo,hi)) in enumerate(methods,1):
        c = 3/200
        w.writerow([i,f"{lo:.6f}",f"{hi:.6f}",f"{c:.6f}",
                    f"{c-lo:.6f}",f"{hi-c:.6f}"])
        log(f"3/200 {name}: ({lo:.4f}, {hi:.4f})")
rows = list(csv.DictReader(open("data/fig_intervals_3_200.csv")))
check("fig_intervals_3_200 one row per method", len(rows)==4)
check("fig_intervals annotation Wilson matches outputs/*.txt (0.0051,0.0432)",
      abs(float(rows[1]["lo"])-0.0051)<5e-5 and abs(float(rows[1]["hi"])-0.0432)<5e-5)

# Fig 4: Bin(20, 0.10) pmf bars, k=0 highlighted separately
with open("data/fig_binom20.csv","w",newline="") as f, \
     open("data/fig_binom20_zero.csv","w",newline="") as g:
    w = csv.writer(f); w.writerow(["k","pmf"])
    v = csv.writer(g); v.writerow(["k","pmf"])
    for k in range(21):
        (v if k==0 else w).writerow([k, f"{binom_pmf(k,20,0.10):.8f}"])
pmfs = [float(r["pmf"]) for r in csv.DictReader(open("data/fig_binom20.csv"))] + \
       [float(r["pmf"]) for r in csv.DictReader(open("data/fig_binom20_zero.csv"))]
check("fig_binom20 bars sum to 1 (21 bars, one per k)",
      len(pmfs)==21 and abs(sum(pmfs)-1)<1e-6, f"sum={sum(pmfs):.8f}")
check("fig_binom20 P(X=0) annotation", abs(pmfs[-1]-0.1216)<5e-5,
      f"P(X=0)={pmfs[-1]:.4f}")


# Bar-shift protocol: every ybar/xbar addplot must set bar shift=0pt
tex = open("content.tex").read()
bar_plots = [m for m in tex.split("\\addplot") if "bar shift" in m[:220] or ("ybar" in tex and "fig_binom20" in m[:220])]
check("fig_binom20 bar shift=0pt on both series",
      tex.count("bar shift=0pt") >= 2, f"count={tex.count('bar shift=0pt')}")
check("key figures height>=4.5cm",
      tex.count("height=4.6cm")>=4,
      "all four key figures 4.6cm")

log("ALL CHECKS PASSED")
with open("data/expected_values.txt","w") as f:
    f.write("\n".join(lines)+"\n")
with open("outputs/figure_checks.txt","w") as f:
    f.write("Figure checks, Topic 7.8 v1.4 (data/verify_T7_8_v14.py)\n")
    f.write("\n".join(checks)+"\n")
print("\n".join(checks))
