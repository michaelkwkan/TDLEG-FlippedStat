#!/usr/bin/env python3
"""Verify every number on Topic 10.4 slides; generate figure CSVs.
Run from topic dir: python3 data/verify_T10_4_v14.py
"""
import csv, pathlib
import numpy as np
from scipy import stats
B = pathlib.Path(__file__).resolve().parent.parent
def load(name, xc, yc):
    rows = list(csv.DictReader(open(B/"data"/name)))
    pairs = [(float(r[xc]), float(r[yc])) for r in rows
             if float(r[xc]) != -99 and float(r[yc]) != -99]
    return np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs]), len(rows)
def ols(x, y):
    n=len(x); xb,yb=x.mean(),y.mean(); sxx=((x-xb)**2).sum()
    b=((x-xb)*(y-yb)).sum()/sxx; a=yb-b*xb; yh=a+b*x; e=y-yh
    sse=(e**2).sum(); sst=((y-yb)**2).sum(); ssr=sst-sse
    s=np.sqrt(sse/(n-2)); se=s/np.sqrt(sxx); tc=stats.t.ppf(.975,n-2)
    d=dict(n=n,xb=xb,yb=yb,sxx=sxx,a=a,b=b,sse=sse,sst=sst,ssr=ssr,s=s,se=se,
           tc=tc,r2=ssr/sst,F=ssr/(sse/(n-2)),df=n-2)
    d["ci"]=(b-tc*se,b+tc*se)
    def at(x0):
        mu=a+b*x0
        sm=s*np.sqrt(1/n+(x0-xb)**2/sxx); sp=s*np.sqrt(1+1/n+(x0-xb)**2/sxx)
        return mu,(mu-tc*sm,mu+tc*sm),(mu-tc*sp,mu+tc*sp)
    d["at"]=at; return d
def close(name, got, want, tol=5e-3):
    assert abs(got-want)<=tol, f"{name}: {got} != {want}"
    return f"{name} = {got:.6g} (slide {want}) OK"
out=[]
x,y,nrows=load("revision_hours_synthetic.csv","hours","score"); m=ols(x,y)
assert nrows==13 and m["n"]==12
for name,got,want in [("a",m["a"],36.44),("b",m["b"],5.368),("R2",m["r2"],0.880),
  ("s",m["s"],3.870),("Sxx",m["sxx"],38),("SE(b)",m["se"],0.628),
  ("SE doubled Sxx/4",2*m["se"],1.256),("t vs 0",m["b"]/m["se"],8.55),
  ("t vs 4",(m["b"]-4)/m["se"],2.18),("p vs 4",2*stats.t.sf(abs((m["b"]-4)/m["se"]),10),0.054),
  ("tcrit10",m["tc"],2.228),("margin",m["tc"]*m["se"],1.399),
  ("CI lo",m["ci"][0],3.97),("CI hi",m["ci"][1],6.77),
  ("rel margin %",100*m["tc"]*m["se"]/m["b"],26),
  ("SSR",m["ssr"],1095.16),("SSE",m["sse"],149.76),("SST",m["sst"],1244.92),
  ("MSE",m["sse"]/10,14.98),("F",m["F"],73.13),("t^2",(m["b"]/m["se"])**2,73.13),
  ("b per minute",m["b"]/60,0.0895),("SE per minute",m["se"]/60,0.0105)]:
    out.append(close(name,got,want,0.06 if "rel" in name else 5e-3))
assert 2*stats.t.sf(m["b"]/m["se"],10) < 1e-5
for x0,mu,ci,pi in [(6,68.65,(64.91,72.40),(59.25,78.05)),
                    (4,57.92,(55.43,60.41),(48.94,66.89))]:
    gmu,gci,gpi=m["at"](x0)
    out.append(close(f"mu x0={x0}",gmu,mu)); out.append(close(f"CIlo x0={x0}",gci[0],ci[0]))
    out.append(close(f"CIhi x0={x0}",gci[1],ci[1])); out.append(close(f"PIlo x0={x0}",gpi[0],pi[0]))
    out.append(close(f"PIhi x0={x0}",gpi[1],pi[1]))
    assert gpi[1]-gpi[0] > gci[1]-gci[0]
out.append(close("PI hi x0=10 (extrapolation)",m["at"](10)[2][1],102.4,0.05))
# adapted worked example arithmetic (credits slide attribution)
out.append(close("adapted CI lo",-0.0431-2.01*0.0108,-0.0648,5e-4))
out.append(close("adapted CI hi",-0.0431+2.01*0.0108,-0.0214,5e-4))
# fertiliser transfer example
fx,fy,_=load("fertiliser_synthetic.csv","dose_kg_ha","yield_t_ha"); f=ols(fx,fy)
for name,got,want in [("fert b",f["b"],0.0474),("fert SE",f["se"],0.00184),
  ("fert t",f["b"]/f["se"],25.7),("fert CI lo",f["ci"][0],0.0429),("fert CI hi",f["ci"][1],0.0519)]:
    out.append(close(name,got,want,0.05 if name=="fert t" else 5e-4))
# cafe exercise (separate data from worked example)
cx,cy,_=load("cafe_synthetic.csv","staff","drinks_per_hour"); c=ols(cx,cy)
for name,got,want in [("cafe b",c["b"],1.474),("cafe s",c["s"],0.433),("cafe Sxx",c["sxx"],42),
  ("cafe SE",c["se"],0.067),("cafe t vs 1",(c["b"]-1)/c["se"],7.09),
  ("cafe CI lo",c["ci"][0],1.310),("cafe CI hi",c["ci"][1],1.637)]:
    out.append(close(name,got,want,0.01))
mu,ci,pi=c["at"](6)
for name,got,want in [("cafe mu6",mu,10.96),("cafe CIlo6",ci[0],10.58),("cafe CIhi6",ci[1],11.35),
  ("cafe PIlo6",pi[0],9.83),("cafe PIhi6",pi[1],12.09)]:
    out.append(close(name,got,want,0.01))
# ferry method-transfer answer (self-study only)
tx,ty,_=load("transfer_ferry_synthetic.csv","queue_people","wait_minutes"); t=ols(tx,ty)
mu,ci,pi=t["at"](20)
out.append(f"transfer: n={t['n']} a={t['a']:.4f} b={t['b']:.4f} SE={t['se']:.4f} "
           f"t0={t['b']/t['se']:.2f} df={t['df']} CI=({t['ci'][0]:.4f},{t['ci'][1]:.4f}) "
           f"mu20={mu:.4f} CI20=({ci[0]:.2f},{ci[1]:.2f}) PI20=({pi[0]:.2f},{pi[1]:.2f})")
# ---- figure CSVs (plotted with addplot table; never hand-typed) ----
xs=np.arange(1,7.01,0.25)
with open(B/"data/fig_bands.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["x","fit","ci_lo","ci_hi","pi_lo","pi_hi"])
    for x0 in xs:
        mu,ci,pi=m["at"](x0); w.writerow([f"{x0:.2f}",f"{mu:.4f}",f"{ci[0]:.4f}",f"{ci[1]:.4f}",f"{pi[0]:.4f}",f"{pi[1]:.4f}"])
with open(B/"data/fig_points.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["x","y"])
    for xi,yi in zip(x,y): w.writerow([f"{xi:.0f}",f"{yi:.0f}"])
with open(B/"data/fig_slope_ci.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["b","y","err"])
    w.writerow([f"{m['b']:.4f}",1,f"{m['tc']*m['se']:.4f}"])
with open(B/"data/fig_slope_claims.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["claim","y"]); w.writerow([0,1]); w.writerow([4,1])
with open(B/"data/fig_anova.csv","w",newline="") as fh:
    w=csv.writer(fh); w.writerow(["cat","ss"])
    for i,v in enumerate([m["ssr"],m["sse"],m["sst"]],1): w.writerow([i,f"{v:.2f}"])
# figure checks
pts=list(csv.DictReader(open(B/"data/fig_points.csv")))
assert len(pts)==12 and all(float(p["x"])==xi and float(p["y"])==yi for p,xi,yi in zip(pts,x,y))
bands=list(csv.DictReader(open(B/"data/fig_bands.csv")))
r6=[r for r in bands if float(r["x"])==6][0]
assert abs(float(r6["ci_lo"])-64.9089)<1e-3 and abs(float(r6["pi_hi"])-78.0541)<1e-3
assert all(float(r["pi_hi"])-float(r["pi_lo"]) > float(r["ci_hi"])-float(r["ci_lo"]) for r in bands)
bars=[float(r["ss"]) for r in csv.DictReader(open(B/"data/fig_anova.csv"))]
assert abs(bars[0]+bars[1]-bars[2])<0.02, bars
out.append("FIGURE CHECKS: points match shipped data (12); band endpoints at x=6 match outputs; "
           "PI wider than CI at every plotted x; ANOVA bars SSR+SSE=SST; slope-CI error = t*SE. PASS")
(B/"data/T10_4_v14_expected_values.txt").write_text("\n".join(out)+"\n")
print("\n".join(out)); print("ALL CHECKS PASS")
