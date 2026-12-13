#!/usr/bin/env python3
"""Recompute T4_7 values from deck synthetic CSV; assert vs deck outputs."""
import csv, json, math, pathlib, statistics as st
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W04/T4_7")
rows = list(csv.DictReader(open(DECK / "data/w02_survey_synthetic.csv")))
assert len(rows) == 60
sleep_raw = [r["sleep_hours"] for r in rows]
comm_raw = [float(r["commute_min"]) for r in rows]
assert sleep_raw.count("") == 3 and sleep_raw.count("unknown") == 1
assert comm_raw.count(-99.0) == 2
sleep = [float(x) for x in sleep_raw if x not in ("", "unknown")]
comm = [x for x in comm_raw if x != -99]
both_sleep = [float(r["sleep_hours"]) for r in rows
              if r["sleep_hours"] not in ("", "unknown")
              and float(r["commute_min"]) != -99]

def q1(xs):
    xs = sorted(xs); pos = 0.25 * (len(xs) - 1)
    lo, hi = math.floor(pos), math.ceil(pos)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)

def r2(x): return round(x, 2)
raw = {"n": len(comm_raw), "mean": r2(st.mean(comm_raw)),
       "np_std_ddof0": r2(st.pstdev(comm_raw)), "q1": q1(comm_raw)}
correct = {"n": len(comm), "mean": r2(st.mean(comm)),
           "sample_sd_ddof1": r2(st.stdev(comm)),
           "population_sd_ddof0": r2(st.pstdev(comm)), "q1": q1(comm)}
assert raw == {"n": 60, "mean": 40.63, "np_std_ddof0": 32.54, "q1": 30.75}, raw
assert correct == {"n": 58, "mean": 45.45, "sample_sd_ddof1": 20.18,
                   "population_sd_ddof0": 20.0, "q1": 32.5}, correct
ledger = {"rows": 60, "sleep_missing": 60 - len(sleep),
          "commute_missing": 60 - len(comm), "sleep_valid": len(sleep),
          "commute_valid": len(comm), "both_valid": len(both_sleep)}
assert ledger == {"rows": 60, "sleep_missing": 4, "commute_missing": 2,
                  "sleep_valid": 56, "commute_valid": 58, "both_valid": 54}
deletion = {"subset_n": len(sleep), "subset_mean": r2(st.mean(sleep)),
            "complete_case_n": len(both_sleep),
            "complete_case_mean": r2(st.mean(both_sleep)),
            "rows_dropped_any_column": 60 - len(both_sleep),
            "valid_sleep_rows_lost": len(sleep) - len(both_sleep),
            "raw_dropna_rows": 57}
assert deletion["subset_mean"] == 6.91 and deletion["complete_case_mean"] == 6.93
assert deletion["rows_dropped_any_column"] == 6
assert deletion["valid_sleep_rows_lost"] == 2
sorting = {"raw_head": [int(x) for x in sorted(comm_raw)[:5]],
           "valid_five": [int(x) for x in sorted(comm)[:5]],
           "tie_34_count": Counter(comm)[34.0],
           "tie_91_count": Counter(comm)[91.0]}
assert sorting == {"raw_head": [-99, -99, 5, 6, 9],
                   "valid_five": [5, 6, 9, 12, 17],
                   "tie_34_count": 4, "tie_91_count": 2}, sorting
defaults = {"np_std_ddof": 0, "pandas_std_ddof": 1, "r_sd_denominator": "n-1",
            "quartile": "linear interpolation (type 7)",
            "dropna_how": "any", "sentinel": -99, "unknown_declared": False}
# verbatim deck outputs (checked by running in deck; not hand-typed values)
py = (DECK / "outputs/audit_defaults_python.txt").read_text()
r = (DECK / "outputs/audit_defaults_r.txt").read_text()
for s in ["rows in file: 60", "missing sleep_hours: 4",
          "missing commute_min: 2", "valid n sleep / commute / both: 56 / 58 / 54",
          "commute mean (min): 45.45", "commute sample SD, ddof=1 (min): 20.18",
          "commute Q1, linear (min): 32.50",
          "sleep mean, subset deletion: 6.91",
          "sleep mean, complete-case: 6.93",
          "five smallest valid commutes: 5, 6, 9, 12, 17"]:
    assert s in py, s
assert "commute Q1, type 7 (min): 32.50" in r
exp = (DECK / "data/T4_7_v14_expected_values.txt").read_text()
assert "ALL CHECKS PASSED" in exp
vals = {"raw": raw, "correct": correct, "ledger": ledger,
        "deletion": deletion, "sorting": sorting, "defaults": defaults,
        "outputs": {"python": "outputs/audit_defaults_python.txt",
                    "r": "outputs/audit_defaults_r.txt"},
        "source": "deck 4.7 v1.4 content.tex read in full (103 frames); synthetic CSV recomputed; matches outputs/audit_defaults_{r,python}.txt verbatim values; gated exercise answers not used; B11 overlap-missing variant is EXTENSION, unanswered"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T4_7 verify PASS raw", raw, "correct", correct,
      "ledger", ledger, "deletion", deletion, "sorting", sorting)
