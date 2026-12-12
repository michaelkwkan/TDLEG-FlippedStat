#!/usr/bin/env python3
"""Verify Topic 3.6 video values against deck CSVs/expected values.
Gated exercise rows/answers are deliberately not read: summary contexts are
filtered to exams/journeys and small_examples to small_dataset only."""
import csv, json, pathlib, statistics
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W03/T3_6"
def rows(name):
    with open(DECK / "data" / name) as f: return list(csv.DictReader(f))

# Synthetic summary examples (fs36-5/6 exams, fs36-7 journeys)
summary = {}
for r in rows("summary_examples_synthetic.csv"):
    if r["context"] in ("exam_a", "exam_b", "journey_a", "journey_b"):
        mean, sd, val = float(r["mean"]), float(r["sd"]), float(r["value"])
        summary[r["context"]] = {"mean": mean, "sd": sd, "value": val,
                                 "deviation": val - mean, "z": (val - mean) / sd,
                                 "unit": r["unit"], "synthetic": True}
assert summary["exam_a"]["z"] == 1.625 and f"{summary['exam_a']['z']:.2f}" in ("1.62","1.63")  # deck displays 1.63 (half-up)
assert summary["exam_b"]["z"] == 0.80
assert summary["journey_a"]["z"] == 2.00 and summary["journey_b"]["z"] == 2.50
assert summary["exam_a"]["value"] < summary["exam_b"]["value"]
assert summary["exam_a"]["z"] > summary["exam_b"]["z"]  # lower raw score wins

# Small dataset (fs36-8/9): shift then scale, order/shape preserved
x = [float(r["value"]) for r in rows("small_examples.csv") if r["dataset"] == "small_dataset"]
mean, sd = statistics.mean(x), statistics.stdev(x)
dev = [v - mean for v in x]; z = [d / sd for d in dev]
assert x == [1, 2, 3, 3, 5, 6, 7, 9] and mean == 4.5
assert round(sd, 2) == 2.73 and round(sd, 4) == 2.7255
assert [round(v, 2) for v in z] == [-1.28, -0.92, -0.55, -0.55, 0.18, 0.55, 0.92, 1.65]
assert abs(statistics.mean(z)) < 1e-12 and abs(statistics.stdev(z) - 1) < 1e-12
small = {"values": x, "mean": mean, "sd_sample": sd, "deviations": dev, "z": z,
         "z_mean": statistics.mean(z), "z_sd_sample": statistics.stdev(z)}

# Synthetic rainfall (fs36-15, fs36-z-plot): standardising keeps the storm apart
rain_rows = rows("rainfall_synthetic.csv")
rain = [float(r["rainfall_mm"]) for r in rain_rows if float(r["rainfall_mm"]) != -99]
rmean, rsd = statistics.mean(rain), statistics.stdev(rain)
rz = [(v - rmean) / rsd for v in rain]
assert (len(rain_rows), len(rain)) == (13, 12)
assert rain == [0, 0, 1, 2, 2, 3, 4, 5, 6, 8, 12, 68]
assert rmean == 9.25 and statistics.median(rain) == 3.5 and round(rsd, 2) == 18.83
assert round(rz[-1], 2) == 3.12
rainfall = {"rows": len(rain_rows), "n_valid": len(rain), "values": rain, "mean": rmean,
            "median": statistics.median(rain), "sd_sample": rsd, "z": rz,
            "storm_z": rz[-1], "synthetic": True}

# Right-tailed density (fs36-4): original vs standardised curve, shape preserved
dens = rows("fig_density_standardising.csv")[::8]
density = {"x": [float(r["x"]) for r in dens], "original": [float(r["original"]) for r in dens],
           "z": [float(r["z"]) for r in dens], "standardised": [float(r["standardised"]) for r in dens]}
assert density["x"][0] == 0 and max(density["original"]) > 0.25

vals = {"summary": summary, "small": small, "rainfall": rainfall, "density": density,
        "source": "deck fs36-predict-intro/1/2/3/4/5/6/7/8/9/15, fs36-z-plot; "
                  "data/summary_examples_synthetic.csv, small_examples.csv, "
                  "rainfall_synthetic.csv, fig_density_standardising.csv + "
                  "T3_6_v14_expected_values.txt; synthetic labels preserved; "
                  "skewness/kurtosis/workflow/exercises omitted (one insight); gated answers not read"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T3_6 verify PASS: exam z", summary["exam_a"]["z"], summary["exam_b"]["z"],
      "small mean/sd", mean, round(sd, 4), "storm z", round(rz[-1], 4))
