#!/usr/bin/env python3.12
"""Topic 12.8 v1.4 verify: generates synthetic data + figure CSVs and
asserts every number on the slides. Run from the topic folder:
    python3.12 data/verify_T12_8.py
Deterministic (normal-quantile construction); no randomness, no seed.
"""
import csv, math, os
from statistics import NormalDist
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))
    assert cond, f"FAIL {name} {detail}"

def make_gains(n_comp, mean, sd):
    nd = NormalDist()
    z = [nd.inv_cdf((i + 0.5) / n_comp) for i in range(n_comp)]
    mz = sum(z) / n_comp
    sz = math.sqrt(sum((v - mz) ** 2 for v in z) / (n_comp - 1))
    return [round(mean + sd * (v - mz) / sz, 4) for v in z]

def write_cohort(fname, n_start, missing_pos, gains):
    rows, gi = [], 0
    for i in range(1, n_start + 1):
        if i in missing_pos:
            rows.append((f"S{i:02d}", -999))
        else:
            rows.append((f"S{i:02d}", gains[gi])); gi += 1
    assert gi == len(gains)
    with open(os.path.join(HERE, fname), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["learner_id", "gain_points"]); w.writerows(rows)
    return rows

def summary(gains, n_start):
    n = len(gains); m = sum(gains) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in gains) / (n - 1))
    se = sd / math.sqrt(n); tcrit = stats.t.ppf(0.975, n - 1)
    return dict(n=n, mean=m, sd=sd, se=se, tcrit=tcrit,
                lo=m - tcrit * se, hi=m + tcrit * se,
                attrition=100.0 * (n_start - n) / n_start)

def wcsv(fname, header, rows):
    with open(os.path.join(HERE, fname), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# ---- cohorts (synthetic teaching constructions) ----
gains = make_gains(38, 9.5, 8.0)
write_cohort("postcheck_gains_synthetic.csv", 45, {5, 11, 17, 23, 29, 35, 41}, gains)
G = summary(gains, 45)
tgains = make_gains(44, 6.0, 9.0)
write_cohort("transfer_gains_synthetic.csv", 52, {4, 10, 16, 22, 28, 34, 40, 46}, tgains)
T = summary(tgains, 52)

# ---- item / exercise numbers ----
chk("item1 fitted", 20 + 3 * 10 == 50)
chk("item2 residual", 47 - 50 == -3)
chk("item3 r2", abs(1 - 50 / 200 - 0.75) < 1e-12)
chk("item3 RMSE n", abs(math.sqrt(50 / 25) - 1.4142) < 5e-5, f"{math.sqrt(2):.4f}")
chk("item3 s_e n-2", abs(math.sqrt(50 / 23) - 1.4744) < 5e-5, f"{math.sqrt(50/23):.4f}")
chk("item7 accuracy/sensitivity", abs(0.95 - (1 - 0.05)) < 1e-12)
ppv = 0.90 * 0.10 / (0.90 * 0.10 + 0.10 * 0.90)
chk("item8 PPV", abs(ppv - 0.50) < 1e-12)
chk("item8 proxy ratio", abs(0.80 / 0.20 - 4) < 1e-12)
chk("ex1 r2", abs(1 - 30 / 120 - 0.75) < 1e-12)
chk("ex1 accuracy", abs(1 - 0.02 - 0.98) < 1e-12)

# ---- gain illustration numbers (existing deck) ----
chk("gain attrition", abs(G["attrition"] - 15.5556) < 1e-3, f"{G['attrition']:.4f}")
chk("gain mean/sd", abs(G["mean"] - 9.5) < 1e-3 and abs(G["sd"] - 8.0) < 1e-3,
    f"{G['mean']:.4f} {G['sd']:.4f}")
# Authentic Dec 2026 Type/checker-error case: -999 sentinel read as data.
raw_mean = (sum(gains) + 7 * -999) / 45
chk("case raw mean -147 (sentinel as data)", round(raw_mean) == -147
    and abs(raw_mean - (-147.3778)) < 1e-3, f"{raw_mean:.4f}")
chk("case cleaned mean 9.5 over 38 completers", len(gains) == 38
    and abs(G["mean"] - 9.5) < 1e-3, f"n={len(gains)} mean={G['mean']:.4f}")
chk("gain SE", abs(G["se"] - 1.2977) < 5e-4, f"{G['se']:.4f}")
chk("gain t crit df37", abs(G["tcrit"] - 2.0262) < 5e-4, f"{G['tcrit']:.4f}")
chk("gain CI rounds 6.9-12.1", round(G["lo"], 1) == 6.9 and round(G["hi"], 1) == 12.1,
    f"{G['lo']:.4f} {G['hi']:.4f}")
chk("transfer attrition", abs(T["attrition"] - 15.3846) < 1e-3, f"{T['attrition']:.4f}")
chk("transfer mean/sd", abs(T["mean"] - 6.0) < 1e-3 and abs(T["sd"] - 9.0) < 1e-3)
chk("transfer CI", abs(T["lo"] - 3.2633) < 2e-3 and abs(T["hi"] - 8.7367) < 2e-3,
    f"{T['lo']:.4f} {T['hi']:.4f}")

# ---- figure CSVs ----
wcsv("fig_blueprint.csv", ["strand", "items"], [(1, 3), (2, 3), (3, 2), (4, 2)])
chk("blueprint bars sum 10, one per strand", 3 + 3 + 2 + 2 == 10)
wcsv("fig_regression_line.csv", ["x", "yfit"], [(x, 20 + 3 * x) for x in range(0, 13)])
wcsv("fig_regression_point.csv", ["x", "y"], [(10, 47), (10, 50)])
chk("regression point residual -3", 47 - (20 + 3 * 10) == -3)
curve = []
for i in range(1, 51):
    p = i / 100
    curve.append((p, 0.9 * p / (0.9 * p + 0.1 * (1 - p)), 1 - p))
wcsv("fig_ppv_curve.csv", ["prev", "ppv"], [(p, round(v, 6)) for p, v, a in curve])
wcsv("fig_accuracy_curve.csv", ["prev", "acc"], [(p, round(a, 6)) for p, v, a in curve])
wcsv("fig_metrics_point.csv", ["prev", "ppv"], [(0.10, 0.50)])
chk("PPV curve at prev .10", abs(curve[9][1] - 0.5) < 1e-9)
chk("flag-nobody acc at prev .05", abs((1 - 0.05) - 0.95) < 1e-12)
wcsv("fig_selection.csv", ["group", "rate"], [(1, 0.80), (2, 0.20)])
chk("selection ratio 4", abs(0.8 / 0.2 - 4) < 1e-12)
wcsv("fig_gain_interval.csv", ["x", "y"],
     [(round(G["lo"], 4), 1), (9.5, 1), (round(G["hi"], 4), 1)])
wcsv("fig_gain_zero.csv", ["x", "y"], [(0, 0.2), (0, 1.8)])
bins = list(range(-10, 31, 5))
counts = [sum(1 for v in gains if bins[i] <= v < bins[i + 1]) for i in range(len(bins) - 1)]
centers = [(bins[i] + bins[i + 1]) / 2 for i in range(len(bins) - 1)]
wcsv("fig_gain_hist.csv", ["center", "count"], list(zip(centers, counts)))
chk("gain hist counts sum 38", sum(counts) == 38, str(counts))
chk("gain hist one bar per bin", len(counts) == 8)

# ---- outputs match (checked when present; run code first, then re-run) ----
def out_has(fname, needles):
    p = os.path.join(TOPIC, "outputs", fname)
    if not os.path.exists(p):
        return None
    txt = open(p).read()
    return all(n in txt for n in needles)
for fname, needles in [
    ("gain_check_r.txt", ["starters: 45", "completers: 38", "attrition %: 15.6",
                          "mean gain: 9.5000", "sd gain (n-1): 8.0000"]),
    ("gain_check_python.txt", ["starters: 45", "completers: 38", "attrition %: 15.6",
                               "mean gain: 9.5000", "sd gain (ddof=1): 8.0000",
                               "sd gain (ddof=0): 7.8940"]),
    ("transfer_check_r.txt", ["starters: 52", "completers: 44", "mean gain: 6.0000"]),
    ("transfer_check_python.txt", ["starters: 52", "completers: 44", "mean gain: 6.0000"]),
]:
    r = out_has(fname, needles)
    if r is not None:
        chk(f"outputs/{fname} matches slides", r)

with open(os.path.join(HERE, "T12_8_expected_values.txt"), "w") as f:
    f.write("Topic 12.8 expected values (verify_T12_8.py)\n")
    f.write(f"item1 fitted(10)=50 slope=3 marks/hour intercept=20 marks\n")
    f.write(f"item2 residual=-3 marks\nitem3 r2=0.75 RMSE={math.sqrt(2):.4f} s_e={math.sqrt(50/23):.4f}\n")
    f.write("item7 accuracy=0.95 sensitivity=0\nitem8 PPV=0.50 proxy ratio=4\n")
    f.write(f"gain: starters=45 completers=38 attrition={G['attrition']:.4f}% "
            f"mean={G['mean']:.4f} sd={G['sd']:.4f} SE={G['se']:.4f} "
            f"tcrit(df37)={G['tcrit']:.4f} CI=({G['lo']:.4f},{G['hi']:.4f})\n")
    f.write(f"transfer: starters=52 completers=44 attrition={T['attrition']:.4f}% "
            f"mean={T['mean']:.4f} sd={T['sd']:.4f} SE={T['se']:.4f} "
            f"CI=({T['lo']:.4f},{T['hi']:.4f})\n")
    f.write(f"gain hist counts={counts} sum={sum(counts)}\n")
    f.write(f"authentic case (Dec 2026, Type/checker error): raw mean with "
            f"-999 read as data={raw_mean:.4f} (about -147); cleaned mean="
            f"{G['mean']:.4f} over {len(gains)} completers\n")

os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("Topic 12.8 figure checks (verify_T12_8.py)\n")
    for name, ok, detail in checks:
        f.write(f"{'PASS' if ok else 'FAIL'}: {name} {detail}\n")
    f.write(f"{sum(1 for _, ok, _ in checks if ok)}/{len(checks)} checks pass\n")

print(f"ALL {len(checks)} ASSERTIONS PASS")
print(f"gain CI ({G['lo']:.4f}, {G['hi']:.4f})  transfer CI ({T['lo']:.4f}, {T['hi']:.4f})")
print("hist counts", counts)
