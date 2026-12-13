#!/usr/bin/env python3
"""Recompute T5_6 values from deck CSVs/outputs; audit omitted examples too."""
import csv, json, pathlib
from fractions import Fraction as F
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_6")

# die: even world {2,4,6}, exceed 3 -> {4,6}
faces = list(range(1, 7)); even = [x for x in faces if x % 2 == 0]
assert even == [2, 4, 6] and F(3, 6) == F(1, 2) and F(2, 3) > F(1, 2)
assert F(2, 6) / F(3, 6) == F(2, 3)

# two aces without replacement; replaced comparison; chain three red (omitted, audited)
assert F(4, 52) * F(3, 51) == F(1, 221) and abs(1/221 - 0.0045) < 0.0001
assert F(4, 52) ** 2 == F(1, 169) and abs(1/169 - 0.0059) < 0.0001
assert F(26, 52) * F(25, 51) * F(24, 50) == F(2, 17) and abs(2/17 - 0.118) < 0.001

# tutorial synthetic CSV
tut = {r["attendance"]: (int(r["pass"]), int(r["fail"]))
       for r in csv.DictReader(open(DECK / "data/tutorial_synthetic.csv"))}
assert tut == {"attended": (80, 20), "did_not_attend": (45, 55)}
assert F(80, 100) == F(4, 5) and F(45, 100) == F(9, 20)
assert F(125, 200) == F(5, 8) and F(80, 200) == F(2, 5)  # marginal, joint
assert F(80, 125) == F(16, 25) and F(80, 100) - F(45, 100) == F(35, 100)
assert F(80, 100) / F(80, 125) == F(5, 4) == F(125, 200) / F(100, 200)  # ratio = base rates
fig1 = [float(r["rate"]) for r in csv.DictReader(open(DECK / "data/fig_pass_rates.csv"))]
fig2 = [float(r["rate"]) for r in csv.DictReader(open(DECK / "data/fig_two_directions.csv"))]
assert fig1 == [0.80, 0.45] and fig2 == [0.80, 0.64]

# email adapted example (omitted from video; audited for deck-defect check)
em = {r["format"]: (int(r["spam"]), int(r["not_spam"]))
      for r in csv.DictReader(open(DECK / "data/email_counts.csv"))}
assert em == {"plain_text": (209, 986), "html": (158, 2568)}
assert abs(209/1195 - 0.175) < 0.001 and abs(158/2726 - 0.058) < 0.001
assert abs(209/367 - 0.569) < 0.001 and abs(209/3921 - 0.053) < 0.001
assert F(1195, 3921) * F(209, 1195) == F(209, 3921)

# urn tree 5R 3B without replacement
paths = {"RR": F(5, 8) * F(4, 7), "RB": F(5, 8) * F(3, 7),
         "BR": F(3, 8) * F(5, 7), "BB": F(3, 8) * F(2, 7)}
assert [str(paths[k]) for k in ("RR", "RB", "BR", "BB")] == ["5/14", "15/56", "15/56", "3/28"]
assert sum(paths.values()) == 1
assert paths["RR"] + paths["BR"] == F(35, 56) == F(5, 8) == F(5, 8)  # second red = first red

# seed germination (omitted transfer; audited)
assert abs(0.6 * 0.80 + 0.4 * 0.50 - 0.68) < 1e-12

# commute synthetic CSV + verbatim outputs
com = {r["mode"]: (int(r["late"]), int(r["on_time"]))
       for r in csv.DictReader(open(DECK / "data/cuhk_commute_synthetic.csv"))}
assert com == {"MTR": (18, 102), "Bus/minibus": (24, 56)}
assert F(18, 120) == F(3, 20) and F(24, 80) == F(3, 10)
assert abs(0.60 * 0.15 + 0.40 * 0.30 - 0.21) < 1e-12 and F(42, 200) == F(21, 100)
assert F(18, 42) == F(3, 7) and abs(18/42 - 0.429) < 0.001
for name, rev in [("conditional_rates_python.txt", "P(MTR | late): 0.42857142857142855"),
                  ("conditional_rates_r.txt", "P(MTR | late): 0.4285714")]:
    t = (DECK / "outputs" / name).read_text()
    for s in ["rows in file: 2", "missing values: 0", "row totals:", "grand total: 200",
              "P(late | mode): [0.15, 0.3]" if "python" in name else "P(late | mode): 0.15 0.3",
              "P(late): 0.21", "total-probability check: 0.21", rev,
              "no randomness, so no seed is needed"]:
        assert s in t, (name, s)

# factory synthetic CSV
fac = {r["machine"]: (int(r["alarm"]), int(r["no_alarm"]))
       for r in csv.DictReader(open(DECK / "data/factory_synthetic.csv"))}
assert fac == {"faulty": (9, 1), "fault_free": (99, 891)}
assert sum(a + b for a, b in fac.values()) == 1000
assert F(9, 10) == F(9, 10) and 9 + 99 == 108 and F(9, 108) == F(1, 12)
assert abs(1/12 - 0.083) < 0.001 and F(99, 108) > F(9, 10)  # false alarms >90% of alarms

vals = {
 "die": {"faces": faces, "even": even, "p_gt3": 0.50, "p_gt3_given_even": "2/3"},
 "aces": {"first": "4/52", "second_given_first": "3/51", "both": "1/221",
          "both_dec": round(1/221, 4), "replaced": "1/169"},
 "tutorial": {"n": 200, "attended_pass": 80, "attended": 100, "not_pass": 45, "not": 100,
              "pass_total": 125, "p_pass_given_attended": 0.80, "p_pass_given_not": 0.45,
              "p_pass": 0.625, "p_attended_given_pass": 0.64, "gap_pp": 35, "ratio": 1.25},
 "urn": {"red": 5, "blue": 3, "paths_56": {"RR": 20, "RB": 15, "BR": 15, "BB": 6},
         "p_second_red": "35/56 = 5/8 = 0.625"},
 "commute": {"mtr_late": 18, "mtr": 120, "bus_late": 24, "bus": 80, "late_total": 42,
             "p_late_mtr": 0.15, "p_late_bus": 0.30, "p_late": 0.21,
             "p_mtr_given_late": round(18/42, 3)},
 "factory": {"n": 1000, "faulty": 10, "faulty_alarm": 9, "healthy": 990,
             "healthy_alarm": 99, "alarms": 108, "p_alarm_given_fault": 0.90,
             "p_fault_given_alarm": "1/12", "p_fault_given_alarm_dec": round(1/12, 3)},
 "workflow": {"excel_row": "=B2/SUM(B2:C2) = 0.15", "excel_reverse": "=B2/SUM(B2:B3) = 0.429",
              "output_lines": ["rows in file: 2", "missing values: 0",
                               "row totals: [120, 80]", "grand total: 200",
                               "P(late | mode): [0.15, 0.3]",
                               "total-probability check: 0.21",
                               "P(MTR | late): 0.42857142857142855"]},
 "source": "deck 5.6 v1.4 content.tex read in full (92 frames + titlepage incl. gated/appendix); "
           "tutorial/commute/factory/email recomputed from shipped CSVs, fig CSVs matched, "
           "verbatim R/Python outputs asserted; synthetic/illustrative labels as in deck; "
           "email adapted example omitted; gated answers not used; B13 base-rate EXTENSION "
           "posed unanswered (not computed here)"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T5_6 verify PASS die 2/3 aces 1/221 tutorial 0.80/0.64 urn 5/8 commute 0.21/0.429 factory 9/108")
