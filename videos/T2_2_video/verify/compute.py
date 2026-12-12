#!/usr/bin/env python3
"""Recompute every T2.2 on-screen number from the deck's shipped synthetic
survey; assert vs deck verbatim R/Python outputs + expected-values file.
Air-quality variant is posed unanswered: only deck-stated inputs recorded,
its kept/zero-filled means are NOT computed here."""
import csv, json, pathlib, statistics
from collections import Counter

V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W02/T2_2"
raw_text = (DECK / "data/w02_survey_synthetic.csv").read_text().strip().splitlines()
rows = list(csv.DictReader(open(DECK / "data/w02_survey_synthetic.csv")))
cols = list(rows[0].keys())
sleep_raw = [r["sleep_hours"] for r in rows]
commute_raw = [int(r["commute_min"]) for r in rows]
sleep = [float(x) for x in sleep_raw if x not in ("", "unknown")]
commute = [x for x in commute_raw if x != -99]
both = sum(1 for r in rows if r["sleep_hours"] not in ("", "unknown")
           and int(r["commute_min"]) != -99)
faculty = Counter(r["faculty"] for r in rows)
order = ["Arts", "Business", "Social Science", "Engineering", "Medicine", "Science"]
# label/encoding check: labels clean (no stray whitespace), exactly 6 faculties
assert all(r["faculty"] == r["faculty"].strip() and r["faculty"].isascii() for r in rows)
assert sorted(faculty) == sorted(order)
problems = []
for i, r in enumerate(rows, 1):
    if r["sleep_hours"] == "":
        problems.append({"row": i, "col": "sleep_hours", "kind": "blank"})
    elif r["sleep_hours"] == "unknown":
        problems.append({"row": i, "col": "sleep_hours", "kind": "unknown"})
    if int(r["commute_min"]) == -99:
        problems.append({"row": i, "col": "commute_min", "kind": "-99"})
mean = lambda xs: sum(xs) / len(xs)
vals = {
    "dims": {"lines": len(raw_text), "rows": len(rows), "cols": len(cols),
             "cells": len(rows) * len(cols), "columns": cols,
             "unique_id": len({r["id"] for r in rows}),
             "duplicated_id": len(rows) - len({r["id"] for r in rows})},
    "counts": {"sleep_blank": sleep_raw.count(""), "sleep_unknown": sleep_raw.count("unknown"),
               "commute_sentinel": commute_raw.count(-99), "problem_cells": len(problems),
               "problems": problems, "n_rows": len(rows), "n_sleep": len(sleep),
               "n_commute": len(commute), "n_both": both,
               "missing_by_column": [0, 0, 0, len(rows) - len(sleep), len(rows) - len(commute), 0],
               "usable_by_column": [60, 60, 60, len(sleep), len(commute), 60]},
    "types": {"id_mean": mean([int(r["id"]) for r in rows]),
              "year_mean": round(mean([int(r["year"]) for r in rows]), 2),
              "sleep_stored": "text (character/object)", "commute_stored": "integer"},
    "commute": {"valid": sorted(commute), "valid_min": min(commute), "valid_max": max(commute),
                "mean_valid": round(mean(commute), 2), "n_valid": len(commute),
                "total_valid": sum(commute), "mean_kept": round(mean(commute_raw), 2),
                "n_kept": len(commute_raw), "shift": round(2 * (-99 - mean(commute)) / 60, 2),
                "sentinel": -99, "k": 2, "median_valid": statistics.median(commute),
                "sd_valid": round(statistics.stdev(commute), 2)},
    "repair": {"sleep_mean": round(mean(sleep), 2), "sleep_total": round(sum(sleep), 1),
               "sleep_median": statistics.median(sleep),
               "sleep_sd": round(statistics.stdev(sleep), 2),
               "sleep_min": min(sleep), "sleep_max": max(sleep),
               "commute_mean": round(mean(commute), 2)},
    "faculty": {"labels": order, "counts": [faculty[k] for k in order],
                "total": sum(faculty.values())},
    "zero": {"sleep_zero_mean": round(sum(sleep) / 60, 2),
             "sleep_mean": round(mean(sleep), 2), "missing_sleep": 60 - len(sleep)},
    # Deck fs22-38 stated inputs only, posed unanswered; no solution computed.
    "variant": {"rows": 24, "recorded": 20, "coded": 4, "code": -999,
                "recorded_mean_stated": 30.0},
    "source": "deck T2_2 data/w02_survey_synthetic.csv (synthetic), "
              "code/import_check.{R,py}, outputs/import_check_{r,python}.txt, "
              "prompts/prompt_weak.txt, data/T2_2_v14_expected_values.txt",
    "seed": None,
}
d, c, cm = vals["dims"], vals["counts"], vals["commute"]
assert (d["lines"], d["rows"], d["cols"], d["cells"], d["unique_id"], d["duplicated_id"]) == (61, 60, 6, 360, 60, 0)
assert (c["sleep_blank"], c["sleep_unknown"], c["commute_sentinel"], c["problem_cells"]) == (3, 1, 2, 6)
assert (c["n_rows"], c["n_sleep"], c["n_commute"], c["n_both"]) == (60, 56, 58, 54)
assert vals["types"]["id_mean"] == 30.5 and vals["types"]["year_mean"] == 1.85
assert (cm["total_valid"], cm["mean_valid"], cm["mean_kept"], cm["shift"]) == (2636, 45.45, 40.63, -4.81)
assert (cm["valid_min"], cm["valid_max"], cm["median_valid"], cm["sd_valid"]) == (5, 91, 45.5, 20.18)
r = vals["repair"]
assert (r["sleep_total"], r["sleep_mean"], r["sleep_median"], r["sleep_sd"], r["sleep_min"], r["sleep_max"]) == (386.8, 6.91, 7.0, 0.83, 5.2, 9.0)
assert vals["faculty"]["counts"] == [13, 13, 11, 10, 7, 6] and vals["faculty"]["total"] == 60
assert vals["zero"]["sleep_zero_mean"] == 6.45
py_out = (DECK / "outputs/import_check_python.txt").read_text()
r_out = (DECK / "outputs/import_check_r.txt").read_text()
for s in ("dims rows x cols: 60 x 6", "unique/duplicated ids: 60 0",
          "sleep blank/unknown: 3 1", "commute -99 codes: 2",
          "BEFORE commute mean/n: 40.63 60",
          "missing by column: [0, 0, 0, 4, 2, 0]",
          "usable n by column: [60, 60, 60, 56, 58, 60]",
          "usable both sleep+commute: 54",
          "AFTER sleep mean/med/sd/range: [6.91, 7.0, 0.83, 5.2, 9.0]",
          "AFTER commute mean/med/sd/range: [45.45, 45.5, 20.18, 5.0, 91.0]"):
    assert s in py_out, s
for s in ("BEFORE commute mean/n: 40.63 60", "missing by column: 0 0 0 4 2 0",
          "usable n by column: 60 60 60 56 58 60"):
    assert s in r_out, s
assert "average commute" in (DECK / "prompts/prompt_weak.txt").read_text()
exp = (DECK / "data/T2_2_v14_expected_values.txt").read_text()
assert "6 problem cells" in exp or "problem cells 6" in exp
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T2_2 verify PASS: 60x6=360, 6 problem cells, n 60/56/58/54, "
      "commute 45.45 (n=58) vs 40.63 kept shift -4.81, sleep 6.91, zero 6.45, "
      "faculty partition 60, labels clean")
