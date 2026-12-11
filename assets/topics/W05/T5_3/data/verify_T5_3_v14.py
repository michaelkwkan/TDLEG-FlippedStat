#!/usr/bin/env python3
"""Assert every number in Topic 5.3 v1.4 and generate its figure CSVs.

Run from the topic folder:  python3 data/verify_T5_3_v14.py
All scenarios are original/synthetic teaching constructions. The coin
simulation uses a fixed seed so the plotted cumulative proportions
reproduce exactly. Figure CSVs are written here and plotted in the deck
with \\addplot table; no plotted coordinate is hand-typed in the .tex.
Writes data/T5_3_v14_expected_values.txt.
"""
import csv, itertools, random, re
from fractions import Fraction as F

out = []
def log(s=""):
    out.append(s); print(s)
def close(a, b, tol=5e-4):
    assert abs(a - b) < tol, (a, b)

# --- Frequency simulation (seeded): cumulative proportion of heads ---
random.seed(20261210)
heads, pts = 0, []
marks = [10, 20, 30, 50, 75, 100, 150, 200, 300, 400, 500, 650, 800, 1000]
for n in range(1, 1001):
    heads += random.random() < 0.5
    if n in marks:
        pts.append((n, heads, round(heads / n, 3)))
assert pts[3] == (50, 32, 0.64) and pts[-1] == (1000, 527, 0.527)
log(f"coin simulation (seed 20261210) cumulative points: {pts}")
log("early 32/50 = 64.0%; after 1000 flips 527 heads = 52.7%")
with open("data/fig_coin_cumulative.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "heads", "prop"]); w.writerows(pts)
back = list(csv.DictReader(open("data/fig_coin_cumulative.csv")))
assert [(int(r["n"]), int(r["heads"]), float(r["prop"])) for r in back] == pts
assert all(abs(float(r["prop"]) - int(r["heads"]) / int(r["n"])) < 5e-4 for r in back)
log("figure check: fig_coin_cumulative.csv points match the seeded run; "
    "each prop = heads/n (annotations 32 of 50 and 527 of 1000 match)")

# --- Calibration illustration and Hong Kong record ---
assert F(28, 100) == F(7, 25)
cal_sd = (100 * 0.3 * 0.7) ** 0.5
assert abs(cal_sd - 4.58) < 0.01 and 20 < 30 - 2 * cal_sd and 30 + 2 * cal_sd < 41
log(f"calibration illustration: 28/100 = 28%; expected 30, SD={cal_sd:.2f}, "
    "so 20-40 is about +/-2.2 SD (illustrative, quantified in Topic 6.2)")
rows = list(csv.DictReader(open("data/t5_3_forecast_synthetic.csv")))
assert len(rows) == 200 and {r["forecast_pct"] for r in rows} == {"30"}
rainy = sum(int(r["rained"]) for r in rows); dry = 200 - rainy
assert (rainy, dry) == (54, 146)
assert F(rainy, 200) == F(27, 100) and F(dry, 200) == F(73, 100)
close(1 - 0.30, 0.70, 1e-12)
log("Hong Kong synthetic record: 200 days forecast at 30%; rained 54 (0.27), "
    "dry 146 (0.73); complement of forecast 1-0.30 = 0.70")
for path, x, prop in [("data/fig_forecast_bar.csv", 1, 0.30),
                      ("data/fig_observed_bar.csv", 2, rainy / 200)]:
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x", "prop"]); w.writerow([x, f"{prop:.2f}"])
fb = list(csv.DictReader(open("data/fig_forecast_bar.csv")))
ob = list(csv.DictReader(open("data/fig_observed_bar.csv")))
assert float(fb[0]["prop"]) == 0.30 and float(ob[0]["prop"]) == rainy / 200
assert rainy + dry == 200
log("figure check: forecast bar 0.30 = the constant forecast_pct/100; "
    "observed bar 0.27 = 54/200 from the shipped data; rainy + dry = 200")

# --- Axioms: assignments, monotonicity, Dutch book ---
loaded = [F(1, 10)] * 5 + [F(1, 2)]
assert sum(loaded) == 1 and all(p >= 0 for p in loaded)
assert 4 * F(3, 10) == F(6, 5)
log("loaded die 5x0.1+0.5 = 1.0 (valid); four 0.3s sum to 1.2 (invalid)")
pairs = [(i, j) for i in range(1, 7) for j in range(1, 7)]
assert sum(1 for p in pairs if sum(p) >= 10) == 6
assert sum(1 for p in pairs if sum(p) == 12) == 1
log("monotonicity example: P(total>=10) = 6/36 >= P(total=12) = 1/36")
cost = F(3, 5) + F(3, 5)
assert cost == F(6, 5) and cost - 1 == F(1, 5)
log("Dutch book: quoter pays 0.6+0.6 = 1.2 for both tickets, receives "
    "exactly 1, guaranteed loss 0.2")

# --- Complement rule examples ---
three = list(itertools.product("HT", repeat=3))
assert len(three) == 8 and sum("H" in c for c in three) == 7
assert F(7, 8) == 1 - F(1, 8)
log("three fair coins: at least one head = 7/8 = 0.875 = 1 - 1/8 (TTT)")
close(1 - 0.94, 0.06, 1e-12)
log("reliability illustration: P(no failure) = 0.94 stated, so "
    "P(at least one failure) = 0.06")
close(1 / 0.3, 3.333, 1e-3)
log(f"AI reciprocal error: 1/0.30 = {1/0.3:.2f} > 1 impossible; complement 0.70")

# --- Exercises (separate data from the worked examples) ---
assert F(3, 8) + F(5, 8) == 1
log("exercise spinner: P(red) = 3/8, P(not red) = 5/8 (> 1/2, predict-first)")
assert F(2, 5) - F(1, 5) == F(1, 5)
log("exercise monotonicity: A in B, P(A)=0.2, P(B)=0.4, so P(B and not A)=0.2")
close(0.45 + 0.55, 1.0, 1e-12); close(0.45 + 0.65, 1.10, 1e-12)
log("exercise coherence: 0.45+0.55 = 1.00 coherent; 0.45+0.65 = 1.10, "
    "guaranteed loss 0.10")
four = list(itertools.product("HT", repeat=4))
assert len(four) == 16 and sum("T" in c for c in four) == 15
assert F(15, 16) == 1 - F(1, 16)
assert F(1, 2) ** 10 == F(1, 1024) and 2 ** 10 - 1 == 1023
log("exercise four coins: at least one tail = 15/16 = 1 - 1/16 (HHHH); "
    "ten coins: complement 2^-10 = 1/1024 vs 1023 direct outcomes")
assert F(66, 150) == F(11, 25) and F(84, 150) == F(14, 25)
close(1 - 0.40, 0.60, 1e-12); close(1 / 0.40, 2.50, 1e-12)
log("exercise forecast record (new data): 150 days forecast at 40%, rained "
    "66 (0.44), dry 84 (0.56); complement 0.60; reciprocal 1/0.40 = 2.50")

# --- Part B outputs shipped verbatim contain the headline numbers ---
for path, version in [("outputs/calibration_axioms_r.txt", "R version 4.3.3"),
                      ("outputs/calibration_axioms_python.txt", "Python 3.12.3")]:
    t = open(path).read()
    assert version in t, (path, version)
    for needle in ["rows in file: 200", "missing values: 0",
                   "rainy days: 54 of 200 = 0.27", "dry days:   146 of 200 = 0.73",
                   "proportions sum to: 1.00", "complement of forecast 0.30: 0.70",
                   "reciprocal trap 1/0.30 = 3.33", "loaded die sums to: 1.0",
                   "four 0.3 quotes sum to: 1.2", "Dutch-book loss"]:
        assert needle in t, (path, needle)
log("outputs: R 4.3.3 and Python 3.12.3 verbatim files contain every "
    "headline number above")

# --- Deck-source guards (v1.4) ---
tex = open("content.tex").read()
for fig in ["data/fig_coin_cumulative.csv", "data/fig_forecast_bar.csv",
            "data/fig_observed_bar.csv"]:
    assert f"table[" in tex and fig in tex, fig
assert "coordinates" not in tex, "hand-typed plotted coordinates remain"
assert "SYNTHETIC" not in tex and not re.search(r"\bP\.\d", tex)
assert "Source:" not in tex and "Read:" not in tex
assert "32 of 50" in tex and "527 of 1000" in tex  # annotations = figure CSV
log("deck guards: all statistical figures via \\addplot table from the CSVs "
    "above; no hand-typed coordinates, no SYNTHETIC caps, no P.xx, "
    "no Source:/Read: lines")

log("")
log("ALL CHECKS PASSED")
with open("data/T5_3_v14_expected_values.txt", "w") as f:
    f.write("\n".join(out) + "\n")
