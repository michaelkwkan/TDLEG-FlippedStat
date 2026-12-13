#!/usr/bin/env python3
"""Recompute T5_4 values by enumeration/formula; assert vs deck 5.4 outputs."""
import csv, itertools, json, math, pathlib
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_4")

# Officers vs committees, 3 from 10 (deck F23-F26, F55-F56)
students = list(range(10))
ordered = list(itertools.permutations(students, 3))
committees = list(itertools.combinations(students, 3))
groups = Counter(frozenset(o) for o in ordered)
assert len(ordered) == 720 == math.perm(10, 3) == 10 * 9 * 8
assert len(committees) == 120 == math.comb(10, 3)
assert set(groups.values()) == {6} and len(groups) == 120
assert 720 // 6 == 120 and math.factorial(3) == 6
abc = ["".join(p) for p in itertools.permutations("ABC")]
assert abc == ["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"]
claim_pct = round(100 * 3 / 720, 1)          # illustrative AI claim, deck F55
assert claim_pct == 0.4
serve = 3 / 10                                # symmetry check, deck F56
assert serve == 0.3

# STATISTICS repeated letters (deck F21-F22); AAB small check enumerated
word = "STATISTICS"; counts = Counter(word)
assert len(word) == 10 and counts == {"S": 3, "T": 3, "I": 2, "A": 1, "C": 1}
denom = math.factorial(3) * math.factorial(3) * math.factorial(2)
stat = math.factorial(10) // denom
assert (math.factorial(10), denom, stat) == (3628800, 72, 50400)
assert len(set(itertools.permutations("AAB"))) == 3 == math.factorial(3) // math.factorial(2)

# Society team, synthetic CSV (deck F38-F39, F50-F52 outputs)
rows = list(csv.DictReader(open(DECK / "data/t5_4_society_synthetic.csv")))
assert len(rows) == 12
senior = [int(r["senior"]) for r in rows]
assert sum(senior) == 2
teams = list(itertools.combinations(range(12), 3))
none = sum(1 for t in teams if sum(senior[i] for i in t) == 0)
total, at_least = len(teams), len(teams) - none
assert (total, none, at_least) == (220, 120, 100)
assert math.comb(12, 3) == 220 and math.comb(10, 3) == 120
assert math.perm(12, 3) == 1320 and 1320 // 220 == 6
prob = at_least / total
assert abs(prob - 5 / 11) < 1e-12 and round(prob, 4) == 0.4545
for fn in ("counting_teams_r.txt", "counting_teams_python.txt"):
    txt = (DECK / "outputs" / fn).read_text()
    for needle in ("220", "120", "100", "0.4545", "1320"):
        assert needle in txt, (fn, needle)

values = {
  "officers": {"n": 10, "k": 3, "ordered": 720, "stages": [10, 9, 8],
               "committees": 120, "orderings_each": 6, "abc_orders": abc,
               "claim_pct": claim_pct, "serve_prob": serve},
  "statistics_word": {"letters": 10, "counts": dict(counts),
                      "labelled": 3628800, "swap_divisor": 72,
                      "distinct": 50400, "aab_check": 3},
  "society": {"members": 12, "seniors": 2, "non_seniors": 10,
              "total_teams": 220, "no_senior": 120, "at_least_one": 100,
              "prob": round(prob, 4), "prob_fraction": "5/11",
              "ordered_triples": 1320, "ordered_factor": 6},
  "source": "deck 5.4 v1.4 content.tex read in full (81 frames + titlepage); "
            "permutations/combinations enumerated and grouped (each committee "
            "exactly 6 ordered triples); STATISTICS formula + AAB enumeration; "
            "society synthetic CSV enumerated, asserted vs verbatim R/Python "
            "outputs; gated exercise/self-study answers not used; B12 "
            "four-person variant EXTENSION, unanswered",
}
(V / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("T5_4 verify OK", values["officers"], values["society"])
