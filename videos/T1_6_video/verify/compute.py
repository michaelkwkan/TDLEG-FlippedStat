#!/usr/bin/env python3
"""Recompute T1_6_video values from deck synthetic data; assert deck-stated values.
One insight: count first, blanks stay blank. Clinic posed unanswered: inputs only,
solution deliberately not computed/stored."""
import csv, json, pathlib, statistics
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W01/T1_6")
rows=list(csv.DictReader(open(DECK/"data/w01_quiz_synthetic.csv")))
cells=[r["quiz_score"] for r in rows]           # B2:B21 in file order
scores=[float(c) for c in cells if c!=""]
n=len(scores); total=sum(scores); mean=total/n
wrong=[float(c) if c!="" else 0.0 for c in cells]
# absent-in-one-blank state (deck F13): COUNT 18, COUNTA 19, COUNTBLANK 1, mean unchanged
absent=[c for c in cells]; absent[cells.index("")]="absent"
# edge "": a formula returning empty text is counted by COUNTA and COUNTBLANK (deck F6)
vals={
 "quiz":{"rows":len(rows),"cells":cells,"scores":scores,"blank_rows":[i+2 for i,c in enumerate(cells) if c==""],
  "count":n,"counta":sum(1 for c in cells if c!=""),"countblank":sum(1 for c in cells if c==""),
  "counta_id":len(rows),"total":total,"mean":mean,"mean2":round(mean,2),
  "median":statistics.median(scores),"minimum":min(scores),"maximum":max(scores),
  "wrong_count":len(wrong),"wrong_mean":round(sum(wrong)/len(wrong),2),
  "mean_drop":round(mean-sum(wrong)/len(wrong),2),
  "absent_count":sum(1 for c in absent if c not in ("","absent")),
  "absent_counta":sum(1 for c in absent if c!=""),
  "absent_countblank":sum(1 for c in absent if c==""),
  "absent_mean2":round(mean,2)},
 "edge":{"formula":'=IF(B8="","",B8)',"looks_blank":True,"counta_counts_it":True,"countblank_counts_it":True},
 "sheets":{"formulas":["=COUNT(B2:B21)","=COUNTBLANK(B2:B21)","=SUM(B2:B21)","=AVERAGE(B2:B21)"],
  "identical_syntax_and_results":True,"count":n,"countblank":2,"total":total,"mean2":round(mean,2)},
 "clinic":{"appointments":10,"recorded":8,"blank":2,"claimed":14.8},  # inputs only, posed unanswered
 "source":"deck W01/T1_6 data/w01_quiz_synthetic.csv (synthetic); clinic claim inputs F39 only"}
q=vals["quiz"]
assert (q["rows"],q["count"],q["counta"],q["countblank"],q["counta_id"])==(20,18,18,2,20)  # F4
assert q["count"]+q["countblank"]==q["rows"]                                                # F5
assert total==1083 and q["mean2"]==60.17 and q["median"]==61                               # F7
assert (q["minimum"],q["maximum"])==(33,82)                                                 # F7
assert (q["absent_count"],q["absent_counta"],q["absent_countblank"],q["absent_mean2"])==(18,19,1,60.17)  # F13
assert q["wrong_count"]==20 and q["wrong_mean"]==54.15 and q["mean_drop"]==6.02             # F13-F14
assert vals["sheets"]["mean2"]==60.17
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T1_6 verify PASS: COUNT=18 COUNTA=18 COUNTBLANK=2 SUM=1083 AVERAGE=60.17 absent 18/19/1 zeros 20/54.15")
