#!/usr/bin/env python3
"""Verify every on-screen number for T2_4_video (rebuild-full v5) against
deck 2.4 frames fs24-1/4/5/7/8/10/12/14/15/21/23/24/25/30 and the deck
expected-values file. Writes ../values.json.

One insight: random sampling is fair only inside the frame it is given;
missing cases have inclusion probability zero, so flawless (even huge)
samples centre on the frame value, not the target.

The harder variant (register covering 80%, sample doubled) is posed
unsolved: only the deck's 80% coverage is recorded, no answer computed.
Repeated-estimate markers in B06/B07 are a qualitative visualisation of
the deck claim 'centred on 7.0, varying around it' (fs24-8) - no invented
estimate values are asserted anywhere.
"""
import itertools, json, pathlib
from math import comb

HERE = pathlib.Path(__file__).resolve()
VDIR = HERE.parents[1]
DECK = HERE.parents[4] / "fs_slides/topics/W02/T2_4"

expected = (DECK / "data/T2_4_v14_expected_values.txt").read_text()
for needle in ["target mean 6.8", "frame bias +0.2", "800@7.0, 200@6.0",
               "coverage 80%", "11/21=52.4% (fair 33.3%)"]:
    assert needle in expected, needle

# Hook (fs24-1): 5,000 email replies.
email_replies = 5000

# Undercoverage sleep example, stipulated/synthetic (fs24-7/8).
under = {"target_n": 1000, "frame_n": 800, "excluded_n": 200,
         "frame_mean": 7.0, "excluded_mean": 6.0}
under["target_mean"] = (800 * 7.0 + 200 * 6.0) / 1000
under["bias"] = round(under["frame_mean"] - under["target_mean"], 10)
assert under["target_mean"] == 6.8 and under["bias"] == 0.2
assert under["frame_n"] + under["excluded_n"] == under["target_n"]

# Dot-field visual scaling (EXTENSION, exact): 50 dots, each = 20 students.
dot_scale = {"dots_total": 50, "students_per_dot": 20,
             "dots_in_frame": 40, "dots_excluded": 10}
assert dot_scale["dots_total"] * 20 == under["target_n"]
assert dot_scale["dots_in_frame"] * 20 == under["frame_n"]
assert dot_scale["dots_excluded"] * 20 == under["excluded_n"]

# SRS fairness (fs24-21/23/24): inclusion n/N inside, exactly 0 outside.
# Exact check on the deck's tiny case N=6, n=2: each unit in 5 of 15 samples.
samples = list(itertools.combinations(range(6), 2))
assert len(samples) == comb(6, 2) == 15
assert all(sum(u in s for s in samples) == 5 for u in range(6))
assert 5 / 15 == 2 / 6
srs = {"inclusion_formula": "n/N", "unlisted_inclusion": 0,
       "tiny_N": 6, "tiny_n": 2, "tiny_samples": 15, "tiny_appearances": 5}

# Duplicate defect (fs24-24/25): one name listed twice, N=6, n=2.
# Frame has 7 entries; P(at least one copy drawn) = 1 - C(5,2)/C(7,2) = 11/21.
dup_prob = 1 - comb(5, 2) / comb(7, 2)
duplicate = {"N": 6, "n": 2, "frame_entries": 7,
             "fair": 2 / 6, "fair_pct": round(100 * 2 / 6, 1),
             "dup": dup_prob, "dup_pct": round(100 * dup_prob, 1)}
assert abs(dup_prob - 11 / 21) < 1e-12
assert duplicate["fair_pct"] == 33.3 and duplicate["dup_pct"] == 52.4

# Screening register (fs24-14): coverage only; harder variant posed unsolved.
screening_coverage = {"target_n": 12000, "frame_n": 9600, "coverage": 9600 / 12000}
assert screening_coverage["coverage"] == 0.8
# Dot-field for B11: 80% of 50 dots inside the register boundary.
assert 0.8 * dot_scale["dots_total"] == 40

values = {
    "email_replies": email_replies,
    "undercoverage": under,
    "dot_scale": dot_scale,
    "srs": srs,
    "duplicate": duplicate,
    "screening_coverage": screening_coverage,
    "source": ("deck fs24-1 (5,000 replies), fs24-7/8 (stipulated sleep "
               "800@7.0 + 200@6.0 -> 6.8, bias +0.2), fs24-21/23/24 "
               "(SRS n/N, unlisted 0), fs24-24/25 (duplicate 33.3% -> 52.4%), "
               "fs24-14 (register coverage 80%, variant posed unsolved); "
               "asserted against data/T2_4_v14_expected_values.txt"),
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("compute OK:", json.dumps({k: values[k] for k in
      ["email_replies", "undercoverage", "duplicate", "screening_coverage"]}))
