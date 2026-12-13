#!/usr/bin/env python3
"""Verify Topic 4.1 video values against deck CSVs.
Gated exercise data/answers deliberately not read: recomputed from synthetic
tutorial groups and shape counterexample only."""
import csv, json, pathlib, statistics
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path.home()/"workspace/flippedstat/fs_slides/topics/W04/T4_1"
def rows(name):
    with open(DECK/"data"/name) as f: return list(csv.DictReader(f))
def q7(xs,p):
    xs=sorted(xs); h=(len(xs)-1)*p; lo=int(h); frac=h-lo
    return xs[lo]+frac*(xs[min(lo+1,len(xs)-1)]-xs[lo])
tut=rows("tutorial_groups_synthetic.csv"); assert len(tut)==45
groups={}
for g in "ABC":
    xs=[float(r["score"]) for r in tut if r["group"]==g]; assert len(xs)==15
    q1,med,q3=q7(xs,.25),q7(xs,.5),q7(xs,.75); iqr=q3-q1
    flo,fhi=q1-1.5*iqr,q3+1.5*iqr
    inside=[x for x in xs if flo<=x<=fhi]; out=[x for x in xs if x<flo or x>fhi]
    counts=[sum(1 for x in xs if lo<=x<lo+10) for lo in (40,50,60,70,80)]
    counts_default=[sum(1 for x in xs if lo<x<=lo+10) for lo in (40,50,60,70,80)]  # R hist right=TRUE (40,50]...
    groups[g]={"n":15,"scores":sorted(xs),"mean":statistics.mean(xs),"sd":statistics.stdev(xs),
      "sd_ddof0":statistics.pstdev(xs),"median":med,"q1":q1,"q3":q3,"iqr":iqr,
      "min":min(xs),"max":max(xs),"range":max(xs)-min(xs),"fences":[flo,fhi],
      "whiskers":[min(inside),max(inside)],"outliers":out,"hist_counts":counts,
      "hist_counts_right_true":counts_default,"synthetic":True}
exp={"A":(61,63,68,7,53,72,[0,3,9,3,0]),"B":(62.5,67,71.5,9,43,85,[1,1,9,2,2]),"C":(55,61,63,8,51,67,[0,6,9,0,0])}
for g,(q1,med,q3,iqr,mn,mx,counts) in exp.items():
    d=groups[g]; assert (d["q1"],d["median"],d["q3"],d["iqr"],d["min"],d["max"],d["hist_counts"])==(q1,med,q3,iqr,mn,mx,counts),g
assert [round(groups[g]["mean"],2) for g in "ABC"]==[63.67,66.67,59.8]
assert [round(groups[g]["sd"],2) for g in "ABC"]==[5.83,10.59,5.12]
assert groups["B"]["fences"]==[49.0,85.0] and groups["B"]["whiskers"]==[52,85] and groups["B"]["outliers"]==[43]
assert groups["B"]["hist_counts_right_true"]==[1,3,7,3,1]
def wins(a,b):
    A=[float(r["score"]) for r in tut if r["group"]==a]; B=[float(r["score"]) for r in tut if r["group"]==b]
    w=sum(1 for x in A for y in B if x>y); t=sum(1 for x in A for y in B if x==y)
    return {"wins":w,"ties":t,"pairs":225,"p":(w+0.5*t)/225}
W={"B_beats_A":wins("B","A"),"B_beats_C":wins("B","C"),"A_beats_C":wins("A","C")}
assert (W["B_beats_A"]["wins"],W["B_beats_A"]["ties"],round(W["B_beats_A"]["p"],3))==(132,2,0.591)
assert (W["B_beats_C"]["wins"],W["B_beats_C"]["ties"],round(W["B_beats_C"]["p"],3))==(165,11,0.758)
assert (W["A_beats_C"]["wins"],W["A_beats_C"]["ties"],round(W["A_beats_C"]["p"],3))==(154,11,0.709)
ce_rows=rows("shape_counterexample_synthetic.csv"); ce={}
for name in ("near_centre","pushed_out"):
    xs=[float(r["value"]) for r in ce_rows if r["dataset"]==name]; assert len(xs)==9
    ce[name]={"n":9,"values":sorted(xs),"mean":statistics.mean(xs),"sd":statistics.stdev(xs),
      "q1":q7(xs,.25),"median":q7(xs,.5),"q3":q7(xs,.75),"min":min(xs),"max":max(xs),"synthetic":True}
assert [round(ce[k]["sd"],2) for k in ce]==[12.47,15.35]
for k in ce: assert (ce[k]["mean"],ce[k]["q1"],ce[k]["median"],ce[k]["q3"],ce[k]["min"],ce[k]["max"])==(60,50,60,70,40,80)
vals={"groups":groups,"wins":W,"counterexample":ce,
 "hist":{"bins":[[40,50],[50,60],[60,70],[70,80],[80,90]],"boundary":"[lo,hi)","counts":{g:groups[g]["hist_counts"] for g in "ABC"}},
 "defaults":{"B_counts_[40,50)":[1,1,9,2,2],"B_counts_(40,50]_R_hist_default":[1,3,7,3,1],
   "quartile_convention":"inclusive type 7 / linear","sd_divisor":"n-1 (ddof=1)"},
 "source":"deck fs41 frames (see crosswalk); data/tutorial_groups_synthetic.csv, shape_counterexample_synthetic.csv; synthetic labels preserved; county/faceting/exercises/prompt-card omitted (one insight); gated answers not read"}
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T4_1 verify PASS: medians 63/67/61 IQR 7/9/8 B fences 49/85 outlier 43 P(B>A)=0.591 SD counterexample 12.47/15.35")
