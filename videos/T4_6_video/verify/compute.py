#!/usr/bin/env python3
"""Recompute T4_6 values from deck synthetic CSVs; assert vs deck outputs."""
import csv, json, pathlib, statistics as st
from collections import Counter
V=pathlib.Path(__file__).resolve().parent.parent
DECK=pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W04/T4_6")
def rows(name):
    with open(DECK/"data"/name) as f: return list(csv.DictReader(f))
students=rows("students_synthetic.csv"); enrol=rows("enrolments_synthetic.csv")
quiz=rows("quiz_wide_synthetic.csv"); qinfo=rows("quiz_info_synthetic.csv")
assert len(students)==4 and len(enrol)==4
sids=[int(r["sid"]) for r in students]; esids=[int(r["sid"]) for r in enrol]
assert sids==[101,102,103,104] and esids==[101,101,102,105]
keys={"students_sid_distinct":len(set(sids)),"students_rows":4,
 "enrol_sid_distinct":len(set(esids)),"enrol_rows":4,
 "pair_distinct":len({(r["sid"],r["course"]) for r in enrol}),
 "course_distinct":len({r["course"] for r in enrol}),
 "stat1011_count":sum(r["course"]=="STAT1011" for r in enrol)}
assert keys=={"students_sid_distinct":4,"students_rows":4,"enrol_sid_distinct":3,
 "enrol_rows":4,"pair_distinct":4,"course_distinct":2,"stat1011_count":3}
cnt=Counter(esids); m=[cnt.get(s,0) for s in sids]
inner=sum(m); left=sum(max(1,x) for x in m)
assert m==[2,1,0,0] and inner==3 and left==5
# actual joins
inner_rows=[(s,e) for s in students for e in enrol if s["sid"]==e["sid"]]
left_rows=[]
for s in students:
    matches=[e for e in enrol if e["sid"]==s["sid"]]
    left_rows += [(s,e) for e in matches] or [(s,None)]
assert len(inner_rows)==3 and len(left_rows)==5
orphans={"left_unmatched":[s for s in sids if cnt.get(s,0)==0],
 "right_unmatched":[e for e in esids if e not in sids],
 "stat1011_before":3,"stat1011_after_inner":sum(e["course"]=="STAT1011" for _,e in inner_rows)}
assert orphans=={"left_unmatched":[103,104],"right_unmatched":[105],"stat1011_before":3,"stat1011_after_inner":2}
science_students=sum(r["faculty"]=="Science" for r in students)
science_left=sum(s["faculty"]=="Science" for s,_ in left_rows)
share={"science_students":science_students,"students":4,"student_share":science_students/4,
 "science_left_rows":science_left,"left_rows":5,"left_share":science_left/5}
assert share["student_share"]==0.5 and share["left_share"]==0.6
# duplicated student 101
dup=students+[students[0]]
dup_inner=[(s,e) for s in dup for e in enrol if s["sid"]==e["sid"]]
explosion={"m":2,"n":2,"rows_for_101":sum(s["sid"]=="101" for s,_ in dup_inner),
 "inner_before":3,"inner_after":len(dup_inner),"orders":3,"items":4,"orders_items_rows":12}
assert explosion["rows_for_101"]==4 and explosion["inner_after"]==5
# quiz wide -> long
long_rows=[]
for r in quiz:
    for q in (1,2,3):
        val=r[f"q{q}"]; long_rows.append({"student":r["student"],"quiz":q,
            "score":float(val) if val!="" else None})
scores=[r["score"] for r in long_rows if r["score"] is not None]
maxmark={int(r["quiz"]):float(r["max_mark"]) for r in qinfo}
pct=[100*r["score"]/maxmark[r["quiz"]] for r in long_rows if r["score"] is not None]
quiz_vals={"wide_rows":len(quiz),"occasions":3,"long_rows":len(long_rows),
 "non_missing":len(scores),"scores":scores,"mean_pct":st.mean(pct),
 "joined_rows":len(long_rows),"max_mark":10,"missing":[["Wong",2]]}
assert len(long_rows)==6 and len(scores)==5 and st.mean(pct)==76.0
dupcell={"scores":[7,9],"averaged":st.mean([7,9])}; assert dupcell["averaged"]==8.0
# verbatim deck outputs
py=(DECK/"outputs/join_reshape_audit_python.txt").read_text()
r=(DECK/"outputs/join_reshape_audit_r.txt").read_text()
for s in ["ledger predicts inner: 3 left: 5","actual inner rows: 3 actual left rows: 5",
 "left-unmatched students: [103, 104]","right-unmatched enrolments: [105]",
 "duplicated 101: inner rows 3 -> 5 rows for 101: 4",
 "Science share of students: 0.5 of left-join rows: 0.6",
 "long rows: 6 non-missing scores: 5","mean pct: 76.0",
 "duplicated cell averaged by pivot_table(): 8.0"]:
    assert s in py,s
assert "ledger predicts inner: 3  left: 5" in r
vals={"students":[{"sid":int(x["sid"]),"surname":x["surname"],"faculty":x["faculty"]} for x in students],
 "enrolments":[{"sid":int(x["sid"]),"course":x["course"]} for x in enrol],
 "keys":keys,"ledger":{"sids":sids,"m_i":m,"inner":inner,"left":left,
   "left_contrib":[max(1,x) for x in m]},
 "left_join":[{"sid":int(s["sid"]),"surname":s["surname"],"faculty":s["faculty"],
   "course":e["course"] if e else None} for s,e in left_rows],
 "orphans":orphans,"science_share":share,"explosion":explosion,
 "orders_items":{"orders":3,"items":4,"rows":12,"correct_key":"order_id","correct_rows":4},
 "quiz":quiz_vals,"duplicated_cell":dupcell,
 "source":"deck 4.6 v1.4 content.tex read in full (90 frames); synthetic CSVs recomputed; matches outputs/join_reshape_audit_{r,python}.txt verbatim values; gated exercise answers not used; B12 double-duplication variant is EXTENSION, unanswered"}
(V/"values.json").write_text(json.dumps(vals,indent=1)+"\n")
print("T4_6 verify PASS m",m,"inner/left",inner,left,"science",share,
 "explosion",explosion,"quiz",quiz_vals,"dupcell",dupcell)
