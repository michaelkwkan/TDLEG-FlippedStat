#!/usr/bin/env python3
"""Verify Topic 3.3 video values against deck CSVs/expected values (fs33 frames in crosswalk)."""
import csv, json, pathlib, statistics
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W03/T3_3"

def rows(name):
    with open(DECK / "data" / name) as f: return list(csv.DictReader(f))

# Commute, synthetic (fs33-28/29, fs33-reading-output)
c = rows("commute_synthetic.csv")
valid = [float(r["commute_min"]) for r in c if float(r["commute_min"]) != -99]
modes = Counter(r["transport_mode"] for r in c)
commute = {"rows": len(c), "missing": len(c) - len(valid), "n": len(valid),
           "values": valid, "total": sum(valid), "mean": statistics.mean(valid),
           "median": statistics.median(valid),
           "trimmed1": statistics.mean(sorted(valid)[1:-1]),
           "mode": modes.most_common(1)[0][0], "mode_count": modes.most_common(1)[0][1],
           "long": [48, 75]}
assert (commute["rows"], commute["missing"], commute["n"]) == (13, 1, 12)
assert commute["total"] == 390 and commute["mean"] == 32.5 and commute["median"] == 27.5
assert commute["trimmed1"] == 29.7 and commute["mode"] == "MTR" and commute["mode_count"] == 7
assert 12 * commute["mean"] == 390 and commute["mean"] - commute["median"] == 5.0
commute["at_or_below_median"] = sum(1 for x in valid if x <= commute["median"])
commute["trimmed_discards"] = [min(valid), max(valid)]
commute["trimmed_sum"] = sum(sorted(valid)[1:-1])
# Excel TRIMMEAN(array,0.1) on n=12: total excluded floor(0.1*12)=1 -> rounded
# down to a multiple of two -> 0 excluded (deck fs33-compare / fs33-case-g7)
commute["excel_trim_excluded"] = (int(0.1 * commute["n"]) // 2) * 2
assert commute["at_or_below_median"] == 6
assert commute["trimmed_discards"] == [18.0, 75.0] and commute["trimmed_sum"] == 297.0
assert commute["excel_trim_excluded"] == 0

# Halls, synthetic (fs33-22/23)
h = rows("halls_synthetic.csv")
halls = {"groups": [{"hall": r["hall"], "residents": int(r["residents"]),
                     "mean_sleep_h": float(r["mean_sleep_h"])} for r in h]}
halls["weighted"] = sum(g["residents"] * g["mean_sleep_h"] for g in halls["groups"]) / sum(g["residents"] for g in halls["groups"])
halls["unweighted"] = statistics.mean(g["mean_sleep_h"] for g in halls["groups"])
halls["totals"] = [g["residents"] * g["mean_sleep_h"] for g in halls["groups"]]
halls["total_residents"] = sum(g["residents"] for g in halls["groups"])
assert halls["weighted"] == 6.7 and halls["unweighted"] == 7.0
assert halls["totals"] == [1300.0, 375.0] and halls["total_residents"] == 250

# Assays, synthetic (fs33-18/19)
a = [float(r["vitamin_c_mg"]) for r in rows("assays_synthetic.csv")]
assays = {"values": a, "mean": statistics.mean(a), "trimmed1": statistics.mean(sorted(a)[1:-1]),
          "total": sum(a), "middle": sorted(a)[1:-1], "middle_sum": sum(sorted(a)[1:-1])}
assert assays["total"] == 238.0 and assays["middle"] == [45.0, 46.0, 47.0]
assert assays["middle_sum"] == 138.0
assert a == [42, 45, 46, 47, 58] and assays["mean"] == 47.6 and assays["trimmed1"] == 46.0

# Small balance example (fs33-5/11/14) + sensitivity base (fs33-25/25-cont)
small_rows = rows("small_examples.csv")
bal = [float(r["value"]) for r in small_rows if r["dataset"] == "balance"]
base = [float(r["value"]) for r in small_rows if r["dataset"] == "sensitivity_base"]
small = {"values": bal, "mean": statistics.mean(bal), "median": statistics.median(bal),
         "mode": statistics.mode(bal), "total": sum(bal),
         "deviations": [x - statistics.mean(bal) for x in bal],
         "below_median": sum(1 for x in bal if x < statistics.median(bal)),
         "above_median": sum(1 for x in bal if x > statistics.median(bal))}
assert small["total"] == 36.0 and sum(small["deviations"]) == 0.0
assert (small["below_median"], small["above_median"]) == (4, 4)
assert bal == [1, 2, 3, 3, 5, 6, 7, 9] and small["mean"] == 4.5
assert small["median"] == 4 and small["mode"] == 3
assert base == [2, 4, 5, 5, 6, 7, 7, 8, 9, 10, 11] and sum(base) == 74
sens = {"base": base, "base_sum": sum(base),
        "points": [{"added": x, "mean": (sum(base) + x) / 12,
                    "median": statistics.median(base + [x])} for x in (11, 25, 45, 60)]}
assert sens["points"][1] == {"added": 25, "mean": 8.25, "median": 7}
assert all(p["median"] == 7 for p in sens["points"])  # median stays at 7 (fs33-25-cont)
sens["mean_per_unit"] = 1 / 12  # each extra unit on x12 adds 1/12 to the mean
assert abs(sens["points"][3]["mean"] - 134 / 12) < 1e-12  # x12=60 -> 11.166...

# Districts, synthetic fictional (fs33-26) — harder variant context, posed not solved
d = sorted(float(r["population_thousands"]) for r in rows("districts_synthetic.csv"))
districts = {"n": len(d), "values": d, "mean": statistics.mean(d),
             "trimmed10": statistics.mean(d[2:-2]), "median": statistics.median(d),
             "largest": d[-1], "next_largest": d[-2]}
assert districts["n"] == 20 and districts["mean"] == 61.65
assert districts["trimmed10"] == 44.0 and districts["median"] == 39.0
assert districts["largest"] == 360 and districts["next_largest"] == 130

vals = {"commute": commute, "halls": halls, "assays": assays, "small": small,
        "sensitivity": sens, "districts": districts,
        "source": "deck fs33-5/11/14/15, fs33-17/18/19, fs33-20/22/23, fs33-25/25-cont, fs33-26, fs33-28/29/30/32, fs33-compare, fs33-case-w31/g7; data/commute_synthetic.csv, halls_synthetic.csv, assays_synthetic.csv, districts_synthetic.csv, small_examples.csv + T3_3_v14_expected_values.txt; synthetic/illustrative labels preserved; gated exercise answers not used; B11 doubling posed, not computed"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T3_3 verify PASS: commute mean/median/trimmed", commute["mean"], commute["median"],
      commute["trimmed1"], "halls", halls["weighted"], "sens@25", sens["points"][1])
