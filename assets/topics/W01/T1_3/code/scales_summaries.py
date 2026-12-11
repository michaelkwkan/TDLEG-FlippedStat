# AI-generated code, checked by running. Topic 1.3.
# Run: python3 code/scales_summaries.py (topic folder)
import platform
import pandas as pd
print("Python", platform.python_version(),
      "| pandas", pd.__version__)
f = pd.read_csv("data/faculty_survey_synthetic.csv")
s = pd.read_csv("data/satisfaction_synthetic.csv")
print("faculty rows:", len(f), "missing faculty:",
      int(f["faculty"].isna().sum()))
print("satisfaction rows:", len(s), "missing:",
      int(s["satisfaction_code"].isna().sum()))
f["faculty"] = pd.Categorical(
    f["faculty"],
    categories=["Arts", "Science", "Medicine"])
tab = f["faculty"].value_counts(sort=False)
print("faculty counts:",
      ", ".join(f"{k} {v}" for k, v in tab.items()))
print("faculty proportions:", ", ".join(
    f"{k} {v:.3f}" for k, v in (tab / len(f)).items()))
print("mode faculty:", tab.idxmax())
print("mean faculty code (trap):",
      f["faculty_code"].mean())
relabel = {"Arts": 3, "Science": 1, "Medicine": 2}
print("mean after relabelling (trap):",
      f["faculty"].astype(str).map(relabel).mean())
lev = ["Very dissatisfied", "Dissatisfied",
       "Neutral", "Satisfied", "Very satisfied"]
s["satisfaction_label"] = pd.Categorical(
    s["satisfaction_label"],
    categories=lev, ordered=True)
stab = s["satisfaction_label"].value_counts(
    sort=False)
print("satisfaction counts:",
      ", ".join(str(v) for v in stab))
print("satisfaction proportions:",
      ", ".join(f"{v:.3f}" for v in stab / len(s)))
cum = (stab / len(s)).cumsum()
print("cumulative proportions:",
      ", ".join(f"{v:.3f}" for v in cum))
print("median category:",
      lev[int((cum >= 0.5).to_numpy().argmax())])
print("mean satisfaction code (trap):",
      s["satisfaction_code"].mean())
recode = {1: 1, 2: 2, 3: 3, 4: 4, 5: 10}
print("mean after recoding 1,2,3,4,10 (trap):",
      s["satisfaction_code"].map(recode).mean())
print("value_counts() alone orders by frequency:",
      " | ".join(s["satisfaction_label"]
                 .value_counts().index.astype(str)))
print("cat.codes are 0-based; median code:",
      s["satisfaction_label"].cat.codes.median())
