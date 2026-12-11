# AI-generated code, checked by running. Run from topic folder.
import platform
import pandas as pd

print("Python", platform.python_version(),
      "| pandas", pd.__version__)
d = pd.read_csv("data/screening_counts_synthetic.csv")
print("rows:", len(d), "missing counts:",
      int(d["count"].isna().sum()))
print("total people n:", int(d["count"].sum()))
def get(cond, res):
    return int(d.loc[(d.condition == cond) &
                     (d.result == res), "count"].iloc[0])
tp, fn = get("yes", "positive"), get("yes", "negative")
fp, tn = get("no", "positive"), get("no", "negative")
n = int(d["count"].sum())
print(f"prevalence: {tp+fn}/{n} = {(tp+fn)/n:.3f}")
print(f"P(positive | condition): {tp}/{tp+fn} = "
      f"{tp/(tp+fn):.3f}")
print(f"false-positive rate: {fp}/{fp+tn} = "
      f"{fp/(fp+tn):.3f}")
print(f"P(condition | positive): {tp}/{tp+fp} = "
      f"{tp/(tp+fp):.3f}")
