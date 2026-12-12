#!/usr/bin/env python3
"""Verify Topic 2.8 video values against deck synthetic CSV, verbatim outputs
and expected-values file. Illustrative/invented material labelled as in deck;
the -77 variant is posed only (given numbers stored, answer not computed)."""
import csv, json, pathlib, statistics
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W02/T2_8"
rows = list(csv.DictReader(open(DECK / "data/w02_survey_synthetic.csv")))
assert len(rows) == 60 and len(rows[0]) == 6
sleep_raw = [r["sleep_hours"].strip() for r in rows]
comm_raw = [r["commute_min"].strip() for r in rows]
sleep = [float(x) for x in sleep_raw if x not in ("", "unknown")]
comm = [float(x) for x in comm_raw if x != "-99"]
overview = {"rows": 60, "cols": 6,
  "sleep_missing": {"blank": sleep_raw.count(""), "unknown": sleep_raw.count("unknown"),
                    "total": 60 - len(sleep), "valid_n": len(sleep)},
  "commute_missing": {"minus99": comm_raw.count("-99"), "total": 60 - len(comm),
                      "valid_n": len(comm)},
  "complete_cases": sum(1 for r in rows if r["sleep_hours"].strip() not in ("", "unknown")
                        and r["commute_min"].strip() != "-99"),
  "sleep_missing_ids": [int(r["id"]) for r in rows if r["sleep_hours"].strip() in ("", "unknown")],
  "commute_missing_ids": [int(r["id"]) for r in rows if r["commute_min"].strip() == "-99"]}
assert overview["sleep_missing"] == {"blank": 3, "unknown": 1, "total": 4, "valid_n": 56}
assert overview["commute_missing"] == {"minus99": 2, "total": 2, "valid_n": 58}
assert overview["complete_cases"] == 54
assert overview["sleep_missing_ids"] == [5, 18, 23, 34]
assert overview["commute_missing_ids"] == [10, 42]
sleep_v = {"n": len(sleep), "mean": round(statistics.mean(sleep), 2),
           "median": statistics.median(sleep), "sd_sample": round(statistics.stdev(sleep), 2),
           "min": min(sleep), "max": max(sleep)}
assert sleep_v == {"n": 56, "mean": 6.91, "median": 7.0, "sd_sample": 0.83, "min": 5.2, "max": 9.0}, sleep_v
wrong = (sum(comm) - 198) / 60
commute = {"n": len(comm), "sum": sum(comm), "mean": round(statistics.mean(comm), 2),
           "median": statistics.median(comm), "sd_sample": round(statistics.stdev(comm), 2),
           "min": min(comm), "max": max(comm), "code": -99, "n_codes": 2,
           "wrong_n": 60, "wrong_mean": round(wrong, 2),
           "wrong_median": statistics.median(comm + [-99, -99]),
           "drag": round(statistics.mean(comm) - wrong, 2),
           "drag_pct": round(100 * (statistics.mean(comm) - wrong) / statistics.mean(comm), 1),
           "code_below_min": min(comm) - (-99)}
assert commute["sum"] == 2636 and commute["mean"] == 45.45 and commute["median"] == 45.5
assert commute["wrong_mean"] == 40.63 and commute["drag"] == 4.81 and commute["drag_pct"] == 10.6
assert commute["wrong_median"] == 45.0 and commute["min"] == 5 and commute["max"] == 91
assert commute["code_below_min"] == 104
sat = Counter(int(r["satisfaction_1to5"]) for r in rows)
sat_counts = [sat[i] for i in range(1, 6)]
satisfaction = {"counts": sat_counts, "n": 60, "median_category": 4,
                "choose_1_2": sat_counts[0] + sat_counts[1],
                "choose_4_5": sat_counts[3] + sat_counts[4],
                "choose_4_5_pct": round(100 * (sat_counts[3] + sat_counts[4]) / 60, 1),
                "code_mean_illustrative": round(sum((i + 1) * c for i, c in enumerate(sat_counts)) / 60, 2)}
assert sat_counts == [4, 8, 15, 16, 17] and satisfaction["choose_1_2"] == 12
assert satisfaction["choose_4_5"] == 33 and satisfaction["choose_4_5_pct"] == 55.0
assert satisfaction["code_mean_illustrative"] == 3.57
yr = Counter(int(r["year"]) for r in rows); year_counts = [yr[i] for i in range(1, 5)]
year = {"counts": year_counts, "years12": year_counts[0] + year_counts[1],
        "years12_pct": round(100 * (year_counts[0] + year_counts[1]) / 60, 1)}
assert year_counts == [29, 18, 6, 7] and year["years12"] == 47 and year["years12_pct"] == 78.3
fac = Counter(r["faculty"] for r in rows)
faculty = {k: fac[k] for k in sorted(fac)}
assert faculty == {"Arts": 13, "Business": 13, "Engineering": 10,
                   "Medicine": 7, "Science": 6, "Social Science": 11}, faculty
rubric = {"marks_grouped": [3, 2, 2, 1, 2], "total": 10, "before_mean": 5, "process": 2}
assert sum(rubric["marks_grouped"]) == rubric["total"] == 10
# verbatim deck outputs must carry the same headline lines shown on screen
for name in ("survey_overview_r.txt", "survey_overview_python.txt"):
    out = (DECK / "outputs" / name).read_text()
    for line in ("rows x cols: 60 x 6", "sleep missing: blank 3", "commute missing: -99 count 2",
                 "valid n: sleep 56", "mean 6.91 median 7.0 sd 0.83",
                 "mean 45.45 median 45.5 sd 20.18", "wrong mean if -99 kept: 40.63 (n=60)"):
        assert line in out, (name, line)
vals = {"overview": overview, "sleep": sleep_v, "commute": commute,
        "satisfaction": satisfaction, "year": year, "faculty": faculty, "rubric": rubric,
        "harder": {"code": -77, "n_codes": 2, "genuine_mean": 45.0,
                   "note": "posed variant from fs28-predict-exercises; answer not computed/shown"},
        "source": "deck fs28-07/13/18/20/21/23/27/35; data/w02_survey_synthetic.csv SYNTHETIC; outputs verbatim; illustrative/invented labels preserved"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T2_8 verify PASS: sleep", sleep_v, "commute mean/wrong", commute["mean"], commute["wrong_mean"],
      "sat", sat_counts, "year", year_counts)
