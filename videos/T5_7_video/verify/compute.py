#!/usr/bin/env python3
"""Recompute T5_7 values from deck synthetic CSVs / enumeration; assert vs deck outputs."""
import csv, itertools, json, pathlib
from fractions import Fraction as F
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_7")
def table(name,cols):
    return [[int(r[c]) for c in cols] for r in csv.DictReader(open(DECK/"data"/name))]
def margins(t):
    return [sum(r) for r in t],[t[0][j]+t[1][j] for j in range(2)],sum(map(sum,t))
w=table("workshop_independent_synthetic.csv",["pass","fail"]); assert w==[[96,64],[144,96]]
rt,ct,n=margins(w); assert (rt,ct,n)==([160,240],[240,160],400)
assert F(96,160)==F(144,240)==F(240,400)==F(3,5)
assert F(96,400)==F(160,400)*F(240,400)==F(24,100)
assert F(64,160)==F(96,240)==F(2,5) and F(64,400)==F(160,400)*F(160,400)==F(16,100)
d=table("workshop_dependent_synthetic.csv",["pass","fail"]); assert d==[[112,48],[128,112]]
assert margins(d)==(rt,ct,n)  # same margins
assert F(112,160)==F(7,10) and abs(128/240-0.5333333)<1e-6
assert F(112,400)==F(28,100) and F(112,400)-F(24,100)==F(4,100)
fig_i=[float(r["pass_rate"]) for r in csv.DictReader(open(DECK/"data/fig_row_rates_independent.csv"))]
fig_d=[float(r["pass_rate"]) for r in csv.DictReader(open(DECK/"data/fig_row_rates_dependent.csv"))]
assert fig_i==[0.6,0.6] and fig_d[0]==0.7 and abs(fig_d[1]-128/240)<1e-12
# coin / die / three events enumerated
seqs=["".join(s) for s in itertools.product("HT",repeat=2)]
A={s for s in seqs if s[0]=="H"};B={s for s in seqs if s[1]=="H"};C={s for s in seqs if s.count("H")==1}
assert len(A)==len(B)==len(C)==2 and len(A&B)==len(A&C)==len(B&C)==1 and len(A&B&C)==0
assert F(1,4)==F(1,2)*F(1,2) and F(0)!=F(1,8)
faces=list(range(1,7));E={x for x in faces if x%2==0};M={x for x in faces if x%3==0}
assert E=={2,4,6} and M=={3,6} and E&M=={6} and F(1,6)==F(1,2)*F(1,3)
# sensors
assert abs(0.02*0.02-0.0004)<1e-12 and abs(1-0.0004-0.9996)<1e-12 and abs(2*0.02*0.98-0.0392)<1e-12
# halls
halls=list(csv.DictReader(open(DECK/"data/smokers_by_hall_synthetic.csv")))
sizes=[int(r["hall_size"]) for r in halls];obs=[int(r["smokers"]) for r in halls]
assert sizes==[4373,4736,4912] and obs==[223,279,609] and sum(sizes)==14021 and sum(obs)==1111
rate=1111/14021;exp=[round(s*rate,1) for s in sizes]
assert exp==[346.5,375.3,389.2] and abs(sum(s*rate for s in sizes)-1111)<1e-9
obs_rates=[round(100*o/s,1) for o,s in zip(obs,sizes)];assert obs_rates==[5.1,5.9,12.4] and round(100*rate,1)==7.9
# commute + verbatim outputs
c=table("hk_commute_synthetic.csv",["early","late"]);assert c==[[270,90],[180,60]]
assert margins(c)==([360,240],[450,150],600)
assert F(270,360)==F(180,240)==F(3,4) and F(270,600)==F(360,600)*F(450,600)==F(45,100)
expected=[[360*450/600,360*150/600],[240*450/600,240*150/600]];assert expected==[[270,90],[180,60]]
for name in ["independence_check_r.txt","independence_check_python.txt"]:
    t=(DECK/"outputs"/name).read_text()
    for s in ["rows in file: 2","missing values: 0","grand total: 600","early rate by route:"]:
        assert s in t,(name,s)
assert "0.44999999999999996" in (DECK/"outputs/independence_check_python.txt").read_text()
vals={
 "workshop":{"table":w,"row_totals":rt,"col_totals":ct,"n":n,"row_rates":[0.60,0.60],"overall":0.60,"joint":0.24,"product":0.24,"p_a":0.40,"p_b":0.60,"fail_rates":[0.40,0.40],"complement_joint":0.16,"complement_product":0.16},
 "dependent":{"table":d,"row_rates":[0.70,round(128/240,4)],"joint":0.28,"product":0.24,"excess":0.04,"shift":16},
 "disjoint":{"joint":0,"edge":"P(A)=0"},
 "coin":{"p_a":"1/2","p_b":"1/2","joint":"1/4"},
 "die":{"even":[2,4,6],"multiple3":[3,6],"overlap":[6],"p_even":"1/2","p_mult3":"1/3","joint":"1/6"},
 "coins3":{"sequences":seqs,"pairwise":"1/4","triple":0,"product":"1/8"},
 "sensors":{"each_fail":0.02,"both_fail":0.0004,"at_least_one_works":0.9996,"exactly_one_fails":0.0392},
 "halls":{"sizes":sizes,"observed":obs,"expected":exp,"overall_rate":round(rate,4),"overall_pct":7.9,"observed_pct":obs_rates,"labels":["Hall A","Hall B","Hall C"]},
 "commute":{"table":c,"row_rates":[0.75,0.75],"joint":0.45,"product":0.45,"expected":expected},
 "workflow":{"excel_rate":"=B2/SUM(B2:C2) = 0.75","excel_expected":"=SUM(B2:C2)*SUM(B$2:B$3)/SUM($B$2:$C$3) = 270","python_product":"0.44999999999999996"},
 "source":"deck 5.7 v1.4 content.tex read in full (95 content frames); workshop/dependent/commute/hall CSVs recomputed, fig CSVs matched, coin/die/three-events enumerated, sensors recomputed; matches outputs/independence_check_{r,python}.txt verbatim values; synthetic/illustrative labels as in deck; halls adapted IMS CC BY-SA 3.0 (deck F85) with invented synthetic labels; gated exercise/self-study answers (F73-F82) not used; B14 subgroup split is EXTENSION, unanswered"}
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T5_7 verify PASS workshop",w,"dependent",d,"halls exp",exp,"commute",c)
