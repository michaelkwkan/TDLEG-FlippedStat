#!/usr/bin/env python3
"""Verify Topic 3.4 video values against deck CSVs/expected values (fs34 frames in crosswalk)."""
import csv, json, math, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W03/T3_4"

def rows(name):
    with open(DECK / "data" / name) as f: return list(csv.DictReader(f))

def quantile(sorted_x, p, convention):
    n = len(sorted_x)
    h = (n - 1) * p + 1 if convention == "inclusive" else (n + 1) * p
    lo = math.floor(h)
    if lo >= n: return sorted_x[-1]
    return sorted_x[lo - 1] + (h - lo) * (sorted_x[lo] - sorted_x[lo - 1])

def summary(x):
    x = sorted(x)
    q1, med, q3 = quantile(x, .25, "inclusive"), statistics.median(x), quantile(x, .75, "inclusive")
    iqr = q3 - q1
    lo_f, hi_f = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    inside = [v for v in x if lo_f <= v <= hi_f]
    return {"n": len(x), "values": x, "min": x[0], "q1": q1, "median": med, "q3": q3,
            "max": x[-1], "iqr": iqr, "fence_lo": lo_f, "fence_hi": hi_f,
            "whisker_lo": min(inside), "whisker_hi": max(inside),
            "outliers": [v for v in x if v < lo_f or v > hi_f]}

# Conventions, small example (fs34-14/15/16) — exercise dataset deliberately not read
small_rows = rows("small_examples.csv")
q = sorted(float(r["value"]) for r in small_rows if r["dataset"] == "quartile_example")
conventions = {"values": q, "median": statistics.median(q),
    "exclusive": {"q1": quantile(q, .25, "exclusive"), "q3": quantile(q, .75, "exclusive")},
    "halves": {"q1": statistics.median(q[:4]), "q3": statistics.median(q[4:])},
    "inclusive": {"q1": quantile(q, .25, "inclusive"), "q3": quantile(q, .75, "inclusive")}}
assert q == [1, 2, 3, 3, 5, 6, 7, 9] and conventions["median"] == 4
assert conventions["exclusive"] == {"q1": 2.25, "q3": 6.75}
assert conventions["halves"] == {"q1": 2.5, "q3": 6.5}
assert conventions["inclusive"] == {"q1": 2.75, "q3": 6.25}

# Boxplot example, illustrative synthetic (fs34-23/24/25, robustness fs34-34/35 context)
box_x = [float(r["value"]) for r in small_rows if r["dataset"] == "boxplot_example"]
box = summary(box_x)
assert (box["q1"], box["median"], box["q3"], box["iqr"]) == (5, 7, 9.25, 4.25)
assert box["fence_lo"] == -1.375 and box["fence_hi"] == 15.625
assert (box["whisker_lo"], box["whisker_hi"], box["outliers"]) == (2, 11, [25])

# Journeys, synthetic (fs34-28/29/30)
j = rows("journeys_synthetic.csv")
journeys = {}
for mode in ("MTR", "bus"):
    journeys[mode] = summary([float(r["time_min"]) for r in j if r["mode"] == mode])
assert len(j) == 24
m, b = journeys["MTR"], journeys["bus"]
assert (m["q1"], m["median"], m["q3"], m["iqr"]) == (35.75, 37.5, 39.25, 3.5)
assert (m["fence_lo"], m["fence_hi"], m["outliers"]) == (30.5, 44.5, [55])
assert (b["q1"], b["median"], b["q3"], b["iqr"]) == (46.5, 51, 57.75, 11.25)
assert (b["fence_lo"], b["fence_hi"], b["outliers"]) == (29.625, 74.625, [78])
journeys["median_gap"] = b["median"] - m["median"]
journeys["iqr_ratio"] = b["iqr"] / m["iqr"]
assert journeys["median_gap"] == 13.5 and round(journeys["iqr_ratio"], 1) == 3.2
assert b["q1"] > m["q3"]  # middle halves do not overlap (fs34-30)

# Sleep, synthetic (fs34-47/49, case G1/G2): inclusive vs R hinges
s = rows("sleep_synthetic.csv")
sleep_vals = []
for r in s:
    try: sleep_vals.append(float(r["sleep_hours"]))
    except (ValueError, TypeError): pass
sleep = summary(sleep_vals)
sleep.update({"rows": len(s), "missing": len(s) - len(sleep_vals),
              "p90": quantile(sorted(sleep_vals), .9, "inclusive"),
              "hinge_q1": 6.4, "hinge_q3": 7.45})  # deck fs34-49 / expected values
sleep["hinge_iqr"] = sleep["hinge_q3"] - sleep["hinge_q1"]
sleep["hinge_fence_hi"] = sleep["hinge_q3"] + 1.5 * sleep["hinge_iqr"]
assert (sleep["rows"], sleep["missing"], sleep["n"]) == (60, 4, 56)
assert tuple(round(sleep[k], 6) for k in ("min", "q1", "median", "q3", "max")) == (5.2, 6.4, 7.0, 7.425, 9.0)
assert round(sleep["p90"], 6) == 7.85 and round(sleep["iqr"], 6) == 1.025
assert round(sleep["fence_hi"], 6) == 8.9625 and sleep["outliers"] == [9.0]
assert round(sleep["hinge_iqr"], 6) == 1.05 and round(sleep["hinge_fence_hi"], 6) == 9.025
assert sleep["fence_hi"] < 9.0 < sleep["hinge_fence_hi"]  # label flips by convention

# Robustness (fs34-34/35): replace 25 by 12; range/IQR/sample SD contrast.
# Harder slide-25 variant (B11) is posed only and deliberately not computed.
rob_x = [float(r["value"]) for r in small_rows if r["dataset"] == "robustness_variant"]
rob = summary(rob_x)
def spread_block(x, s):
    return {"values": sorted(x), "range": max(x) - min(x), "iqr": s["iqr"],
            "median": s["median"], "mean": statistics.mean(x),
            "sd_sample": statistics.stdev(x)}
robustness = {"with_25": spread_block(box_x, box), "with_12": spread_block(rob_x, rob)}
assert sorted(rob_x) == [2, 4, 5, 5, 6, 7, 7, 8, 9, 10, 11, 12]
assert (robustness["with_25"]["range"], robustness["with_12"]["range"]) == (23, 10)
assert robustness["with_25"]["iqr"] == robustness["with_12"]["iqr"] == 4.25
assert robustness["with_25"]["median"] == robustness["with_12"]["median"] == 7
assert round(robustness["with_25"]["mean"], 2) == 8.25
assert round(robustness["with_12"]["mean"], 2) == 7.17
assert round(robustness["with_25"]["sd_sample"], 2) == 5.86  # deck fs34-34
assert round(robustness["with_12"]["sd_sample"], 2) == 2.98  # deck fs34-34
box["range"] = box["max"] - box["min"]

vals = {"conventions": conventions, "box_example": box, "journeys": journeys, "sleep": sleep,
        "robustness": robustness,
        "source": "deck fs34-4/5/6, fs34-14/15/16, fs34-19/20/21, fs34-23/24/25, fs34-27/28/29/30, fs34-32/33, fs34-34/35, fs34-47/49, fs34-case-g1g2(-answer); data/journeys_synthetic.csv, sleep_synthetic.csv, small_examples.csv + T3_4_v14_expected_values.txt; synthetic/illustrative labels preserved; gated exercises not read"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T3_4 verify PASS: box", box["q1"], box["median"], box["q3"], box["fence_hi"],
      "journeys gap", journeys["median_gap"], "sleep fences", sleep["fence_hi"], sleep["hinge_fence_hi"])
