#!/usr/bin/env python3
"""Topic 7.6 v1.4 verify: asserts every slide number, writes figure CSVs,
outputs/figure_checks.txt and data/expected_values.txt.
Run from the T7_6 folder: python3 data/verify_T7_6_v14.py"""
import csv, math, random, statistics as st
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
OUT.mkdir(exist_ok=True)
log, checks = [], []
def L(s): log.append(s)
def close(a, b, tol, name):
    assert abs(a - b) <= tol, (name, a, b)
    L(f"{name}: {a:.6g} (slide {b})")
def check(name, ok, detail):
    checks.append(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    assert ok, (name, detail)
def write_csv(name, header, rows):
    with open(DATA / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

Z = stats.norm.ppf(0.975)
# --- worked examples ---
close(stats.t.ppf(0.975, 24), 2.064, 5e-4, "t24 crit")
close(52.4 - stats.t.ppf(0.975, 24) * 2, 48.27, 0.01, "mean CI lo")
close(52.4 + stats.t.ppf(0.975, 24) * 2, 56.53, 0.01, "mean CI hi")
# audit check: quoted (48.3,56.5) matches t=2.064, NOT 1.96 (which gives 48.48,56.32)
close(52.4 - 1.96*2, 48.48, 1e-9, "1.96 interval lo (not quoted)")
close(52.4 + 1.96*2, 56.32, 1e-9, "1.96 interval hi (not quoted)")
assert abs((52.4 - stats.t.ppf(0.975,24)*2) - 48.3) < 0.05
ph, se = 84/200, math.sqrt(0.42*0.58/200)
close(se, 0.0349, 5e-5, "prop SE"); close(ph - Z*se, 0.352, 5e-4, "Wald lo")
close(ph + Z*se, 0.488, 5e-4, "Wald hi")
# Wilson + Clopper-Pearson exact for comparison (named methods)
den = 1 + Z**2/200; cen = (ph + Z**2/400)/den
half = Z*math.sqrt(ph*(1-ph)/200 + Z**2/(4*200**2))/den
L(f"Wilson 84/200: ({cen-half:.4f}, {cen+half:.4f})")
lo = stats.beta.ppf(0.025, 84, 200-84+1); hi = stats.beta.ppf(0.975, 85, 200-84)
L(f"Clopper-Pearson exact 84/200: ({lo:.4f}, {hi:.4f})")
sed = math.sqrt(100/30 + 100/30); close(sed, 2.58, 0.01, "diff SE")
close(stats.t.ppf(0.975, 58), 2.00, 0.01, "t58 crit")
close(4 - stats.t.ppf(0.975, 58)*sed, -1.17, 0.01, "diff CI lo")
close(4 + stats.t.ppf(0.975, 58)*sed, 9.17, 0.01, "diff CI hi")
# poll difference SE (multinomial): Var(ph1-ph2)=(p1+p2-(p1-p2)^2)/n
close(math.sqrt((1 - 0.04**2)/1068), 0.0306, 5e-5, "poll diff SE")
L(f"poll diff 95% Wald CI: 0.04 +- {Z*math.sqrt((1-0.04**2)/1068):.4f}")

# --- coverage simulation seed 7606 (Python random, as originally) ---
rng = random.Random(7606); mu, sig, n, B = 50.0, 10.0, 16, 2000
tc = stats.t.ppf(0.975, n-1); cov = [0, 0, 0]; wsum = 0.0; first20 = []
for i in range(B):
    x = [rng.gauss(mu, sig) for _ in range(n)]
    m, s = st.mean(x), st.stdev(x)
    cov[0] += abs(m-mu) <= Z*sig/math.sqrt(n)
    cov[1] += abs(m-mu) <= tc*s/math.sqrt(n)
    cov[2] += abs(m-mu) <= Z*s/math.sqrt(n)
    wsum += 2*tc*s/math.sqrt(n)
    if i < 20:
        hh = tc*s/math.sqrt(n); first20.append((i+1, m, hh, abs(m-mu) <= hh))
assert tuple(cov) == (1919, 1908, 1870), cov
close(wsum/B, 10.46, 0.01, "mean t width")
close(math.sqrt(0.95*0.05/B), 0.005, 5e-4, "MC SE B=2000")
close(tc, 2.13, 0.01, "t15 crit")
assert [r[0] for r in first20 if not r[3]] == [4, 16]
L(f"coverage counts z-known/t/z-with-s: {cov} / {B}")
write_csv("fig_intervals_cover.csv", ["x", "mid", "errplus", "errminus"],
          [(i, f"{m:.4f}", f"{h:.4f}", f"{h:.4f}") for i, m, h, c in first20 if c])
write_csv("fig_intervals_miss.csv", ["x", "mid", "errplus", "errminus"],
          [(i, f"{m:.4f}", f"{h:.4f}", f"{h:.4f}") for i, m, h, c in first20 if not c])
check("intervals points", len(first20) == 20 and sum(r[3] for r in first20) == 18,
      "20 intervals, 18 cover, misses are 4 and 16")
write_csv("fig_coverage_procedures.csv", ["x", "coverage", "label"],
          [(1, cov[0]/B, "0.960"), (2, cov[1]/B, "0.954"), (3, cov[2]/B, "0.935")])
check("coverage bars", [round(c/B, 3) for c in cov] == [0.960, 0.954, 0.935],
      "bar heights match 1919/1908/1870 of 2000")

# --- exact Wald coverage ---
def wald_cov(p, nn):
    return sum(math.comb(nn, k)*p**k*(1-p)**(nn-k) for k in range(nn+1)
               if abs(k/nn - p) <= Z*math.sqrt((k/nn)*(1-k/nn)/nn))
for p, nn, slide in [(0.05,40,0.868),(0.05,100,0.878),(0.10,40,0.915),(0.10,100,0.932),
                     (0.30,40,0.930),(0.30,100,0.950),(0.50,40,0.919),(0.50,100,0.943)]:
    close(wald_cov(p, nn), slide, 6e-4, f"Wald cov p={p} n={nn}")
grid = [i/100 for i in range(2, 99)]
write_csv("fig_wald_coverage.csv", ["p", "n40", "n100"],
          [(p, f"{wald_cov(p,40):.5f}", f"{wald_cov(p,100):.5f}") for p in grid])
check("wald curve", abs(wald_cov(0.05, 40) - 0.868) < 5e-4,
      "curve passes through table values, e.g. 0.868 at p=0.05,n=40")

# --- width / planning ---
close(stats.norm.ppf(0.995)/Z, 1.31, 0.01, "99/95 width ratio")
close(math.sqrt(25/100), 0.50, 1e-9, "halving width")
for margin, slide_n in [(2, 97), (1, 385)]:
    need = (Z*10/margin)**2; assert math.ceil(need) == slide_n
    L(f"planning margin {margin}: n >= {need:.2f} -> {slide_n}")
need = Z**2*0.25/0.03**2; assert math.ceil(need) == 1068
L(f"planning proportion margin 0.03: n >= {need:.1f} -> 1068")
write_csv("fig_width_n.csv", ["n", "margin"],
          [(nn, f"{Z*10/math.sqrt(nn):.4f}") for nn in range(10, 401, 5)])
check("width curve", abs(Z*10/math.sqrt(97) - 1.99) < 0.01 and
      abs(Z*10/math.sqrt(385) - 1.00) < 0.01,
      "margin 1.99 at n=97 and 1.00 at n=385 (sigma=10)")

# --- t vs z density figure ---
xs = [i/50 for i in range(-200, 201)]
write_csv("fig_t_z.csv", ["x", "t15", "z"],
          [(x, f"{stats.t.pdf(x,15):.6f}", f"{stats.norm.pdf(x):.6f}") for x in xs])
for name, pdf in [("t15", lambda x: stats.t.pdf(x, 15)), ("z", stats.norm.pdf)]:
    integ = sum(pdf(x) for x in xs) * 0.02
    check(f"{name} density integral", abs(integ - 1) < 0.002,
          f"trapezoid-free sum over [-4,4] = {integ:.4f} (truncated tail allowed)")

# --- sleep data ---
sleep = [float(r["sleep_hours"]) for r in csv.DictReader(open(DATA/"sleep_synthetic.csv"))]
assert len(sleep) == 28
m, s = st.mean(sleep), st.stdev(sleep); se_s = s/math.sqrt(28)
close(m, 6.393, 5e-4, "sleep mean"); close(s, 1.021, 5e-4, "sleep sd")
close(se_s, 0.193, 5e-4, "sleep SE"); close(stats.t.ppf(0.975, 27), 2.052, 5e-4, "t27 crit")
close(m - stats.t.ppf(0.975, 27)*se_s, 6.00, 0.01, "sleep CI lo")
close(m + stats.t.ppf(0.975, 27)*se_s, 6.79, 0.01, "sleep CI hi")
close(m - Z*se_s, 6.01, 0.01, "sleep wrong-z lo"); close(m + Z*se_s, 6.77, 0.01, "sleep wrong-z hi")
close((m-min(sleep))/s, 1.95, 0.01, "sleep min z"); close((max(sleep)-m)/s, 1.77, 0.01, "sleep max z")
close(2*stats.t.cdf(1.959964, 27)-1, 0.940, 5e-4, "exact z-with-s coverage df27")
write_csv("fig_sleep_points.csv", ["x", "sleep"],
          [(i+1, v) for i, v in enumerate(sleep)])
check("sleep points", len(sleep) == 28 and min(sleep) == 4.4 and max(sleep) == 8.2,
      "28 plotted points match data/sleep_synthetic.csv, range 4.4-8.2")
# shipped R/Python outputs carry the same interval
for fn in ["sleep_ci-R.txt", "sleep_ci-python.txt"]:
    txt = (OUT/fn).read_text(); assert "5.997" in txt and "6.788" in txt, fn
check("sleep outputs", True, "outputs/sleep_ci-{R,python}.txt show (5.997, 6.789)")

# --- exercises + transfer ---
close(stats.t.ppf(0.975, 15), 2.131, 5e-4, "ex t15")
close(30 - stats.t.ppf(0.975, 15)*2, 25.74, 0.01, "ex mean lo")
close(30 + stats.t.ppf(0.975, 15)*2, 34.26, 0.01, "ex mean hi")
close(0.30 - Z*math.sqrt(0.3*0.7/150), 0.227, 5e-4, "ex sites lo")
close(0.30 + Z*math.sqrt(0.3*0.7/150), 0.373, 5e-4, "ex sites hi")
close(stats.norm.ppf(0.95)/Z, 0.84, 0.01, "90/95 width ratio")
close(1/math.sqrt(2), 0.71, 0.01, "doubling n width ratio")
close((1/math.sqrt(2))*(stats.norm.ppf(0.95)/Z), 0.60, 0.01, "combined width ratio")
wait = [float(r["wait_minutes"]) for r in csv.DictReader(open(DATA/"transfer_wait_synthetic.csv"))]
assert len(wait) == 24
mw, sw = st.mean(wait), st.stdev(wait)
close(mw, 5.675, 5e-4, "transfer mean"); close(sw, 1.361, 5e-4, "transfer sd")
close(stats.t.ppf(0.975, 23), 2.069, 5e-4, "t23 crit")
close(mw - stats.t.ppf(0.975, 23)*sw/math.sqrt(24), 5.10, 0.01, "transfer CI lo")
close(mw + stats.t.ppf(0.975, 23)*sw/math.sqrt(24), 6.25, 0.01, "transfer CI hi")
for fn in ["transfer_wait-R.txt", "transfer_wait-python.txt"]:
    txt = (OUT/fn).read_text(); assert "5.1004" in txt and "6.249" in txt, fn
check("transfer outputs", True, "both languages give (5.1004, 6.2496) minutes")

(DATA/"expected_values.txt").write_text("\n".join(log) + "\nALL CHECKS PASSED\n")
(OUT/"figure_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(log)); print("\n".join(checks)); print("ALL CHECKS PASSED")
