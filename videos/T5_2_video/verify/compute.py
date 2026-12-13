#!/usr/bin/env python3
"""Recompute T5_2 values from deck synthetic CSVs / enumeration; assert vs deck outputs."""
import csv, json, pathlib
from collections import Counter
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_2")

rows = list(csv.DictReader(open(DECK / "data/t5_2_commute_synthetic.csv")))
assert len(rows) == 120 and set(rows[0]) == {"mtr", "bus"}
cells = Counter((int(r["mtr"]), int(r["bus"])) for r in rows)
commute = {"n": 120, "mtr_only": cells[(1, 0)], "both": cells[(1, 1)],
           "bus_only": cells[(0, 1)], "neither": cells[(0, 0)]}
commute["mtr_margin"] = commute["mtr_only"] + commute["both"]
commute["bus_margin"] = commute["bus_only"] + commute["both"]
commute["margin_sum"] = commute["mtr_margin"] + commute["bus_margin"]
commute["at_least_one"] = commute["mtr_only"] + commute["both"] + commute["bus_only"]
commute["not_both"] = commute["n"] - commute["both"]
assert commute == {"n": 120, "mtr_only": 44, "both": 34, "bus_only": 18,
                   "neither": 24, "mtr_margin": 78, "bus_margin": 52,
                   "margin_sum": 130, "at_least_one": 96, "not_both": 86}, commute
assert commute["mtr_only"] + commute["both"] + commute["bus_only"] + commute["neither"] == 120
assert commute["mtr_margin"] + commute["bus_margin"] - commute["both"] == commute["at_least_one"]

# two dice events (deck F13-F14)
pairs = [(i, j) for i in range(1, 7) for j in range(1, 7)]
A = [p for p in pairs if sum(p) >= 10]; B = [p for p in pairs if p[0] == p[1]]
dice = {"pairs": len(pairs), "A": A, "B": B, "overlap": sorted(set(A) & set(B)),
        "union": len(set(A) | set(B)), "union_pct": round(100 * len(set(A) | set(B)) / 36, 1)}
assert len(A) == len(B) == 6 and dice["overlap"] == [(5, 5), (6, 6)]
assert dice["union"] == 10 and dice["union_pct"] == 27.8

# one die inclusive or (deck F27-F28)
Ae, Be = {2, 4, 6}, {5, 6}
one_die = {"A": sorted(Ae), "B": sorted(Be), "union": sorted(Ae | Be),
           "intersection": sorted(Ae & Be), "union_prob": "2/3"}
assert one_die["union"] == [2, 4, 5, 6] and one_die["intersection"] == [6]

def regions(n, a, b, both):
    r = {"n": n, "a_margin": a, "b_margin": b, "only_a": a - both, "both": both,
         "only_b": b - both}
    r["neither"] = n - r["only_a"] - both - r["only_b"]
    r["at_least_one"] = r["only_a"] + both + r["only_b"]
    r["not_both"] = n - both
    assert r["only_a"] + both + r["only_b"] + r["neither"] == n
    assert a + b - both == r["at_least_one"]
    return r

clubs = regions(40, 18, 12, 5)
assert (clubs["only_a"], clubs["both"], clubs["only_b"], clubs["neither"]) == (13, 5, 7, 15)
assert clubs["at_least_one"] == 25 and clubs["not_both"] == 35
clubs["not_coding"] = 40 - 18
assert clubs["not_coding"] == 22
# illustrative claim errors (deck F66-F67, labelled invented in deck)
clubs["claim_at_least_one"] = 30; clubs["claim_neither"] = 10; clubs["claim_not_coding"] = 30

quadrats = regions(50, 22, 17, 9)
assert (quadrats["only_a"], quadrats["both"], quadrats["only_b"], quadrats["neither"]) == (13, 9, 8, 20)
assert quadrats["at_least_one"] == 30

# verbatim deck outputs (R + Python) contain headline numbers
for name in ("region_counts_r.txt", "region_counts_python.txt"):
    t = (DECK / "outputs" / name).read_text()
    for needle in ("rows in file: 120", "missing values: 0", "both: 34",
                   "MTR only: 44", "bus only: 18", "neither: 24",
                   "regions sum to: 120", "at least one: 96", "not both: 86"):
        assert needle in t, (name, needle)

vals = {"commute": commute, "dice": dice, "one_die": one_die,
        "clubs": clubs, "quadrats": quadrats,
        "source": "deck 5.2 v1.4 content.tex read in full (92 frames); commute CSV recomputed; "
                  "dice/one-die enumerated; clubs/quadrats region arithmetic; matches outputs/"
                  "region_counts_{r,python}.txt verbatim values; gated exercise/self-study "
                  "answers not used; B12 third-event variant is EXTENSION, unanswered"}
(V / "values.json").write_text(json.dumps(vals, indent=1) + "\n")
print("T5_2 verify PASS commute", commute, "dice union", dice["union"],
      "clubs", clubs["at_least_one"], "quadrats", quadrats["at_least_one"])
