# AI-generated code, checked by running. Topic 2.1 tidy-rectangle check.
# Run from this topic folder: python3 code/check_rectangle.py
import platform
import pandas as pd
print("Python", platform.python_version(), "| pandas", pd.__version__)
d = pd.read_csv("data/survey_synthetic.csv", encoding="utf-8")
print("dimensions (rows x cols):", d.shape[0], "x", d.shape[1])
print("columns:", ", ".join(d.columns))
print(d.dtypes.to_string())     # guessed types: check sleep_hours!
print("unique id:", d["id"].nunique(),
      " duplicated id:", int(d["id"].duplicated().sum()))
print("sleep blank/NaN:", int(d["sleep_hours"].isna().sum()),
      " unknown:", int((d["sleep_hours"] == "unknown").sum()))
print("commute -99 code:", int((d["commute_min"] == -99).sum()))
sleep = pd.to_numeric(d["sleep_hours"], errors="coerce")  # -> NaN
print("valid sleep:", int(sleep.notna().sum()),
      " valid commute:", int((d["commute_min"] != -99).sum()))
print(d["faculty"].value_counts().to_string())  # by count, not A-Z
print("grain check: rows == unique id?", len(d) == d["id"].nunique())
