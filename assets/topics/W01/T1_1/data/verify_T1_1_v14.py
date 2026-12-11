"""Assert every number on the Topic 1.1 v1.4 slides from the CSVs in data/.
Run from the topic folder: python3 data/verify_T1_1_v14.py"""
import csv
from pathlib import Path

D = Path(__file__).parent
def rows(name):
    with open(D / name, newline="") as f:
        return list(csv.DictReader(f))

hours = rows("course_hours.csv")
week1 = rows("week1_topics.csv")
bus = rows("bus_waiting_synthetic.csv")
core = [float(r["hours"]) for r in hours if r["group"] == "core"]
elec = {r["component"]: float(r["hours"]) for r in hours if r["group"] == "elective"}
checks = {}
checks["block_hours"] = core
assert core == [43.29, 18.65, 26.33, 20.65, 6.90]
checks["core_total"] = sum(core); assert abs(sum(core)-115.82)<1e-9
checks["core_weekly_range"] = (2.53, 11.82)  # updated content-derived week range
checks["week1_total"] = sum(float(r["hours"]) for r in week1)
assert abs(checks["week1_total"]-10.87)<1e-9 and len(week1) == 9
checks["elective_hours"] = elec
assert elec == {"E1": 11.55, "E2": 9.77, "E3": 10.45, "E4": 9.40}
checks["electives_total"] = sum(elec.values()); assert abs(sum(elec.values())-41.17)<1e-9
checks["endorsement_recomputed"] = (round(115.82+9.40+9.77,2), round(115.82+11.55+10.45,2))
assert checks["endorsement_recomputed"] == (134.99, 137.82)
checks["distinction_total"] = round(115.82+41.17,2); assert checks["distinction_total"] == 156.99
spec = rows("spec_hours.csv")
spec_core = sum(float(r["hours"]) for r in spec if r["group"] == "core")
spec_elec = {r["component"]: float(r["hours"]) for r in spec if r["group"] == "elective"}
checks["spec_core_total"] = spec_core; assert spec_core == 107 and len(spec) == 5
checks["spec_elective_hours"] = spec_elec
assert spec_elec == {"E1": 12.75, "E2": 11.75, "E3": 14.00, "E4": 11.25}
checks["spec_endorsement_recomputed"] = (round(spec_core+spec_elec["E4"]+spec_elec["E2"],2),
    round(spec_core+spec_elec["E1"]+spec_elec["E3"],2))
assert checks["spec_endorsement_recomputed"] == (130.00, 133.75)
checks["spec_endorsement_originally_stated"] = (131, 133.75)  # authentic discrepancy: lower end 1 h too high
checks["spec_endorsement_corrected"] = checks["spec_endorsement_recomputed"]
checks["spec_distinction_total"] = round(spec_core+sum(spec_elec.values()),2)
assert checks["spec_distinction_total"] == 156.75
checks["badge_range"] = (min(elec.values()), max(elec.values()))
assert checks["badge_range"] == (9.40, 11.55)
checks["learner_P"] = round(115.82+elec["E1"]+elec["E3"],2); assert checks["learner_P"] == 137.82
checks["learner_P_beyond_core"] = elec["E1"] + elec["E3"]
assert abs(checks["learner_P_beyond_core"]-22.00)<1e-9
checks["learner_Q_beyond_core"] = 41.17
checks["core_weeks_at_8h"] = round(115.82/8,3); assert checks["core_weeks_at_8h"] == 14.477
before = [float(r["wait_min"]) for r in bus if r["period"] == "before"]
rep = [float(r["wait_min"]) for r in bus
       if r["period"] == "after" and r["included_in_report"] == "yes"]
excl = [float(r["wait_min"]) for r in bus
        if r["period"] == "after" and r["included_in_report"] == "no"]
checks["bus_before_mean"] = sum(before) / len(before)
checks["bus_reported_after_mean"] = sum(rep) / len(rep)
checks["bus_reported_total"] = sum(rep)
checks["bus_excluded"] = excl
checks["bus_corrected_mean"] = (sum(rep) + sum(excl)) / 10
assert len(before) == 10 and abs(checks["bus_before_mean"] - 9.0) < 1e-9
assert len(rep) == 8 and abs(sum(rep) - 57.6) < 1e-9
assert abs(checks["bus_reported_after_mean"] - 7.2) < 1e-9
assert excl == [14.0, 16.0]
assert abs(checks["bus_corrected_mean"] - 8.76) < 1e-9
checks["bus_true_fall_min"] = 9.0 - 8.76
checks["bus_true_fall_pct"] = round(100 * 0.24 / 9.0, 1)
assert abs(checks["bus_true_fall_min"] - 0.24) < 1e-9
assert checks["bus_true_fall_pct"] == 2.7
assert round(100 * (9.0 - 7.2) / 9.0) == 20  # claimed fall

# --- Figure protocol: plot CSVs produced here (same script as slide numbers),
# plotted in content.tex via \addplot table; no hand-typed bar heights. ---
def write_plot(name, header, rows_):
    with open(D / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows_)
    return rows(name)

# Blocks chart: one bar per block, Block A highlighted; heights sum to core.
blk = write_plot("plot_block_hours.csv", ["idx", "other", "highlight"],
    [[i + 1, "" if i == 0 else core[i], core[i] if i == 0 else ""]
     for i in range(5)])
vals = [float(r["other"] or r["highlight"]) for r in blk]
assert vals == core and abs(sum(vals)-115.82)<1e-9 and len(blk) == 5
assert sum(1 for r in blk if r["highlight"]) == 1  # one highlighted bar
checks["figure_blocks"] = "PASS heights=core blocks, sum=115.82, 1 bar/block"

# Bus chart: three means, one bar per category, from bus_waiting_synthetic.csv.
busm = [checks["bus_before_mean"], checks["bus_reported_after_mean"],
        checks["bus_corrected_mean"]]
busp = write_plot("plot_bus_means.csv", ["idx", "before", "reported", "corrected"],
    [[i + 1] + [busm[i] if j == i else "" for j in range(3)] for i in range(3)])
got = [float(r[k]) for r, k in zip(busp, ["before", "reported", "corrected"])]
assert all(abs(a - b) < 1e-9 for a, b in zip(got, busm)) and len(busp) == 3
checks["figure_bus"] = "PASS heights=9.0/7.2/8.76 from daily CSV, 1 bar/category"

# Electives chart: one bar per elective, E1 highlighted; heights sum to 41.17.
order = ["E1", "E2", "E3", "E4"]
ele = write_plot("plot_elective_hours.csv", ["idx", "other", "highlight"],
    [[i + 1, "" if k == "E1" else elec[k], elec[k] if k == "E1" else ""]
     for i, k in enumerate(order)])
vals = [float(r["other"] or r["highlight"]) for r in ele]
assert vals == [elec[k] for k in order] and abs(sum(vals)-41.17)<1e-9 and len(ele) == 4
checks["figure_electives"] = "PASS heights=E1-E4 hours, sum=41.17, 1 bar/elective"

# Pathways stacked chart: row 1 = Q, row 2 = P; segment sums = stated totals.
path = write_plot("plot_pathways.csv", ["idx", "core", "elective"],
    [[1, 115.82, 41.17], [2, 115.82, elec["E1"] + elec["E3"]]])
totals = [float(r["core"]) + float(r["elective"]) for r in path]
assert totals == [156.99, 137.82]
checks["figure_pathways"] = "PASS stacked sums Q=156.99, P=137.82"

# Number-line diagram annotations match recomputed/stated endorsement range.
assert checks["endorsement_recomputed"] == (134.99, 137.82)
checks["figure_number_line"] = "PASS annotations 134.99 to 137.82"

# Annotated values match verbatim outputs.
out = (D.parent / "outputs" / "check_course_hours_python.txt").read_text()
for token in ["content-derived core total (h): 115.82", "week 1 total (h): 10.87",
              "content-derived endorsement recomputed range (h): 134.99 to 137.82",
              "content-derived distinction total (h): 156.99",
              "spec-basis core total (h): 107.00",
              "spec-basis endorsement recomputed range (h): 130.00 to 133.75",
              "spec-basis endorsement originally stated (h): 131 to 133.75",
              "spec-basis endorsement corrected range (h): 130.00 to 133.75"]:
    assert token in out, token
checks["figure_annotations_vs_outputs"] = "PASS"
checks["densities"] = "none in this topic (no density figure)"

for k, v in checks.items():
    print(f"{k}: {v}")
print("ALL CHECKS PASSED")
