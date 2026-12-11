# AI-generated code, checked by running. Run from the topic folder.
import platform
import pandas as pd

print("Python", platform.python_version(), "| pandas", pd.__version__)
hours = pd.read_csv("data/course_hours.csv")
week1 = pd.read_csv("data/week1_topics.csv")
spec = pd.read_csv("data/spec_hours.csv")
for name, frame in [("course_hours", hours), ("week1_topics", week1),
                    ("spec_hours", spec)]:
    print(name, "rows:", len(frame),
          "missing hours:", int(frame["hours"].isna().sum()))
core = hours.loc[hours["group"] == "core", "hours"].sum()
elec = sorted(hours.loc[hours["group"] == "elective", "hours"])
print(f"content-derived core total (h): {core:.2f}")
print(f"week 1 total (h): {week1['hours'].sum():.2f}")
print(f"content-derived electives total (h): {sum(elec):.2f}")
print(f"content-derived endorsement recomputed range (h): "
      f"{core + sum(elec[:2]):.2f} to {core + sum(elec[2:]):.2f}")
print("content-derived stated endorsement range (h): 134.99 to 137.82")
print(f"content-derived distinction total (h): {core + sum(elec):.2f}")
spec_core = spec.loc[spec["group"] == "core", "hours"].sum()
spec_elec = sorted(spec.loc[spec["group"] == "elective", "hours"])
print(f"spec-basis core total (h): {spec_core:.2f}")
print(f"spec-basis endorsement recomputed range (h): "
      f"{spec_core + sum(spec_elec[:2]):.2f} to "
      f"{spec_core + sum(spec_elec[2:]):.2f}")
print("spec-basis endorsement originally stated (h): 131 to 133.75")
print("spec-basis endorsement corrected range (h): 130.00 to 133.75")
print(f"core at 8 h/week (weeks): {core / 8:.3f}")
