#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.10 v1.4. Synthetic data only.

Generates the shipped CSVs and figure CSVs, reads them back, and asserts
all slide numbers (stratified/cluster design, design effect, survey
sample size, exercises, method-transfer exercise, figure checks).
No randomness is used, so no seed is needed.
"""
import csv, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

def write_csv(name, header, rows):
    p = HERE / name
    with p.open("w", newline="") as f:
        wr = csv.writer(f); wr.writerow(header); wr.writerows(rows)
    with p.open(newline="") as f:
        back = list(csv.DictReader(f))
    assert len(back) == len(rows), name
    return back

def design(W, mu, sd, n):
    mean = sum(w * m for w, m in zip(W, mu))
    within = sum(w * s * s for w, s in zip(W, sd))
    between = sum(w * (m - mean) ** 2 for w, m in zip(W, mu))
    total = within + between
    ws = [w * s for w, s in zip(W, sd)]
    neyman_exact = [n * x / sum(ws) for x in ws]
    return dict(mean=mean, within=within, between=between, total=total,
                ws=ws, neyman_exact=neyman_exact,
                srs_var=total / n, srs_se=math.sqrt(total / n),
                neyman_se=sum(ws) / math.sqrt(n),
                unweighted_exact=sum(a * m for a, m in zip(neyman_exact, mu)) / n)

# --- Commute survey (preserved verified synthetic strata, n=400) ---
strata = [("On campus", 0.25, 12, 6), ("Nearby (Sha Tin)", 0.35, 35, 12),
          ("Far (other districts)", 0.40, 65, 18)]
W = [r[1] for r in strata]; mu = [r[2] for r in strata]; sd = [r[3] for r in strata]
assert abs(sum(W) - 1) < 1e-12
d = design(W, mu, sd, 400)
close(d["mean"], 41.25); close(d["within"], 189.0); close(d["between"], 453.2, 0.05)
close(d["total"], 642.2, 0.05); close(math.sqrt(d["total"]), 25.34, 0.01)
close(d["srs_var"], 1.605, 0.001); close(d["srs_se"], 1.27, 0.01)
prop_n = [100, 140, 160]
assert prop_n == [round(400 * w) for w in W] and sum(prop_n) == 400
prop_var = sum(w * w * s * s / k for w, s, k in zip(W, sd, prop_n))
close(prop_var, 0.4725, 1e-9); close(math.sqrt(prop_var), 0.69, 0.01)
close(prop_var / d["srs_var"], 0.294, 0.001)
close(d["ws"][0], 1.5); close(d["ws"][1], 4.2); close(d["ws"][2], 7.2)
close(sum(d["ws"]), 12.9)
ney_n = [round(x) for x in d["neyman_exact"]]
assert ney_n == [47, 130, 223] and sum(ney_n) == 400, ney_n
close(d["neyman_se"], 0.645, 1e-9)
close(d["unweighted_exact"], 49.07, 0.01)
close(d["unweighted_exact"] - d["mean"], 7.82, 0.01)
unweighted_rounded = sum(k * m for k, m in zip(ney_n, mu)) / 400
close(unweighted_rounded, 49.02, 0.01)
log(f"commute: mean {d['mean']:.2f}, within {d['within']:.1f}, between "
    f"{d['between']:.1f}, total {d['total']:.1f}, SD {math.sqrt(d['total']):.2f}; "
    f"SRS var {d['srs_var']:.3f} SE {d['srs_se']:.2f}; proportional var "
    f"{prop_var:.4f} SE {math.sqrt(prop_var):.2f} ratio {prop_var/d['srs_var']:.3f}; "
    f"Neyman n {ney_n} SE {d['neyman_se']:.3f}; unweighted (exact alloc) "
    f"{d['unweighted_exact']:.2f}, bias {d['unweighted_exact']-d['mean']:.2f}, "
    f"unweighted (rounded counts) {unweighted_rounded:.2f}")

back = write_csv("commute_strata_synthetic.csv",
                 ["stratum", "share", "mean_min", "sd_min"], strata)
assert [float(r["share"]) for r in back] == W
assert [float(r["mean_min"]) for r in back] == [float(x) for x in mu]
assert [float(r["sd_min"]) for r in back] == [float(x) for x in sd]
assert all(all(v != "" for v in r.values()) for r in back)

# --- Design effect: m=20, n=400 ---
deff_rows = []
for rho in [0.0, 0.02, 0.05, 0.10, 0.15, 0.20]:
    deff = 1 + 19 * rho
    deff_rows.append((rho, deff, 400 / deff, math.sqrt(deff)))
for rho, deff, neff, infl in deff_rows:
    close(deff, 1 + 19 * rho, 1e-12); close(neff * deff, 400, 1e-9)
close(deff_rows[1][1], 1.38); close(deff_rows[2][1], 1.95)
close(deff_rows[2][2], 205, 0.5); close(deff_rows[2][3], 1.40, 0.01)
close(deff_rows[3][1], 2.90); close(deff_rows[5][1], 4.80)
close(deff_rows[5][2], 83, 0.5)
log("DEFF (m=20): " + "; ".join(
    f"rho={r:.2f} DEFF={f:.2f} n_eff={e:.0f} SE x{i:.2f}"
    for r, f, e, i in deff_rows))

# --- Survey sample size chain ---
def chain(margin, N, deff, resp):
    n0 = 1.96 ** 2 * 0.25 / margin ** 2
    fpc = n0 / (1 + (n0 - 1) / N)
    r1 = math.ceil(fpc); r2 = math.ceil(r1 * deff); inv = math.ceil(r2 / resp)
    return n0, fpc, r1, r2, inv
n0, fpc, r1, r2, inv = chain(0.03, 12000, 1.95, 0.70)
close(n0, 1067.1, 0.05); assert math.ceil(n0) == 1068
close(fpc, 980.0, 0.05); assert (r1, r2, inv) == (981, 1913, 2733)
close(981 * 1.95, 1912.95); close(1913 / 0.70, 2732.9, 0.05)
log(f"sample size: n0 {n0:.1f} -> {math.ceil(n0)}; FPC {fpc:.1f} -> {r1}; "
    f"xDEFF 1.95 -> {r2}; /0.70 -> {inv} invitations")
# Sample size for a mean (margin 2 min)
n_srs_mean = (1.96 * math.sqrt(d["total"]) / 2) ** 2
n_strat_mean = (1.96 * math.sqrt(d["within"]) / 2) ** 2
close(math.sqrt(d["within"]), 13.75, 0.01)
close(n_srs_mean, 617, 0.5); close(n_strat_mean, 182, 0.5)
log(f"mean margin 2 min: SRS n {n_srs_mean:.1f} (~617), stratified n "
    f"{n_strat_mean:.1f} (~182), within SD {math.sqrt(d['within']):.2f}")

# --- Exercises (separate numbers) ---
# Ex1: W=(0.6,0.4), sd=(10,20), n=300
ws = [0.6 * 10, 0.4 * 20]; assert ws == [6.0, 8.0]
assert [round(300 * x / 14) for x in ws] == [129, 171]
close(14 / math.sqrt(300), 0.81, 0.01)
ex1_prop_var = 0.36 * 100 / 180 + 0.16 * 400 / 120
close(ex1_prop_var, 0.733, 0.001); close(math.sqrt(ex1_prop_var), 0.86, 0.01)
# Ex2: m=25, rho=0.04, n=500
close(1 + 24 * 0.04, 1.96); close(500 / 1.96, 255, 0.5)
# Ex4 (sample size): margin 0.02, DEFF 1.5, response 0.60, no FPC
ex_n0 = 1.96 ** 2 * 0.25 / 0.02 ** 2
close(ex_n0, 2401, 1e-9); assert math.ceil(2401 * 1.5) == 3602
assert math.ceil(3602 / 0.6) == 6004
log(f"exercises: Neyman 129/171 SE {14/math.sqrt(300):.2f} vs proportional "
    f"180/120 var {ex1_prop_var:.3f} SE {math.sqrt(ex1_prop_var):.2f}; "
    f"DEFF 1.96 n_eff {500/1.96:.0f}; n0 2401 -> 3602 -> 6004 invitations")

# --- Method-transfer exercise: library waiting-time strata ---
transfer = [("Undergraduate", 0.50, 8, 4), ("Postgraduate", 0.30, 14, 9),
            ("Staff", 0.20, 5, 3)]
W2 = [r[1] for r in transfer]; mu2 = [r[2] for r in transfer]
sd2 = [r[3] for r in transfer]
assert abs(sum(W2) - 1) < 1e-12
t = design(W2, mu2, sd2, 300)
close(t["mean"], 9.2); close(t["within"], 34.1, 0.05)
close(t["between"], 11.16, 0.01); close(t["total"], 45.26, 0.01)
close(t["srs_se"], 0.39, 0.01)
t_prop_n = [150, 90, 60]
t_prop_var = sum(w * w * s * s / k for w, s, k in zip(W2, sd2, t_prop_n))
close(t_prop_var, 0.114, 0.001); close(math.sqrt(t_prop_var), 0.34, 0.01)
t_ney = [round(x) for x in t["neyman_exact"]]
assert t_ney == [113, 153, 34] and sum(t_ney) == 300
close(t["neyman_se"], 0.31, 0.01)
close(t["unweighted_exact"], 10.72, 0.01)
t_deff = 1 + 14 * 0.04; close(t_deff, 1.56)
tn0, tfpc, tr1, tr2, tinv = chain(0.04, 8000, t_deff, 0.65)
close(tn0, 600.25, 0.01); close(tfpc, 558.4, 0.05)
assert (tr1, tr2, tinv) == (559, 873, 1344)
log(f"transfer library: mean {t['mean']:.1f}, SRS SE {t['srs_se']:.2f}, "
    f"proportional {t_prop_n} SE {math.sqrt(t_prop_var):.2f}, Neyman {t_ney} "
    f"SE {t['neyman_se']:.2f}, unweighted (exact) {t['unweighted_exact']:.2f}; "
    f"DEFF {t_deff:.2f}; n0 {tn0:.2f} FPC {tfpc:.1f} -> {tr1} -> {tr2} -> {tinv}")
back = write_csv("transfer_library_strata_synthetic.csv",
                 ["stratum", "share", "mean_min", "sd_min"], transfer)
assert [float(r["share"]) for r in back] == W2

# --- Figure CSVs (plotted with addplot table) ---
# Fig 1: stratum means (one bar per stratum; shares sum to 1)
rows = [(i + 1, m) for i, m in enumerate(mu)]
back = write_csv("fig_strata.csv", ["x", "mean_min"], rows)
assert [float(r["mean_min"]) for r in back] == [12.0, 35.0, 65.0]
assert abs(sum(W) - 1) < 1e-12
# Fig 2: allocation, proportional vs Neyman (grouped, shared categories)
rows = [(i + 1, p, k) for i, (p, k) in enumerate(zip(prop_n, ney_n))]
back = write_csv("fig_allocation.csv", ["x", "proportional", "neyman"], rows)
assert sum(int(r["proportional"]) for r in back) == 400
assert sum(int(r["neyman"]) for r in back) == 400
# Fig 3: SE by design (one bar per design)
ses = [d["srs_se"], math.sqrt(prop_var), d["neyman_se"]]
rows = [(i + 1, round(v, 4)) for i, v in enumerate(ses)]
back = write_csv("fig_se.csv", ["x", "se_min"], rows)
for r, v in zip(back, ses): close(float(r["se_min"]), v, 1e-3)
# Fig 4: DEFF curve (dense grid; every point matches 1+19*rho)
rows = [(round(0.01 * i, 2), round(1 + 19 * 0.01 * i, 4)) for i in range(21)]
back = write_csv("fig_deff.csv", ["rho", "deff"], rows)
for r in back: close(float(r["deff"]), 1 + 19 * float(r["rho"]), 1e-3)
assert float(back[5]["deff"]) == 1.95 and float(back[20]["deff"]) == 4.8
# Fig 5: sample-size chain bars
chain_vals = [math.ceil(n0), r1, r2, inv]
rows = [(i + 1, v) for i, v in enumerate(chain_vals)]
back = write_csv("fig_chain.csv", ["x", "count"], rows)
assert [int(r["count"]) for r in back] == [1068, 981, 1913, 2733]
# Fig 6: margin vs n for a proportion (worst case p=0.5)
rows = [(k, round(1.96 * 0.5 / math.sqrt(k), 5))
        for k in (100, 200, 400, 800, 1068, 1600, 2401, 4000)]
back = write_csv("fig_margin.csv", ["n", "margin"], rows)
for r in back:
    close(float(r["margin"]), 0.98 / math.sqrt(float(r["n"])), 1e-4)
close(float(back[4]["margin"]), 0.03, 0.001)
# Follow-up sensitivity quoted on slides: rho=0.10 instead of 0.05
close(1 + 19 * 0.10, 2.90); assert math.ceil(981 * 2.90) == 2845
assert math.ceil(2845 / 0.70) == 4065
log("follow-up sensitivity: rho=0.10 DEFF 2.90 -> 2845 responses -> "
    "4065 invitations (vs 1913 -> 2733 at rho=0.05)")
# Fig 7: variance components (stacked, one bar)
back = write_csv("fig_varcomp.csv", ["x", "within", "between"],
                 [(1, round(d["within"], 1), round(d["between"], 1))])
close(float(back[0]["within"]) + float(back[0]["between"]), 642.2, 0.05)
log("figures: strata means 12/35/65 (shares sum 1); allocation bars sum "
    "400/400; SE bars 1.27/0.69/0.645; DEFF curve points match 1+19rho "
    "(1.95 at rho=0.05); chain 1068/981/1913/2733; margin curve matches "
    "0.98/sqrt(n), 0.03 at n=1068")

(HERE / "E1_10_v14_expected_values.txt").write_text(
    "Topic E1.10 v1.4 expected values (asserted by verify_E1_10_v14.py)\n"
    + "\n".join(out) + "\n")
log("ALL CHECKS PASSED")
