"""Deterministic synthetic data for Topic E2.4 (no randomness)."""
import csv

def write(path, header, rows):
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows([header] + rows)

# Cohort: 800 exposed (64 cases), 1200 unexposed (48 cases), 5 years.
rows = ([[1, 1]] * 64 + [[1, 0]] * 736 +
        [[0, 1]] * 48 + [[0, 0]] * 1152)
write("data/drinks_cohort_synthetic.csv",
      ["daily_sugary_drinks", "new_diabetes"], rows)
# Case-control from same cohort: all 112 cases, one quarter of non-cases.
rows = ([[1, 1]] * 64 + [[1, 0]] * 184 +
        [[0, 1]] * 48 + [[0, 0]] * 288)
write("data/drinks_casecontrol_synthetic.csv",
      ["daily_sugary_drinks", "case"], rows)
write("data/person_time_synthetic.csv",
      ["group", "new_cases", "person_years"],
      [["daily", 64, 3800], ["not_daily", 48, 5900]])
write("data/prevalence_survey_synthetic.csv",
      ["existing_cases", "population"], [[46, 1000]])
write("data/prevalence_scenarios_synthetic.csv",
      ["scenario", "incidence_per_1000_year", "mean_duration_years"],
      [["baseline", 5, 5], ["double_incidence", 10, 5],
       ["double_duration", 5, 10]])
# Transfer cohort: 240 night-shift (36 cases), 360 day-shift (27 cases).
rows = ([[1, 1]] * 36 + [[1, 0]] * 204 +
        [[0, 1]] * 27 + [[0, 0]] * 333)
write("data/transfer_shift_synthetic.csv",
      ["night_shift", "new_hypertension"], rows)
print("data written")
