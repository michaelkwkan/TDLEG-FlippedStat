# AI-generated code, checked by running. Run: python3 code/import_check.py
import platform, pandas as pd
print("Python", platform.python_version(), "| pandas", pd.__version__)
raw = pd.read_csv("data/w02_survey_synthetic.csv")  # naive: types guessed
print("dims rows x cols:", raw.shape[0], "x", raw.shape[1])
print("types:", "; ".join(str(t) for t in raw.dtypes))
print("unique/duplicated ids:", raw["id"].nunique(),
      int(raw["id"].duplicated().sum()))
print("sleep blank/unknown:", int(raw["sleep_hours"].isna().sum()),
      int((raw["sleep_hours"] == "unknown").sum()))
print("commute -99 codes:", int((raw["commute_min"] == -99).sum()))
print("BEFORE commute mean/n:", round(raw["commute_min"].mean(), 2),
      int(raw["commute_min"].notna().sum()))
d = pd.read_csv("data/w02_survey_synthetic.csv",  # declare remaining codes
                na_values={"sleep_hours": ["unknown"],
                           "commute_min": [-99]})  # blank/NA default NaN
d["faculty"] = d["faculty"].astype("category")  # nominal: category levels
print("AFTER types sleep/commute/faculty:", d["sleep_hours"].dtype,
      d["commute_min"].dtype, d["faculty"].dtype)
print("missing by column:", d.isna().sum().tolist())
print("usable n by column:", d.notna().sum().tolist())
print("usable both sleep+commute:",
      int(d[["sleep_hours", "commute_min"]].notna().all(axis=1).sum()))
sm = lambda x: [round(v, 2) for v in (x.mean(), x.median(), x.std(),
                                      x.min(), x.max())]  # std: ddof=1
print("AFTER sleep mean/med/sd/range:", sm(d["sleep_hours"]))
print("AFTER commute mean/med/sd/range:", sm(d["commute_min"]))
print("faculty counts:", d["faculty"].value_counts().to_dict())
print("year counts:", d["year"].value_counts().sort_index().to_dict(),
      "satisfaction range:", d["satisfaction_1to5"].min(),
      d["satisfaction_1to5"].max())  # partitions must total 60
