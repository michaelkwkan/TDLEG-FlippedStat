#!/usr/bin/env python3
"""Verify Topic 3.2 video values against deck CSVs (fs32 frames in crosswalk)."""
import csv, json, pathlib, statistics
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path.home()/"workspace/flippedstat/fs_slides/topics/W03/T3_2"
def rows(name):
    with open(DECK/"data"/name) as f: return list(csv.DictReader(f))
raw=rows("sleep_synthetic.csv")
vals_sleep=[float(r["sleep_hours"]) for r in raw if r["sleep_hours"] not in ("","unknown")]
def hist(width,lo=5.0):
    bins={}
    for x in vals_sleep:
        k=int((x-lo)//width); bins[k]=bins.get(k,0)+1
    out=[]
    for k in range(max(bins)+1):
        c=bins.get(k,0); out.append(dict(lo=lo+k*width,hi=lo+(k+1)*width,count=c,density=c/(len(vals_sleep)*width)))
    return out
w1,w05=hist(1.0),hist(0.5)
sleep=dict(rows=len(raw),missing=len(raw)-len(vals_sleep),n=len(vals_sleep),values=sorted(vals_sleep),
 mean=sum(vals_sleep)/len(vals_sleep),median=statistics.median(vals_sleep),
 stack_at_7=sum(1 for x in vals_sleep if x==7.0),lone_max=max(vals_sleep),hist_w1=w1,hist_w05=w05,
 peak_w1=max(b["density"] for b in w1),peak_w05=max(b["density"] for b in w05))
assert (sleep["rows"],sleep["missing"],sleep["n"])==(60,4,56)
assert [b["count"] for b in w1]==[7,19,25,4,1] and [b["count"] for b in w05]==[3,4,9,10,16,9,3,1,1]
assert round(sleep["mean"],2)==6.91 and sleep["median"]==7.0 and sleep["stack_at_7"]==6 and sleep["lone_max"]==9.0
assert round(sleep["peak_w1"],3)==0.446 and round(sleep["peak_w05"],3)==0.571
assert abs(sum(b["density"]*(b["hi"]-b["lo"]) for b in w1)-1)<1e-9
# Unequal bins (fs32-9): merge [8,10)
uneq=w1[:3]+[dict(lo=8.0,hi=10.0,count=w1[3]["count"]+w1[4]["count"],density=(w1[3]["count"]+w1[4]["count"])/(56*2))]
unequal=dict(bins=uneq,last_count=uneq[-1]["count"],last_density=uneq[-1]["density"],last_area=uneq[-1]["density"]*2)
assert unequal["last_count"]==5 and round(unequal["last_density"],3)==0.045 and round(unequal["last_area"],3)==0.089
# Counterexample synthetic (fs32-28/29)
cx=[float(r["value"]) for r in rows("counterexample_synthetic.csv")]
m=sum(cx)/len(cx); sd=(sum((x-m)**2 for x in cx)/len(cx))**0.5
counter=dict(values=cx,mean=m,median=statistics.median(cx),skewness=sum(((x-m)/sd)**3 for x in cx)/len(cx))
assert m==8.4 and counter["median"]==9.0 and round(counter["skewness"],2)==0.75
# Clinic grouped synthetic: counts only, posed variant not solved (fs32-33)
clinic_bins=[dict(lo=int(r["bin_lo_min"]),hi=int(r["bin_hi_min"]),count=int(r["count"])) for r in rows("clinic_waits_grouped_synthetic.csv")]
clinic=dict(bins=clinic_bins,n=sum(b["count"] for b in clinic_bins))
assert clinic["n"]==48 and clinic_bins[-1]=={"lo":90,"hi":150,"count":1}
vals=dict(sleep=sleep,unequal=unequal,counterexample=counter,clinic=clinic,
 source="deck fs32-2/5/6/7/9/13/20-23/27-30/33; data/sleep_synthetic.csv, counterexample_synthetic.csv, clinic_waits_grouped_synthetic.csv; synthetic/schematic labels preserved")
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T3_2 verify PASS n",sleep["n"],"counts",[b["count"] for b in w1],"peaks",round(sleep["peak_w1"],3),round(sleep["peak_w05"],3),"counter",m,counter["median"])
