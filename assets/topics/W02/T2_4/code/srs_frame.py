# AI-generated code, checked by running. Topic 2.4: SRS from a frame.
# Run from this topic folder: python3 code/srs_frame.py
import sys
import numpy as np
import pandas as pd
print("Python", sys.version.split()[0], "| pandas", pd.__version__,
      "| numpy", np.__version__)
d = pd.read_csv("data/park_frame_synthetic.csv")  # synthetic teaching data
print("rows in file:", len(d))
print("missing exercise_min (-99):", int((d.exercise_min == -99).sum()))
print("duplicate resident_id rows:", int(d.resident_id.duplicated().sum()))
print("ineligible rows:", int((d.eligible != "yes").sum()))
f = d[d.eligible == "yes"].drop_duplicates("resident_id")  # clean frame
print("clean frame N:", len(f))
print("frame support proportion:", round(f.supports_park.mean(), 4))
rng = np.random.default_rng(2026)   # Generator; not R's algorithm
idx = rng.choice(len(f), size=36, replace=False)  # without replacement
s = f.iloc[idx]
print("sample n:", len(s), "inclusion prob:", 36 / len(f))
print("sample support proportion:", round(s.supports_park.mean(), 4))
print("sample district counts:"); print(s.district.value_counts().sort_index())
print("frame district counts:"); print(f.district.value_counts().sort_index())
ex = s.loc[s.exercise_min != -99, "exercise_min"]  # drop missing code
print("sample exercise mean, valid", len(ex), ":", round(ex.mean(), 2))
