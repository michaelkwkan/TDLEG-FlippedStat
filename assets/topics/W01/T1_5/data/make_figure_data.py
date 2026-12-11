"""Generate every data-plot CSV for Topic 1.5 slides. Run from topic folder:

    python3 data/make_figure_data.py

Slides draw these files with pgfplots \\addplot table; no bar height,
density or point coordinate is hand-typed in content.tex. Sources are
the shipped datasets in data/ and the verbatim outputs in outputs/,
plus the labelled illustrative constants below (invented teaching
values, not measurements of any product). Conceptual diagrams
(next-token loop, two paths, fluency panels, evidence gate, H-code
map, C.R.O.S.S. steps) carry no data and are exempt.
"""
import csv


def write(name, header, rows):
    with open(f"data/{name}", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", name, len(rows), "rows")


# Temperature figure: illustrative next-token probabilities (invented).
# Each temperature is a probability distribution: bars must sum to 1.
candidates = ["60.17", "60.2", "61.0", "59.8"]
low = [0.62, 0.20, 0.10, 0.08]
high = [0.34, 0.25, 0.22, 0.19]
assert abs(sum(low) - 1) < 1e-12 and abs(sum(high) - 1) < 1e-12
assert all(0 <= p <= 1 for p in low + high)  # support check
write("fig_temperature.csv", ["x", "low", "high"],
      [(i + 1, lo, hi) for i, (lo, hi) in enumerate(zip(low, high))])

# Candidate-values number line: illustrative rerun values (invented),
# with the verified mean marked separately on the slide.
# level = stacking height so labels do not collide.
write("fig_candidates.csv", ["value", "level"],
      [(54.15, 0.55), (59.8, 0.95), (61.0, 0.95), (60.17, 0.55)])

# PM2.5 dot plot: points must match the shipped dataset exactly;
# level stacks repeated readings.
rows = list(csv.DictReader(open("data/pm25_shatin_synthetic.csv")))
vals = [float(r["pm25_ug_m3"]) for r in rows if r["pm25_ug_m3"] != ""]
assert len(vals) == 10 and sum(vals) == 240
seen = {}
dots = []
for v in sorted(vals):
    seen[v] = seen.get(v, 0) + 1
    dots.append((v, 0.32 + 0.40 * (seen[v] - 1)))
assert len(dots) == 10  # one point per recorded reading
write("fig_pm25_dots.csv", ["pm25", "level"], dots)

# Bootstrap strip plot: first 8 resample means parsed from the shipped
# verbatim outputs, so points match outputs/ by construction.
for lang, src, dst, level in [
        ("R", "outputs/quiz_recompute_r.txt", "fig_bootstrap_r.csv", 1.55),
        ("Python", "outputs/quiz_recompute_python.txt",
         "fig_bootstrap_python.csv", 0.75)]:
    text = open(src).read()
    first8 = [float(v) for v in
              text.split("first 8 bootstrap means:")[1].split()[:8]]
    assert len(first8) == 8
    write(dst, ["value", "level"], [(v, level) for v in first8])

print("ALL FIGURE DATA CHECKS PASSED: Topic 1.5")
