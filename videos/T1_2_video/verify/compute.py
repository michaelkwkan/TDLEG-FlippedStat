#!/usr/bin/env python3
"""Enumerate every n=2 sample (without replacement) from the deck's tiny
population and assert every on-screen number against deck F35-F39.
Writes ../values.json. The harder variant (n=3) is deliberately NOT computed."""
import csv, itertools, json, math, pathlib, random

HERE = pathlib.Path(__file__).resolve()
VDIR = HERE.parents[1]
DECK = HERE.parents[4] / "fs_slides/topics/W01/T1_2"

with open(DECK / "data/tiny_population.csv") as f:
    population = [float(r["value"]) for r in csv.DictReader(f)]
population = [int(v) if v == int(v) else v for v in population]

mu = sum(population) / len(population)
samples = [list(p) for p in itertools.combinations(population, 2)]
means = [sum(s) / 2 for s in samples]
means_sorted = sorted(means)
counts = {str(int(m)): means.count(m) for m in sorted(set(means))}
hit_count = sum(1 for m in means if m == mu)
miss_distances = [abs(m - mu) for m in means_sorted]
sum_means = sum(means)
mean_of_means = sum_means / len(means)
var_means = sum((m - mean_of_means) ** 2 for m in means) / len(means)
sd_means = math.sqrt(var_means)
appearances = {str(v): sum(1 for s in samples if v in s) for v in population}

# Deck claims (F35-F39 + expected-values file) — fail loudly on any mismatch.
assert population == [2, 4, 6, 8], population
assert mu == 5, mu
assert means_sorted == [3, 4, 5, 5, 6, 7], means_sorted
assert len(samples) == 6 and hit_count == 2
assert sorted(set(d for d in miss_distances if d > 0)) == [1, 2]
assert [d*d for d in miss_distances] == [4, 1, 0, 0, 1, 4]
assert sum_means == 30 and mean_of_means == mu
assert abs(var_means - 10 / 6) < 1e-12 and round(var_means, 2) == 1.67
assert round(sd_means, 2) == 1.29, sd_means
assert set(appearances.values()) == {3}, appearances

# Presentation draw order (hit, low miss, high miss, then completion).
draw_pairs = [[2, 8], [2, 4], [6, 8], [4, 6], [2, 6], [4, 8]]
assert sorted(map(tuple, draw_pairs)) == sorted(map(tuple, samples))

# Monte Carlo rain (Kan extra comment 23:00): repeated n=2 draws WITHOUT
# replacement from the same tiny population, population reset every trial.
# Visualisation of the exact deck distribution above, not a new dataset.
# Representative seed: chi-square closest to its expected value (df=4), so the
# rain looks like a genuine simulation, neither freakish nor suspiciously perfect.
mc_n = 1000
expected = {m: counts[str(int(m))] / len(means) for m in sorted(set(means))}
best = None
for seed in range(2000):
    rng = random.Random(seed)
    mc = {m: 0 for m in sorted(set(means))}
    for _ in range(mc_n):
        mc[sum(rng.sample(population, 2)) / 2] += 1
    chi2 = sum((mc[m] - mc_n * expected[m]) ** 2 / (mc_n * expected[m]) for m in mc)
    if best is None or abs(chi2 - 4.0) < abs(best[0] - 4.0):
        best = (chi2, seed, mc)
mc_chi2, mc_seed, mc_counts_map = best
assert sum(mc_counts_map.values()) == mc_n
for m in mc_counts_map:
    assert abs(mc_counts_map[m] / mc_n - expected[m]) < 0.03, (m, mc_counts_map)
assert mc_counts_map[mu] > 1.55 * max(mc_counts_map[m] for m in mc_counts_map if m != mu)

values = {
    "population": population,
    "n_population": len(population),
    "sample_size": 2,
    "mu": mu,
    "samples": samples,
    "means": means,
    "means_sorted": means_sorted,
    "draw_pairs": draw_pairs,
    "draw_means": [sum(p) / 2 for p in draw_pairs],
    "counts": counts,
    "n_samples": len(samples),
    "hit_count": hit_count,
    "miss_count": len(samples) - hit_count,
    "miss_distances": miss_distances,
    "squared_distances": [d*d for d in miss_distances],
    "sum_means": sum_means,
    "mean_of_means": mean_of_means,
    "var_means": var_means,
    "var_numerator": sum((m - mean_of_means) ** 2 for m in means),
    "var_means_rounded": round(var_means, 2),
    "sd_means": sd_means,
    "sd_means_rounded": round(sd_means, 2),
    "appearances_each": 3,
    "appearances": appearances,
    "mc_n": mc_n,
    "mc_seed": mc_seed,
    "mc_chi2": round(mc_chi2, 3),
    "mc_means": sorted(mc_counts_map),
    "mc_counts": [mc_counts_map[m] for m in sorted(mc_counts_map)],
    "mc_proportions": [round(mc_counts_map[m] / mc_n, 3) for m in sorted(mc_counts_map)],
    "mc_expected_proportions": [round(expected[m], 3) for m in sorted(mc_counts_map)],
    "source": "deck T1_2 data/tiny_population.csv; F35-F39; exact enumeration + seeded Monte Carlo rain (n=2 without replacement, reset each trial) visualising same distribution",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("compute OK:", json.dumps({k: values[k] for k in
      ["mu", "means_sorted", "hit_count", "sum_means", "mean_of_means",
       "var_means_rounded", "sd_means_rounded", "appearances"]}))
