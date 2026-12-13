#!/usr/bin/env python3
"""Recompute T4_4 values from deck synthetic CSVs; assert vs deck outputs/expected."""
import csv, json, math, pathlib
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W04/T4_4")

def rows(name):
    with open(DECK / "data" / name) as f:
        return list(csv.DictReader(f))

# delay causes
d = rows("delay_causes_synthetic.csv")
causes = [r["cause"] for r in d]
counts = [int(r["count"]) for r in d]
n = sum(counts)
shares = [100 * c / n for c in counts]
angles = [3.6 * s for s in shares]
assert n == 400 and counts == [168, 118, 84, 22, 8]
assert shares == [42.0, 29.5, 21.0, 5.5, 2.0] and sum(shares) == 100.0
assert [round(a, 1) for a in angles] == [151.2, 106.2, 75.6, 19.8, 7.2]
assert round(sum(angles), 6) == 360.0
assert shares[0] + shares[1] == 71.5
assert shares[0] / shares[2] == 2.0
assert shares[0] / shares[3] > 7  # deck bar title: over seven times weather
# overslept nearer connecting than weather (angle gaps)
assert abs(angles[2] - angles[1]) < abs(angles[2] - angles[3])

# area / radius trap
a = rows("area_example.csv")
vals = [float(r["value"]) for r in a]; radii = [float(r["radius_cm"]) for r in a]
assert vals == [25.0, 100.0] and radii == [0.55, 1.10]
assert vals[1] / vals[0] == 4 and radii[1] / radii[0] == 2
assert (radii[1] / radii[0]) ** 2 == 4 and 4 ** 2 == 16

# fee / enrolment index
f = rows("fee_enrolment_synthetic.csv")
years = [int(r["year"]) for r in f]
fee = [float(r["fee_hkd_thousand"]) for r in f]
enr = [float(r["enrolment"]) for r in f]
fee_i = [100 * x / fee[0] for x in fee]
enr_i = [100 * x / enr[0] for x in enr]
assert years == [2022, 2023, 2024, 2025, 2026]
assert fee_i == [100.0, 102.5, 107.5, 112.5, 115.0]
assert enr_i == [100.0, 98.75, 95.0, 92.5, 90.0]
assert fee_i[-1] - enr_i[-1] == 25.0
rebased = [round(100 * x / fee_i[2], 1) for x in fee_i]
assert rebased == [93.0, 95.3, 100.0, 104.7, 107.0]
assert round(100 / fee_i[2], 3) == 0.930
# rebasing preserves ratios
for i in range(5):
    for j in range(5):
        assert abs((100*fee_i[i]/fee_i[2]) / (100*fee_i[j]/fee_i[2]) - fee_i[i]/fee_i[j]) < 1e-9

# library index
lib = rows("library_synthetic.csv")
vis = [float(r["visits_thousand"]) for r in lib]
dow = [float(r["downloads_thousand"]) for r in lib]
vis_i = [100 * x / vis[0] for x in vis]
dow_i = [100 * x / dow[0] for x in dow]
assert vis_i == [100.0, 105.0, 110.0, 117.5, 125.0]
assert dow_i == [100.0, 110.0, 130.0, 160.0, 200.0]
assert all(dw > v for dw, v in zip(dow, vis))

# verbatim output artefacts present in deck outputs
py_out = (DECK / "outputs/chart_choice_index_python.txt").read_text()
r_out = (DECK / "outputs/chart_choice_index_r.txt").read_text()
assert "total late students: 400" in py_out and "75.60000000000001" in py_out
assert "shares sum (%): 100.0" in py_out and "top two share (%): 71.5" in py_out
assert "2026 gap (index points): 25.0" in py_out
assert "fee rebased to 2024: 93.0, 95.3, 100.0, 104.7, 107.0" in py_out
assert "pie angles (deg): 7.2, 19.8, 75.6, 106.2, 151.2" in r_out

vals_out = {
 "delay": {"n": n, "synthetic": True, "causes": causes, "counts": counts,
   "shares": shares, "angles": [round(x, 1) for x in angles],
   "top_two": 71.5, "largest_over_overslept": 2.0,
   "largest_over_weather": shares[0] / shares[3]},
 "area": {"values": vals, "radii_cm": radii, "value_ratio": 4,
   "honest_radius_ratio": 2, "honest_area_ratio": 4, "trap_area_ratio": 16},
 "fee_enrolment": {"years": years, "fee": fee, "enrolment": enr,
   "fee_index": fee_i, "enrolment_index": enr_i, "gap_2026": 25.0,
   "rebase_factor_2024": 100 / fee_i[2], "fee_rebased_2024": rebased},
 "library": {"visits": vis, "downloads": dow,
   "visits_index": vis_i, "downloads_index": dow_i},
 "source": "deck 4.4 v1.4 content.tex read in full (80 frames); synthetic "
           "CSVs recomputed; matches outputs/chart_choice_index_{r,python}.txt "
           "verbatim values; gated exercise answers not used; B12 rebase-to-2026 "
           "variant is EXTENSION, unanswered"}
(V / "values.json").write_text(json.dumps(vals_out, indent=1) + "\n")
print("T4_4 verify PASS n", n, "shares", shares, "angles",
      [round(x,1) for x in angles], "fee_i", fee_i, "enr_i", enr_i,
      "rebased", rebased, "library", vis_i, dow_i)
