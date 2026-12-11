"""Generate every statistical-figure CSV for Topic 3.6 (run from topic folder).

All plotted densities, bar heights and points on the slides come from
these files via \\addplot table; nothing is hand-typed in the .tex.
Source data: data/rainfall_synthetic.csv, data/small_examples.csv,
data/summary_examples_synthetic.csv, plus named theoretical densities
(gamma(3,1) for the skew/standardising schematics, normal, Laplace).
"""
import csv, math, statistics as st

def write(name, header, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print("wrote", name, len(rows), "rows")

def shape(x):
    n = len(x); xbar = sum(x) / n
    s = math.sqrt(sum((v - xbar) ** 2 for v in x) / (n - 1))
    return xbar, s, [(v - xbar) / s for v in x]

def stack(values):
    """Dot-plot stack levels for (rounded) repeated values."""
    seen, out = {}, []
    for v in values:
        k = round(v, 3); seen[k] = seen.get(k, 0) + 1
        out.append((v, seen[k]))
    return out

# --- summary-example bar charts: exam and transport z-scores ---
rows = {r["context"]: r for r in
        csv.DictReader(open("data/summary_examples_synthetic.csv"))}
def zsum(key):
    r = rows[key]
    return (float(r["value"]) - float(r["mean"])) / float(r["sd"])
write("fig_exam_z.csv", ["idx", "z_b", "z_a"],
      [(1, f"{zsum('exam_b'):.4f}", "nan"),
       (2, "nan", f"{zsum('exam_a'):.4f}")])
write("fig_transport_z.csv", ["idx", "z_a", "z_b"],
      [(1, f"{zsum('journey_a'):.4f}", "nan"),
       (2, "nan", f"{zsum('journey_b'):.4f}")])

# --- small dataset: standardised dot plot and cubed-deviation bars ---
small = [int(r["value"]) for r in csv.DictReader(open("data/small_examples.csv"))
         if r["dataset"] == "small_dataset"]
xbar, s, z = shape(small)
write("fig_small_z.csv", ["z", "level"],
      [(f"{v:.4f}", lvl) for v, lvl in stack(z)])
write("fig_cubed_deviations.csv",
      ["idx", "deviation", "cube_neg", "cube_pos", "cube_max"],
      [(i + 1, f"{v - xbar:.4f}",
        f"{(v - xbar) ** 3:.4f}" if v < xbar else "nan",
        f"{(v - xbar) ** 3:.4f}" if xbar <= v < max(small) else "nan",
        f"{(v - xbar) ** 3:.4f}" if v == max(small) else "nan")
       for i, v in enumerate(small)])

# --- rainfall: dot plot points, mean/median lines, z-score dot plot ---
rain = [int(r["rainfall_mm"]) for r in
        csv.DictReader(open("data/rainfall_synthetic.csv"))
        if int(r["rainfall_mm"]) != -99]
rbar, rs, rz = shape(rain)
write("fig_rainfall_points.csv", ["rainfall_mm", "y_dry", "y_storm"],
      [(v, f"{0.30 if lvl == 1 else 0.52:.2f}" if v < max(rain) else "nan",
        "0.30" if v == max(rain) else "nan")
       for v, lvl in stack(rain)])
write("fig_rainfall_mean_line.csv", ["x", "y"],
      [(f"{rbar:.4f}", 0.08), (f"{rbar:.4f}", 0.88)])
write("fig_rainfall_median_line.csv", ["x", "y"],
      [(f"{st.median(rain):.4f}", 0.08), (f"{st.median(rain):.4f}", 0.88)])
write("fig_rainfall_z.csv", ["z", "level_dry", "level_storm"],
      [(f"{v:.4f}", lvl, "nan") for v, lvl in stack(rz[:-1])] +
      [(f"{rz[-1]:.4f}", "nan", 1)])

# --- illustrative power bars: cubing and fourth powers ---
write("fig_cubing.csv", ["deviation", "cube_neg", "cube_pos"],
      [(d, d ** 3 if d < 0 else "nan", d ** 3 if d > 0 else "nan")
       for d in (-2, -1, 1, 2)])
write("fig_fourth_powers.csv", ["z", "z4", "z4_extreme"],
      [(d, d ** 4 if d < 3 else "nan", d ** 4 if d == 3 else "nan")
       for d in (1, 2, 3)])

# --- theoretical densities ---
def gamma3(x):   # gamma(shape=3, scale=1): mean 3, sd sqrt(3)
    return x ** 2 * math.exp(-x) / 2 if x > 0 else 0.0
def normal(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
def laplace(x):  # variance 1
    return math.exp(-math.sqrt(2) * abs(x)) / math.sqrt(2)

# Standardising: original gamma(3,1) and its true standardisation
# z = (x - 3)/sqrt(3), density sqrt(3) * gamma3(3 + sqrt(3) z).
write("fig_density_standardising.csv", ["x", "original", "z", "standardised"],
      [(f"{x:.3f}", f"{gamma3(x):.6f}",
        f"{(x - 3) / math.sqrt(3):.4f}",
        f"{math.sqrt(3) * gamma3(x):.6f}")
       for x in [i * 0.05 for i in range(0, 201)]])          # x in [0,10]
# Sign of g1: mirrored gamma (left), normal (symmetric), gamma (right),
# each centred at 0 in location only, as labelled on the slide.
write("fig_density_skew_sign.csv", ["x", "left", "symmetric", "right"],
      [(f"{x:.3f}", f"{gamma3(3 - x):.6f}", f"{normal(x):.6f}",
        f"{gamma3(x + 3):.6f}")
       for x in [-6 + i * 0.05 for i in range(0, 241)]])     # x in [-6,6]
# Tail weight: standard normal vs variance-1 Laplace.
write("fig_density_tails.csv", ["x", "normal", "laplace"],
      [(f"{x:.3f}", f"{normal(x):.6f}", f"{laplace(x):.6f}")
       for x in [-4 + i * 0.04 for i in range(0, 201)]])     # x in [-4,4]

# --- excess-kurtosis reference points (theoretical + our small data) ---
m2 = sum((v - xbar) ** 2 for v in small) / len(small)
m4 = sum((v - xbar) ** 4 for v in small) / len(small)
our_excess = m4 / m2 ** 2 - 3
write("fig_kurtosis_above.csv", ["excess", "y", "label"],
      [(-1.2, 0, "uniform $-1.2$"), (0, 0, "normal $0$"),
       (3, 0, "Laplace $3$")])
write("fig_kurtosis_below.csv", ["excess", "y", "label"],
      [(f"{our_excess:.4f}", 0, "our data $-1.07$")])
print("done")
