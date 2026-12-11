#!/usr/bin/env python3
"""Verify every number on Topic E2.7 slides (v1.4).

Main cohort preserved exactly: n=240, seed 17,
hours ~ N(6.5,2.8) clipped [0.5,14] rounded 0.1,
tutorial ~ Bernoulli(0.55), logit P(pass) = -2.3 + 0.30*hours + 0.90*tutorial.
Regeneration is asserted row-by-row against shipped data/pass_synthetic.csv.
Transfer cohort: n=200, seed 42, logit P(ontime) = -1.8 + 0.45*planning
+ 0.70*reminder (synthetic, observational reminder).
Resume-callback coefficients are quoted textbook values credited on the
deck's Credits slide; only transforms are recomputed here.
Writes figure CSVs + expected-values file beside itself.
"""
import math, pathlib, re
import numpy as np
from scipy import optimize, stats

HERE = pathlib.Path(__file__).parent
OUT = []
def log(s=""):
    OUT.append(str(s)); print(s)
def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)
def sig(e):
    return 1.0 / (1.0 + math.exp(-e))

def fit(X, y, offset=None, b_init=None):
    X = np.asarray(X, float); y = np.asarray(y, float)
    off = np.zeros(len(y)) if offset is None else np.asarray(offset, float)
    b = np.zeros(X.shape[1]) if b_init is None else np.array(b_init, float)
    for _ in range(100):
        mu = 1.0 / (1.0 + np.exp(-(off + X @ b)))
        W = mu * (1 - mu)
        step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - mu))
        b = b + step
        if np.max(np.abs(step)) < 1e-12:
            break
    mu = 1.0 / (1.0 + np.exp(-(off + X @ b)))
    W = mu * (1 - mu)
    cov = np.linalg.inv(X.T @ (X * W[:, None]))
    ll = float(np.sum(y * np.log(mu) + (1 - y) * np.log(1 - mu)))
    return b, np.sqrt(np.diag(cov)), cov, ll

def profile_ci(X, y, j, b, ll_max, se_j=0.3):
    crit = stats.chi2.ppf(0.95, 1)
    keep = [k for k in range(X.shape[1]) if k != j]
    def gap(v):
        _, _, _, ll = fit(X[:, keep], y, offset=v * X[:, j], b_init=b[keep])
        return 2 * (ll_max - ll) - crit
    lo = optimize.brentq(gap, b[j] - 4*se_j, b[j])
    hi = optimize.brentq(gap, b[j], b[j] + 4*se_j)
    return lo, hi

# ---------- main cohort: regenerate seed 17, assert shipped CSV ----------
rng = np.random.default_rng(17); n = 240
hours = np.clip(rng.normal(6.5, 2.8, n), 0.5, 14).round(1)
tut = rng.binomial(1, 0.55, n)
p_true = 1.0 / (1.0 + np.exp(-(-2.3 + 0.30 * hours + 0.90 * tut)))
y = rng.binomial(1, p_true)
back = np.loadtxt(HERE / "pass_synthetic.csv", delimiter=",", skiprows=1)
assert back.shape == (240, 3)
assert np.allclose(back[:, 0], hours) and (back[:, 1] == tut).all() and (back[:, 2] == y).all()
assert int(y.sum()) == 118 and int(tut.sum()) == 128
close(hours.mean(), 6.29, 0.01); close(hours.std(ddof=1), 2.78, 0.01)
assert (int((tut == 0).sum()), int(y[tut == 0].sum())) == (112, 46)
assert (int((tut == 1).sum()), int(y[tut == 1].sum())) == (128, 72)
log("main synthetic n=240 seed17 pass=118 (49.2%) tutorial=128 hours mean 6.29 sd 2.78")
log("pass rate no tutorial 46/112=41.1%, tutorial 72/128=56.3%; shipped CSV matches regeneration")

X = np.column_stack([np.ones(n), hours, tut])
b, se, cov, ll = fit(X, y)
for got, want in zip(b, (-2.417, 0.302, 0.893)): close(got, want, 0.001)
for got, want in zip(se, (0.457, 0.059, 0.289)): close(got, want, 0.001)
z = b / se
for got, want in zip(z, (-5.29, 5.15, 3.09)): close(got, want, 0.01)
close(2 * stats.norm.sf(abs(z[2])), 0.0020, 0.0002)
close(ll, -147.20, 0.01); close(-2 * ll + 6, 300.39, 0.01)
log(f"fit b=({b[0]:.3f},{b[1]:.3f},{b[2]:.3f}) se=({se[0]:.3f},{se[1]:.3f},{se[2]:.3f}) "
    f"z=({z[0]:.2f},{z[1]:.2f},{z[2]:.2f}) p_tut=0.0020 logLik={ll:.2f} AIC={-2*ll+6:.2f}")
log("truth (-2.3,0.30,0.90) recovered approximately")

# ORs: Wald and profile-likelihood, both named on slides
wald_want = {1: (1.35, 1.21, 1.52), 2: (2.44, 1.39, 4.31)}
prof_want = {1: (1.35, 1.21, 1.53), 2: (2.44, 1.40, 4.35)}
or_rows = {}
for j, name in ((1, "hours"), (2, "tutorial")):
    orr = math.exp(b[j])
    wlo, whi = math.exp(b[j] - 1.96 * se[j]), math.exp(b[j] + 1.96 * se[j])
    plo, phi = [math.exp(v) for v in profile_ci(X, y, j, b, ll, se[j])]
    for got, want in zip((orr, wlo, whi), wald_want[j]): close(got, want, 0.01)
    for got, want in zip((orr, plo, phi), prof_want[j]): close(got, want, 0.01)
    or_rows[j] = (orr, wlo, whi, plo, phi)
    log(f"OR {name}={orr:.2f} Wald 95% CI ({wlo:.2f},{whi:.2f}) "
        f"profile-likelihood 95% CI ({plo:.2f},{phi:.2f})")
close(math.exp(5 * b[1]), 4.54, 0.02)
log(f"OR 5 extra hours = {math.exp(5*b[1]):.2f}")

pred_want = {(2,0):0.140,(2,1):0.285,(6,0):0.354,(6,1):0.572,(10,0):0.647,(10,1):0.818}
for (h,t), want in pred_want.items():
    got = sig(b[0] + b[1]*h + b[2]*t); close(got, want, 0.001)
    log(f"pred hours={h} tutorial={t}: eta={b[0]+b[1]*h+b[2]*t:.3f} p={got:.3f}")
for t, lo_w, hi_w in ((0,0.265,0.454),(1,0.479,0.660)):
    x = np.array([1.0,6.0,float(t)])
    eta, s_eta = float(x @ b), math.sqrt(float(x @ cov @ x))
    lo, hi = sig(eta-1.96*s_eta), sig(eta+1.96*s_eta)
    close(lo, lo_w, 0.001); close(hi, hi_w, 0.001)
    log(f"Wald-on-eta 95% CI p hours=6 tutorial={t}: ({lo:.3f},{hi:.3f}) eta={eta:.3f} se(eta)={s_eta:.3f}")
for h, rr_w in ((2,2.03),(6,1.62),(10,1.26)):
    rr = sig(b[0]+b[1]*h+b[2]) / sig(b[0]+b[1]*h); close(rr, rr_w, 0.01)
    log(f"tutorial risk ratio hours={h}: {rr:.2f} (OR stays 2.44)")

# ---------- resume-callback quoted coefficients: transforms only ----------
close(sig(-2.4998), 0.076, 0.001); close(sig(-2.4998+0.8668), 0.163, 0.001)
close(math.exp(0.8668), 2.38, 0.01); close(sig(-1.6330)/sig(-2.4998), 2.15, 0.01)
close(math.exp(0.4429), 1.56, 0.01)
close(sig(-2.3955), 0.0835, 0.0005); close(sig(-2.3955-0.4429), 0.0553, 0.0005)
close(1/sig(-2.3955), 12.0, 0.1); close(1/sig(-2.3955-0.4429), 18.1, 0.1)
log("resume honours: p=0.076/0.163 OR=2.38 RR=2.15; name profile p=0.0835/0.0553, OR=1.56, ~12 vs ~18 applications")

# ---------- exercises: new numbers, separate from worked examples ----------
eta_ex = -1.90 + 0.25*4 + 0.70; close(eta_ex, -0.20, 1e-9); close(sig(eta_ex), 0.450, 0.001)
p2, p3 = sig(-1.90+0.25*2), sig(-1.90+0.25*3)
p9, p10 = sig(-1.90+0.25*9), sig(-1.90+0.25*10)
log(f"ex1 eta=-0.20 p={sig(eta_ex):.3f}; ex2 gains {100*(p3-p2):.1f}pp (2->3h, {p2:.3f}->{p3:.3f}) "
    f"and {100*(p10-p9):.1f}pp (9->10h, {p9:.3f}->{p10:.3f}), not 25pp")
close(math.exp(0.45), 1.57, 0.01); log("ex3 MTR OR=exp(0.45)=1.57")
close(math.exp(3*0.40), 3.32, 0.01)
lo4, hi4 = math.exp(1.20-1.96*0.30), math.exp(1.20+1.96*0.30)
close(lo4, 1.84, 0.01); close(hi4, 5.98, 0.01)
log(f"ex4 OR 3 units b=0.40 se=0.10: {math.exp(1.2):.2f}, Wald 95% CI ({lo4:.2f},{hi4:.2f})")

# ---------- transfer cohort (seed 42) ----------
rng2 = np.random.default_rng(42); m = 200
planning = np.clip(rng2.normal(3.0, 1.5, m), 0.0, 8.0).round(1)
reminder = rng2.binomial(1, 0.5, m)
pt = 1.0/(1.0+np.exp(-(-1.8 + 0.45*planning + 0.70*reminder)))
ontime = rng2.binomial(1, pt)
(HERE/"transfer_ontime_synthetic.csv").write_text(
    "planning,reminder,ontime\n" + "\n".join(
        f"{a:.1f},{r},{o}" for a,r,o in zip(planning,reminder,ontime)) + "\n")
Xt = np.column_stack([np.ones(m), planning, reminder])
bt, set_, covt, llt = fit(Xt, ontime)
log(f"transfer n=200 seed42 ontime={int(ontime.sum())} reminder={int(reminder.sum())} "
    f"planning mean {planning.mean():.2f} sd {planning.std(ddof=1):.2f}")
log(f"transfer fit b=({bt[0]:.3f},{bt[1]:.3f},{bt[2]:.3f}) se=({set_[0]:.3f},{set_[1]:.3f},{set_[2]:.3f}) "
    f"AIC={-2*llt+6:.2f}")
for j, name in ((1,"planning"),(2,"reminder")):
    orr = math.exp(bt[j]); wlo, whi = math.exp(bt[j]-1.96*set_[j]), math.exp(bt[j]+1.96*set_[j])
    plo, phi = [math.exp(v) for v in profile_ci(Xt, ontime, j, bt, llt, set_[j])]
    log(f"transfer OR {name}={orr:.2f} Wald 95% CI ({wlo:.2f},{whi:.2f}) profile 95% CI ({plo:.2f},{phi:.2f})")
for pl in (1,3,5):
    log(f"transfer pred planning={pl}: no reminder p={sig(bt[0]+bt[1]*pl):.3f}, "
        f"reminder p={sig(bt[0]+bt[1]*pl+bt[2]):.3f}")

# ---------- figure CSVs (plotted via addplot table) ----------
eta_grid = np.linspace(-5, 5, 201)
(HERE/"fig_sigmoid.csv").write_text("eta p line\n" + "\n".join(
    f"{e:.3f} {sig(e):.6f} {0.5+0.15*e:.4f}" for e in eta_grid) + "\n")
(HERE/"fig_resume_points.csv").write_text(
    "eta p\n-2.4998 %.6f\n-1.6330 %.6f\n0 0.5\n" % (sig(-2.4998), sig(-1.6330)))
h_grid = np.linspace(0, 14, 141)
(HERE/"fig_fitted.csv").write_text("hours p_no p_tut\n" + "\n".join(
    f"{h:.2f} {sig(b[0]+b[1]*h):.6f} {sig(b[0]+b[1]*h+b[2]):.6f}" for h in h_grid) + "\n")
# OR interval figure: y=4 tut Wald, 3 tut profile, 2 hours Wald, 1 hours profile
def or_csv(fname, idx_lo, idx_hi):
    rows = []
    for j, yy in ((2,4),(1,2)) if idx_lo==1 else ((2,3),(1,1)):
        orr = or_rows[j][0]; lo, hi = or_rows[j][idx_lo], or_rows[j][idx_hi]
        rows.append(f"{orr:.4f} {yy} {hi-orr:.4f} {orr-lo:.4f}")
    (HERE/fname).write_text("or y errplus errminus\n" + "\n".join(rows) + "\n")
or_csv("fig_or_wald.csv", 1, 2); or_csv("fig_or_profile.csv", 3, 4)

# figure checks
sig_vals = np.array([sig(e) for e in eta_grid])
assert np.all((sig_vals > 0) & (sig_vals < 1)) and np.all(np.diff(sig_vals) > 0)
close(sig(0), 0.5, 1e-12)
fitted = np.loadtxt(HERE/"fig_fitted.csv", skiprows=1)
assert np.allclose(fitted[:,1], [sig(b[0]+b[1]*h) for h in fitted[:,0]], atol=1e-6)
assert np.allclose(fitted[:,2], [sig(b[0]+b[1]*h+b[2]) for h in fitted[:,0]], atol=1e-6)
assert np.all(fitted[:,2] > fitted[:,1])
for f in ("fig_or_wald.csv","fig_or_profile.csv"):
    arr = np.loadtxt(HERE/f, skiprows=1)
    assert np.all(arr[:,0]-arr[:,3] > 0) and np.all(arr[:,2] > 0)
log("figure checks PASS: sigmoid in (0,1) strictly increasing, sig(0)=0.5; "
    "fitted curves match formula, tutorial curve above; OR error bars positive, lower bounds >0")
log("no bar chart in deck, so bar-shift check is not applicable")

content = HERE.parent / "content.tex"
if content.exists():
    heights = [float(v) for v in re.findall(r"height=([0-9.]+)cm", content.read_text())]
    assert heights and min(heights) >= 4.5, heights
    log(f"figure height guard PASS: heights {heights} cm, all >= 4.5")

(HERE/"E2_7_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
log("wrote E2_7_v14_expected_values.txt")
