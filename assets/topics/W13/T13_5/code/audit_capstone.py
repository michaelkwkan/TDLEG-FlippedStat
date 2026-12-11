# AI-generated code, checked by running
# (Python 3.12.3, pandas 2.1.4). Run from topic folder:
# python3 code/audit_capstone.py
import pandas as pd

df = pd.read_csv("data/capstone_audit_raw_synthetic.csv",
                 dtype={"faculty_code": str})
att = pd.read_csv("data/attendance_synthetic.csv")
print("rows_raw:", len(df))
print("duplicate_rows:",
      int(df.duplicated(subset="id").sum()))
df = df.drop_duplicates(subset="id")  # first copy
print("students_after_dedup:", len(df))
miss_out = df["outcome"].isna()
miss_hrs = df["hours"].isna()
print("missing_outcome:", int(miss_out.sum()))
print("missing_hours:", int(miss_hrs.sum()))
print("missing_both:", int((miss_out & miss_hrs).sum()))
complete = int((~miss_out & ~miss_hrs).sum())
print(f"complete_cases: {complete} "
      f"({100 * complete / len(df):.1f}%)")
for g in ["A", "B"]:
    sel = df["group"] == g
    print(f"outcome_missing_group_{g}: "
          f"{int(miss_out[sel].sum())}/{int(sel.sum())} "
          f"= {100 * miss_out[sel].mean():.1f}%")
fault_sci = df["faculty_code"] == "SCI"
fault_sleep = df["sleep_hours"] == -99
fault_age = (df["age"] < 10) | (df["age"] > 100)
affected = int((fault_sci | fault_sleep
                | fault_age).sum())
print(f"coding_faults: SCI={int(fault_sci.sum())} "
      f"sleep_-99={int(fault_sleep.sum())} "
      f"age_flag={int(fault_age.sum())} "
      f"affected_rows={affected}")
obs = df.loc[~miss_out, "prior_score"]
mis = df.loc[miss_out, "prior_score"]
print(f"prior_mean_outcome_observed: {obs.mean():.1f} "
      f"(n={len(obs)})")
print(f"prior_mean_outcome_missing: {mis.mean():.1f} "
      f"(n={len(mis)})")
m = df.merge(att, on="id", how="left",
             validate="one_to_one")
print(f"join: kept={len(m)} "
      f"matched={int(df['id'].isin(att['id']).sum())} "
      f"capstone_only="
      f"{int((~df['id'].isin(att['id'])).sum())} "
      f"second_only="
      f"{int((~att['id'].isin(df['id'])).sum())}")
# pandas mean() skips missing values by default
print("mean_outcome_default_pandas_skipna: "
      f"{df['outcome'].mean():.4f}")
print(f"sd_prior_pandas_ddof1: "
      f"{df['prior_score'].std():.4f}")
print(f"sd_prior_numpy_ddof0: "
      f"{df['prior_score'].to_numpy().std():.4f}")
