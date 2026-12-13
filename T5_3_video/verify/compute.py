#!/usr/bin/env python3
"""Recompute T5_3 values from deck synthetic CSVs / enumeration; assert vs deck outputs."""
import csv, itertools, json, pathlib, random
from fractions import Fraction as F
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_3")
# coin simulation: regenerate seeded run and compare shipped figure CSV
random.seed(20261210); heads=0; pts=[]; marks=[10,20,30,50,75,100,150,200,300,400,500,650,800,1000]
for n in range(1,1001):
    heads += random.random() < 0.5
    if n in marks: pts.append([n,heads,round(heads/n,3)])
fig=[[int(r["n"]),int(r["heads"]),float(r["prop"])] for r in csv.DictReader(open(DECK/"data/fig_coin_cumulative.csv"))]
assert pts==fig and pts[3]==[50,32,0.64] and pts[-1]==[1000,527,0.527]
# forecast record
rows=list(csv.DictReader(open(DECK/"data/t5_3_forecast_synthetic.csv")))
assert len(rows)==200 and {r["forecast_pct"] for r in rows}=={"30"}
rainy=sum(int(r["rained"]) for r in rows); dry=200-rainy
assert (rainy,dry)==(54,146)
# calibration illustration, assignments, Dutch book, complement, reliability, dice
assert F(28,100)==F(7,25)
assert abs(5*0.1+0.5-1.0)<1e-12 and abs(4*0.3-1.2)<1e-12
assert abs(0.6+0.6-1-0.2)<1e-12
seqs=["".join(s) for s in itertools.product("HT",repeat=3)]
assert len(seqs)==8 and seqs.count("TTT")==1 and sum("H" in s for s in seqs)==7
assert F(1)-F(1,8)==F(7,8)
assert abs(1-0.94-0.06)<1e-12 and abs(1-0.30-0.70)<1e-12 and round(1/0.30,2)==3.33
pairs=[(a,b) for a in range(1,7) for b in range(1,7)]
ge10=[p for p in pairs if sum(p)>=10]; eq12=[p for p in pairs if sum(p)==12]
assert len(ge10)==6 and len(eq12)==1 and set(eq12)<=set(ge10)
totals=sorted({sum(p) for p in pairs}); assert totals==list(range(2,13)) and len(totals)==11
vals={
 "claims":{"p":0.30,"complement":0.70,"reciprocal":3.33},
 "coin":{"points":pts,"at50":{"n":50,"heads":32,"prop":0.64},"at1000":{"n":1000,"heads":527,"prop":0.527},"fair":0.5},
 "calibration":{"forecast":0.30,"n1":100,"rainy1":28,"obs1":0.28,"n2":200,"rainy2":rainy,"dry2":dry,"obs2":0.27,"dry_obs":0.73,"dry_forecast":0.70},
 "assignments":{"loaded_die":[0.1,0.1,0.1,0.1,0.1,0.5],"loaded_sum":1.0,"four_quotes":[0.3,0.3,0.3,0.3],"four_sum":1.2},
 "dutch":{"quote_each":0.6,"pay":1.2,"receive":1,"loss":0.2},
 "coins3":{"sequences":seqs,"with_head":7,"none":"TTT","p_none":"1/8","p_head":"7/8","p_head_dec":0.875},
 "reliability":{"no_failure":0.94,"at_least_one_failure":0.06},
 "dice":{"ge10":len(ge10),"eq12":len(eq12),"pairs":36,"totals":totals},
 "workflow":{"excel":"=AVERAGE(B2:B201) = 0.27","r_default":"mean(x) = NA unless na.rm=TRUE","pandas_default":".mean() skipna=True"},
 "source":"deck 5.3 v1.4 content.tex read in full (83 content frames); seeded coin run regenerated and matched to fig_coin_cumulative.csv; forecast CSV recomputed; coins/dice enumerated; matches outputs/calibration_axioms_{r,python}.txt verbatim values; synthetic/illustrative labels as in deck; gated exercise/self-study answers (F66-F70) not used; B13 varying-forecast grouping is EXTENSION, unanswered"}
for name in ["calibration_axioms_r.txt","calibration_axioms_python.txt"]:
    t=(DECK/"outputs"/name).read_text()
    for s in ["rows in file: 200","missing values: 0","rainy days: 54 of 200 = 0.27","dry days:   146 of 200 = 0.73","proportions sum to: 1.00","complement of forecast 0.30: 0.70","reciprocal trap 1/0.30 = 3.33","loaded die sums to: 1.0 (valid)","four 0.3 quotes sum to: 1.2 (invalid)","Dutch-book loss, quotes 0.6 + 0.6: 0.2"]:
        assert s in t,(name,s)
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T5_3 verify PASS coin",pts[3],pts[-1],"forecast",rainy,dry)
