#!/usr/bin/env python3
"""Recompute T5_5 values: enumerate cards/die, recompute clubs CSV, assert vs deck outputs."""
import csv, itertools, json, pathlib
from fractions import Fraction as F
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_5")

# cards: suits x ranks; red = hearts/diamonds, face = J/Q/K
cards = [(s, r) for s in "HDCS" for r in range(1, 14)]
red = [c for c in cards if c[0] in "HD"]
face = [c for c in cards if c[1] >= 11]
both = [c for c in cards if c in red and c in face]
union = [c for c in cards if c in red or c in face]
assert (len(cards), len(red), len(face), len(both), len(union)) == (52, 26, 12, 6, 32)
assert F(len(union), 52) == F(8, 13) and abs(32/52 - 0.62) < 0.005
regions_cards = {"only_red": 20, "both": 6, "only_face": 6, "neither": 20}
assert sum(regions_cards.values()) == 52

# subjects (synthetic, deck fs55-08/09)
assert 90 + 70 - 40 == 120 and F(120, 200) == F(3, 5) and 200 - 120 == 80

# die: even vs {1}, disjoint, not independent
even, one = {2, 4, 6}, {1}
assert even & one == set() and F(3, 6) + F(1, 6) == F(4, 6)
assert F(1, 2) * F(1, 6) == F(1, 12) != 0

# triage partition (synthetic, deck fs55-20)
assert abs(0.50 + 0.30 + 0.20 - 1.00) < 1e-12 and abs(0.50 + 0.30 - 0.80) < 1e-12

# MTR (synthetic, omitted from video; audited for deck-defect check)
assert 150 + 90 - 60 == 180 and F(180, 240) == F(3, 4)
# email (adapted, omitted; audited)
assert 1195 + 2726 == 3921 and 367 + 1195 - 209 == 1353 and 3921 - 1353 == 2568

# clubs: recompute from shipped synthetic CSV
rows = list(csv.DictReader(open(DECK / "data/clubs_synthetic.csv")))
assert len(rows) == 100
def col(r, c): return int(r[c])
single = [sum(col(r, c) for r in rows) for c in ("club_a", "club_b", "club_c")]
pair = [sum(col(r, a) & col(r, b) for r in rows)
        for a, b in [("club_a", "club_b"), ("club_a", "club_c"), ("club_b", "club_c")]]
triple = sum(col(r, "club_a") & col(r, "club_b") & col(r, "club_c") for r in rows)
union_ie = sum(single) - sum(pair) + triple
direct = sum(1 for r in rows if col(r, "club_a") or col(r, "club_b") or col(r, "club_c"))
assert single == [40, 35, 30] and pair == [15, 12, 10] and triple == 5
assert union_ie == direct == 73 and 100 - direct == 27
assert abs(sum(single)/100 - 1.05) < 1e-12
# eight regions from membership patterns
from collections import Counter
pat = Counter((col(r, "club_a"), col(r, "club_b"), col(r, "club_c")) for r in rows)
regions = [pat[(1,0,0)], pat[(0,1,0)], pat[(0,0,1)], pat[(1,1,0)],
           pat[(1,0,1)], pat[(0,1,1)], pat[(1,1,1)], pat[(0,0,0)]]
assert regions == [18, 15, 13, 10, 7, 5, 5, 27] and sum(regions) == 100
assert sum(regions[:7]) == 73
# tally check: triple +3-3+1, pair-only +2-1, single-only +1
assert 3 - 3 + 1 == 1 and 2 - 1 == 1
# union bounds
assert max(single)/100 == 0.40 and min(1, sum(single)/100) == 1 and 0.40 <= 0.73 <= 1 < 1.05
# region CSV shipped with deck agrees
fig = [int(r["count"]) for r in csv.DictReader(open(DECK / "data/fig_club_regions.csv"))]
assert fig == regions, fig
# verbatim outputs agree (both languages)
for name in ["clubs_union_python.txt", "clubs_union_r.txt"]:
    t = (DECK / "outputs" / name).read_text()
    for s in ["rows read: 100", "missing values: 0", "union (inclusion-exclusion): 73",
              "union (direct row count): 73", "P(at least one club): 0.73",
              "P(no club): 0.27", "naive sum of singles / n: 1.05"]:
        assert s in t, (name, s)

vals = {
 "cards": {"n": 52, "red": 26, "face": 12, "both": 6, "naive": 38, "union": 32,
           "p_union": "8/13", "p_union_dec": round(32/52, 4), "regions": regions_cards},
 "subjects": {"n": 200, "maths": 90, "stats": 70, "both": 40, "union": 120,
              "p_union": 0.60, "neither": 80, "p_neither": 0.40,
              "regions": [50, 40, 30, 80]},
 "die": {"even": [2, 4, 6], "one": [1], "p_union": "4/6", "p_both": 0,
         "product": "1/12"},
 "triage": {"routine": 0.50, "urgent": 0.30, "critical": 0.20, "sum": 1.00,
            "routine_or_urgent": 0.80},
 "clubs": {"n": 100, "single": single, "pair": pair, "triple": triple,
           "union_ie": union_ie, "direct": direct, "p_union": 0.73,
           "none": 27, "p_none": 0.27, "naive": 1.05, "regions": regions},
 "tally": {"triple": [3, -3, 1], "pair_only": [2, -1], "single_only": [1]},
 "bounds": {"lower": 0.40, "upper": 1, "claimed": 1.05, "actual": 0.73},
 "workflow": {"excel": "=(SUM(B2:D2)-SUM(B3:D3)+B4)/B5 = 0.73",
              "missing_code": -99,
              "output_lines": ["rows read: 100", "missing values: 0",
                               "single counts: [40, 35, 30]",
                               "pairwise counts: [15, 12, 10] triple: 5",
                               "union (inclusion-exclusion): 73",
                               "union (direct row count): 73",
                               "P(at least one club): 0.73",
                               "naive sum of singles / n: 1.05"]},
 "source": "deck 5.5 v1.4 content.tex read in full (76 frames incl. titlepage/gated/appendix); cards/die enumerated; clubs recomputed from data/clubs_synthetic.csv and matched to fig_club_regions.csv + outputs/clubs_union_{python,r}.txt verbatim; subjects/triage/MTR/email audited, no deck maths defect found; synthetic/illustrative labels as in deck; gated answers not used; B13 four-club tally EXTENSION unanswered (not computed here)"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T5_5 verify PASS cards", len(union), "clubs", single, pair, triple, union_ie, regions)
