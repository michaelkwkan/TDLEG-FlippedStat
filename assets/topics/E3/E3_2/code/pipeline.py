# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4).
# Run from the topic directory: python3 code/pipeline.py
import pandas as pd

raw = pd.read_csv("data/mtr_commute_synthetic.csv")
print("rows read:", len(raw), "cols:", len(raw.columns))
print("missing per column:")
print(raw.isna().sum())
print("mode labels as read:")
print(raw["mode"].value_counts())
dedup = raw.drop_duplicates()
print("after exact-duplicate removal:", len(dedup))
dedup = dedup.assign(mode=dedup["mode"].str.lower())
print("mode labels after recode:")
print(dedup["mode"].value_counts())
keep = dedup["journey_min"].notna() & (dedup["journey_min"] > 0)
print("excluded, journey blank or <= 0:", int((~keep).sum()))
clean = dedup[keep]
print("analysed rows:", len(clean))
print(clean.groupby("mode")["journey_min"].agg(["count", "sum", "mean"]))
print("overall mean:", clean["journey_min"].mean(),
      "total:", clean["journey_min"].sum())
print("pandas version:", pd.__version__)
