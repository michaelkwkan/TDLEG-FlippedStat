#!/usr/bin/env python3
"""Verify every number in Topic E1.7 (v1.4) and generate figure CSVs.

All planning values are stipulated/synthetic. Preserved verified numbers
from the v1.2 deck (incl. simulated power 0.798, B=10000, seed 20261210,
Python random.Random sufficient-statistic simulation) are re-asserted here.
Run from the topic directory:  python3 data/verify_E1_7_v14.py
"""
import csv
import math
import random
from pathlib import Path
from statistics import NormalDist

from scipy import stats
from statsmodels.stats.power import TTestIndPower, TTestPower

HERE = Path(__file__).resolve().parent
N = NormalDist()
z = N.inv_cdf
lines = []


def log(s):
    lines.append(s)
    print(s)


def close(a, b, tol=5e-4):
    assert abs(a - b) < tol, (a, b)


def n_z(delta, sd, power=0.80, alpha=0.05, paired=False, one_sided=False):
    za = z(1 - alpha) if one_sided else z(1 - alpha / 2)
    k = 1 if paired else 2
    return k * sd**2 * (za + z(power)) ** 2 / delta**2


def power_z(n, delta=4.0, sd=12.0, alpha=0.05):
    lam = delta / (sd * math.sqrt(2 / n))
    c = z(1 - alpha / 2)
    return N.cdf(lam - c) + N.cdf(-lam - c)


def power_t(n, delta=4.0, sd=12.0, paired=False, alpha=0.05):
    df = n - 1 if paired else 2 * n - 2
    ncp = delta / (sd / math.sqrt(n)) if paired else delta / (sd * math.sqrt(2 / n))
    crit = stats.t.ppf(1 - alpha / 2, df)
    return 1 - stats.nct.cdf(crit, df, ncp) + stats.nct.cdf(-crit, df, ncp)


# ---- shipped planning inputs read back and asserted
rows = list(csv.DictReader(open(HERE / "planning_inputs_synthetic.csv")))
assert len(rows) == 3
base, paired_row, mtr = rows
assert (float(base["delta"]), float(base["sd"])) == (4.0, 12.0)
assert (float(paired_row["delta"]), float(paired_row["sd"])) == (3.0, 9.0)
assert (float(mtr["delta"]), float(mtr["sd"])) == (5.0, 20.0)
log("planning_inputs_synthetic.csv: 3 rows, base delta=4 sd=12, "
    "paired delta=3 sd_d=9, MTR delta=5 sd=20")

# ---- base case: z formula and exact t (preserved numbers)
close(4 / 12, 1 / 3)
v = n_z(4, 12)
log(f"z formula n per group {v:.2f} -> {math.ceil(v)}")
close(v, 141.28, 0.01)
assert math.ceil(v) == 142
exact_n = TTestIndPower().solve_power(effect_size=4 / 12, alpha=0.05,
                                      power=0.80, alternative="two-sided")
log(f"exact two-sample t n per group {exact_n:.2f} -> {math.ceil(exact_n)}")
close(exact_n, 142.25, 0.01)
assert math.ceil(exact_n) == 143
for n, p in [(142, 0.799), (143, 0.802)]:
    close(power_t(n), p, 0.0015)
    log(f"exact t power at n={n}/group {power_t(n):.3f}")
# statsmodels and manual noncentral-t agree
close(TTestIndPower().power(effect_size=4 / 12, nobs1=142, alpha=0.05,
                            alternative="two-sided"), power_t(142), 1e-6)

# ---- power curve values (preserved) and figure CSV
curve_points = [(50, 0.385), (60, 0.447), (70, 0.505), (80, 0.559),
                (100, 0.654), (142, 0.802), (200, 0.915), (284, 0.978)]
for n, p in curve_points:
    close(power_z(n), p, 0.0015)
    log(f"z-approx power n={n}/group {power_z(n):.3f}")
with open(HERE / "fig_power_curve.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["n", "power", "target"])
    for n in range(20, 301, 2):
        w.writerow([n, f"{power_z(n):.6f}", "0.8"])
with open(HERE / "fig_power_points.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["n", "power"])
    for n, _ in curve_points:
        w.writerow([n, f"{power_z(n):.6f}"])
# read back: plotted points match asserted values
pts = list(csv.DictReader(open(HERE / "fig_power_points.csv")))
assert len(pts) == len(curve_points)
for row, (n, p) in zip(pts, curve_points):
    assert int(row["n"]) == n
    close(float(row["power"]), p, 0.0015)
log("fig_power_curve.csv + fig_power_points.csv: 8 marker values match "
    "asserted power curve (142/group -> 0.802)")

# ---- sampling densities of the mean difference at n=142/group
se = 12 * math.sqrt(2 / 142)
crit_z = z(0.975) * se
log(f"SE of difference at n=142/group {se:.3f} marks; "
    f"z critical difference {crit_z:.2f} marks")
close(se, 1.424, 0.001)
close(crit_z, 2.79, 0.01)
xs = [(-6 + 0.05 * i) for i in range(321)]  # -6 .. 10
with open(HERE / "fig_densities.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["x", "dens_h0", "dens_alt"])
    for x in xs:
        w.writerow([f"{x:.2f}",
                    f"{stats.norm.pdf(x, 0, se):.6f}",
                    f"{stats.norm.pdf(x, 4, se):.6f}"])
for name, xv in [("fig_crit_pos.csv", crit_z), ("fig_crit_neg.csv", -crit_z)]:
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["x", "y"])
        w.writerow([f"{xv:.4f}", "0"])
        w.writerow([f"{xv:.4f}", "0.30"])
dens = list(csv.DictReader(open(HERE / "fig_densities.csv")))
for col in ("dens_h0", "dens_alt"):
    area = sum(float(r[col]) for r in dens) * 0.05
    log(f"fig_densities.csv {col} integrates to {area:.4f} over plotted support")
    close(area, 1.0, 0.002)
# power as area of alt density beyond the z critical value
tail = 1 - N.cdf((crit_z - 4) / se) + N.cdf((-crit_z - 4) / se)
close(tail, power_z(142), 1e-9)
log(f"alt-density area beyond +/-{crit_z:.2f} = {tail:.3f} (z power at 142)")

# ---- levers (preserved) and bar figure CSV
levers = []
v2 = n_z(2, 12)
log(f"delta=2 needs {v2:.1f} -> {math.ceil(v2)}/group (halving delta quadruples n)")
close(v2, 565.1, 0.05)
levers.append(("base", math.ceil(n_z(4, 12))))
levers.append(("delta2", math.ceil(v2)))
v90 = n_z(4, 12, power=0.90)
log(f"power 0.90 needs {v90:.1f} -> {math.ceil(v90)}/group (z formula)")
close(v90, 189.1, 0.05)
levers.append(("power90", math.ceil(v90)))
attr = math.ceil(142 / 0.85)
log(f"attrition 15%: recruit ceil(142/0.85) = {attr}/group "
    f"(exact-t version ceil(143/0.85) = {math.ceil(143 / 0.85)})")
assert attr == 168 and math.ceil(143 / 0.85) == 169
levers.append(("attrition15", attr))
with open(HERE / "fig_levers.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["x", "n_required"])
    for i, (_, val) in enumerate(levers, start=1):
        w.writerow([i, val])
bar = list(csv.DictReader(open(HERE / "fig_levers.csv")))
assert [int(r["n_required"]) for r in bar] == [142, 566, 190, 168]
log("fig_levers.csv bars [142, 566, 190, 168] match asserted lever prices")

# ---- paired design (preserved)
vp = n_z(3, 9, paired=True)
log(f"paired z formula {vp:.1f} -> {math.ceil(vp)} pairs")
close(vp, 70.6, 0.05)
paired_exact = TTestPower().solve_power(effect_size=3 / 9, alpha=0.05,
                                        power=0.80, alternative="two-sided")
log(f"paired exact t {paired_exact:.2f} -> {math.ceil(paired_exact)} pairs")
close(paired_exact, 72.58, 0.01)
assert math.ceil(paired_exact) == 73
for n, p in [(71, 0.791), (73, 0.802)]:
    close(power_t(n, 3, 9, paired=True), p, 0.0015)
    log(f"paired exact t power at {n} pairs {power_t(n, 3, 9, paired=True):.3f}")

# ---- MTR transfer example in the text (preserved)
vm = n_z(5, 20)
log(f"MTR signage n {vm:.1f} -> {math.ceil(vm)}/arm")
close(vm, 251.2, 0.05)
assert math.ceil(vm) == 252

# ---- audit claim: post-hoc power and the one-sided trap (preserved)
close(power_z(60), 0.447, 0.0015)
log(f"z power at 60/group {power_z(60):.3f} (the invented claim's 45%)")
v1 = n_z(4, 12, one_sided=True)
log(f"one-sided z formula {v1:.1f}/group; 71 in total is wrong under every reading")
close(v1, 111.3, 0.05)
one_exact = TTestIndPower().solve_power(effect_size=4 / 12, alpha=0.05,
                                        power=0.80, alternative="larger")
log(f"one-sided exact t {one_exact:.2f} -> {math.ceil(one_exact)}/group")
close(one_exact, 111.97, 0.01)

# ---- simulation of the planned pooled two-sample t-test (preserved 0.798)
# Sufficient statistics under normality: mean difference and pooled SD are
# independent; this is exactly the planned test, not an approximation of it.
def simulate(B, seed=20261210, n=142, delta=4.0, sd=12.0):
    rng = random.Random(seed)
    df = 2 * n - 2
    crit = stats.t.ppf(0.975, df)
    hits = 0
    for _ in range(B):
        d = rng.gauss(delta, sd * math.sqrt(2 / n))
        sp = sd * math.sqrt(2 * rng.gammavariate(df / 2, 1) / df)
        hits += abs(d / (sp * math.sqrt(2 / n))) > crit
    return hits / B


sim = simulate(10000)
mc_se = math.sqrt(0.8 * 0.2 / 10000)
log(f"simulated t power {sim:.3f} (B=10000, seed 20261210, MC SE {mc_se:.3f})")
close(sim, 0.798, 0.0015)
close(mc_se, 0.004, 0.0005)
sim_big = simulate(100000)
log(f"follow-up B=100000 same seed stream: {sim_big:.4f} "
    f"(MC SE {math.sqrt(0.8 * 0.2 / 100000):.4f})")
close(sim_big, 0.8005, 0.0005)

# ---- follow-up output changes quoted on slides
exact90 = TTestIndPower().solve_power(effect_size=4 / 12, alpha=0.05,
                                      power=0.90, alternative="two-sided")
log(f"follow-up power 0.90 exact t {exact90:.2f} -> {math.ceil(exact90)}/group "
    f"(z formula gave 190)")
close(exact90, 190.10, 0.01)
assert math.ceil(exact90) == 191
exact_d3 = TTestIndPower().solve_power(effect_size=3 / 12, alpha=0.05,
                                       power=0.80, alternative="two-sided")
log(f"follow-up delta=3 exact t {exact_d3:.2f} -> {math.ceil(exact_d3)}/group "
    f"(z formula {n_z(3, 12):.1f} -> {math.ceil(n_z(3, 12))})")
close(exact_d3, 252.13, 0.01)

# ---- exercises (separate numbers from the worked example)
v15 = n_z(4, 15)
log(f"exercise sigma=15: {v15:.1f} -> {math.ceil(v15)}/group, "
    f"growth factor {(15 / 12) ** 2:.4f}")
close(v15, 220.7, 0.05)
assert math.ceil(v15) == 221
close((15 / 12) ** 2, 1.5625, 1e-9)
ratio90 = (z(0.975) + z(0.90)) ** 2 / (z(0.975) + z(0.80)) ** 2
log(f"exercise power 0.80->0.90 cost ratio {ratio90:.2f}")
close(ratio90, 1.34, 0.01)
v_clinic = n_z(3, 10)
log(f"exercise clinic delta=3 sd=10: {v_clinic:.1f} -> {math.ceil(v_clinic)}/group")
close(v_clinic, 174.4, 0.05)
assert math.ceil(v_clinic) == 175

# ---- method-transfer exercise (new scenario, both languages)
trow = list(csv.DictReader(open(HERE / "transfer_tutoring_planning_synthetic.csv")))
assert len(trow) == 1
td, tsd = float(trow[0]["delta"]), float(trow[0]["sd"])
assert (td, tsd) == (6.0, 15.0)
vt = n_z(td, tsd)
log(f"transfer peer-tutoring delta=6 sd=15: z {vt:.2f} -> {math.ceil(vt)}/group")
close(vt, 98.11, 0.01)
texact = TTestIndPower().solve_power(effect_size=td / tsd, alpha=0.05,
                                     power=0.80, alternative="two-sided")
log(f"transfer exact t {texact:.2f} -> {math.ceil(texact)}/group; "
    f"recruit with 10% attrition ceil({math.ceil(texact)}/0.90) = "
    f"{math.ceil(math.ceil(texact) / 0.90)}/group")
close(texact, 99.08, 0.01)
assert math.ceil(texact) == 100
assert math.ceil(100 / 0.90) == 112
close(power_t(99, td, tsd), 0.800, 0.0015)
log(f"transfer exact t power at 99/group {power_t(99, td, tsd):.3f}, "
    f"at 100/group {power_t(100, td, tsd):.3f}")

# ---- default traps quoted on slides
trap = TTestIndPower().solve_power(effect_size=4.0, alpha=0.05,
                                   power=0.80, alternative="two-sided")
log(f"default trap (R sd=1 default / Python effect_size=delta): "
    f"n {trap:.2f} -> {math.ceil(trap)}/group instead of 143")
close(trap, 2.41, 0.01)

log("ALL ASSERTIONS PASSED")
(HERE / "E1_7_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
