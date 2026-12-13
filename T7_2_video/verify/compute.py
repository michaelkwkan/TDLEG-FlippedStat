#!/usr/bin/env python3
"""Recompute every on-screen number for T7_2_video from deck schemes,
asserting against deck frames F1-F93 (content.tex order), shipped figure
CSVs, synthetic CSV and verbatim R/Python outputs. Read-only on the deck
(the deck's own verify script rewrites figure CSVs, so it is NOT run).
Writes ../values.json. Gated exercise answers (F71-F79, F82) are NOT
computed or used; B15 harder variant is posed unanswered, NOT computed.
Water-scenario beat B11 adapts IMS Ch.13 Ex.15 (CC BY-SA 3.0, deck F84);
attribution + share-alike carried in credits scene and description."""
import csv, itertools, json, math, pathlib, statistics

HERE = pathlib.Path(__file__).resolve()
VDIR = HERE.parents[1]
DECK = HERE.parents[4] / "fs_slides/topics/W07/T7_2"

def rows(p):
    with open(DECK / p) as f:
        return list(csv.DictReader(f))

def close(a, b, tol=5e-5):
    assert abs(a - b) <= tol, (a, b)

# --- exact population {2,4,6,8}, n=2 WITH replacement (F7-F11) ---
pop = [2, 4, 6, 8]
mu = sum(pop) / 4
var_pop = sum((x - mu) ** 2 for x in pop) / 4
close(mu, 5.0, 1e-12); close(var_pop, 5.0, 1e-12)
means16 = [(a + b) / 2 for a, b in itertools.product(pop, repeat=2)]
counts = {m: means16.count(m) for m in sorted(set(means16))}
assert [counts[m] for m in (2, 3, 4, 5, 6, 7, 8)] == [1, 2, 3, 4, 3, 2, 1]
mean_of_means = sum(means16) / 16
var_means = sum((m - mean_of_means) ** 2 for m in means16) / 16
close(mean_of_means, 5.0, 1e-12); close(var_means, 2.5, 1e-12)
close(var_means, var_pop / 2, 1e-12)  # sigma^2/n
fig = rows("data/fig_exact_counts.csv")
assert [(float(r["xbar"]), int(r["count"])) for r in fig] == \
       [(float(m), counts[m]) for m in (2, 3, 4, 5, 6, 7, 8)]
exact = dict(mu=mu, var_pop=var_pop, counts=[counts[m] for m in (2,3,4,5,6,7,8)],
             mean_of_means=mean_of_means, var_means=var_means,
             sd_means=math.sqrt(var_means))

# --- synthetic gamma commute population + simulation (F2-F3, F12-F15) ---
mu_c, sig_c = 45.0, 20.0
shape = (mu_c / sig_c) ** 2
close(2 / math.sqrt(shape), 0.89, 5e-3)  # skewness (F12)
first_five = [43.7, 45.5, 40.0, 38.3, 44.7]  # F3, seeded
close(mu_c - min(first_five), 6.7, 1e-9)  # "nearly 7 below" (F3)
hist = rows("data/fig_sim_histogram.csv")
centres = [float(r["centre"]) for r in hist]
hcounts = [int(r["count"]) for r in hist]
assert hcounts == [2, 167, 1414, 3573, 3205, 1358, 254, 26, 1]
assert sum(hcounts) == 10000
se25 = sig_c / math.sqrt(25)
close(se25, 4.0, 1e-12)
sim = dict(mu=mu_c, sigma=sig_c, skewness=2 / math.sqrt(shape),
           first_five=first_five, centres=centres, counts=hcounts,
           B=10000, n=25, mean_of_means=44.999, sd_of_means=4.005,
           theory_mean=45.0, theory_se=se25, r_mean=44.981, r_sd=3.978)
close(sim["sd_of_means"], 4.01, 5e-3)  # F13 rounded

# --- 53 on two scales (F16, F21-F23) + illustrative AI claim (F66-F68) ---
two = dict(xbar=53.0, se=se25, z=(53 - 45) / se25, indiv=(53 - 45) / 20.0,
           two_se=2 * se25)
close(two["z"], 2.0, 1e-12); close(two["indiv"], 0.4, 1e-12)
close(two["two_se"], 8.0, 1e-12)

# --- ecology transfer (F27-F29), synthetic ---
eco = dict(mu=12.0, sigma=6.0, n=36, xbar=13.4, se=6 / math.sqrt(36),
           z=(13.4 - 12) / 1.0)
close(eco["se"], 1.0, 1e-12); close(eco["z"], 1.4, 1e-12)

# --- 1/sqrt(n) law (F30-F35) ---
table = {n: 20 / math.sqrt(n) for n in (1, 4, 25, 100, 400, 10000)}
for n, deck in [(1, 20), (4, 10), (25, 4), (100, 2), (400, 1), (10000, 0.2)]:
    close(table[n], deck, 1e-12)
assert 100 - 25 == 75 and 400 - 100 == 300  # extra obs per halving (F32)
curve = rows("data/fig_se_curve.csv")
for r in curve[::10]:
    close(float(r["se"]), 20 / math.sqrt(float(r["n"])), 1e-5)
pts = rows("data/fig_se_points.csv")
assert [(int(r["n"]), float(r["se"])) for r in pts] == [(25, 4), (100, 2), (400, 1)]
dens = rows("data/fig_se_densities.csv")
# bell approximations centred 45 with SD = SE (F35); check peaks ~ 1/(sd*sqrt(2pi))
peak25 = max(float(r["dens_n25"]) for r in dens)
peak100 = max(float(r["dens_n100"]) for r in dens)
close(peak25, 1 / (4 * math.sqrt(2 * math.pi)), 2e-3)
close(peak100, 1 / (2 * math.sqrt(2 * math.pi)), 2e-3)
law = dict(table={str(k): v for k, v in table.items()},
           extra_25_100=75, extra_100_400=300,
           peak_n25=peak25, peak_n100=peak100)

# --- proportions are means (F36-F37) ---
prop = dict(se_p50_n100=math.sqrt(0.5 * 0.5 / 100),
            se_p20_n100=math.sqrt(0.2 * 0.8 / 100),
            bound_n100=1 / (2 * math.sqrt(100)))
close(prop["se_p50_n100"], 0.05, 1e-12); close(prop["se_p20_n100"], 0.04, 1e-12)

# --- water scenario, IMS-adapted synthetic (F38-F40, credits F84) ---
water = dict(n=800, repeats=1000,
             se_p05=math.sqrt(0.05 * 0.95 / 800),
             se_p30=math.sqrt(0.30 * 0.70 / 800),
             expect_p05=800 * 0.05,
             inflate_250=math.sqrt(800 / 250))
close(water["se_p05"], 0.0077, 5e-5); close(water["se_p30"], 0.0162, 5e-5)
close(water["expect_p05"], 40.0, 1e-12); close(water["inflate_250"], 1.79, 5e-3)
close(water["se_p05"] * 100, 0.77, 5e-3); close(water["se_p30"] * 100, 1.62, 5e-3)

# --- what SE does not measure (F41-F42): identical draws => Var = sigma^2 ---
close(20.0 ** 2, 400.0, 1e-12)

# --- workflow: Dataset B synthetic file + verbatim outputs (F43-F65) ---
data = rows("data/commute_sample_synthetic.csv")
assert len(data) == 60
vals = [float(r["commute_min"]) for r in data]
missing = sum(1 for v in vals if v == -99)
valid = [v for v in vals if v != -99]
assert missing == 2 and len(valid) == 58
xbar = statistics.mean(valid)
s1 = statistics.stdev(valid)                       # ddof=1
s0 = statistics.pstdev(valid)                      # ddof=0 (numpy default)
est_se = s1 / math.sqrt(58)
close(xbar, 44.998, 5e-4); close(s1, 20.254, 5e-4)
close(s0, 20.079, 5e-4); close(est_se, 2.659, 5e-4)
close(s0 / math.sqrt(58), 2.636, 5e-4)             # wrong-default SE (F61)
close(4 / math.sqrt(10000), 0.04, 1e-12)           # MC noise, mean (F60)
close(4 / math.sqrt(20000), 0.028, 5e-4)           # MC noise, sd (F60)
close(20 / 25, 0.8, 1e-12)                         # divide-by-n error (F64)
py_out = (DECK / "outputs/sampling_distribution_python.txt").read_text()
r_out = (DECK / "outputs/sampling_distribution_r.txt").read_text()
for frag in ["rows in file: 60", "missing commute_min: 2", "valid n: 58",
             "sample mean xbar (min): 44.998", "estimated SE = s/sqrt(n) (min): 2.659",
             "mean of sample means (min): 44.999",
             "sd of sample means, ddof=1 (min): 4.005",
             "theory: mu = 45  sigma/sqrt(n) = 4.0"]:
    assert frag in py_out, frag
for frag in ["mean of sample means (min): 44.981", "sd of sample means (min): 3.978"]:
    assert frag in r_out, frag
# NOTE: verbatim SE(phat) line (p=0.16) deliberately NOT shown: it is also
# gated Exercise III material (F78-F79).
workflow = dict(rows_read=60, missing=2, valid_n=58, xbar=xbar, s=s1,
                s_ddof0=s0, est_se=est_se, wrong_se=s0 / math.sqrt(58),
                sim_mean=44.999, sim_sd=4.005, r_mean=44.981, r_sd=3.978,
                mc_mean=0.04, mc_sd=4 / math.sqrt(20000),
                output_lines=[
                    "rows in file: 60",
                    "missing commute_min: 2",
                    "valid n: 58",
                    "sample mean xbar (min): 44.998",
                    "estimated SE = s/sqrt(n) (min): 2.659",
                    "mean of sample means (min): 44.999",
                    "sd of sample means, ddof=1 (min): 4.005",
                    "theory: mu = 45  sigma/sqrt(n) = 4.0",
                ])

values = dict(exact=exact, sim=sim, two_scales=two, ecology=eco, law=law,
              proportions=prop, water=water, workflow=workflow,
              source="deck T7_2 shipped synthetic CSVs, fig_*.csv, verbatim R/Python outputs; F1-F68, F80, F84")
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
