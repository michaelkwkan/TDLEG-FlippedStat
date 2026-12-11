"""Figure CSVs from the shipped data (never hand-typed heights)."""
import pandas as pd

d = pd.read_csv("data/drinks_cohort_synthetic.csv")
cc = pd.read_csv("data/drinks_casecontrol_synthetic.csv")
for name, df, out in [("cohort", d, "new_diabetes"),
                      ("casecontrol", cc, "case")]:
    risk = df.groupby("daily_sugary_drinks")[out].mean() * 100
    dx = -0.19 if name == "cohort" else 0.19
    pd.DataFrame({"x": [1 + dx, 2 + dx],
                  "pct": [round(risk.loc[1], 1), round(risk.loc[0], 1)],
                  "label": [f"{risk.loc[1]:.1f}\\%",
                            f"{risk.loc[0]:.1f}\\%"]}
                 ).to_csv(f"data/fig_risks_{name}.csv", index=False)
pt = pd.read_csv("data/person_time_synthetic.csv")
rate = pt["new_cases"] / pt["person_years"] * 1000
pd.DataFrame({"x": [1, 2], "rate": [round(v, 1) for v in rate],
              "label": [f"{v:.1f}" for v in rate]}
             ).to_csv("data/fig_rates.csv", index=False)
sc = pd.read_csv("data/prevalence_scenarios_synthetic.csv")
odds = sc["incidence_per_1000_year"] / 1000 * sc["mean_duration_years"]
prev = odds / (1 + odds) * 100
pd.DataFrame({"x": [1, 2, 3], "pct": [round(v, 2) for v in prev],
              "label": [f"{v:.2f}" + chr(92) + "%" for v in prev]}
             ).to_csv("data/fig_prevalence.csv", index=False)
print("figure CSVs written")
