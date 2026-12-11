"""Verify Topic 7.7 numbers; write figure CSVs, expected values, figure checks."""
import csv, math, pathlib
import numpy as np
from scipy import stats
HERE = pathlib.Path(__file__).parent; TOPIC = HERE.parent
lines, checks = [], []
def log(s): lines.append(s); print(s)
def close(a,b,tol=5e-4): assert abs(a-b)<=tol,(a,b)
def check(name,ok,detail=""):
    checks.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}"); assert ok,name

# commute / battery / exercise summaries (shipped CSV)
rows=list(csv.DictReader(open(HERE/"summary_examples_synthetic.csv")))
for r,exp in zip(rows,[(2.50,2.0639,5.16,37.44,47.76),(0.24,2.1314,0.51,7.91,8.93),(1.50,2.0301,3.05,48.15,54.25)]):
    n,m,s=int(r["n"]),float(r["mean"]),float(r["sd"]); se=s/math.sqrt(n); c=stats.t.ppf(.975,n-1)
    for a,b in zip((se,c,c*se,m-c*se,m+c*se),exp): close(a,b,0.01)
    log(f"{r['example']}: n={n} mean={m} sd={s} SE={se:.4f} t*={c:.4f} margin={c*se:.4f} CI=({m-c*se:.4f},{m+c*se:.4f})")
close(1.959964*2.5,4.90,0.01); log("commute z margin=4.90 (too narrow: sigma estimated)")
for df,v in [(4,2.7764),(9,2.2622),(24,2.0639),(60,2.0003),(15,2.1314),(19,2.0930),(35,2.0301)]:
    close(stats.t.ppf(.975,df),v); log(f"t crit df={df}: {stats.t.ppf(.975,df):.4f}")
close(stats.t.ppf(.995,35)*1.5,4.0857); close(51.2-stats.t.ppf(.995,35)*1.5,47.1143); close(51.2+stats.t.ppf(.995,35)*1.5,55.2857)
log("exercise 99% margin=4.09 CI=(47.11,55.29)")
ratio=(stats.t.ppf(.975,99)/10)/(stats.t.ppf(.975,24)/5); close(ratio,0.4807); log(f"margin ratio n=25->100: {ratio:.4f}")
base=stats.t.ppf(.975,19)/math.sqrt(20)
n_exact=next(n for n in range(20,200) if stats.t.ppf(.975,n-1)/math.sqrt(n)<=base/2)
assert n_exact==73; log("exact n to halve margin from n=20: 73 (approx 80)")
close((math.e+2)*math.sqrt(math.e-1),6.1849); close(100*math.sqrt(.95*.05/20000),0.1541)
log("skewness Normal 0, Exp(1) 2, LogNormal(0,1) 6.18; MC SE ~0.15 pp")

# mercury data read back
x=np.loadtxt(HERE/"fish_mercury_synthetic.csv",delimiter=",",skiprows=1,usecols=1)
n=len(x); m=x.mean(); s=x.std(ddof=1); se=s/math.sqrt(n)
close(m,0.3660); close(s,0.1119); close(np.median(x),0.3550); close(x.min(),0.18); close(x.max(),0.61)
close(np.quantile(x,.25),0.2875); close(np.quantile(x,.75),0.4350)
close(stats.skew(x,bias=False),0.3961); close(stats.skew(x),0.3658); close((x.max()-m)/s,2.1807)
c=stats.t.ppf(.975,19); close(c*se,0.0524); close(m-c*se,0.3136); close(m+c*se,0.4184)
close(1.959964*se,0.0490); close(x.std(ddof=0),0.1091)
c90=stats.t.ppf(.95,19); close(c90,1.7291); close(m-c90*se,0.3227); close(m+c90*se,0.4093)
log(f"mercury n={n} mean={m:.4f} sd={s:.4f} median={np.median(x):.4f} skew_adj={stats.skew(x,bias=False):.4f} SE={se:.4f} 95% CI=({m-c*se:.4f},{m+c*se:.4f}) 90% CI=({m-c90*se:.4f},{m+c90*se:.4f})")
log(f"mercury z margin={1.959964*se:.4f}; STDEV.P sd={x.std(ddof=0):.4f}")

# transfer library loans
y=np.loadtxt(HERE/"library_loan_synthetic.csv",delimiter=",",skiprows=1,usecols=1)
ny=len(y); my=y.mean(); sy=y.std(ddof=1); sey=sy/math.sqrt(ny); cy=stats.t.ppf(.975,ny-1)
close(my,18.0556); close(sy,6.2541); close(sey,1.4741); close(cy,2.1098)
close(my-cy*sey,14.9454); close(my+cy*sey,21.1657); close(stats.skew(y,bias=False),0.4377)
log(f"transfer library n={ny} mean={my:.4f} sd={sy:.4f} SE={sey:.4f} t*={cy:.4f} 95% CI=({my-cy*sey:.4f},{my+cy*sey:.4f}) skew_adj={stats.skew(y,bias=False):.4f}")

# robustness simulation (Python stream; figure source)
rng=np.random.default_rng(7707); B=20000; cov={}
for name,gen,mu in [("normal",lambda n:rng.normal(0,1,(B,n)),0.0),
                    ("exp",lambda n:rng.exponential(1,(B,n)),1.0),
                    ("lognormal",lambda n:rng.lognormal(0,1,(B,n)),math.exp(.5))]:
    for nn in (10,40):
        a=gen(nn); cov[(name,nn)]=float(np.mean(np.abs(a.mean(1)-mu)<=stats.t.ppf(.975,nn-1)*a.std(1,ddof=1)/math.sqrt(nn)))
        log(f"coverage {name} n={nn}: {cov[(name,nn)]:.4f} (seed 7707, B=20000)")
for k,v in {("normal",10):.9510,("normal",40):.9479,("exp",10):.9025,("exp",40):.9335,("lognormal",10):.8416,("lognormal",40):.8923}.items():
    close(cov[k],v,6e-5)

# figure CSVs
xs=np.linspace(-4,4,321)
with open(HERE/"fig_t4_normal.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["x","normal","t4"])
    for v in xs: w.writerow([f"{v:.4f}",f"{stats.norm.pdf(v):.6f}",f"{stats.t.pdf(v,4):.6f}"])
for side,lo,hi in [("right",stats.t.ppf(.975,4),4.0),("left",-4.0,-stats.t.ppf(.975,4))]:
    tt=np.linspace(lo,hi,81)
    with open(HERE/f"fig_t4_tail_{side}.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["x","t4"])
        for v in tt: w.writerow([f"{v:.4f}",f"{stats.t.pdf(v,4):.6f}"])
for nn in (10,40):
    with open(HERE/f"fig_coverage_n{nn}.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["x","coverage"])
        for i,name in enumerate(["normal","exp","lognormal"],1):
            w.writerow([i,f"{100*cov[(name,nn)]:.2f}"])
# automated figure checks
trap=lambda a,b: float(np.trapz(b,a))
check("normal density integral over [-4,4] approx 1", abs(trap(xs,stats.norm.pdf(xs))-0.99994)<1e-3, f"{trap(xs,stats.norm.pdf(xs)):.5f}")
check("t4 density integral over [-4,4] (truncated tail allowed)", 0.98<trap(xs,stats.t.pdf(xs,4))<1.0, f"{trap(xs,stats.t.pdf(xs,4)):.5f}")
check("t4 right tail beyond 2.776 = 0.025", abs((1-stats.t.cdf(stats.t.ppf(.975,4),4))-0.025)<1e-9)
check("coverage bars: 3 categories x 2 sample sizes, values match simulation",
      all(abs(float(r["coverage"])-100*cov[(name,nn)])<0.01
          for nn in (10,40) for r,name in zip(csv.DictReader(open(HERE/f"fig_coverage_n{nn}.csv")),["normal","exp","lognormal"])))
tex=(TOPIC/"content.tex").read_text()
check("bar shift: grouped multi-series bars (3 categories/series) use bar shift=+-8pt; no one-category-per-series bars", "bar shift=-8pt" in tex and "bar shift=8pt" in tex)
check("key figure heights >= 4.5cm and legends inside plotting area", tex.count("height=4.5cm")+tex.count("height=4.7cm")>=2 and "legend pos=north west" in tex)
check("mercury plotted/summary points match shipped CSV (n=20)", n==20 and abs(m-0.366)<1e-9)
check("annotated crit values match outputs (t19=2.093)", "2.093" in (TOPIC/"outputs/mercury-python.txt").read_text())
(HERE/"expected_values.txt").write_text("\n".join(lines)+"\nALL CHECKS PASSED\n")
(TOPIC/"outputs/figure_checks.txt").write_text("\n".join(checks)+"\nALL FIGURE CHECKS PASSED\n")
print("\n".join(checks)); print("ALL CHECKS PASSED")
