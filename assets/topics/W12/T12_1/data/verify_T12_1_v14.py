"""Verify every number in Topic 12.1 v1.4 and generate shipped/figure CSVs.
All data are original synthetic teaching data. Complexity simulation seed 121.
Run from topic dir: python3 data/verify_T12_1_v14.py
"""
import csv, math, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
lines = []
def log(s=""): lines.append(str(s)); print(s)
def close(a, b, tol=5e-4): assert abs(float(a)-float(b)) <= tol, (a, b)
def write_csv(name, header, rows):
    with open(HERE/name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

log("Topic 12.1 v1.4 expected values (original synthetic data)")

# --- 12.1.1 shuttle errors: 6 rows shipped, row 6 is -99 missing, valid n=5
A = np.array([0.,0,0,0,6]); B = np.array([2.,2,2,2,2])
write_csv("shuttle_errors_synthetic.csv", ["journey","err_a_min","err_b_min"],
          [[i+1, int(A[i]), int(B[i])] for i in range(5)] + [[6,-99,-99]])
for nm, e in [("A",A),("B",B)]:
    log(f"loss model {nm}: MSE={np.mean(e**2):.4f} RMSE={np.sqrt(np.mean(e**2)):.4f} "
        f"MAE={np.mean(np.abs(e)):.4f} n-1-divisor root={np.sqrt(np.sum(e**2)/4):.4f} "
        f"sd_ddof0={e.std(ddof=0):.4f} sd_ddof1={e.std(ddof=1):.4f}")
close(np.mean(A**2),7.2); close(np.sqrt(np.mean(A**2)),2.6833); close(np.mean(np.abs(A)),1.2)
close(np.mean(B**2),4.0); close(np.sqrt(np.mean(B**2)),2.0); close(np.mean(np.abs(B)),2.0)
close(np.sqrt(np.sum(A**2)/4),3.0); close(A.std(ddof=0),2.4); close(A.std(ddof=1),2.6833)
assert np.sqrt(np.mean(A**2)) >= np.mean(np.abs(A))  # RMSE >= MAE check
# Huber (delta=2) mean for A,B: 0.5e^2 if |e|<=2 else 2(|e|-1)
def huber(e,d=2.0): return np.where(np.abs(e)<=d, 0.5*e**2, d*(np.abs(e)-0.5*d))
log(f"Huber delta=2 mean: A={np.mean(huber(A)):.4f} B={np.mean(huber(B)):.4f}")
close(np.mean(huber(A)),2.0); close(np.mean(huber(B)),2.0)
# 6 vs three 2s pricing
close(36, 3*4+24); log("one 6-min miss squared=36 vs three 2-min misses squared sum=12; absolute 6 vs 6")

# loss-curve figure data: e in [-4,4]
es = np.linspace(-4,4,81)
write_csv("fig_loss_curves.csv", ["e","squared","absolute","huber"],
          [[f"{e:.2f}", f"{e**2:.4f}", f"{abs(e):.4f}", f"{float(huber(np.array([e]))[0]):.4f}"] for e in es])
# check plotted points match formulas at e=4: 16, 4, huber 6
close(4**2,16); close(float(huber(np.array([4.]))[0]),6.0)
log("fig_loss_curves: 81 points e=-4..4; at e=4 squared=16 absolute=4 huber(delta=2)=6")
# loss bar figure data (one category per series point, bar shift=0pt in TeX)
write_csv("fig_loss_rmse.csv", ["x","value"], [[1,f"{np.sqrt(np.mean(A**2)):.4f}"],[3,"2.0000"]])
write_csv("fig_loss_mae.csv", ["x","value"], [[2,"1.2000"],[4,"2.0000"]])
log("fig_loss bars: A RMSE 2.6833 MAE 1.2000; B RMSE 2.0000 MAE 2.0000 (match outputs)")

# --- two-point Y in {0,10}, P(Y=10)=0.3
def esq(c): return 0.7*c**2 + 0.3*(10-c)**2
def eabs(c): return 0.7*abs(c) + 0.3*abs(10-c)
close(esq(3),21.0); close(esq(0),30.0); close(eabs(0),3.0); close(eabs(3),4.2)
close(0.3*100-9,21.0)
log("two-point Y: mean=3 median=0 Var=21; E sq c=3:21.0 c=0:30.0; E abs c=0:3.0 c=3:4.2")

# --- 12.1.2 complexity simulation, seed 121, x~U(-2,2), y=1+2x-0.5x^2+N(0,1)
rng = np.random.default_rng(121); n = 60
x = rng.uniform(-2,2,n); y = 1+2*x-0.5*x**2+rng.normal(0,1,n)
xt = rng.uniform(-2,2,2000); yt = 1+2*xt-0.5*xt**2+rng.normal(0,1,2000)
write_csv("complexity_train_synthetic.csv", ["x","y"],
          [[f"{a:.6f}", f"{b:.6f}"] for a,b in zip(x,y)])
write_csv("complexity_test_synthetic.csv", ["x","y"],
          [[f"{a:.6f}", f"{b:.6f}"] for a,b in zip(xt,yt)])
expected = {0:(2.5231,2.6198),1:(1.1791,1.1987),2:(1.0343,1.0127),3:(1.0039,1.0315),
            5:(1.0038,1.0320),8:(0.9721,1.0774),12:(0.9660,1.1283),20:(0.7573,3.2541)}
fig_rows = []
for d,(etr,ete) in expected.items():
    c = np.polyfit(x,y,d)
    tr = float(np.sqrt(np.mean((y-np.polyval(c,x))**2)))
    te = float(np.sqrt(np.mean((yt-np.polyval(c,xt))**2)))
    close(tr,etr,2e-3); close(te,ete,2e-3)
    # R summary sigma analogue: sqrt(SSE/(n-(d+1)))
    sigma = float(np.sqrt(np.sum((y-np.polyval(c,x))**2)/(n-(d+1))))
    log(f"degree {d:2d}: train RMSE={tr:.4f} test RMSE={te:.4f} sigma_n-p={sigma:.4f} optimism={te-tr:.4f}")
    fig_rows.append([d, f"{tr:.4f}", f"{te:.4f}"])
write_csv("fig_complexity.csv", ["degree","train_rmse","test_rmse"], fig_rows)
write_csv("fig_noise_floor.csv", ["degree","rmse"], [[0,"1.0000"],[20,"1.0000"]])
log("fig_complexity points match asserted train/test RMSE; noise floor SD=1.0; best test at degree 2")

# --- 12.1.3 umbrella joint model: P(R=1)=.5, U|R .9/.1, W|R .8/.2, U indep W given R
rows = []
for r in (0,1):
    for u in (0,1):
        for w in (0,1):
            p = 0.5*(0.9 if (r==1)==(u==1) else 0.1)*(0.8 if (r==1)==(w==1) else 0.2) \
                if True else 0
            # explicit: P(U=u|R=r), P(W=w|R=r)
            pu = (0.9 if u==1 else 0.1) if r==1 else (0.1 if u==1 else 0.9)
            pw = (0.8 if w==1 else 0.2) if r==1 else (0.2 if w==1 else 0.8)
            rows.append([r,u,w,round(0.5*pu*pw,4)])
write_csv("umbrella_model_synthetic.csv", ["rain","umbrella","wet","prob"], rows)
probs = np.array([r[3] for r in rows]); close(probs.sum(),1.0,1e-9)
def cond(u):
    num = sum(p for r,uu,w,p in rows if uu==u and w==1)
    den = sum(p for r,uu,w,p in rows if uu==u)
    return num/den
close(cond(1),0.74); close(cond(0),0.26); close(cond(1)-cond(0),0.48)
pw1 = sum(p for r,u,w,p in rows if w==1); close(pw1,0.50)
log(f"umbrella: probs sum={probs.sum():.4f} P(W=1|U=1)={cond(1):.4f} P(W=1|U=0)={cond(0):.4f} "
    f"predictive contrast=0.4800 P(W=1)=P(W=1|do(U=1))={pw1:.4f} causal contrast=0.0000")
write_csv("fig_umbrella.csv", ["x","value"], [[1,"0.7400"],[2,"0.2600"],[3,"0.5000"]])
log("fig_umbrella bars 0.74/0.26/0.50 match asserted conditionals and intervention")

# --- exercises (separate data): C=(3,0,0,0), D=(1.5 x4)
C = np.array([3.,0,0,0]); D = np.array([1.5]*4)
write_csv("exercise_errors_synthetic.csv", ["journey","err_c_min","err_d_min"],
          [[i+1, C[i], D[i]] for i in range(4)])
close(np.sqrt(np.mean(C**2)),1.5); close(np.mean(np.abs(C)),0.75)
close(np.sqrt(np.mean(D**2)),1.5); close(np.mean(np.abs(D)),1.5)
log("exercise C RMSE=1.5000 MAE=0.7500; D RMSE=1.5000 MAE=1.5000")

# --- method transfer: ferry errors E,F on 8 held-out journeys
E = np.array([0,1,0,2,0,1,0,7.]); F = np.array([2,2,1,2,3,2,1,2.])
write_csv("transfer_ferry_errors_synthetic.csv", ["journey","err_e_min","err_f_min"],
          [[i+1, int(E[i]), int(F[i])] for i in range(8)])
for nm,e in [("E",E),("F",F)]:
    log(f"transfer {nm}: RMSE={np.sqrt(np.mean(e**2)):.4f} MAE={np.mean(np.abs(e)):.4f} "
        f"sd_ddof0={e.std(ddof=0):.4f} sd_ddof1={e.std(ddof=1):.4f}")
close(np.sqrt(np.mean(E**2)),2.6220); close(np.mean(np.abs(E)),1.375)
close(np.sqrt(np.mean(F**2)),1.9685); close(np.mean(np.abs(F)),1.875)

log("ALL CHECKS PASSED")
(HERE/"T12_1_v14_expected_values.txt").write_text("\n".join(lines)+"\n")
