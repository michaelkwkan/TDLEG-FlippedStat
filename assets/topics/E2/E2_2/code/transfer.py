import platform
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/transfer_canteen_synthetic.csv")
print("rows:", len(d), "| missing cells:", int(d.isna().sum().sum()))
tab = pd.crosstab(d["cohort"], d["lunch_source"])
print("counts:"); print(tab.to_string())
print("row % within cohort:")
print((pd.crosstab(d["cohort"], d["lunch_source"],
       normalize="index") * 100).round(1).to_string())
sat = d["satisfaction"].value_counts().sort_index()
print("satisfaction counts 1-5:", sat.tolist())
print("share scoring 4-5:", f"{sat.loc[4:].sum()}/{len(d)} = "
      f"{sat.loc[4:].sum() / len(d) * 100:.1f}%")
print(d.groupby("cohort")["skipped_lunch"].agg(["sum", "count", "mean"])
      .round(3).to_string())
