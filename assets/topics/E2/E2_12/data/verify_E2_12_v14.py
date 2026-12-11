#!/usr/bin/env python3
"""Verify every number on Topic E2.12 slides (v1.4).

All scenarios are original synthetic teaching constructions.
Satisfaction counts A 20/50/80/50 and B 10/30/80/80 (n=200
each) and commute counts dry 400/200/300/100, rainy
500/250/100/150 (n=1000 each) are preserved from v1.2 and
asserted against the shipped CSVs copied into this data/
folder. Exercise and transfer datasets are new synthetic
counts stipulated here and written as CSVs. Figure CSVs are
written here and plotted with addplot table; grouped bar
charts keep explicit bar shift=-8pt/+8pt in content.tex
(each series spans all categories), checked below.
Run from the topic folder:
  python3 data/verify_E2_12_v14.py
Writes data/E2_12_expected_values.txt and
outputs/figure_checks.txt.
"""
import csv
import math
import pathlib
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT, CHECKS = [], []


def log(s=""):
    OUT.append(str(s)); print(s)


def check(name, ok, detail=""):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    assert ok, (name, detail)


def close(a, b, tol=0.0006):
    assert abs(float(a) - float(b)) <= tol, (a, b)


def write_rows(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


def expand(pairs):
    rows = []
    for row, n in pairs:
        rows += [row] * n
    return rows


# ---------- preserved satisfaction data ----------
A = [20, 50, 80, 50]
B = [10, 30, 80, 80]
assert sum(A) == sum(B) == 200
rows = list(csv.DictReader(open(HERE / "satisfaction_synthetic.csv")))
cnt = Counter((r["group"], r["y"]) for r in rows)
assert len(rows) == 400
assert [cnt[("A", k)] for k in ["SD", "D", "A", "SA"]] == A
assert [cnt[("B", k)] for k in ["SD", "D", "A", "SA"]] == B
log(f"satisfaction A={A} B={B} n=200 each, CSV read back ok")

ors = []
for k in range(3):
    oa = sum(A[k + 1:]) / sum(A[:k + 1])
    ob = sum(B[k + 1:]) / sum(B[:k + 1])
    ors.append(ob / oa)
    log(f"cut {k+1}: oddsA={oa:.3f} oddsB={ob:.3f} "
        f"OR={ob/oa:.3f} logOR={math.log(ob/oa):.3f}")
for got, exp in zip(ors, [2.111, 2.154, 2.000]):
    close(got, exp, 0.001)
for got, exp in zip([math.log(o) for o in ors],
                    [0.747, 0.767, 0.693]):
    close(got, exp, 0.001)


def po_mle(counts0, counts1):
    """MLE for logit P(Y>k)=alpha_k+beta*x, Newton, finite diff."""
    def nll(th):
        ll = 0.0
        for counts, x in [(counts0, 0), (counts1, 1)]:
            cum = [1 / (1 + math.exp(-(th[k] + th[3] * x)))
                   for k in range(3)]
            probs = [1 - cum[0], cum[0] - cum[1],
                     cum[1] - cum[2], cum[2]]
            ll += sum(c * math.log(q)
                      for c, q in zip(counts, probs))
        return -ll
    th = [2.2, 0.6, -1.1, 0.7]
    for _ in range(60):
        h = 1e-5
        g, H = [], [[0.0] * 4 for _ in range(4)]
        for i in range(4):
            tp, tm = th.copy(), th.copy()
            tp[i] += h; tm[i] -= h
            g.append((nll(tp) - nll(tm)) / (2 * h))
            for j in range(4):
                a, b, c, dd = (th.copy() for _ in range(4))
                a[i] += h; a[j] += h
                b[i] += h; b[j] -= h
                c[i] -= h; c[j] += h
                dd[i] -= h; dd[j] -= h
                H[i][j] = (nll(a) - nll(b) - nll(c)
                           + nll(dd)) / (4 * h * h)
        M = [row[:] + [g[i]] for i, row in enumerate(H)]
        for i in range(4):
            piv = max(range(i, 4), key=lambda r: abs(M[r][i]))
            M[i], M[piv] = M[piv], M[i]
            for r in range(4):
                if r != i:
                    f = M[r][i] / M[i][i]
                    for cc in range(i, 5):
                        M[r][cc] -= f * M[i][cc]
        step = [M[i][4] / M[i][i] for i in range(4)]
        th = [th[i] - step[i] for i in range(4)]
        if max(abs(s) for s in step) < 1e-10:
            break
    # SE(beta) from inverse Hessian (finite difference)
    h = 1e-5
    H = [[0.0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            a, b, c, dd = (th.copy() for _ in range(4))
            a[i] += h; a[j] += h
            b[i] += h; b[j] -= h
            c[i] -= h; c[j] += h
            dd[i] -= h; dd[j] -= h
            H[i][j] = (nll(a) - nll(b) - nll(c)
                       + nll(dd)) / (4 * h * h)
    M = [row[:] + [1.0 if i == 3 else 0.0]
         for i, row in enumerate(H)]
    for i in range(4):
        piv = max(range(i, 4), key=lambda r: abs(M[r][i]))
        M[i], M[piv] = M[piv], M[i]
        for r in range(4):
            if r != i:
                f = M[r][i] / M[i][i]
                for cc in range(i, 5):
                    M[r][cc] -= f * M[i][cc]
    var_beta = M[3][4] / M[3][3]
    alphas, beta = th[:3], th[3]

    def shares(x):
        cum = [1 / (1 + math.exp(-(alphas[k] + beta * x)))
               for k in range(3)]
        return [1 - cum[0], cum[0] - cum[1],
                cum[1] - cum[2], cum[2]], cum
    return alphas, beta, math.sqrt(var_beta), shares


alphas, beta, se, shares = po_mle(A, B)
log(f"PO MLE alphas={[round(a, 3) for a in alphas]} "
    f"beta={beta:.3f} SE={se:.3f} OR={math.exp(beta):.3f}")
close(beta, 0.726, 0.001); close(math.exp(beta), 2.067, 0.001)
close(se, 0.187, 0.001)
lo, hi = math.exp(beta - 1.96 * se), math.exp(beta + 1.96 * se)
log(f"Wald 95% CI for common OR: {lo:.3f} to {hi:.3f}")
close(lo, 1.433, 0.002); close(hi, 2.982, 0.002)
log(f"zeta thresholds (polr/OrderedModel) = "
    f"{[-round(a, 3) for a in alphas]}")
for a, z in zip(alphas, [-2.204, -0.634, 1.119]):
    close(-a, z, 0.001)
# OrderedModel raw threshold params are log-increments
close(math.exp(0.451), -alphas[1] + alphas[0], 0.01)
pA, cumA = shares(0)
pB, cumB = shares(1)
log("model shares A: " + " ".join(f"{p:.3f}" for p in pA))
log("model shares B: " + " ".join(f"{p:.3f}" for p in pB)
    + " observed B: " + " ".join(f"{c/200:.3f}" for c in B))
for got, exp in zip(pB, [0.051, 0.153, 0.393, 0.403]):
    close(got, exp, 0.001)
for got, exp in zip(pA, [0.099, 0.247, 0.407, 0.246]):
    close(got, exp, 0.001)
log("model P(Y>k|B): " + " ".join(f"{c:.3f}" for c in cumB)
    + " observed: 0.950 0.800 0.400")
assert max(abs(p - c / 200) for p, c in zip(pB, B)) <= 0.0075
close(sum(pB), 1.0); close(sum(pA), 1.0)
# mean-score trap
mA = sum((i + 1) * c for i, c in enumerate(A)) / 200
mB = sum((i + 1) * c for i, c in enumerate(B)) / 200
log(f"mean scores 1-4: A={mA:.2f} B={mB:.2f} gap={mB-mA:.2f}")
close(mA, 2.80); close(mB, 3.15)
close((20 + 2 * 50 + 3 * 80 + 10 * 50) / 200, 4.30)
close((10 + 2 * 30 + 3 * 80 + 10 * 80) / 200, 5.55)
log("SA recoded as 10: means 4.30 and 5.55, gap 1.25")
close(math.exp(-beta), 0.484, 0.001)
log(f"reversed coding beta={-beta:.3f} OR={math.exp(-beta):.3f}")

# ---------- preserved commute data ----------
dry = {"MTR": 400, "bus": 200, "walk": 300, "taxi": 100}
rain = {"MTR": 500, "bus": 250, "walk": 100, "taxi": 150}
rows = list(csv.DictReader(open(HERE / "commute_synthetic.csv")))
cnt = Counter((int(r["rainy"]), r["mode"]) for r in rows)
assert len(rows) == 2000
assert all(cnt[(0, m)] == dry[m] and cnt[(1, m)] == rain[m]
           for m in dry)
log(f"commute dry={list(dry.values())} rainy={list(rain.values())}"
    " n=1000 each, CSV read back ok")
for m in dry:
    rrr = (rain[m] / rain["MTR"]) / (dry[m] / dry["MTR"])
    log(f"mode {m}: dry={dry[m]/10:.0f}% rainy={rain[m]/10:.0f}% "
        f"RRR vs MTR={rrr:.3f} logRRR={math.log(rrr):.3f}")
close((100 / 500) / (300 / 400), 0.267, 0.001)
close(math.log((100 / 500) / (300 / 400)), -1.322, 0.001)
close((150 / 500) / (100 / 400), 1.200)
close(math.log(1.2), 0.182, 0.001)
close((200 / 1000 - 300 / 1000) / (300 / 1000), -1 / 3, 0.001)
log("walking share 30% to 10%: relative fall 66.7%, not 73.3%")
# baseline change to walk (follow-up / exercise check)
for m in ["MTR", "bus", "taxi"]:
    rrr = (rain[m] / rain["walk"]) / (dry[m] / dry["walk"])
    log(f"RRR {m} vs walk = {rrr:.3f}")
close((500 / 100) / (400 / 300), 3.750)
close((250 / 100) / (200 / 300), 3.750)
close((150 / 100) / (100 / 300), 4.500)

# ---------- new exercise datasets (separate numbers) ----------
# Pain exercise: control 30/60/70/40, treatment 49/71/56/24.
ctrl, trt = [30, 60, 70, 40], [49, 71, 56, 24]
assert sum(ctrl) == sum(trt) == 200
write_rows(HERE / "exercise_pain_synthetic.csv",
           ["y", "group"],
           expand([((lab, g), c)
                   for g, counts in [("control", ctrl),
                                     ("treatment", trt)]
                   for lab, c in zip(
                       ["none", "mild", "moderate", "severe"],
                       counts)]))
pain_ors = []
for k in range(3):
    o_c = sum(ctrl[k + 1:]) / sum(ctrl[:k + 1])
    o_t = sum(trt[k + 1:]) / sum(trt[:k + 1])
    pain_ors.append(o_t / o_c)
log("exercise pain cut ORs treatment vs control: "
    + " ".join(f"{o:.3f}" for o in pain_ors))
for got, exp in zip(pain_ors, [0.544, 0.545, 0.545]):
    close(got, exp, 0.001)
_, b_pain, se_pain, _ = po_mle(ctrl, trt)
log(f"exercise pain PO beta={b_pain:.3f} SE={se_pain:.3f} "
    f"OR={math.exp(b_pain):.3f}")
close(b_pain, -0.607, 0.001)
close(math.exp(b_pain), 0.545, 0.001)

# Venue exercise: cohort1 300/150/350/200, cohort2 350/250/200/200
# modes library/cafe/home/other, n=1000 each, library baseline.
v1 = {"library": 300, "cafe": 150, "home": 350, "other": 200}
v2 = {"library": 350, "cafe": 250, "home": 200, "other": 200}
assert sum(v1.values()) == sum(v2.values()) == 1000
write_rows(HERE / "exercise_venue_synthetic.csv",
           ["venue", "cohort"],
           expand([((m, c), n)
                   for c, dd in [(1, v1), (2, v2)]
                   for m, n in dd.items()]))
for m in v1:
    rrr = (v2[m] / v2["library"]) / (v1[m] / v1["library"])
    log(f"exercise venue {m}: {v1[m]/10:.0f}% to {v2[m]/10:.0f}% "
        f"RRR vs library={rrr:.3f}")
close((250 / 350) / (150 / 300), 1.429, 0.001)
close((200 / 350) / (350 / 300), 0.490, 0.001)
close((200 / 350) / (200 / 300), 0.857, 0.001)
# RRR = 1 miniature: library 300->360, cafe 150->180 of 1000
close((180 / 360) / (150 / 300), 1.000)
log("exercise RRR=1 miniature: library 30% to 36%, "
    "cafe 15% to 18%, RRR cafe vs library = 1.000")

# ---------- method-transfer dataset: sleep quality ----------
hall, home = [40, 55, 35, 20], [19, 42, 47, 42]
assert sum(hall) == sum(home) == 150
write_rows(HERE / "transfer_sleep_synthetic.csv",
           ["y", "residence"],
           expand([((lab, g), c)
                   for g, counts in [("hall", hall),
                                     ("home", home)]
                   for lab, c in zip(
                       ["poor", "fair", "good", "excellent"],
                       counts)]))
t_ors = []
for k in range(3):
    o_h = sum(hall[k + 1:]) / sum(hall[:k + 1])
    o_m = sum(home[k + 1:]) / sum(home[:k + 1])
    t_ors.append(o_m / o_h)
log("transfer sleep cut ORs home vs hall: "
    + " ".join(f"{o:.3f}" for o in t_ors))
for got, exp in zip(t_ors, [2.507, 2.520, 2.528]):
    close(got, exp, 0.001)
_, b_tr, se_tr, shares_tr = po_mle(hall, home)
lo, hi = (math.exp(b_tr - 1.96 * se_tr),
          math.exp(b_tr + 1.96 * se_tr))
log(f"transfer PO beta={b_tr:.3f} SE={se_tr:.3f} "
    f"OR={math.exp(b_tr):.3f} Wald CI {lo:.3f} to {hi:.3f}")
close(b_tr, 0.924, 0.001); close(math.exp(b_tr), 2.519, 0.001)
p_hall, _ = shares_tr(0)
p_home, _ = shares_tr(1)
log("transfer predicted hall: "
    + " ".join(f"{p:.3f}" for p in p_hall)
    + " observed: " + " ".join(f"{c/150:.3f}" for c in hall))
log("transfer predicted home: "
    + " ".join(f"{p:.3f}" for p in p_home)
    + " observed: " + " ".join(f"{c/150:.3f}" for c in home))

# ---------- figure CSVs ----------
write_rows(HERE / "fig_satisfaction.csv",
           ["reply", "pctA", "pctB"],
           [[lab, f"{a/2:.1f}", f"{b/2:.1f}"]
            for lab, a, b in zip(["SD", "D", "A", "SA"], A, B)])
write_rows(HERE / "fig_cut_ors.csv", ["cut", "or"],
           [[k + 1, f"{o:.3f}"] for k, o in enumerate(ors)])
write_rows(HERE / "fig_or_lines.csv", ["x", "one", "fitted"],
           [[0.6, "1.000", f"{math.exp(beta):.3f}"],
            [3.4, "1.000", f"{math.exp(beta):.3f}"]])
write_rows(HERE / "fig_commute.csv",
           ["mode", "pctDry", "pctRainy"],
           [[m, f"{dry[m]/10:.1f}", f"{rain[m]/10:.1f}"]
            for m in ["MTR", "bus", "walk", "taxi"]])
write_rows(HERE / "fig_transfer_sleep.csv",
           ["quality", "pctHall", "pctHome"],
           [[lab, f"{h/1.5:.2f}", f"{m/1.5:.2f}"]
            for lab, h, m in zip(
                ["poor", "fair", "good", "excellent"],
                hall, home)])

# figure checks: bar sums, one bar per category, shifts in tex
sat = list(csv.DictReader(open(HERE / "fig_satisfaction.csv")))
check("fig_satisfaction bars sum to 100% per group",
      abs(sum(float(r["pctA"]) for r in sat) - 100) < 1e-9
      and abs(sum(float(r["pctB"]) for r in sat) - 100) < 1e-9,
      "A 10/25/40/25, B 5/15/40/40")
com = list(csv.DictReader(open(HERE / "fig_commute.csv")))
check("fig_commute bars sum to 100% per weather",
      abs(sum(float(r["pctDry"]) for r in com) - 100) < 1e-9
      and abs(sum(float(r["pctRainy"]) for r in com) - 100) < 1e-9,
      "dry 40/20/30/10, rainy 50/25/10/15")
trf = list(csv.DictReader(open(HERE / "fig_transfer_sleep.csv")))
check("fig_transfer_sleep bars sum to 100% per residence",
      abs(sum(float(r["pctHall"]) for r in trf) - 100) < 0.02
      and abs(sum(float(r["pctHome"]) for r in trf) - 100) < 0.02,
      "hall 40/55/35/20 of 150, home 19/42/47/42 of 150")
cut = list(csv.DictReader(open(HERE / "fig_cut_ors.csv")))
check("fig_cut_ors points match cut ORs 2.111/2.154/2.000",
      [r["or"] for r in cut] == ["2.111", "2.154", "2.000"])
lines = list(csv.DictReader(open(HERE / "fig_or_lines.csv")))
check("fig_or_lines fitted line at common OR 2.067, null at 1",
      all(r["fitted"] == "2.067" and r["one"] == "1.000"
          for r in lines))
tex = (TOPIC / "content.tex").read_text() \
    if (TOPIC / "content.tex").exists() else ""
check("grouped bars keep bar shift=-8pt and +8pt (3 charts)",
      tex.count("bar shift=-8pt") == 3
      and tex.count("bar shift=8pt") == 3
      and "bar shift=0pt" not in tex,
      "each series spans all categories; 0pt would overlap")
check("figures plotted with addplot table from CSVs",
      tex.count("addplot") >= 8 and "table[" in tex
      and "coordinates" not in tex)
log("figure CSVs written: fig_satisfaction, fig_cut_ors, "
    "fig_or_lines, fig_commute, fig_transfer_sleep")
log("ALL CHECKS PASSED")
(HERE / "E2_12_expected_values.txt").write_text(
    "\n".join(OUT) + "\n")
(TOPIC / "outputs").mkdir(exist_ok=True)
(TOPIC / "outputs" / "figure_checks.txt").write_text(
    "\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
