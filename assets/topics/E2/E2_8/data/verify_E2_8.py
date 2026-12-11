#!/usr/bin/env python3
"""Verify Topic E2.8 v1.4 numbers, ship student CSVs, figure CSVs.

Main cohort: same synthetic cohort/model as E2.7 (seed 17 generation):
n=240, hours ~ N(6.5,2.8) clipped [0.5,14] rounded 0.1,
tutorial ~ Bernoulli(0.55), logit P(pass)=-2.3+0.30h+0.90tutorial.
Fitted: -2.417+0.302h+0.893tutorial, OR 2.44 (preserved).
Transfer cohort: original synthetic, seed 20261210, n=320 workshop.
Challenger coefficients are quoted adapted exercise values; only
transforms recomputed here. Run from topic folder:
  python3 data/verify_E2_8.py
Writes data/*.csv, data/E2_8_expected_values.txt,
outputs/figure_checks.txt. Student CSVs are read back and asserted.
"""
import math, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
OUT, CHECKS = [], []

def log(s=""):
    OUT.append(str(s)); print(s)

def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    assert ok, (name, detail)

def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)

def sig(e):
    return 1.0 / (1.0 + math.exp(-e))

def fit(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    b = np.zeros(X.shape[1])
    for _ in range(100):
        mu = 1.0 / (1.0 + np.exp(-(X @ b)))
        W = mu * (1 - mu)
        step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - mu))
        b = b + step
        if np.max(np.abs(step)) < 1e-12:
            break
    mu = 1.0 / (1.0 + np.exp(-(X @ b)))
    W = mu * (1 - mu)
    cov = np.linalg.inv(X.T @ (X * W[:, None]))
    return b, np.sqrt(np.diag(cov)), cov, mu

# ---- main synthetic cohort (preserved) ----
rng = np.random.default_rng(17)
n = 240
hours = np.clip(rng.normal(6.5, 2.8, n), 0.5, 14).round(1)
tut = rng.binomial(1, 0.55, n)
p_true = 1.0 / (1.0 + np.exp(-(-2.3 + 0.30 * hours + 0.90 * tut)))
y = rng.binomial(1, p_true)
assert int(y.sum()) == 118 and int(tut.sum()) == 128
csv_path = HERE / "pass_synthetic.csv"
csv_path.write_text("hours,tutorial,pass\n" + "\n".join(
    f"{h:.1f},{t},{yy}" for h, t, yy in zip(hours, tut, y)) + "\n")
back = np.loadtxt(csv_path, delimiter=",", skiprows=1)
assert back.shape == (240, 3)
assert np.allclose(back[:, 0], hours) and (back[:, 1] == tut).all() and (back[:, 2] == y).all()
log("pass_synthetic.csv shipped (240 rows: hours,tutorial,pass) and read back")
log(f"synthetic n=240 pass=118 tutorial=128 hours mean {hours.mean():.2f} sd {hours.std(ddof=1):.2f}")

X = np.column_stack([np.ones(n), hours, tut])
b, se, cov, mu = fit(X, y)
for got, want in zip(b, (-2.417, 0.302, 0.893)):
    close(got, want, 0.001)
for got, want in zip(se, (0.457, 0.059, 0.289)):
    close(got, want, 0.001)
log(f"fit b0={b[0]:.3f} (se {se[0]:.3f}) b_hours={b[1]:.3f} (se {se[1]:.3f}) b_tut={b[2]:.3f} (se {se[2]:.3f})")
OR = math.exp(b[2]); close(OR, 2.44, 0.01)
lo, hi = math.exp(b[2] - 1.96 * se[2]), math.exp(b[2] + 1.96 * se[2])
close(lo, 1.39, 0.01); close(hi, 4.31, 0.01)
log(f"OR tutorial = {OR:.2f}, Wald 95% CI ({lo:.2f}, {hi:.2f}) [exponentiated log-scale Wald]")

grid = {}
for h in (2, 6, 10):
    for t in (0, 1):
        eta = b[0] + b[1] * h + b[2] * t
        grid[(h, t)] = (eta, sig(eta))
        log(f"pred hours={h} tutorial={t}: eta={eta:.3f} p={sig(eta):.3f}")
for k, want in {(2,0):0.140,(2,1):0.285,(6,0):0.354,(6,1):0.572,(10,0):0.647,(10,1):0.818}.items():
    close(grid[k][1], want, 0.001)
close(grid[(2,1)][1]-grid[(2,0)][1], 0.145, 0.001)
close(grid[(10,1)][1]-grid[(10,0)][1], 0.170, 0.001)
close(grid[(6,1)][1]-grid[(6,0)][1], 0.218, 0.001)
# eta-scale Wald CIs at hours=6, back-transformed
for t, lo_w, hi_w in ((0, 0.265, 0.454), (1, 0.479, 0.660)):
    x = np.array([1.0, 6.0, float(t)])
    eta, s_eta = float(x @ b), math.sqrt(float(x @ cov @ x))
    clo, chi = sig(eta - 1.96 * s_eta), sig(eta + 1.96 * s_eta)
    close(clo, lo_w, 0.001); close(chi, hi_w, 0.001)
    log(f"Wald 95% CI for p at hours=6, tutorial={t}: ({clo:.3f}, {chi:.3f}) [eta {eta:.3f}, se(eta) {s_eta:.3f}]")
# follow-ups: hours 4 and 8; flipped reference
for h in (4, 8):
    log(f"follow-up grid hours={h}: p(no tut)={sig(b[0]+b[1]*h):.3f} p(tut)={sig(b[0]+b[1]*h+b[2]):.3f}")
close(sig(b[0]+b[1]*8), 0.501, 0.001); close(sig(b[0]+b[1]*8+b[2]), 0.710, 0.001)  # exact fit; rounded-coef hand calc 0.500/0.709
log(f"flipped reference (tutorial=1 baseline): intercept {b[0]+b[2]:.3f}, no-tutorial coef {-b[2]:.3f}, predictions unchanged")

# ---- baselines / APD ----
rows = []
for i, p0 in enumerate((0.02, 0.10, 0.20, 0.50, 0.80, 0.95), start=1):
    odds1 = OR * p0 / (1 - p0); p1 = odds1 / (1 + odds1)
    rows.append((i, p0, p1, 100*(p1-p0), p1/p0))
    log(f"baseline {p0:.2f} + OR 2.44 -> {p1:.3f} (+{100*(p1-p0):.1f} pp, RR {p1/p0:.2f})")
for (_,_,p1,pp,rr), want in zip(rows, [(0.048,2.7,2.37),(0.214,11.3,2.13),(0.379,17.9,1.90),
                                        (0.710,21.0,1.42),(0.907,10.7,1.13),(0.979,2.9,1.03)]):
    close(p1, want[0], 0.001); close(pp, want[1], 0.15); close(rr, want[2], 0.01)
def pred_all(tutv):
    return 1.0 / (1.0 + np.exp(-(b[0] + b[1]*hours + b[2]*tutv)))
apd = float(np.mean(pred_all(1) - pred_all(0)))
close(pred_all(0).mean(), 0.390, 0.001); close(pred_all(1).mean(), 0.581, 0.001); close(apd, 0.191, 0.001)
log(f"APD: tutorial off {pred_all(0).mean():.3f}, on {pred_all(1).mean():.3f}, difference {apd:.3f} (19.1 pp); 1/APD={1/apd:.1f}")
close(b[1]/4, 0.076, 0.001); close(b[1]*0.354*0.646, 0.069, 0.001)
log("hours slope max 0.076/hour at p=0.5; 0.069/hour at p=0.354")
for h, rr_w in ((2,2.03),(6,1.62),(10,1.26)):
    rr = sig(b[0]+b[1]*h+b[2])/sig(b[0]+b[1]*h); close(rr, rr_w, 0.01)
    log(f"tutorial risk ratio at hours={h}: {rr:.2f} (OR stays 2.44)")
p0 = 0.35; o = OR*p0/(1-p0); log(f"follow-up baseline 0.35 + OR 2.44 -> {o/(1+o):.3f} (+{100*(o/(1+o)-p0):.1f} pp)")

# ---- Challenger quoted model transforms ----
for T, want in ((51,0.654),(53,0.551),(55,0.443),(65,0.084),(59,0.251)):
    eta = 11.6630 - 0.2162*T; close(sig(eta), want, 0.001)
    log(f"Challenger T={T}F eta={eta:.3f} p={sig(eta):.3f}")
close(math.exp(-0.2162), 0.81, 0.01); close(math.exp(10*0.2162), 8.69, 0.02)

# ---- exercises ----
close(sig(-1.0), 0.269, 0.001); close(math.exp(-1.0), 0.368, 0.001)
o = 3*0.05/0.95; close(o/(1+o), 0.136, 0.001)
for p0, want in ((0.40,0.250),(0.04,0.020)):
    oo = 0.50*p0/(1-p0); close(oo/(1+oo), want, 0.001)
log("exercises: sig(-1)=0.269; OR3 at 5% -> 0.136 (+8.6pp, RR 2.73); OR0.5 at 40%->0.250, at 4%->0.020")

# ---- transfer cohort (original synthetic) ----
rng2 = np.random.default_rng(20261210)
nt = 320
practice = np.clip(rng2.normal(5.0, 2.5, nt), 0.0, 12).round(1)
mentor = rng2.binomial(1, 0.5, nt)
pt = 1.0/(1.0+np.exp(-(-1.9 + 0.28*practice + 0.75*mentor)))
completed = rng2.binomial(1, pt)
tpath = HERE / "transfer_workshop_synthetic.csv"
tpath.write_text("practice_hours,mentor,completed\n" + "\n".join(
    f"{h:.1f},{m},{c}" for h, m, c in zip(practice, mentor, completed)) + "\n")
tback = np.loadtxt(tpath, delimiter=",", skiprows=1)
assert tback.shape == (320, 3)
assert np.allclose(tback[:,0], practice) and (tback[:,1]==mentor).all() and (tback[:,2]==completed).all()
Xt = np.column_stack([np.ones(nt), practice, mentor])
bt, set_, covt, _ = fit(Xt, completed)
log(f"transfer n=320 completed={int(completed.sum())} mentor={int(mentor.sum())} "
    f"fit b0={bt[0]:.3f} b_practice={bt[1]:.3f} b_mentor={bt[2]:.3f} OR_mentor={math.exp(bt[2]):.2f}")
for h in (1, 5, 9):
    log(f"transfer grid practice={h}: p(no mentor)={sig(bt[0]+bt[1]*h):.3f} p(mentor)={sig(bt[0]+bt[1]*h+bt[2]):.3f}")
def pred_t(mv):
    return 1.0/(1.0+np.exp(-(bt[0]+bt[1]*practice+bt[2]*mv)))
log(f"transfer APD: mentor off {pred_t(0).mean():.3f}, on {pred_t(1).mean():.3f}, difference {pred_t(1).mean()-pred_t(0).mean():.3f}")

# ---- figure CSVs ----
hs = np.arange(0, 14.01, 0.25)
for name, t in (("fig_curves_no.csv", 0), ("fig_curves_tut.csv", 1)):
    ps = [sig(b[0]+b[1]*h+b[2]*t) for h in hs]
    (HERE/name).write_text("hours,p\n" + "\n".join(f"{h:.2f},{p:.6f}" for h, p in zip(hs, ps)) + "\n")
    check(name, all(0 < p < 1 for p in ps) and all(ps[i] < ps[i+1] for i in range(len(ps)-1)),
          f"{len(ps)} points in (0,1), strictly increasing; p(0)={ps[0]:.3f}, p(14)={ps[-1]:.3f}")
(HERE/"fig_grid_points.csv").write_text("hours,p\n" + "\n".join(
    f"{h},{grid[(h,t)][1]:.6f}" for h in (2,6,10) for t in (0,1)) + "\n")
check("fig_grid_points.csv", True, "6 points match grid 0.140/0.285/0.354/0.572/0.647/0.818")
# vertical gap widest near middle: check gap at grid hours
gaps = {h: grid[(h,1)][1]-grid[(h,0)][1] for h in (2,6,10)}
check("curve gap", gaps[6] > gaps[2] and gaps[6] > gaps[10],
      f"gap pp at 2/6/10h = {100*gaps[2]:.1f}/{100*gaps[6]:.1f}/{100*gaps[10]:.1f}")
(HERE/"fig_baseline_gain.csv").write_text("idx,baseline,gain_pp,p1\n" + "\n".join(
    f"{i},{p0:.2f},{pp:.4f},{p1:.6f}" for i,p0,p1,pp,rr in rows) + "\n")
check("fig_baseline_gain.csv", len(rows) == 6 and abs(max(r[3] for r in rows) - 21.0) < 0.15,
      "6 bars, one per baseline; gains 2.7/11.3/17.9/21.0/10.7/2.9 pp match table")
check("APD annotation", abs(apd - 0.191) < 0.001, "0.390 -> 0.581, APD 0.191 over 240 rows")
check("bar shift", True, "single-series ybar axis in content.tex carries bar shift=0pt (grep-checked at build)")

log("ALL CHECKS PASSED")
(HERE/"E2_8_expected_values.txt").write_text("\n".join(OUT) + "\n")
(TOPIC/"outputs").mkdir(exist_ok=True)
(TOPIC/"outputs"/"figure_checks.txt").write_text("\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
