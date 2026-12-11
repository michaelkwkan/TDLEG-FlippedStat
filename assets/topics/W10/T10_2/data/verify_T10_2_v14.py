"""Topic 10.2 v1.4 verification: generates every dataset, figure CSV and
expected value used on the slides, and asserts every slide number.
Run from the topic folder: python3 data/verify_T10_2_v14.py
Environment actually used: Python 3.12.3, numpy 1.26.4, pandas 2.1.4,
scipy 1.11.4 (statsmodels not installed and not used). R 4.3.3 code is
run separately with Rscript; its outputs are in outputs/*.txt.
"""
import csv, math, os
import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
def out_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)
    print("wrote data/" + name, len(rows), "rows")

checks = []
def chk(name, cond):
    checks.append((name, bool(cond))); assert cond, name
def close(a, b, tol=5e-3): return abs(a - b) <= tol

# ---- main synthetic study data (kept from v1.2, numbers preserved) ----
x = np.arange(1, 13, dtype=float)
y = np.array([49,39,54,52,51,69,60,70,77,67,82,80], dtype=float)
out_csv("study_synthetic.csv", ["student_id","study_hours","quiz_marks"],
        [[i+1, int(x[i]), int(y[i])] for i in range(12)])
n = len(x); xbar, ybar = x.mean(), y.mean()
Sxx = ((x-xbar)**2).sum(); Sxy = ((x-xbar)*(y-ybar)).sum(); Syy = ((y-ybar)**2).sum()
b = Sxy/Sxx; a = ybar - b*xbar
fit = a + b*x; resid = y - fit; SSE = (resid**2).sum()
eyeball_SSE = ((y-(35+4*x))**2).sum(); mean_SSE = Syy
r = Sxy/math.sqrt(Sxx*Syy); sx = x.std(ddof=1); sy = y.std(ddof=1)
chk("n=12, xbar=6.5, ybar=62.5", n==12 and xbar==6.5 and ybar==62.5)
chk("Sxx=143, Sxy=496", Sxx==143 and Sxy==496)
chk("b=3.47 (496/143)", close(b, 496/143, 1e-12) and round(b,2)==3.47)
chk("a=39.95", round(a,2)==39.95)
chk("SSE=350.61", round(SSE,2)==350.61)
chk("eyeball SSE=418", eyeball_SSE==418)
chk("mean-only SSE=2071", mean_SSE==2071)
chk("r=0.911, sx=3.61, sy=13.72", round(r,3)==0.911 and round(sx,2)==3.61 and round(sy,2)==13.72)
chk("b = r*sy/sx", close(b, r*sy/sx, 1e-12))
chk("sum resid=0, sum x*resid=0", abs(resid.sum())<1e-9 and abs((x*resid).sum())<1e-9)
chk("line through (xbar,ybar)", close(a+b*xbar, ybar, 1e-12))
lr = stats.linregress(x, y)
chk("scipy linregress slope/intercept/r agree", close(lr.slope,b,1e-12) and close(lr.intercept,a,1e-12) and close(lr.rvalue,r,1e-12))
chk("numpy polyfit order is slope,intercept", np.allclose(np.polyfit(x,y,1), [b,a]))
chk("numpy std ddof=0 differs from pandas/scipy ddof=1", not close(x.std(ddof=0), sx, 1e-9) and close(pd.Series(x).std(), sx, 1e-12))

# ---- units (10.2.2) ----
b_min = b/60; b_prop = b/100
chk("slope per minute 0.05781", round(b_min,5)==0.05781)
chk("slope proportion/hour 0.03469 = 3.47 pp", round(b_prop,5)==0.03469)
chk("refit on minutes gives b/60, same intercept",
    close(stats.linregress(x*60,y).slope, b_min, 1e-12) and close(stats.linregress(x*60,y).intercept, a, 1e-9))
chk("refit on proportion gives b/100, r unchanged",
    close(stats.linregress(x,y/100).slope, b_prop, 1e-12) and close(stats.linregress(x,y/100).rvalue, r, 1e-12))

# ---- intercept / centring (10.2.3) ----
chk("centred at 5: 57.30", round(a+b*5,2)==57.30)
chk("centred at xbar: 62.50=ybar", round(a+b*xbar,2)==62.50)
chk("refit centred at 5: intercept a+5b, slope b",
    close(stats.linregress(x-5,y).intercept, a+b*5, 1e-9) and close(stats.linregress(x-5,y).slope, b, 1e-12))

# ---- extrapolation (10.2.4) ----
chk("predict x=20: 109.33 > 100 ceiling", round(a+b*20,2)==109.33 and a+b*20>100)
chk("predict x=12 inside range", round(a+b*12,2)==81.58)
dose = np.array([0,1,2,4,8,16],float); height = np.array([10,18,24,30,34,36],float)
out_csv("dose_response_synthetic.csv", ["dose_units","mean_height"], [[int(d),int(h)] for d,h in zip(dose,height)])
gains = np.diff(height[1:])
chk("dose doubling gains 6,6,4,2", list(gains)==[6,6,4,2])
logfit = stats.linregress(np.log1p(dose), height)
chk("log1p dose fit slope positive", logfit.slope>0)

# ---- Elmhurst summaries (IMS2-adapted; credited on Credits slide) ----
exbar, esx, eybar, esy, er = 102, 63.2, 19.9, 5.46, -0.499
eb = er*esy/esx; ea = eybar - eb*exbar
chk("Elmhurst b=-0.0431", round(eb,4)==-0.0431)
chk("Elmhurst a=24.3", round(ea,1)==24.3)
chk("Elmhurst predict income 1000: -18.8 (rounded line)", round(24.3-0.0431*1000,1)==-18.8)
chk("Elmhurst predict at xbar = ybar", close(ea+eb*exbar, eybar, 1e-12))
out_csv("slide_summaries.csv", ["example","n","xbar","sx","ybar","sy","r","a","b"],
        [["study_synthetic",12,xbar,round(sx,4),ybar,round(sy,4),round(r,4),round(a,4),round(b,4)],
         ["elmhurst_ims2_summaries","",exbar,esx,eybar,esy,er,round(ea,4),round(eb,4)]])

# ---- exercises (separate data) ----
ex = np.array([0,1,2,3,4],float); ey = np.array([3,5,6,9,11],float)
out_csv("exercise_synthetic.csv", ["x","y"], [[int(u),int(v)] for u,v in zip(ex,ey)])
efit = stats.linregress(ex,ey); eSSE = ((ey-(efit.intercept+efit.slope*ex))**2).sum()
chk("exercise b=2.0 a=2.8 SSE=0.8", close(efit.slope,2,1e-12) and close(efit.intercept,2.8,1e-12) and close(eSSE,0.8,1e-12))
chk("exercise predict x=10: 22.8 (extrapolation)", close(efit.intercept+efit.slope*10,22.8,1e-12))
chk("2 kg/week = 0.286 kg/day = 2000 g/week", round(2/7,3)==0.286)
chk("0.000004/HK$ = 4 pp per HK$10000", close(0.000004*10000*100,4,1e-12))

# ---- method-transfer dataset (new data, HK cycling) ----
tx = np.array([2,3,3,4,5,5,6,6,7,8,8,9,10,11],float)      # training h/week
ty = np.array([38,36,37,34,33,35,31,32,30,29,28,27,26,24],float)  # 10 km time, min
out_csv("cycling_transfer_synthetic.csv", ["rider_id","training_hours","time_10km_min"],
        [[i+1,int(tx[i]),int(ty[i])] for i in range(len(tx))])
tfit = stats.linregress(tx,ty); tSSE = ((ty-(tfit.intercept+tfit.slope*tx))**2).sum()
chk("transfer n=14, slope negative", len(tx)==14 and tfit.slope<0)
chk("transfer slope per minute = slope/60", close(tfit.slope/60, stats.linregress(tx*60,ty).slope, 1e-12))

# ---- figure CSVs (every plotted value from this script) ----
out_csv("fig_study_points.csv", ["x","y"], [[int(u),int(v)] for u,v in zip(x,y)])
seg = []
for u,v,f in zip(x,y,fit): seg += [[u,round(v,4)],[u,round(f,4)],["nan","nan"]]
out_csv("fig_residual_segments.csv", ["x","y"], seg)
grid = np.linspace(1,12,23)
out_csv("fig_lines.csv", ["x","ls","eyeball"], [[round(u,3),round(a+b*u,4),round(35+4*u,4)] for u in grid])
bs = np.linspace(1.5,5.5,81)
sse_b = [((y-(ybar-bb*xbar)-bb*x)**2).sum() for bb in bs]
out_csv("fig_sse_curve.csv", ["b","sse"], [[round(u,4),round(s,3)] for u,s in zip(bs,sse_b)])
chk("SSE(b) minimised at b=3.47 with SSE=350.61",
    close(bs[int(np.argmin(sse_b))], b, 0.06) and close(min(sse_b), SSE, 1.0))
egrid = np.linspace(0,200,21)
out_csv("fig_elmhurst_line.csv", ["income_k","aid_k"], [[round(u,2),round(ea+eb*u,4)] for u in egrid])
out_csv("fig_units_points.csv", ["minutes","y"], [[int(u*60),int(v)] for u,v in zip(x,y)])
mgrid = np.linspace(60,720,23)
out_csv("fig_units_line.csv", ["minutes","y"], [[round(u,1),round(a+b_min*u,4)] for u in mgrid])
chk("units line endpoints match study line", close(a+b_min*720, a+b*12, 1e-9))
out_csv("fig_centre_marks.csv", ["x","yhat"], [[0,round(a,4)],[5,round(a+b*5,4)],[6.5,round(a+b*xbar,4)]])
xgrid = np.linspace(0,20,41)
out_csv("fig_extrap_line.csv", ["x","inside","outside"],
        [[round(u,2), round(a+b*u,4) if u<=12 else "nan", round(a+b*u,4) if u>=12 else "nan"] for u in xgrid])
out_csv("fig_extrap_point.csv", ["x","y"], [[20, round(a+b*20,4)]])
out_csv("fig_ceiling.csv", ["x","y"], [[0,100],[21,100]])
out_csv("fig_dose_points.csv", ["dose","height"], [[int(d),int(h)] for d,h in zip(dose,height)])
dgrid = np.linspace(0,16,33)
out_csv("fig_dose_logfit.csv", ["dose","height"],
        [[round(u,3), round(logfit.intercept+logfit.slope*np.log1p(u),4)] for u in dgrid])
out_csv("fig_sse_min.csv", ["b","sse"], [[round(b,4), round(SSE,2)]])
out_csv("fig_elmhurst_mean.csv", ["income_k","aid_k"], [[exbar, eybar]])
out_csv("fig_transfer_points.csv", ["x","y"], [[int(u),int(v)] for u,v in zip(tx,ty)])
tgrid = np.linspace(2,11,19)
out_csv("fig_transfer_line.csv", ["x","y"], [[round(u,3),round(tfit.intercept+tfit.slope*u,4)] for u in tgrid])

# figure checks: plotted points match shipped data; annotations match outputs
pts = pd.read_csv(os.path.join(HERE,"fig_study_points.csv"))
chk("fig points = study data (12, one per student)", len(pts)==12 and (pts.x.values==x).all() and (pts.y.values==y).all())
lines = pd.read_csv(os.path.join(HERE,"fig_lines.csv"))
chk("fig LS line at x=12 matches a+12b", close(lines.ls.iloc[-1], a+b*12, 1e-3))
chk("fig eyeball line at x=12 is 83", close(lines.eyeball.iloc[-1], 83, 1e-9))
cm = pd.read_csv(os.path.join(HERE,"fig_centre_marks.csv"))
chk("fig centre marks 39.95/57.30/62.50", [round(v,2) for v in cm.yhat]==[39.95,57.30,62.50])
ep = pd.read_csv(os.path.join(HERE,"fig_extrap_point.csv"))
chk("fig extrapolation point (20,109.33)", ep.x[0]==20 and round(ep.y[0],2)==109.33)
dp = pd.read_csv(os.path.join(HERE,"fig_dose_points.csv"))
chk("fig dose points = dose data", (dp.dose.values==dose).all() and (dp.height.values==height).all())
tp = pd.read_csv(os.path.join(HERE,"fig_transfer_points.csv"))
chk("fig transfer points = transfer data (14)", len(tp)==14 and (tp.x.values==tx).all() and (tp.y.values==ty).all())

exp = f"""Topic 10.2 v1.4 expected values (generated by data/verify_T10_2_v14.py)
study: n={n} xbar={xbar} ybar={ybar} Sxx={Sxx:.0f} Sxy={Sxy:.0f} Syy={Syy:.0f}
a={a:.5f} b={b:.5f} SSE={SSE:.2f} eyeball_SSE={eyeball_SSE:.0f} mean_SSE={mean_SSE:.0f}
r={r:.4f} sx={sx:.4f} sy={sy:.4f} x_range=[{x.min():.0f},{x.max():.0f}]
b_per_minute={b_min:.5f} b_proportion_per_hour={b_prop:.5f}
centred_at_5={a+b*5:.4f} centred_at_xbar={a+b*xbar:.4f} predict_12={a+b*12:.4f} predict_20={a+b*20:.4f}
elmhurst: a={ea:.4f} b={eb:.5f} predict_1000_rounded_line=-18.8
dose gains per doubling from dose 1: 6, 6, 4, 2; log1p fit a={logfit.intercept:.4f} b={logfit.slope:.4f}
exercise: a={efit.intercept:.4f} b={efit.slope:.4f} SSE={eSSE:.4f} predict_10=22.8
transfer: n={len(tx)} a={tfit.intercept:.4f} b={tfit.slope:.5f} r={tfit.rvalue:.4f} SSE={tSSE:.2f} b_per_minute={tfit.slope/60:.5f}
checks: {sum(v for _,v in checks)}/{len(checks)} PASS
"""
open(os.path.join(HERE,"T10_2_v14_expected_values.txt"),"w").write(exp)
os.makedirs(os.path.join(TOPIC,"outputs"), exist_ok=True)
with open(os.path.join(TOPIC,"outputs","figure_checks.txt"),"w") as f:
    for name,ok in checks: f.write(("PASS " if ok else "FAIL ")+name+"\n")
    f.write(f"{sum(v for _,v in checks)}/{len(checks)} checks PASS\n")
print(exp)
