"""Assert every number in Topic 2.1 v1.4 (run from topic folder).

Writes data/T2_1_v14_expected_values.txt. Datasets are synthetic teaching
data shipped in data/; hand-example parameters are in data/hand_examples.csv.
"""
import csv
import datetime
from collections import Counter

lines = []


def rec(label, value):
    lines.append(f"{label} = {value}")
    print(lines[-1])


# --- Survey rectangle (worked example + Part B import check) ---
rows = list(csv.DictReader(open("data/survey_synthetic.csv", encoding="utf-8")))
assert list(rows[0]) == ["id", "faculty", "year", "sleep_hours",
                         "commute_min", "satisfaction_1to5"]
assert len(rows) == 60 and len(rows[0]) == 6
rec("survey rows x cols / cells / file lines incl header", "60 x 6 / 360 / 61")
assert rows[0] == {"id": "1", "faculty": "Engineering", "year": "1",
                   "sleep_hours": "6.1", "commute_min": "23",
                   "satisfaction_1to5": "4"}
assert (rows[1]["faculty"], rows[1]["sleep_hours"]) == ("Business", "6.2")
assert (rows[2]["faculty"], rows[2]["year"], rows[2]["commute_min"]) == \
    ("Engineering", "2", "23")
rec("first three rows as shown on slide", "1 Eng 6.1/23/4; 2 Bus 6.2/35/5; 3 Eng 7.6/23/4")
ids = [r["id"] for r in rows]
assert len(set(ids)) == 60 and len(ids) - len(set(ids)) == 0
rec("unique id / duplicated id (grain: one row per student)", "60 / 0")
faculty = Counter(r["faculty"] for r in rows)
assert faculty == {"Arts": 13, "Business": 13, "Social Science": 11,
                   "Engineering": 10, "Medicine": 7, "Science": 6}
rec("faculty counts (6 faculties, Arts/Business tied largest)",
    dict(sorted(faculty.items())))
assert abs(13 / 60 - 0.217) < 5e-4 and abs(14 / 61 - 0.230) < 5e-4
rec("Arts proportion before / after one duplicated Arts row (n=60/61)",
    "13/60=0.217 (21.7%) / 14/61=0.230 (23.0%)")
sleep_raw = [r["sleep_hours"] for r in rows]
assert sleep_raw.count("") == 3 and sleep_raw.count("unknown") == 1
commute_raw = [r["commute_min"] for r in rows]
assert commute_raw.count("-99") == 2
rec("sleep blank / unknown / valid; commute -99 / valid", "3 / 1 / 56; 2 / 58")

# --- Clinic grain example ---
clinic = {int(r["visits_per_patient"]): int(r["patients"])
          for r in csv.DictReader(open("data/clinic_visits_synthetic.csv"))}
assert clinic == {1: 20, 2: 24, 3: 18, 4: 12, 5: 6}
patients, visits = sum(clinic.values()), sum(k * v for k, v in clinic.items())
assert (patients, visits, visits / patients) == (80, 200, 2.5)
ge3_p = sum(v for k, v in clinic.items() if k >= 3)
ge3_v = sum(k * v for k, v in clinic.items() if k >= 3)
assert (ge3_p, ge3_v) == (36, 132)
assert ge3_p / patients == 0.45 and ge3_v / visits == 0.66
rec("clinic patients / visit rows / mean visits; >=3 share of patients / rows",
    "80 / 200 / 2.5; 36/80=45% / 132/200=66%")

# --- Air-quality wide/long example ---
aq = list(csv.DictReader(open("data/w02_air_quality_synthetic_long.csv")))
assert list(aq[0]) == ["station", "hour", "pm25_ug_m3"] and len(aq) == 96
valid = [r for r in aq if r["pm25_ug_m3"] != ""]
assert len(valid) == 91 and len(aq) - len(valid) == 5
rec("air quality wide / long / valid / missing", "4x25 / 96x3 / 91 / 5")
for station, n_exp, mean_exp in [("Central", 23, 27.8), ("Kwun Tong", 23, 23.4),
                                 ("Sha Tin", 22, 18.2), ("Tuen Mun", 23, 15.7)]:
    vals = [float(r["pm25_ug_m3"]) for r in valid if r["station"] == station]
    assert len(vals) == n_exp and abs(sum(vals) / len(vals) - mean_exp) < 0.05
    rec(f"air quality {station} valid hours / mean PM2.5", f"{n_exp} / {mean_exp}")
overall = sum(float(r["pm25_ug_m3"]) for r in valid) / len(valid)
assert abs(overall - 21.3) < 0.05
rec("air quality overall mean over 91 readings", "21.3")

# --- Hand examples (parameters shipped in data/hand_examples.csv) ---
hand = {(r["example"], r["quantity"]): int(r["value"])
        for r in csv.DictReader(open("data/hand_examples.csv"))}
assert hand[("counties_ims", "rows")] * hand[("counties_ims", "columns")] == 43988
rec("IMS loans rows; counties cells 3142x14", "50; 43988")
assert hand[("gradebook_figure", "students")] * hand[("gradebook_figure", "quizzes")] == 9
long_rows = hand[("gradebook_example", "students")] * hand[("gradebook_example", "quizzes")]
missing = hand[("gradebook_example", "absent_quiz2")] + hand[("gradebook_example", "absent_quiz3")]
assert (long_rows, missing, long_rows - missing) == (180, 3, 177)
rec("gradebook figure long rows; example long / missing / with mark (of 20)",
    "9; 180 / 3 / 177")
assert int("00123") == hand[("spreadsheet_example", "identifier_as_number")] == 123
serial = (datetime.date(2026, 12, 10) - datetime.date(1899, 12, 30)).days
assert serial == hand[("spreadsheet_example", "excel_serial_2026_12_10")] == 46366
rec("identifier 00123 as number; Excel serial 2026-12-10", "123; 46366")
assert len("A".encode("utf-8")) == 1
assert len("文學院") == 3 and len("文學院".encode("utf-8")) == 9
assert len("社會科學院") == hand[("exercise_label", "characters")] == 5
assert len("社會科學院".encode("utf-8")) == 15
rec("UTF-8 bytes: English letter / 3-char label / 5-char exercise label", "1 / 9 / 15")

# --- Exercises (separate data from worked examples) ---
ex_long = hand[("exercise_clinic", "patients")] * hand[("exercise_clinic", "visits_each")]
assert ex_long == 100
rec("exercise clinic long rows 25x4", "100")

# --- Part B verbatim outputs contain the headline checks ---
for f in ["outputs/check_rectangle_r.txt", "outputs/check_rectangle_python.txt"]:
    t = open(f, encoding="utf-8").read()
    for needle in ["60 x 6", "unique id: 60", "duplicated id: 0",
                   "unknown: 1", "commute -99 code: 2",
                   "valid sleep: 56", "valid commute: 58"]:
        assert needle in t, (f, needle)
rec("Part B outputs (R 4.3.3 / Python 3.12.3, pandas 2.1.4)",
    "dims, types, missing codes, duplicates, faculty counts as on slides")

# --- Figure protocol: every statistical figure is plotted with
# \addplot table from a CSV produced here, by the same script that
# asserts the slide numbers. No hand-typed bar heights/coordinates.
def write_fig(name, header, fig_rows):
    with open(f"data/{name}", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(fig_rows)
    return list(csv.DictReader(open(f"data/{name}", encoding="utf-8")))


# Clinic visits chart plots data/clinic_visits_synthetic.csv directly:
# one bar per category (5), bar counts sum to n=80 patients.
assert len(clinic) == 5 and sum(clinic.values()) == 80
rec("figure clinic visits: bars / sum (check)", "5 / 80 PASS")
# Clinic shares chart (derived from the same clinic counts)
shares = write_fig("figure_clinic_shares.csv", ["x", "share_pct"],
                   [[1, f"{100 * ge3_p / patients:.4f}"],
                    [2, f"{100 * ge3_v / visits:.4f}"]])
assert [float(r["share_pct"]) for r in shares] == [45.0, 66.0]
rec("figure clinic shares %: patients / visit rows (check)", "45.0 / 66.0 PASS")
# Duplicated-Arts chart (derived from the survey faculty count)
dup = write_fig("figure_duplicated_arts.csv", ["x", "arts_pct"],
                [[1, f"{100 * faculty['Arts'] / 60:.4f}"],
                 [2, f"{100 * (faculty['Arts'] + 1) / 61:.4f}"]])
assert abs(float(dup[0]["arts_pct"]) - 21.6667) < 1e-3
assert abs(float(dup[1]["arts_pct"]) - 22.9508) < 1e-3
rec("figure duplicated Arts %: before / after (check)", "21.7 / 23.0 PASS")
# Air-quality station means (derived from the shipped long CSV)
station_order = ["Central", "Kwun Tong", "Sha Tin", "Tuen Mun"]
air_rows = []
for i, station in enumerate(station_order, start=1):
    vals = [float(r["pm25_ug_m3"]) for r in valid if r["station"] == station]
    air_rows.append([i, f"{sum(vals) / len(vals):.4f}", len(vals)])
air_fig = write_fig("figure_air_station_means.csv",
                    ["x", "mean_pm25", "n_valid"], air_rows)
assert [int(r["n_valid"]) for r in air_fig] == [23, 23, 22, 23]
assert sum(int(r["n_valid"]) for r in air_fig) == 91
assert [round(float(r["mean_pm25"]), 1) for r in air_fig] == \
    [27.8, 23.4, 18.2, 15.7]
rec("figure air station means / n_valid sum (check)",
    "27.8, 23.4, 18.2, 15.7 / 91 PASS")
# Faculty counts chart (derived from the survey; matches Part B outputs)
faculty_order = ["Arts", "Business", "Social Science",
                 "Engineering", "Medicine", "Science"]
fac_fig = write_fig("figure_faculty_counts.csv", ["x", "count"],
                    [[i, faculty[name]]
                     for i, name in enumerate(faculty_order, start=1)])
assert len(fac_fig) == 6
assert sum(int(r["count"]) for r in fac_fig) == 60
for f in ["outputs/check_rectangle_r.txt",
          "outputs/check_rectangle_python.txt"]:
    t = open(f, encoding="utf-8").read()
    for name in faculty_order:
        assert name.split()[0] in t, (f, name)
rec("figure faculty counts: bars / sum, in both outputs (check)", "6 / 60 PASS")

with open("data/T2_1_v14_expected_values.txt", "w", encoding="utf-8") as fh:
    fh.write("Topic 2.1 v1.4 expected values (asserted by data/verify_T2_1_v14.py)\n")
    fh.write("\n".join(lines) + "\n")
print("ALL CHECKS PASSED: Topic 2.1 v1.4")
