# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4).
import pandas as pd

df = pd.read_csv("data/capstone_audit_raw_synthetic.csv",
                 dtype={"faculty_code": str})
att = pd.read_csv("data/attendance_synthetic.csv")
df = df.drop_duplicates(subset="id")
# Follow-up 1: affected rows, not the fault sum.
fault = ((df["faculty_code"] == "SCI") | (df["sleep_hours"] == -99)
         | (df["age"] < 10) | (df["age"] > 100))
print("affected_rows_not_fault_sum:", int(fault.sum()), "not 9+7+2=18")
# Follow-up 2: the missing-value default behind the outcome mean.
print(f"mean_outcome_skipna_True: {df['outcome'].mean():.4f} "
      f"over {int(df['outcome'].count())} observed")
print(f"mean_outcome_skipna_False: {df['outcome'].mean(skipna=False)}")
# Follow-up 3: left join keeps 240 rows; inner join would keep 235.
print("left_join_rows:", len(df.merge(att, on="id", how="left")),
      "inner_join_rows:", len(df.merge(att, on="id", how="inner")))
