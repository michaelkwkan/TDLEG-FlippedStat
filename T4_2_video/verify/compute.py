#!/usr/bin/env python3
"""Verify Topic 4.2 video values from deck synthetic CSVs (read in full).
Asserted against deck content.tex / outputs/*.txt / expected-values file.
Gated exercise answers not used."""
import csv, json, math, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W04/T4_2"
def pts(name):
    return [[float(r["x"]), float(r["y"])] for r in csv.DictReader(open(DECK/"data"/name))]
def corr(p):
    mx, my = statistics.fmean(x for x,_ in p), statistics.fmean(y for _,y in p)
    return (sum((x-mx)*(y-my) for x,y in p) /
            math.sqrt(sum((x-mx)**2 for x,_ in p)*sum((y-my)**2 for _,y in p)))
def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i]); r=[0.0]*len(v); k=0
    while k < len(v):
        j=k
        while j+1 < len(v) and v[order[j+1]]==v[order[k]]: j+=1
        for m in range(k,j+1): r[order[m]]=(k+j)/2+1
        k=j+1
    return r
def spear(p): return corr(list(zip(ranks([x for x,_ in p]), ranks([y for _,y in p]))))

rows=list(csv.DictReader(open(DECK/"data/study_hours_synthetic.csv")))
study=[[float(r["study_hours"]), float(r["score"])] for r in rows]
groups={g:[[float(r["study_hours"]),float(r["score"])] for r in rows if r["group"]==g] for g in "ABC"}
assert len(study)==45 and all(len(v)==15 for v in groups.values())
mh, ms = statistics.fmean(x for x,_ in study), statistics.fmean(y for _,y in study)
r=corr(study)
assert round(mh,2)==4.82 and round(ms,2)==63.38
assert round(r,4)==0.4878 and round(r*r,4)==0.2379 and round(spear(study),4)==0.4005
gr={g:corr(p) for g,p in groups.items()}
assert [round(gr[g],4) for g in "ABC"]==[-0.0634,0.6994,0.6294]
quad=[sum(1 for x,y in study if (x>mh)==a and (y>ms)==b) for a,b in [(1,1),(0,0),(1,0),(0,1)]]
assert quad==[12,13,11,9], quad
ext=[p for p in study if p not in ([1.2,43.0],[7.2,85.0])]
assert len(ext)==43 and round(corr(ext),4)==0.3759
# unit invariance + reversal (deck properties)
assert abs(corr([[x*60,y/100] for x,y in study])-r)<1e-12
assert abs(corr([[-x,y] for x,y in study])+r)<1e-12

hand=pts("fig_hand.csv"); assert hand==[[1,2],[2,3],[3,5],[4,4],[5,6]]
prods=[(x-3)*(y-4) for x,y in hand]; assert prods==[4,1,0,0,4] and sum(prods)==9
assert round(corr(hand),4)==0.9000
par=pts("fig_parabola.csv"); assert len(par)==21 and abs(corr(par))<1e-12 and abs(spear(par))<1e-12
mono=pts("fig_monotone_square.csv"); assert round(corr(mono),4)==0.9746 and round(spear(mono),4)==1.0
rescale=pts("fig_rescale.csv"); assert round(corr(rescale),4)==0.9661
assert abs(corr([[x,y*10] for x,y in rescale])-corr(rescale))<1e-12
trio={k:pts(f"fig_trio_{k}.csv") for k in ("linear","curved","outlier")}
far=pts("fig_trio_outlier_far.csv"); assert far==[[14.0,16.0]]
tr={k:corr(v) for k,v in trio.items()}; tr_out=corr(trio["outlier"]+far)
assert round(tr["linear"],2)==0.85 and round(tr["curved"],2)==0.85
assert round(tr_out,4)==0.8159 and round(tr["outlier"],4)==-0.0912
panels={k:pts(f"fig_panel_{k}.csv") for k in ("neg","weak","cluster")}
assert [round(corr(panels[k]),2) for k in panels]==[-0.98,0.45,0.96]

vals={
 "study":{"n":45,"synthetic":True,"points":study,"groups":groups,
   "mean_hours":mh,"mean_score":ms,"r":r,"r2":r*r,"spearman":spear(study),
   "group_r":gr,"quadrants":quad,"r_without_extremes":corr(ext),
   "extremes":[[1.2,43],[7.2,85]]},
 "hand":{"points":hand,"products":prods,"sum":9,"r":corr(hand)},
 "parabola":{"points":par,"r":corr(par),"spearman":spear(par)},
 "monotone":{"points":mono,"r":corr(mono),"spearman":spear(mono)},
 "rescale":{"points":rescale,"r":corr(rescale)},
 "trio":{**{k:{"points":v,"r":tr[k]} for k,v in trio.items()},
         "far":far,"r_outlier_with_far":tr_out},
 "panels":{k:{"points":v,"r":corr(v)} for k,v in panels.items()},
 "source":"deck 4.2 content.tex read in full; synthetic CSVs recomputed; "
          "matches outputs/scatter_correlation_{r,python}.txt verbatim values; "
          "gated exercise answers not used"}
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T4_2 verify PASS r",round(r,4),"groups",[round(gr[g],4) for g in "ABC"],
      "quad",quad,"parabola",round(corr(par),4),"trio",
      round(tr['linear'],2),round(tr['curved'],2),round(tr_out,2),"->",round(tr['outlier'],2))
