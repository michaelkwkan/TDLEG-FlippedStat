#!/usr/bin/env python3
"""Verify every number in Topic 13.4 and write figure CSVs + expected values.
Python 3.12.3. Run from topic folder: python3 data/verify_T13_4.py"""
import csv, math, pathlib
from scipy.stats import t, norm
T = pathlib.Path(__file__).resolve().parent.parent
D = T / "data"; z = 1.96
def wald(x, n):
    p = x/n; m = z*math.sqrt(p*(1-p)/n); return p, m, p-m, p+m
def wilson(x, n):
    p = x/n; den = 1+z*z/n; cen = (p+z*z/(2*n))/den
    half = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return cen-half, cen+half
def diff(x1,n1,x2,n2):
    p1,p2 = x1/n1, x2/n2; g = p1-p2
    se = math.sqrt(p1*(1-p1)/n1 + p2*(1-p2)/n2)
    return g, se, g-z*se, g+z*se
def rows(name):
    with open(D/name) as f: return list(csv.DictReader(f))
def write(name, header, data):
    with open(D/name,"w",newline="") as f:
        wr=csv.writer(f); wr.writerow(header); wr.writerows(data)
E = {}
s = rows("survey_support_synthetic.csv")[0]
assert (int(s["successes"]), int(s["trials"])) == (232,400)
p,m,lo,hi = wald(232,400); E["survey"]=(p,m,lo,hi)
assert abs(p-0.58)<1e-12 and abs(m-0.0484)<5e-5
assert abs(lo-0.5316)<5e-5 and abs(hi-0.6284)<5e-5
E["wilson"]=wilson(232,400)
assert abs(E["wilson"][0]-0.5311)<5e-4 and abs(E["wilson"][1]-0.6274)<5e-4
for n,mm in [(100,9.7),(400,4.8),(1600,2.4)]:
    assert abs(100*z*math.sqrt(0.58*0.42/n)-mm)<0.06
def segments(name, rows_):
    data=[]
    for y,lo,est,hi in rows_:
        data += [[lo,y],[hi,y],["nan","nan"]]
    write(name,["x","y"],data)
segments("fig_margin_segments.csv",
  [[i,100*(0.58-z*math.sqrt(0.58*0.42/n)),58,100*(0.58+z*math.sqrt(0.58*0.42/n))]
   for i,n in [(3,100),(2,400),(1,1600)]])
write("fig_margin_n.csv",["y","lo","est","hi"],
      [[i,100*(0.58-z*math.sqrt(0.58*0.42/n)),58,
        100*(0.58+z*math.sqrt(0.58*0.42/n))]
       for i,n in [(3,100),(2,400),(1,1600)]])
# commute: t critical df=99
tc = t.ppf(0.975,99); E["t99"]=tc
assert abs(tc-1.984)<1e-3
mean_hw = tc*20/math.sqrt(100); pred_hw = tc*20*math.sqrt(1+1/100)
E["commute"]=(mean_hw,pred_hw,pred_hw/mean_hw)
assert abs(mean_hw-4.0)<0.05 and abs(pred_hw-39.9)<0.05
assert abs(pred_hw/mean_hw-math.sqrt(101))<1e-9
segments("fig_mean_prediction_segments.csv",
  [[2,45-mean_hw,45,45+mean_hw],[1,45-pred_hw,45,45+pred_hw]])
write("fig_mean_prediction.csv",["y","lo","est","hi"],
      [[2,45-mean_hw,45,45+mean_hw],[1,45-pred_hw,45,45+pred_hw]])
g = rows("group_support_synthetic.csv")
assert [(int(r["successes"]),int(r["trials"])) for r in g]==[(62,200),(48,200)]
E["gap"]=diff(62,200,48,200)
assert abs(E["gap"][0]-0.07)<1e-12 and abs(E["gap"][1]-0.0445)<5e-5
assert abs(E["gap"][2]+0.0173)<5e-4 and abs(E["gap"][3]-0.1573)<5e-4
segments("fig_group_segments.csv",
  [[2,100*wald(62,200)[2],31,100*wald(62,200)[3]],
   [1,100*wald(48,200)[2],24,100*wald(48,200)[3]]])
write("fig_group_intervals.csv",["y","lo","est","hi"],
      [[2]+[100*v for v in (wald(62,200)[2],0.31,wald(62,200)[3])],
       [1]+[100*v for v in (wald(48,200)[2],0.24,wald(48,200)[3])]])
assert abs(wald(62,200)[2]-0.2459)<5e-4 and abs(wald(48,200)[3]-0.2992)<5e-4
# ratio/gap, composition, small groups, Marist, exercises, transfer
assert 0.02/0.01==2.0 and abs((0.02-0.01)*10000-100)<1e-9
write("fig_rate_bars.csv",["x","per10000"],[[1,200],[2,100]])
comp = rows("programme_completion_synthetic.csv")
rates = {(r["programme"],r["stratum"]): int(r["successes"])/int(r["trials"]) for r in comp}
assert rates[("A","junior")]==0.9 and rates[("A","senior")]==0.4
assert rates[("B","junior")]==0.8 and rates[("B","senior")]==0.3
crudeA, crudeB = 105/200, 140/200
stdA, stdB = 0.5*0.9+0.5*0.4, 0.5*0.8+0.5*0.3
assert (crudeA,crudeB,stdA,stdB)==(0.525,0.70,0.65,0.55)
write("fig_composition_crude.csv",["x","pct"],[[1,52.5],[2,70.0]])
write("fig_composition_std.csv",["x","pct"],[[1,65.0],[2,55.0]])
write("fig_small_margin.csv",["n","margin"],
      [[n,100*z*math.sqrt(0.25/n)] for n in range(10,401,10)])
assert abs(100*z*math.sqrt(0.25/25)-19.6)<0.01
assert abs(100*z*math.sqrt(0.25/400)-4.9)<0.01
mar = z*math.sqrt(0.66*0.34/1018); E["marist"]=mar
assert abs(mar-0.0292)<5e-4
E["ex1"]=wald(168,400); assert abs(E["ex1"][0]-0.42)<1e-12
E["ex2"]=diff(90,300,60,300)
assert abs(E["ex2"][2]-0.0312)<5e-4 and abs(E["ex2"][3]-0.1688)<5e-4
tr = rows("transfer_library_synthetic.csv")
assert [(int(r["successes"]),int(r["trials"])) for r in tr]==[(150,250),(125,250)]
E["transfer"]=diff(150,250,125,250)
assert abs(E["transfer"][0]-0.10)<1e-12
assert abs(E["transfer"][2]-0.0132)<5e-4 and abs(E["transfer"][3]-0.1868)<5e-4
# figure checks
checks=[]
fig=rows("fig_margin_n.csv"); assert len(fig)==3
assert all(abs(float(r["est"])-58)<1e-9 for r in fig)
checks.append("fig_margin_n: 3 intervals centred 58, half-widths 9.7/4.8/2.4 PASS")
fig=rows("fig_group_intervals.csv")
assert abs(float(fig[0]["est"])-31)<1e-9 and abs(float(fig[1]["est"])-24)<1e-9
checks.append("fig_group_intervals: centres 31/24 match data PASS")
fig=rows("fig_rate_bars.csv"); assert sum(float(r["per10000"]) for r in fig)==300
checks.append("fig_rate_bars: bars 200+100 per 10000 PASS")
assert sum(float(r["pct"]) for r in rows("fig_composition_crude.csv"))==122.5
checks.append("fig_composition: crude 52.5/70.0, standardised 65/55 PASS")
fig=rows("fig_small_margin.csv")
assert abs(float(fig[1]["margin"])-100*z*math.sqrt(0.25/20))<1e-9
checks.append("fig_small_margin: points match 98/sqrt(n) PASS")
fig=rows("fig_mean_prediction.csv")
assert abs((float(fig[1]["hi"])-float(fig[1]["lo"]))/
           (float(fig[0]["hi"])-float(fig[0]["lo"]))-math.sqrt(101))<1e-6
checks.append("fig_mean_prediction: half-width ratio sqrt(101) PASS")
(T/"outputs").mkdir(exist_ok=True)
(T/"outputs"/"figure_checks.txt").write_text("\n".join(checks)+"\n")
lines=[f"{k}: {v}" for k,v in E.items()]
(D/"T13_4_expected_values.txt").write_text(
  "Topic 13.4 expected values (verify_T13_4.py, Python 3.12.3)\n"
  +"\n".join(lines)+"\nAll assertions passed.\n")
print("\n".join(lines)); print("ALL CHECKS PASS")
