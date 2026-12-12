#!/usr/bin/env python3
"""Verify Topic 2.5 video values (measurement-bias insight) against deck examples.
Deck: fs25-10/11 synthetic sensor recorded=1.2*true+5; fs25-19/20 synthetic
proportion p=0.5, bias b=0.03, Var=0.25/n; fs25-predict-exercises pose only."""
import json, math, pathlib
V = pathlib.Path(__file__).resolve().parent.parent
true_vals = [10, 20, 30]
rec = [1.2 * t + 5 for t in true_vals]
sensor = {"true": true_vals, "recorded": rec,
          "true_mean": sum(true_vals) / 3, "recorded_mean": sum(rec) / 3,
          "shifts": [r - t for r, t in zip(rec, true_vals)],
          "n_large": 10000, "large_mean_at_true20": 1.2 * 20 + 5}
sensor["bias"] = sensor["recorded_mean"] - sensor["true_mean"]
assert rec == [17.0, 29.0, 41.0] and sensor["bias"] == 9.0
assert sensor["shifts"] == [7.0, 9.0, 11.0] and sensor["large_mean_at_true20"] == 29.0

def rmse(n, b): return math.sqrt(0.25 / n + b * b)
mse = {"bias": 0.03, "p": 0.5,
       "rmse_n100": rmse(100, 0.03), "rmse_n1e6": rmse(1_000_000, 0.03),
       "rmse_unbiased_n10000": rmse(10_000, 0.0),
       "curve_n": [100, 1000, 10000, 100000, 1000000]}
mse["curve_biased"] = [rmse(n, 0.03) for n in mse["curve_n"]]
mse["curve_unbiased"] = [rmse(n, 0.0) for n in mse["curve_n"]]
# dense curve points for smooth drawing (same formula, log-spaced n)
mse["dense_log10n"] = [2 + 4 * i / 40 for i in range(41)]
mse["dense_biased"] = [rmse(10 ** x, 0.03) for x in mse["dense_log10n"]]
mse["dense_unbiased"] = [rmse(10 ** x, 0.0) for x in mse["dense_log10n"]]
assert round(mse["rmse_n100"], 3) == 0.058 and round(mse["rmse_n1e6"], 3) == 0.030
assert round(mse["rmse_unbiased_n10000"], 3) == 0.005
assert all(y > 0.03 for y in mse["curve_biased"])  # floor never crossed

# Harder variant posed only (fs25-predict-exercises): bias 0.04, n 400 -> 10000.
# No answer computed or shown anywhere in this video.
pose = {"bias": 0.04, "n_from": 400, "n_to": 10000}
vals = {"sensor": sensor, "mse": mse, "exercise_pose": pose,
        "source": "deck fs25-10/11 synthetic sensor, fs25-15 schematic target, fs25-mse/18, fs25-19/20 synthetic MSE floor, fs25-predict-exercises pose; synthetic/schematic labels preserved"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T2_5 verify PASS: sensor bias", sensor["bias"],
      "rmse", round(mse["rmse_n100"], 4), round(mse["rmse_n1e6"], 4),
      "unbiased@10k", mse["rmse_unbiased_n10000"])
