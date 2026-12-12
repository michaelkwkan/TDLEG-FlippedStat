#!/usr/bin/env python3
"""Recompute every T1.9 on-screen number from deck data; assert vs deck
outputs/expected values. Clinic variant is posed unanswered: only the deck's
stated claim inputs are recorded, its solution is NOT computed."""
import csv, json, pathlib, statistics

V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path.home() / "workspace/flippedstat/fs_slides/topics/W01/T1_9"
rows = list(csv.DictReader(open(DECK / "data/w01_quiz_synthetic.csv")))
scores = [float(r["quiz_score"]) for r in rows if r["quiz_score"] != ""]
blank_ids = [int(r["id"]) for r in rows if r["quiz_score"] == ""]
q = {
    "rows": len(rows), "cols": 3, "missing_score": len(rows) - len(scores),
    "missing_hours": sum(1 for r in rows if r["study_hours"] == ""),
    "used": len(scores), "sum": sum(scores), "mean": statistics.mean(scores),
    "median": statistics.median(scores), "sd": statistics.stdev(scores),
    "below60": sum(1 for s in scores if s < 60),
    "at_or_above60": sum(1 for s in scores if s >= 60),
    "blank_as_zero": sum(scores) / len(rows), "scores": scores,
    "blank_ids": blank_ids,
}
assert (q["rows"], q["missing_score"], q["missing_hours"], q["used"],
        q["sum"], q["below60"], q["at_or_above60"]) == (20, 2, 0, 18, 1083, 8, 10)
assert round(q["mean"], 2) == 60.17 and q["median"] == 61.0
assert round(q["sd"], 2) == 10.46 and round(q["blank_as_zero"], 2) == 54.15
r_out = (DECK / "outputs/prompt_contract_r.txt").read_text()
py_out = (DECK / "outputs/prompt_contract_python.txt").read_text()
for s in ("rows in file: 20", "missing quiz_score: 2", "valid n: 18",
          "WRONG blanks-as-zero mean: 54.15"):
    assert s in r_out, s
assert "valid n: 18" in py_out and "below 60" in py_out
weak = (DECK / "prompts/copy_weak.txt").read_text()
assert "average score" in weak and "doing" in weak
contract = (DECK / "prompts/copy_contract.txt").read_text()
assert contract.count("\n") >= 5 and "three checks" in contract
vals = {
    "contract": {"clauses": 5},
    "quiz": q,
    "log": {"fields": ["Date", "Tool", "File", "n", "Prompt", "Output",
                       "Checks", "Decision"]},
    # Deck fs19-21 claim only, posed unanswered; no solution values.
    "clinic": {"patients": 12, "blank": 2, "claimed": 109.17, "threshold": 120},
    "source": "deck T1_9 data/w01_quiz_synthetic.csv, prompts/copy_*.txt, "
              "outputs/prompt_contract_*.txt, data/T1_9_v14_expected_values.txt",
}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T1_9 verify PASS: 20 rows 2 missing n=18 sum 1083 mean 60.17 "
      "wrong 54.15 below60 8/18 at-or-above 10")
