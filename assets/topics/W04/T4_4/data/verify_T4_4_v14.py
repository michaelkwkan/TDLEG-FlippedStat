"""Assert every number in Topic 4.4 v1.4 and generate figure CSVs.
Run from this topic folder: python3 data/verify_T4_4_v14.py
Figure protocol: statistical figures are plotted with \\addplot table from
the fig_*.csv files written here, never from hand-typed coordinates."""
import csv, math

def read(path):
    return list(csv.DictReader(open(path)))

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return read(path)

# --- Delay causes (original synthetic replacement; counts sum to n) ---
d = read("data/delay_causes_synthetic.csv")
counts = [int(r["count"]) for r in d]
assert counts == [168, 118, 84, 22, 8] and sum(counts) == 400
shares = [100 * c / 400 for c in counts]
assert shares == [42.0, 29.5, 21.0, 5.5, 2.0] and sum(shares) == 100.0
assert shares[0] + shares[1] == 71.5          # top two
assert shares[0] / shares[2] == 2.0           # largest vs overslept
assert shares[0] / shares[3] > 7              # over seven times weather
angles = [round(3.6 * s, 1) for s in shares]
assert angles == [151.2, 106.2, 75.6, 19.8, 7.2] and abs(sum(angles) - 360) < 1e-9
# overslept closer (in angle) to late connecting than to weather
assert abs(angles[2] - angles[1]) < abs(angles[2] - angles[3])

# fig: sorted horizontal bars, ascending so largest is on top; one bar/category
order = sorted(range(5), key=lambda i: shares[i])
fig = write_csv("data/fig_delay_bars.csv", ["position", "share_pct"],
                [(pos + 1, shares[i]) for pos, i in enumerate(order)])
assert len(fig) == 5 and sum(float(r["share_pct"]) for r in fig) == 100.0
assert [float(r["share_pct"]) for r in fig] == sorted(shares)

# fig: pie slices drawn clockwise from 90 degrees, in descending share order
rows, start = [], 90.0
for s, a in zip(shares, angles):
    end = start - a
    rows.append((round(start, 1), round(end, 1), round((start + end) / 2, 1), s))
    start = end
fig = write_csv("data/fig_pie_slices.csv",
                ["start_deg", "end_deg", "mid_deg", "share_pct"], rows)
assert abs(sum(float(r["start_deg"]) - float(r["end_deg"]) for r in fig) - 360) < 1e-9
for r, s in zip(fig, shares):
    assert abs((float(r["start_deg"]) - float(r["end_deg"])) - 3.6 * s) < 1e-9

# --- Area / radius trap ---
a = read("data/area_example.csv")
vals = [float(r["value"]) for r in a]; radii = [float(r["radius_cm"]) for r in a]
assert vals == [25, 100] and vals[1] / vals[0] == 4
assert radii[1] / radii[0] == 2 and (radii[1] / radii[0]) ** 2 == 4   # honest
assert 4 ** 2 == 16                                                  # the trap
fig = write_csv("data/fig_area_circles.csv", ["value", "radius_cm"],
                [(int(v), r) for v, r in zip(vals, radii)])
assert [float(r["radius_cm"]) for r in fig] == radii

# --- Fee / enrolment index (2022 = 100), rebasing to 2024 ---
f = read("data/fee_enrolment_synthetic.csv")
fee = [float(r["fee_hkd_thousand"]) for r in f]
enr = [float(r["enrolment"]) for r in f]
assert fee == [40, 41, 43, 45, 46] and enr == [800, 790, 760, 740, 720]
fee_i = [100 * x / fee[0] for x in fee]; enr_i = [100 * x / enr[0] for x in enr]
assert fee_i == [100, 102.5, 107.5, 112.5, 115]
assert enr_i == [100, 98.75, 95, 92.5, 90]
assert fee_i[-1] - enr_i[-1] == 25                       # index points
assert abs(100 / 107.5 - 0.930) < 0.001
rebased = [round(100 * x / fee_i[2], 1) for x in fee_i]
assert rebased == [93.0, 95.3, 100.0, 104.7, 107.0]
assert abs((fee_i[-1] / fee_i[0]) - (rebased[-1] / rebased[0])) < 0.002  # ratios kept
fig = write_csv("data/fig_fee_enrolment_index.csv",
                ["year", "fee_index", "enrolment_index"],
                [(2022 + i, fee_i[i], enr_i[i]) for i in range(5)])
assert [float(r["fee_index"]) for r in fig] == fee_i
assert [float(r["enrolment_index"]) for r in fig] == enr_i

# --- Library transfer example (year 1 = 100) ---
l = read("data/library_synthetic.csv")
vis = [float(r["visits_thousand"]) for r in l]
dow = [float(r["downloads_thousand"]) for r in l]
vis_i = [100 * x / vis[0] for x in vis]; dow_i = [100 * x / dow[0] for x in dow]
assert vis_i == [100, 105, 110, 117.5, 125] and dow_i == [100, 110, 130, 160, 200]
assert all(dw > v for dw, v in zip(dow, vis))             # downloads always larger
fig = write_csv("data/fig_library_index.csv",
                ["year", "visits_index", "downloads_index"],
                [(i + 1, vis_i[i], dow_i[i]) for i in range(5)])
assert [float(r["downloads_index"]) for r in fig] == dow_i

# --- Exercises use separate data from the worked examples ---
ex = {r["item"]: float(r["value"]) for r in read("data/exercises_synthetic.csv")}
assert ex["bubble_large"] / ex["bubble_small"] == 9       # honest radius x3
assert math.sqrt(9) == 3 and 9 ** 2 == 81                 # trap area ratio
canteen = [ex["canteen_waiting_pct"], ex["canteen_price_pct"],
           ex["canteen_seating_pct"], ex["canteen_choice_pct"]]
assert sum(canteen) == 100 and canteen[0] + canteen[1] == 65
assert round(100 * ex["index_2021_base_2026"] / ex["index_2021_base_2024"], 1) == 85.0
assert round(3.6 * ex["pie_share_a_pct"], 1) == 64.8
assert round(3.6 * ex["pie_share_b_pct"], 1) == 93.6

# --- Shipped outputs are verbatim and contain the headline numbers ---
for path, ver in [("outputs/chart_choice_index_r.txt", "R version 4.3.3"),
                  ("outputs/chart_choice_index_python.txt", "Python 3.12.3")]:
    t = open(path).read()
    assert ver in t
    for needle in ["400", "42.0", "71.5", "115", "25", "200"]:
        assert needle in t, (path, needle)

# --- Slide-source lint for this topic ---
tex = open("content.tex").read()
for banned in ["Read:", "Source:", "SYNTHETIC", "Instructor to add",
               "instructor to add", "BRU", "Dallas", "jamovi", "P.1", "P.2",
               "P.3", "P.4", "P.5", "P.6", "P.7", "P.8", "P.9"]:
    assert banned not in tex, banned
for figfile in ["fig_delay_bars.csv", "fig_fee_enrolment_index.csv",
                "fig_library_index.csv"]:
    assert "addplot" in tex and figfile in tex, figfile
assert "lstinputlisting" in tex and "outputs/chart_choice_index_r.txt" in tex
assert "outputs/chart_choice_index_python.txt" in tex
assert "coordinates {" not in tex          # no hand-typed plotted coordinates
print("ALL CHECKS PASSED")
