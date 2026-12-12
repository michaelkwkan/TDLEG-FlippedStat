#!/usr/bin/env python3
"""Recompute T1_5_video values from deck synthetic data; assert deck-stated values.
Deck frames: F2/F8-F9 counts+mean, F13 illustrative temperature, F14 reruns,
F15 recompute, F20-F25 fingerprint/causal, F75/F78 queue claim (posed only)."""
import csv, json, math, pathlib, statistics
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W01/T1_5")
rows=list(csv.DictReader(open(DECK/"data/quiz_synthetic.csv")))
scores=[float(r["quiz_score"]) for r in rows if r["quiz_score"]!=""]
pairs=[(float(r["study_hours"]),float(r["quiz_score"])) for r in rows if r["quiz_score"]!=""]
temp=list(csv.DictReader(open(DECK/"data/fig_temperature.csv")))
cand=[60.17,60.2,61.0,59.8]  # F13 candidate labels
total=sum(scores); n=len(scores); mean=total/n
sd=statistics.stdev(scores)
wrong=[float(r["quiz_score"]) if r["quiz_score"]!="" else 0.0 for r in rows]
wrong_mean=sum(wrong)/len(wrong); wrong_sd=statistics.stdev(wrong)
mx=sum(p[0] for p in pairs)/n; my=mean
r=sum((a-mx)*(b-my) for a,b in pairs)/math.sqrt(sum((a-mx)**2 for a,b in pairs)*sum((b-my)**2 for a,b in pairs))
vals=dict(rows=len(rows),n=n,blanks=len(rows)-n,total=total,mean=mean,mean4=round(mean,4),mean2=round(mean,2),
 sd=round(sd,4),wrong_mean=round(wrong_mean,2),wrong_sd=round(wrong_sd,4),r=round(r,4),
 temp_low=[float(x["low"]) for x in temp],temp_high=[float(x["high"]) for x in temp],
 candidates=cand,reruns=[60.17,61.0,54.15],
 scores=scores,blank_ids=[int(r["id"]) for r in rows if r["quiz_score"]==""] ,
 queue_claim=8.14,queue_rows=14,queue_recorded=11,  # F75/F78 posed only; answer not computed/stored
 seed=None,source="deck data/quiz_synthetic.csv + fig_temperature.csv (synthetic/illustrative); frames F2,F8-F9,F13-F15,F20-F25,F75,F78")
# deck-stated assertions (frame cited)
assert (vals["rows"],vals["n"],vals["blanks"])==(20,18,2)          # F8-F9
assert total==1083 and vals["mean4"]==60.1667 and vals["mean2"]==60.17  # F9, F15
assert round(sd,2)==10.46                                          # F23-F24
assert vals["wrong_mean"]==54.15 and round(wrong_sd,1)==21.0       # F20-F21, F24
assert round(r,2)==-0.24                                           # F25
assert vals["temp_low"]==[0.62,0.2,0.1,0.08] and vals["temp_high"]==[0.34,0.25,0.22,0.19]  # F13 illustrative
assert abs(sum(vals["temp_low"])-1)<1e-9 and abs(sum(vals["temp_high"])-1)<1e-9
assert vals["reruns"]==[60.17,61.0,54.15]                          # F14 illustrative reruns
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T1_5 verify PASS: n=18 blanks=2 total=1083 mean=60.1667 wrong=54.15 sd=10.46 r=-0.24")
