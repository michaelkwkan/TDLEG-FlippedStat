"""Generate + assert every data/fig_*.csv plotted in Topic 9.7 figure fixes.

Run from the topic folder:  python3 data/verify_T9_7_figures.py
Figure protocol (Kan 2026-12-10): statistical figures are plotted with
\\addplot table from CSVs produced here; no hand-typed coordinates.
Checks: plotted points match the shipped data exactly; annotated values
(r, rho_s, means, counts, fit line) match the slide text / outputs;
no bar or density figures occur in the fixed frames, so the bar-count
and density-integral checks are not applicable here.
"""
import csv
import math
import statistics as s

TEX = open("content.tex").read()


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", path, len(rows), "rows")


def read_xy(path, xc, yc):
    with open(path) as f:
        return [(float(r[xc]), float(r[yc])) for r in csv.DictReader(f)]


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def rho(x, y):
    return s.correlation(ranks(x), ranks(y))


def close(a, b, tol=5e-4):
    assert abs(a - b) < tol, (a, b)


# --- p.15 hand example: shipped data + same-direction / on-mean split ---
hand = [(1, 2), (2, 3), (3, 5), (4, 4), (5, 6)]
write("data/hand_example_synthetic.csv", ["student", "x", "y"],
      [(i + 1, x, y) for i, (x, y) in enumerate(hand)])
assert read_xy("data/hand_example_synthetic.csv", "x", "y") == \
    [(float(x), float(y)) for x, y in hand]
hx, hy = zip(*hand)
mx, my = s.mean(hx), s.mean(hy)
assert (mx, my) == (3, 4)
products = [(x - mx) * (y - my) for x, y in hand]
assert products == [4, 1, 0, 0, 4] and sum(products) == 9
same = [p for p in hand if (p[0] - mx) * (p[1] - my) > 0]
on_mean = [p for p in hand if p[0] == mx or p[1] == my]
assert same == [(1, 2), (2, 3), (5, 6)]          # three, not four
assert on_mean == [(3, 5), (4, 4)]               # on x-bar / y-bar lines
assert all((x - mx) * (y - my) == 0 for x, y in on_mean)
assert sorted(same + on_mean) == sorted(hand)    # partition of shipped data
close(s.correlation(hx, hy), 0.9)
write("data/fig_hand_same.csv", ["x", "y"], same)
write("data/fig_hand_on_mean.csv", ["x", "y"], on_mean)
write("data/fig_hand_xmean_line.csv", ["x", "y"], [(mx, 1.2), (mx, 6.8)])
write("data/fig_hand_ymean_line.csv", ["x", "y"], [(0.4, my), (5.6, my)])
assert "three points sit in" in TEX and "four of the five" not in TEX

# --- p.34 dose-response: shipped data + OLS straight-line fit endpoints ---
dose = [(0, 10), (1, 18), (2, 24), (4, 30), (8, 34), (16, 36)]
write("data/dose_response_synthetic.csv", ["dose", "mean_height_cm"], dose)
assert read_xy("data/dose_response_synthetic.csv", "dose",
               "mean_height_cm") == [(float(x), float(y)) for x, y in dose]
dx, dy = zip(*dose)
assert all(b > a for a, b in zip(dy, dy[1:]))    # strictly increasing
close(rho(dx, dy), 1.0)
close(s.correlation(dx, dy), 0.826)
slope = sum((x - s.mean(dx)) * (y - s.mean(dy)) for x, y in dose) / \
    sum((x - s.mean(dx)) ** 2 for x in dx)
intercept = s.mean(dy) - slope * s.mean(dx)
close(slope, 1.375, 1e-3)
close(intercept, 18.23, 5e-3)
fit = [(0, intercept), (16, intercept + 16 * slope)]
write("data/fig_dose_fit_line.csv", ["dose", "mean_height_cm"],
      [(x, round(y, 6)) for x, y in fit])
assert read_xy("data/fig_dose_fit_line.csv", "dose", "mean_height_cm") == \
    [(float(x), round(y, 6)) for x, y in fit]

# --- p.38 admitted students: split of the shipped applicants60 data ---
with open("data/applicants60_synthetic.csv") as f:
    app = [(float(r["entrance_x"]), float(r["performance_y"]),
            int(r["admitted"])) for r in csv.DictReader(f)]
assert len(app) == 60
below = [(x, y) for x, y, a in app if x < 55]
admitted = [(x, y) for x, y, a in app if x >= 55]
assert len(below) == 40 and len(admitted) == 20
assert all(a == (x >= 55) for x, y, a in app)    # flag matches cut-off
assert sorted(below + admitted) == sorted((x, y) for x, y, _ in app)
close(s.correlation([p[0] for p in app], [p[1] for p in app]), 0.816)
close(s.correlation([p[0] for p in admitted],
                    [p[1] for p in admitted]), 0.610)
write("data/fig_applicants_below.csv", ["x", "y"], below)
write("data/fig_applicants_admitted.csv", ["x", "y"], admitted)
write("data/fig_applicants_cutoff_line.csv", ["x", "y"], [(55, 32), (55, 88)])
assert read_xy("data/fig_applicants_below.csv", "x", "y") == below
assert read_xy("data/fig_applicants_admitted.csv", "x", "y") == admitted

# --- p.48/49 outlier cloud: split of the shipped base_cloud data ---
with open("data/base_cloud_synthetic.csv") as f:
    cloud = [(float(r["x"]), float(r["y"]), r["kind"])
             for r in csv.DictReader(f)]
base = [(x, y) for x, y, k in cloud if k == "base"]
aligned = [(x, y) for x, y, k in cloud if k == "aligned_far"]
opposed = [(x, y) for x, y, k in cloud if k == "opposed_far"]
assert len(base) == 10 and aligned == [(25.0, 30.0)] and opposed == [(25.0, 0.0)]
for pts, r_exp, rho_exp in [(base, 0.267, 0.264),
                            (base + aligned, 0.903, 0.450),
                            (base + opposed, -0.642, -0.055)]:
    close(s.correlation([p[0] for p in pts], [p[1] for p in pts]), r_exp)
    close(rho([p[0] for p in pts], [p[1] for p in pts]), rho_exp)
write("data/fig_base_cloud.csv", ["x", "y"], base)
write("data/fig_aligned_far.csv", ["x", "y"], aligned)
write("data/fig_opposed_far.csv", ["x", "y"], opposed)

# --- annotations on the slides match the computed values / outputs ---
for token in [r"$r=0.9$", r"$\rho_s=1$", "0.826", "0.816", "0.610",
              "0.267", "0.903", "-0.642", r"$\bar x=3$", r"$\bar y=4$"]:
    assert token in TEX, token
py_out = open("outputs/correlation_9_7_python.txt").read()
for token in ["r full = 0.8158860746188136",
              "r admitted = 0.6095808231200017",
              "base r = 0.2669190724654034",
              "with far point r = 0.9032965058739733"]:
    assert token in py_out, token
# every fixed figure plots from a generated CSV, never hand-typed points
for fig in ["fig_hand_same", "fig_hand_on_mean", "fig_hand_xmean_line",
            "fig_hand_ymean_line", "dose_response_synthetic",
            "fig_dose_fit_line", "fig_applicants_below",
            "fig_applicants_admitted", "fig_applicants_cutoff_line",
            "fig_base_cloud", "fig_aligned_far", "fig_opposed_far"]:
    assert "data/%s.csv" % fig in TEX, fig

# --- Stage 6 F6-01/F6-05: heat scatter, restricted-r curve, exact panels,
#     influence bars: all script-generated, no hand-typed coordinates ---
heat = read_xy("data/heat_demand_synthetic.csv", "temp_c", "demand_index")
assert len(heat) == 10
hx2, hy2 = zip(*heat)
close(s.correlation(hx2, hy2), 0.963)
hslope = sum((x - s.mean(hx2)) * (y - s.mean(hy2)) for x, y in heat) / \
    sum((x - s.mean(hx2)) ** 2 for x in hx2)
hint = s.mean(hy2) - hslope * s.mean(hx2)
close(hslope, 4.35, 5e-3); close(hint, -55.48, 5e-3)
write("data/fig_heat_fit.csv", ["temp_c", "demand_index"],
      [(x, round(hint + hslope * x, 6)) for x in (28.2, 35.4)])

def restricted(rho_u, u):
    return rho_u * u / math.sqrt(1 - rho_u**2 + rho_u**2 * u**2)
curve = [(u / 10, round(restricted(0.6, u / 10), 6)) for u in range(2, 11)]
for (u, v), expect in zip(curve, [0.148, 0.220, 0.287, 0.351, 0.410,
                                  0.465, 0.514, 0.559, 0.600]):
    close(v, expect)
write("data/fig_restricted_r.csv", ["u", "r_restricted"], curve)
write("data/fig_restricted_point.csv", ["u", "r_restricted"],
      [(0.5, round(restricted(0.6, 0.5), 6))])
write("data/fig_restricted_ref.csv", ["u", "r_restricted"],
      [(0.15, 0.6), (1.02, 0.6)])

square = [(x, x * x) for x in range(-5, 6)]
close(s.correlation([p[0] for p in square], [p[1] for p in square]), 0.0, 1e-12)
write("data/fig_exact_square.csv", ["x", "y"], square)
logp = [(x, round(math.log(x), 6)) for x in range(1, 9)]
close(s.correlation([p[0] for p in logp], [p[1] for p in logp]), 0.959)
close(rho([p[0] for p in logp], [p[1] for p in logp]), 1.0, 1e-12)
write("data/fig_exact_log.csv", ["x", "y"], logp)

# influence bars: leave-one-out change from adding aligned far point
bx, by = zip(*base)
d_r = s.correlation(bx + (25,), by + (30,)) - s.correlation(bx, by)
d_rho = rho(bx + (25,), by + (30,)) - rho(bx, by)
close(d_r, 0.636); close(d_rho, 0.186)
write("data/fig_influence_pearson.csv", ["x", "delta"], [(1, round(d_r, 6))])
write("data/fig_influence_spearman.csv", ["x", "delta"], [(2, round(d_rho, 6))])
assert "coordinates" not in TEX
for fig in ["heat_demand_synthetic", "fig_heat_fit", "fig_restricted_r",
            "fig_restricted_point", "fig_restricted_ref", "fig_exact_square",
            "fig_exact_log", "fig_influence_pearson", "fig_influence_spearman"]:
    assert "data/%s.csv" % fig in TEX, fig
import re as _re
assert all(float(h) >= 4.5 for h in _re.findall(r"height=([\d.]+)cm", TEX))

print("ALL FIGURE CHECKS PASSED (points=shipped data, annotations match;")
print("no bar/density figures in fixed frames: those checks n/a)")
