#!/usr/bin/env python3
"""Recompute every T1.7 on-screen number from deck data; assert deck code and
verbatim outputs contain the exact lines shown. Sensor variant is posed
unanswered: only deck-stated inputs recorded, its solution NOT computed."""
import csv, json, pathlib, random, statistics

V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W01/T1_7"
rows = list(csv.DictReader(open(DECK / "data/w01_quiz_synthetic.csv")))
scores = [float(r["quiz_score"]) for r in rows if r["quiz_score"] != ""]
blank_ids = [int(r["id"]) for r in rows if r["quiz_score"] == ""]
hand = [48, 54, 60, 62, 70]
rng = random.Random(42)
py_draws = [round(rng.random(), 4) for _ in range(5)]

r_code = (DECK / "code/run_code_summary.R").read_text()
py_code = (DECK / "code/run_code_summary.py").read_text()
r_out = (DECK / "outputs/run_code_summary_r.txt").read_text()
py_out = (DECK / "outputs/run_code_summary_python.txt").read_text()
# exact code/output lines shown on screen must exist verbatim in deck artefacts
for s in ('d <- read.csv("data/w01_quiz_synthetic.csv")', "print(names(d))",
          "s <- d$quiz_score", "mean(s, na.rm = TRUE)", "median(s, na.rm = TRUE)",
          "sd(s, na.rm = TRUE)"):
    assert s in r_code, s
for s in ("import pandas as pd", 'd = pd.read_csv("data/w01_quiz_synthetic.csv")',
          "print(list(d.columns))", "s = d.quiz_score", "s.mean()", "s.median()",
          "s.std()"):
    assert s in py_code, s
for s in ('[1] "id"          "quiz_score"  "study_hours"',
          "rows read: 20  blanks: 2  used: 18", "mean: 60.16667",
          "median: 61", "sd (n-1): 10.46141",
          "runif seed 42: 0.9148 0.9371 0.2861 0.8304 0.6417"):
    assert s in r_out, s
for s in ("['id', 'quiz_score', 'study_hours']",
          "rows read: 20 blanks: 2 used: 18",
          "mean: 60.166666666666664", "median: 61.0",
          "std (ddof=1): 10.46141369369304",
          "random seed 42: [0.6394, 0.025, 0.275, 0.2232, 0.7365]"):
    assert s in py_out, s
expected = (DECK / "data/T1_7_v14_expected_values.txt").read_text()
assert "quiz n=18/20 sum=1083 mean=60.1667" in expected

vals = {
    "stale": {"before": [50, 60, 70], "mean_before": statistics.mean([50, 60, 70]),
              "after": [50, 60, 70, 100], "n_after": 4,
              "mean_after": statistics.mean([50, 60, 70, 100])},
    "quiz": {"rows": len(rows), "blanks": len(rows) - len(scores),
             "used": len(scores), "sum": sum(scores),
             "mean": statistics.mean(scores), "median": statistics.median(scores),
             "sd": statistics.stdev(scores),
             "blank_as_zero": sum(scores) / len(rows),
             "scores": scores, "blank_ids": blank_ids},
    "hand": {"scores": hand, "mean": statistics.mean(hand),
             "median": statistics.median(hand), "sd": statistics.stdev(hand),
             "ss": sum((x - statistics.mean(hand)) ** 2 for x in hand)},
    "blank": {"values": [60, 70], "mean": 65.0, "median": 65.0,
              "sd": statistics.stdev([60, 70]), "used": 2},
    "seed": {"python42": py_draws,
             "r42": [0.9148, 0.9371, 0.2861, 0.8304, 0.6417]},
    # Deck fs17-48 stated inputs only, posed unanswered; no solution values.
    "sensor": {"hours": 10, "recorded": 8, "offline": 2},
    "source": "deck T1_7 data/w01_quiz_synthetic.csv, code/run_code_summary.*, "
              "outputs/run_code_summary_*.txt, data/T1_7_v14_expected_values.txt",
}
assert vals["stale"]["mean_before"] == 60 and vals["stale"]["mean_after"] == 70
q = vals["quiz"]
assert (q["rows"], q["blanks"], q["used"], q["sum"], q["blank_ids"]) == \
    (20, 2, 18, 1083, [7, 14])
assert round(q["mean"], 2) == 60.17 and q["median"] == 61.0
assert round(q["sd"], 2) == 10.46 and round(q["blank_as_zero"], 2) == 54.15
h = vals["hand"]
assert h["mean"] == 58.8 and h["median"] == 60 and round(h["sd"], 2) == 8.32
assert abs(h["ss"] - 276.8) < 1e-9
assert round(vals["blank"]["sd"], 2) == 7.07
assert py_draws == [0.6394, 0.025, 0.275, 0.2232, 0.7365]
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T1_7 verify PASS: stale 60->70, 20=18+2 mean 60.17 median 61 sd 10.46, "
      "hand 58.8/60/8.32, blank 65.0 n=2, seed42 py", py_draws)
