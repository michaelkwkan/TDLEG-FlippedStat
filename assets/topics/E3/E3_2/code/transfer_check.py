# AI-generated code, checked by running (Python 3.12.3, pandas 2.1.4).
import numpy as np
import pandas as pd

raw = pd.read_csv("data/canteen_queue_synthetic.csv")
print("rows read:", len(raw))
dedup = raw.drop_duplicates()
print("after exact-duplicate removal:", len(dedup))
dedup = dedup.assign(outlet=dedup["outlet"].str.lower())
clean = dedup[dedup["wait_min"].notna() & (dedup["wait_min"] > 0)]
print("analysed rows:", len(clean))
print(clean.groupby("outlet")["wait_min"].agg(
    ["count", "mean", "std"]))
print("numpy std default (ddof=0):")
print(clean.groupby("outlet")["wait_min"].apply(np.std))
print("overall mean:", clean["wait_min"].mean())
