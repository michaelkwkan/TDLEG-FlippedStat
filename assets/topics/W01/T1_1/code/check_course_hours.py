# AI-generated code, checked by running. Run from the topic folder.
import platform
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__)
hours = pd.read_csv("data/course_hours.csv")
week1 = pd.read_csv("data/week1_topics.csv")
print("course_hours rows:", len(hours),
      "missing hours:", int(hours["hours"].isna().sum()))
print("week1_topics rows:", len(week1),
      "missing hours:", int(week1["hours"].isna().sum()))
core = hours.loc[hours["group"] == "core", "hours"].sum()
elec = sorted(hours.loc[hours["group"] == "elective", "hours"])
print(f"core total (h): {core:.2f}")
print(f"week 1 total (h): {week1['hours'].sum():.2f}")
print(f"electives total (h): {sum(elec):.2f}")
print(f"endorsement recomputed range (h): "
      f"{core + sum(elec[:2]):.2f} to {core + sum(elec[2:]):.2f}")
print("stated endorsement range (h): 134.99 to 137.82")
print(f"distinction total (h): {core + sum(elec):.2f}")
print(f"core at 8 h/week (weeks): {core / 8:.3f}")
