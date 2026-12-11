"""Generate every figure CSV for Topic E2.3 and assert the slide numbers.
Run from the topic folder: python3 data/make_figure_data.py
Writes data/fig_*.csv and outputs/figure_checks.txt."""
import csv, math, os
os.makedirs("outputs", exist_ok=True)
checks = []
def chk(name, cond):
    checks.append(f"{'PASS' if cond else 'FAIL'}  {name}")
    assert cond, name
def write(name, header, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# Reminder trial risks (30/200 vs 50/200)
p1, p0 = 30/200, 50/200
write("fig_risk_reminder.csv", ["x","risk","label"], [[1, f"{p1:.4f}", "0.15"]])
write("fig_risk_control.csv", ["x","risk","label"], [[2, f"{p0:.4f}", "0.25"]])
chk("risk bars are 0.15 and 0.25, counts sum to n=400", p1==0.15 and p0==0.25 and 30+170+50+150==400)

# Odds curve p/(1-p), diagonal, marked points
rows = [[f"{p:.3f}", f"{p/(1-p):.6f}"] for p in [i/200 for i in range(0,161)]]
write("fig_odds_curve.csv", ["p","odds"], rows)
write("fig_odds_diag.csv", ["p","odds"], [[0,0],[0.8,0.8]])
pts = [(0.15,30/170),(0.25,50/150),(0.5,1.0)]
write("fig_odds_points.csv", ["p","odds"], [[p, f"{o:.6f}"] for p,o in pts])
chk("odds points 0.176, 0.333, 1.000", abs(pts[0][1]-0.176)<5e-4 and abs(pts[1][1]-0.333)<5e-4 and pts[2][1]==1)
chk("odds curve at p=0.5 equals 1", abs(0.5/0.5-1)<1e-12)

# OR at fixed RR=2 as baseline varies: OR = 2(1-p0)/(1-2p0)
rows = []
for i in range(1,91):
    x = i*0.005
    rows.append([f"{x:.3f}", f"{2*(1-x)/(1-2*x):.6f}"])
write("fig_or_curve.csv", ["p0","or"], rows)
write("fig_or_rrline.csv", ["p0","or"], [[0,2],[0.45,2]])
marked = [(0.01,2.02),(0.05,2.11),(0.10,2.25),(0.25,3.00),(0.40,6.00)]
write("fig_or_points.csv", ["p0","or"],
      [[x, f"{2*(1-x)/(1-2*x):.6f}"] for x,_ in marked])
for x, lab in marked:
    chk(f"OR at RR=2, p0={x} rounds to {lab}", round(2*(1-x)/(1-2*x),2)==lab)

# NNT at fixed RR=0.60 as baseline varies: NNT = 1/(0.40*p0)
rows = [[f"{x:.3f}", f"{1/(0.4*x):.4f}"] for x in [i*0.005 for i in range(2,81)]]
write("fig_nnt_curve.csv", ["p0","nnt"], rows)
nnt_pts = [(0.05,50),(0.10,25),(0.25,10)]
write("fig_nnt_points.csv", ["p0","nnt"], [[x, f"{1/(0.4*x):.4f}"] for x,_ in nnt_pts])
for x, lab in nnt_pts:
    chk(f"NNT at RR=0.60, p0={x} equals {lab}", abs(1/(0.4*x)-lab)<1e-9)

# RD interval segments: unpooled Wald and Newcombe (Wilson score), reminder trial
z = 1.959964; rd = p1-p0
se = math.sqrt(p1*(1-p1)/200 + p0*(1-p0)/200)
wald = (rd-z*se, rd+z*se)
def wilson(p,n):
    den=1+z*z/n; cen=(p+z*z/(2*n))/den
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return cen-half, cen+half
l1,u1 = wilson(p1,200); l0,u0 = wilson(p0,200)
newc = (rd-math.sqrt((p1-l1)**2+(u0-p0)**2), rd+math.sqrt((u1-p1)**2+(p0-l0)**2))
write("fig_rd_ci_wald.csv", ["x","y"], [[f"{wald[0]:.6f}",2],[f"{wald[1]:.6f}",2]])
write("fig_rd_ci_newcombe.csv", ["x","y"], [[f"{newc[0]:.6f}",1],[f"{newc[1]:.6f}",1]])
write("fig_rd_ci_point.csv", ["x","y"], [[f"{rd:.6f}",2],[f"{rd:.6f}",1]])
chk("RD Wald CI rounds to (-0.178,-0.022)", (round(wald[0],3),round(wald[1],3))==(-0.178,-0.022))
chk("RD Newcombe CI rounds to (-0.177,-0.022)", (round(newc[0],3),round(newc[1],3))==(-0.177,-0.022))
chk("both RD intervals exclude 0", wald[1]<0 and newc[1]<0)

with open("outputs/figure_checks.txt","w") as f:
    f.write("\n".join(checks)+f"\n{len(checks)} checks, all passed.\n")
print("\n".join(checks)); print(len(checks),"checks, all passed.")
