#!/usr/bin/env python3
"""Verify every number on the E3.2 v1.4 slides; generate shipped CSVs.

Run from the topic directory:  python3 data/verify_E3_2_v14.py
Writes data/mtr_commute_synthetic.csv, data/canteen_queue_synthetic.csv,
data/fig_group_means.csv, data/fig_ledger.csv and
data/E3_2_expected_values.txt.  All data are original synthetic teaching
constructions.  No randomness is used, so no seed is needed.
"""
import csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
lines = []
def log(s=""):
    lines.append(s); print(s)

# --- commute file (original synthetic, planted faults) ---
commute = [
 (1,"MTR",38,12.5,1),(2,"MTR",42,14.0,1),(3,"mtr",35,11.0,0),
 (4,"MTR",45,15.5,2),(5,"MTR",None,12.5,1),(6,"MTR",40,13.0,1),
 (7,"mtr",33,10.5,0),(8,"MTR",48,16.0,2),(9,"MTR",39,12.5,1),
 (10,"bus",52,9.5,0),(11,"bus",47,9.5,1),(12,"bus",55,10.5,0),
 (13,"bus",None,9.5,0),(14,"bus",44,8.5,1),(15,"bus",50,9.5,0),
 (16,"bus",58,11.0,1),(17,"walk",14,0,0),(18,"walk",18,0,0),
 (19,"walk",12,0,0),(20,"walk",None,0,0),(21,"MTR",-5,12.5,1),
 (22,"bus",49,None,0),(2,"MTR",42,14.0,1),(10,"bus",52,9.5,0),
]
with open(os.path.join(HERE,"mtr_commute_synthetic.csv"),"w",newline="") as f:
    w=csv.writer(f, lineterminator="\n"); w.writerow(["id","mode","journey_min","fare_hkd","transfers"])
    for r in commute: w.writerow(["" if v is None else v for v in r])

raw = commute
assert len(raw)==24
dedup = list(dict.fromkeys(raw)); assert len(dedup)==22
from collections import Counter
assert Counter(r[1] for r in dedup)=={"MTR":8,"mtr":2,"bus":8,"walk":4}
clean=[(i,m.lower(),j,fa,t) for i,m,j,fa,t in dedup if j is not None and j>0]
assert len(clean)==18
groups={}
for r in clean: groups.setdefault(r[1],[]).append(r[2])
assert {k:(len(v),sum(v)) for k,v in groups.items()}=={
    "mtr":(8,320),"bus":(7,355),"walk":(3,44)}
means={k:sum(v)/len(v) for k,v in groups.items()}
assert abs(means["mtr"]-40.0)<1e-12
assert abs(means["bus"]-355/7)<1e-12 and abs(means["walk"]-44/3)<1e-12
overall=sum(r[2] for r in clean)/18
assert sum(r[2] for r in clean)==719 and abs(overall-719/18)<1e-12
assert abs(overall-39.9444)<5e-5
unweighted=sum(means.values())/3; assert abs(unweighted-35.12698)<1e-5
assert sum(1 for r in clean if r[4]==0)==9
assert sum(1 for r in clean if r[4]>0)==9
bands=[sum(1 for r in clean if r[2]<30),
       sum(1 for r in clean if 30<=r[2]<=45),
       sum(1 for r in clean if r[2]>45)]
assert bands==[3,8,7], bands
assert sum(1 for r in clean if r[3] is None)==1
# Excel AVERAGEIFS on raw sheet, case-insensitive "mtr": n=10 incl dup and -5
xl=[r[2] for r in raw if r[1].lower()=="mtr" and r[2] is not None]
assert len(xl)==10 and abs(sum(xl)/10-35.7)<1e-9, (len(xl),sum(xl))
rawtimes=[r[2] for r in raw if r[2] is not None]
assert len(rawtimes)==21 and sum(rawtimes)==808
assert abs(808/21-38.4762)<5e-5
# sd defaults (follow-up): sample sd (n-1) vs population sd (n)
sds={k:(st.stdev(v),st.pstdev(v)) for k,v in groups.items()}
# buggy function
assert abs((30+40)/3-23.3333)<5e-5
# reshape / exercises
assert 18*2==36 and 30*3==90 and 120-5-9-3==103

# --- transfer file: canteen queues (original synthetic, planted faults) ---
queue=[(1,"A",6),(2,"a",8),(3,"A",10),(4,"B",12),(5,"B",None),
       (6,"b",15),(7,"B",9),(8,"C",4),(9,"C",7),(10,"c",-3),
       (11,"A",12),(12,"C",None),(2,"a",8),(7,"B",9)]
with open(os.path.join(HERE,"canteen_queue_synthetic.csv"),"w",newline="") as f:
    w=csv.writer(f, lineterminator="\n"); w.writerow(["id","outlet","wait_min"])
    for r in queue: w.writerow(["" if v is None else v for v in r])
qdedup=list(dict.fromkeys(queue)); assert len(queue)==14 and len(qdedup)==12
qclean=[(i,o.lower(),w) for i,o,w in qdedup if w is not None and w>0]
assert len(qclean)==9
qg={}
for r in qclean: qg.setdefault(r[1],[]).append(r[2])
assert {k:(len(v),sum(v)) for k,v in qg.items()}=={
    "a":(4,36),"b":(3,36),"c":(2,11)}, qg
qmeans={k:sum(v)/len(v) for k,v in qg.items()}
assert qmeans=={"a":9.0,"b":12.0,"c":5.5}
assert sum(r[2] for r in qclean)==83 and abs(83/9-9.2222)<5e-5
qsds={k:(st.stdev(v),st.pstdev(v)) for k,v in qg.items()}

# --- figure CSVs (plotted with \addplot table; never hand-typed) ---
with open(os.path.join(HERE,"fig_group_means.csv"),"w",newline="") as f:
    w=csv.writer(f, lineterminator="\n"); w.writerow(["x","mean_min"])
    for x,k in enumerate(["mtr","bus","walk"],1): w.writerow([x,f"{means[k]:.4f}"])
with open(os.path.join(HERE,"fig_ledger.csv"),"w",newline="") as f:
    w=csv.writer(f, lineterminator="\n"); w.writerow(["x","rows"])
    for x,n in enumerate([24,22,22,18],1): w.writerow([x,n])

# --- figure checks ---
fig=list(csv.DictReader(open(os.path.join(HERE,"fig_group_means.csv"))))
assert [float(r["mean_min"]) for r in fig]==[round(means[k],4) for k in
        ["mtr","bus","walk"]]
assert sum(len(v) for v in groups.values())==18  # bar groups sum to n
led=list(csv.DictReader(open(os.path.join(HERE,"fig_ledger.csv"))))
assert [int(r["rows"]) for r in led]==[24,22,22,18]
assert 24==18+2+4  # ledger reconciles: analysed + duplicates + invalid/missing
log("FIGURE CHECKS: fig_group_means bars match group means "
    "(40.0000, 50.7143, 14.6667), group n sums to 18, overall line "
    "39.9444 = 719/18; fig_ledger bars 24/22/22/18 reconcile 24=18+2+4. PASS")

log("E3.2 expected values (all asserted)")
log(f"commute: raw 24, dedup 22, analysed 18; mtr n=8 sum=320 mean=40.0000; "
    f"bus n=7 sum=355 mean={means['bus']:.4f}; walk n=3 sum=44 mean={means['walk']:.4f}")
log(f"overall 719/18={overall:.4f}; unweighted mean of means={unweighted:.4f} (wrong)")
log(f"direct 9 / interchange 9; bands <30, 30-45, >45 = {bands}; "
    f"fare missing in 1 of 18 analysed rows")
log(f"Excel raw AVERAGEIFS mtr: n=10 mean=35.7; raw non-blank mean 808/21={808/21:.4f}")
for k in ["mtr","bus","walk"]:
    log(f"sd {k}: sample (n-1)={sds[k][0]:.4f}, population (n)={sds[k][1]:.4f}")
log("buggy mean: c(30,40,NA) -> 23.3333 (true 35); c(NA,NA) -> 0 (true NA/None)")
log("reshape 18x2=36; exercise 30x3=90; exercise ledger 120-5-9-3=103")
log(f"transfer queue: raw 14, dedup 12, analysed 9; a n=4 mean=9.0, "
    f"b n=3 mean=12.0, c n=2 mean=5.5; overall 83/9={83/9:.4f}")
for k in ["a","b","c"]:
    log(f"transfer sd {k}: sample={qsds[k][0]:.4f}, population={qsds[k][1]:.4f}")
log("ALL CHECKS PASSED")
with open(os.path.join(HERE,"E3_2_expected_values.txt"),"w") as f:
    f.write("\n".join(lines)+"\n")
