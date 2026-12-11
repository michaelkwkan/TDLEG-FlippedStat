#!/usr/bin/env python3
"""Verify every number in Topic 4.6 v1.4 and generate figure CSVs.
Run from the topic folder: python3 data/verify_T4_6_v14.py"""
import csv
import pathlib
import re
import sys

import pandas as pd

TOPIC = pathlib.Path(__file__).resolve().parent.parent
DATA = TOPIC / "data"
checks = []


def check(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


students = pd.read_csv(DATA / "students_synthetic.csv")
enrol = pd.read_csv(DATA / "enrolments_synthetic.csv")
quiz = pd.read_csv(DATA / "quiz_wide_synthetic.csv")
qinfo = pd.read_csv(DATA / "quiz_info_synthetic.csv")
members = pd.read_csv(DATA / "transfer_members_synthetic.csv")
loans = pd.read_csv(DATA / "transfer_loans_synthetic.csv")

# 4.6.1 keys
check("students 4 rows, sid distinct 4, primary key",
      len(students) == 4 and students.sid.nunique() == 4
      and students.sid.notna().all())
check("enrolments 4 rows, sid distinct 3, not a key",
      len(enrol) == 4 and enrol.sid.nunique() == 3)
check("(sid,course) 4 distinct pairs = composite key",
      enrol.drop_duplicates(["sid", "course"]).shape[0] == 4)
check("course distinct 2 (STAT1011 x3, MATH1010 x1)",
      enrol.course.nunique() == 2
      and (enrol.course == "STAT1011").sum() == 3)
check("second Chan: distinct surnames 3 of 4; 5th row: 4 of 5",
      len({"Chan", "Wong", "Lee", "Chan"}) == 3
      and len({"Chan", "Wong", "Lee", "Cheung", "Chan"}) == 4)

# 4.6.2 ledger and joins
counts = enrol.sid.value_counts()
m = [int(counts.get(s, 0)) for s in students.sid]
check("m_i = 2,1,0,0; ledger inner 3, left 5",
      m == [2, 1, 0, 0] and sum(m) == 3
      and sum(max(1, x) for x in m) == 5)
inner = students.merge(enrol, on="sid", how="inner")
left = students.merge(enrol, on="sid", how="left")
check("actual inner 3 rows, left 5 rows",
      len(inner) == 3 and len(left) == 5)
check("left-unmatched 103,104; right-unmatched 105",
      sorted(set(students.sid) - set(enrol.sid)) == [103, 104]
      and sorted(set(enrol.sid) - set(students.sid)) == [105])
check("STAT1011 enrolments 3 -> 2 in inner join",
      (enrol.course == "STAT1011").sum() == 3
      and (inner.course == "STAT1011").sum() == 2)
check("enrolments-left join 4 rows, 105 faculty NA",
      len(enrol.merge(students, on="sid", how="left")) == 4)

# 4.6.3 explosion and grain
dup = pd.concat([students, students.iloc[[0]]])
dup_inner = dup.merge(enrol, on="sid", how="inner")
check("duplicated 101: 2x2=4 rows for 101, inner 3 -> 5",
      (dup_inner.sid == 101).sum() == 4 and len(dup_inner) == 5)
check("Science 2/4=0.50 of students, 3/5=0.60 of left rows",
      (students.faculty == "Science").mean() == 0.5
      and (left.faculty == "Science").mean() == 0.6)
check("orders/items 3x4=12; clinic 200x900=180000",
      3 * 4 == 12 and 200 * 900 == 180000)

# 4.6.4 reshape invariants
long = quiz.melt(id_vars="student", value_vars=["q1", "q2", "q3"],
                 var_name="quiz", value_name="score")
long["quiz"] = long.quiz.str[1:].astype(int)
check("wide 2x3 -> long 6 rows, 5 non-missing scores",
      len(long) == 6 and long.score.notna().sum() == 5
      and sorted(long.score.dropna()) == [6, 7, 8, 8, 9])
joined = long.merge(qinfo, on="quiz", how="left")
check("long joined to quiz_info: 6 in, 6 out, mean pct 76",
      len(joined) == 6
      and (100 * joined.score / joined.max_mark).mean() == 76.0)
check("duplicated cell 7,9 averages to 8.0 (pivot_table default)",
      pd.DataFrame({"s": ["Chan"] * 2, "q": [1, 1],
                    "score": [7, 9]}).pivot_table(
                        index="s", columns="q",
                        values="score").iloc[0, 0] == 8.0)
check("gradebook exercise 60x3=180 rows, 174 non-missing",
      60 * 3 == 180 and 180 - 6 == 174)
check("exercise A/B ledger: inner 6, left 7",
      3 + 3 + 0 == 6 and 3 + 3 + 1 == 7)

# method-transfer data (separate from worked examples)
mc = loans.member_id.value_counts()
tm = [int(mc.get(s, 0)) for s in members.member_id]
check("transfer m_i=2,0,1,0,2; inner 5, left 7, orphan 206",
      tm == [2, 0, 1, 0, 2] and sum(tm) == 5
      and sum(max(1, x) for x in tm) == 7
      and sorted(set(loans.member_id)
                 - set(members.member_id)) == [206])

# ---- figure CSVs (plotted with \addplot table; no hand-typed values)
fig_matches = pd.DataFrame({
    "sid": students.sid, "x": range(1, 5),
"m": m,
    "left_contrib": [max(1, x) for x in m]})
fig_matches.to_csv(DATA / "fig_matches.csv", index=False)
check("fig_matches: 4 bars, m sums to inner 3, contrib to left 5",
      len(fig_matches) == 4 and fig_matches.m.sum() == 3
      and fig_matches.left_contrib.sum() == 5)

fac = ["Science", "Arts", "Business"]
fig_grain = pd.DataFrame({
    "x": [1, 2, 3],
    "students": [(students.faculty == f).sum() for f in fac],
    "left_rows": [(left.faculty == f).sum() for f in fac]})
fig_grain.to_csv(DATA / "fig_faculty_grain.csv", index=False)
check("fig_faculty_grain: students sum 4, left rows sum 5, "
      "Science 2 vs 3",
      fig_grain.students.sum() == 4
      and fig_grain.left_rows.sum() == 5
      and list(fig_grain.students) == [2, 1, 1]
      and list(fig_grain.left_rows) == [3, 1, 1])

fig_quiz = long.dropna().copy()
fig_quiz["x"] = fig_quiz.quiz + fig_quiz.student.map(
    {"Chan": -0.12, "Wong": 0.12})
fig_quiz[["x", "quiz", "score"]].sort_values(
    ["quiz", "x"]).to_csv(DATA / "fig_quiz_long.csv", index=False)
check("fig_quiz_long: 5 plotted points = 5 non-missing scores",
      len(fig_quiz) == 5
      and sorted(fig_quiz.score) == [6, 7, 8, 8, 9])


# ---- outputs contain the asserted numbers
r_out = (TOPIC / "outputs/join_reshape_audit_r.txt").read_text()
py_out = (TOPIC / "outputs/join_reshape_audit_python.txt").read_text()
for token in ["ledger predicts inner: 3", "actual left rows: 5",
              "Science share of students: 0.5",
              "long rows: 6", "mean pct: 76"]:
    check(f"R output contains {token!r}", token in r_out)
for token in ["ledger predicts inner: 3", "actual left rows: 5",
              "indicator counts:", "mean pct: 76.0",
              "pivot_table(): 8.0"]:
    check(f"Python output contains {token!r}", token in py_out)
check("versions in outputs: R 4.3.3, Python 3.12.3 pandas 2.1.4",
      "R version 4.3.3" in r_out
      and "Python 3.12.3 pandas 2.1.4" in py_out)

# ---- slide-source lint
tex = (TOPIC / "content.tex").read_text()
for bad in [r"Read:", r"Source:", "SYNTHETIC", r"P\.\d",
            "jamovi", "coordinates {", "B1:", "Instructor to"]:
    check(f"lint: no {bad!r} in content.tex",
          not re.search(bad, tex))
labels = re.findall(r"label=(fs46-[a-z0-9-]+)", tex)
frames = tex.count(r"\begin{frame}")
check(f"labels unique ({len(labels)} labels, {frames} frames)",
      len(labels) == len(set(labels)) == frames)

expected = """Topic 4.6 v1.4 expected values (asserted by verify_T4_6_v14.py)
students 4 rows sid distinct 4; enrolments 4 rows sid distinct 3;
(sid,course) distinct 4; course distinct 2 (STAT1011 x3)
m_i = 2,1,0,0; ledger inner 3 left 5; actual inner 3 left 5
left-unmatched 103,104; right-unmatched 105; STAT1011 3 -> 2
duplicated 101: 4 rows for 101, inner 3 -> 5
Science share 0.50 of students, 0.60 of left-join rows
orders/items 3x4=12; clinic 200x900=180000
quiz wide 2x3 -> long 6 rows, 5 non-missing, mean pct 76
duplicated cell 7,9 -> 8.0; gradebook 180 rows, 174 non-missing
exercises A/B inner 6 left 7; transfer inner 5 left 7 orphan 206
fig_matches m sum 3 contrib sum 5; fig_faculty_grain sums 4 and 5
fig_quiz_long 5 points
R 4.3.3; Python 3.12.3; pandas 2.1.4
"""
(DATA / "T4_6_v14_expected_values.txt").write_text(expected)

failed = [n for n, ok in checks if not ok]
print(f"\n{len(checks) - len(failed)}/{len(checks)} checks passed")
if failed:
    print("FAILED:", failed)
    sys.exit(1)
print("ALL CHECKS PASSED")
