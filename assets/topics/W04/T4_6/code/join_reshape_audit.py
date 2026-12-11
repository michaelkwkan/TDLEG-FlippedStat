# Join and reshape audit: keys, ledger, explosion, grain,
# wide-to-long invariants. pandas. Run from topic folder.
import platform
import pandas as pd

print("Python", platform.python_version(),
      "pandas", pd.__version__)
students = pd.read_csv("data/students_synthetic.csv")
enrol = pd.read_csv("data/enrolments_synthetic.csv")
quiz = pd.read_csv("data/quiz_wide_synthetic.csv")
qinfo = pd.read_csv("data/quiz_info_synthetic.csv")
for nm, d in [("students", students), ("enrol", enrol),
              ("quiz", quiz), ("qinfo", qinfo)]:
    print(nm, "rows:", len(d), "missing cells:",
          int(d.isna().sum().sum()))
# 4.6.1 uniqueness checks: distinct count vs rows, no NA
def uniq(s):
    return bool(s.notna().all() and s.is_unique)
print("students sid is a primary key:",
      uniq(students["sid"]), "distinct:",
      students["sid"].nunique())
print("enrolments sid is a primary key:",
      uniq(enrol["sid"]), "distinct:",
      enrol["sid"].nunique())
pair = list(zip(enrol["sid"], enrol["course"]))
print("(sid, course) is a composite key:",
      len(set(pair)) == len(pair), "distinct:",
      len(set(pair)))
# 4.6.2 ledger: matches m_i per student, predict, then join
counts = enrol["sid"].value_counts()
m = [int(counts.get(s, 0)) for s in students["sid"]]
print("matches m_i for 101,102,103,104:",
      ",".join(map(str, m)))
print("ledger predicts inner:", sum(m),
      "left:", sum(max(1, x) for x in m))
inner = students.merge(enrol, on="sid", how="inner",
                       validate="one_to_many")
left = students.merge(enrol, on="sid", how="left",
                      validate="one_to_many",
                      indicator=True)
print("actual inner rows:", len(inner),
      "actual left rows:", len(left))
print("left-unmatched students:",
      sorted(set(students["sid"]) - set(enrol["sid"])))
print("right-unmatched enrolments:",
      sorted(set(enrol["sid"]) - set(students["sid"])))
print("STAT1011 enrolments before/after inner join:",
      int((enrol["course"] == "STAT1011").sum()), "/",
      int((inner["course"] == "STAT1011").sum()))
print("indicator counts:",
      left["_merge"].value_counts().to_dict())
# 4.6.3 duplicated key: student 101 copied once
dup = pd.concat([students, students.iloc[[0]]])
dup_inner = dup.merge(enrol, on="sid", how="inner")
print("duplicated 101: inner rows", len(inner), "->",
      len(dup_inner), "rows for 101:",
      int((dup_inner["sid"] == 101).sum()))
# grain change: Science share of students vs left rows
print("Science share of students:",
      (students["faculty"] == "Science").mean(),
      "of left-join rows:",
      (left["faculty"] == "Science").mean())
# 4.6.4 wide to long, keeping the missing occasion
long = quiz.melt(id_vars="student",
                 value_vars=["q1", "q2", "q3"],
                 var_name="quiz", value_name="score")
long["quiz"] = long["quiz"].str[1:].astype(int)
print("long rows:", len(long), "non-missing scores:",
      int(long["score"].notna().sum()))
joined = long.merge(qinfo, on="quiz", how="left",
                    validate="many_to_one")
pct = 100 * joined["score"] / joined["max_mark"]
print("long joined to quiz_info rows:", len(joined),
      "mean pct:", pct.mean())
# duplicated cell 7 and 9: pivot_table averages by default
cells = pd.DataFrame({"student": ["Chan", "Chan"],
                      "quiz": [1, 1], "score": [7, 9]})
print("duplicated cell averaged by pivot_table():",
      cells.pivot_table(index="student",
                        columns="quiz",
                        values="score").iloc[0, 0])
print("No randomness, so no seed is needed.")
