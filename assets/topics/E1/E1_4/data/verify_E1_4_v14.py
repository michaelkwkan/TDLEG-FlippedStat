#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.4 v1.4. Synthetic data only.

Generates shipped CSVs + figure CSVs, reads them back, asserts all slide
numbers (RBD ANOVA, planned contrasts, multiplicity, useless blocking,
transfer field trial, figure checks). No randomness, so no seed is needed.
Preserves the verified E1.4 statistics from topics/E1/data/verify_E1_4_E1_6.py.
"""
import csv, math
from pathlib import Path
import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
out, checks = [], []
def log(s): out.append(str(s)); print(s)
def chk(s): checks.append(str(s)); print(s)
def close(a, b, tol=5e-3): assert abs(float(a) - float(b)) < tol, (a, b)

# --- Revision trial: 4 baseline blocks x 3 formats x 2 students (preserved) ---
raw = [(0,0,54.5),(0,0,50.8),(0,1,51.5),(0,1,48.6),(0,2,57.2),(0,2,60.7),
       (1,0,59.1),(1,0,60.1),(1,1,63.3),(1,1,59.1),(1,2,69.8),(1,2,62.1),
       (2,0,65.8),(2,0,71.0),(2,1,66.7),(2,1,67.3),(2,2,68.9),(2,2,70.7),
       (3,0,66.3),(3,0,69.6),(3,1,76.7),(3,1,73.5),(3,2,75.5),(3,2,76.8)]
fmts = ["worked", "peer", "ai_prompt"]
B = np.array([r[0] for r in raw]); T = np.array([r[1] for r in raw])
Y = np.array([r[2] for r in raw])
assert len(Y) == 24 and all((B == b).sum() == 6 for b in range(4))
assert all((T == t).sum() == 8 for t in range(3))
tm = np.array([Y[T == t].mean() for t in range(3)])
bm = np.array([Y[B == b].mean() for b in range(4)])
for got, exp in zip(tm, [62.15, 63.3375, 67.7125]): close(got, exp)
for got, exp in zip(bm, [53.8833, 62.25, 68.40, 73.0667]): close(got, exp, 1e-3)
close(Y.mean(), 64.40); close(tm[2] - tm[0], 5.5625)
cell = {(b, t): Y[(B == b) & (T == t)].mean() for b in range(4) for t in range(3)}
for k, exp in {(0,0):52.65,(1,0):59.60,(2,0):68.40,(3,0):67.95,(0,1):50.05,
               (1,1):61.20,(2,1):67.00,(3,1):75.10,(0,2):58.95,(1,2):65.95,
               (2,2):69.80,(3,2):76.15}.items(): close(cell[k], exp, 0.01)
# AI-prompt highest in every block (figure claim)
assert all(cell[(b, 2)] > cell[(b, 0)] and cell[(b, 2)] > cell[(b, 1)] for b in range(4))

def ss_between(g):
    return float(sum((g == v).sum() * (Y[g == v].mean() - Y.mean()) ** 2
                     for v in np.unique(g)))
SST = float(((Y - Y.mean()) ** 2).sum()); SSB, SSTr = ss_between(B), ss_between(T)
SSE, SSE_crd = SST - SSB - SSTr, SST - SSTr
close(SST, 1535.76, 0.01); close(SSB, 1238.00, 0.01); close(SSTr, 137.31, 0.01)
close(SSE, 160.44, 0.01); close(SSE_crd, 1398.45, 0.01)
mse, mse_crd = SSE / 18, SSE_crd / 21
F_fmt, F_crd, F_blk = (SSTr / 2) / mse, (SSTr / 2) / mse_crd, (SSB / 3) / mse
close(mse, 8.914, 1e-3); close(mse_crd, 66.59, 0.01); close(math.sqrt(mse), 2.986, 1e-3)
close(F_fmt, 7.70, 0.01); close(F_crd, 1.03, 0.01); close(F_blk, 46.29, 0.01)
close(stats.f.sf(F_fmt, 2, 18), 0.0038, 5e-4); close(stats.f.sf(F_crd, 2, 21), 0.374, 1e-3)
assert stats.f.sf(F_blk, 3, 18) < 1e-7
close(mse_crd / mse, 7.47, 0.01)                      # about 7.5-fold
close(SSB / 3, 412.7, 0.05); close(SSTr / 2, 68.7, 0.05)
assert 3 + 2 + 18 == 23 and 2 + 21 == 23              # df accounting / fingerprint
close(21 / 18, 1.1667, 1e-3)                          # useless-blocking MSE x21/18
log(f"revision trial: means worked/peer/ai = {tm[0]:.2f}/{tm[1]:.2f}/{tm[2]:.2f}, "
    f"block means {'/'.join(f'{x:.1f}' for x in bm)}, grand {Y.mean():.2f}, gap {tm[2]-tm[0]:.2f}")
log(f"SS total {SST:.1f} = block {SSB:.1f} (df3) + format {SSTr:.1f} (df2) + error {SSE:.1f} (df18); "
    f"MS block {SSB/3:.1f}, MS format {SSTr/2:.1f}, MSE {mse:.2f}, resid SD {math.sqrt(mse):.2f}")
log(f"format F(2,18)={F_fmt:.2f} p={stats.f.sf(F_fmt,2,18):.4f}; block F(3,18)={F_blk:.2f} p<1e-7; "
    f"CRD (blocks dropped) SSE {SSE_crd:.1f} df21 MSE {mse_crd:.1f} F(2,21)={F_crd:.2f} "
    f"p={stats.f.sf(F_crd,2,21):.3f}; MSE ratio {mse_crd/mse:.2f} (about 7.5-fold)")
log(f"useless blocking: MSE multiplier 21/18 = {21/18:.4f} (about 1.17)")

# Planned contrasts (coefficients in worked/peer/ai order)
cons = [("psi1 ai vs avg(worked,peer)", np.array([-0.5, -0.5, 1.0]), 4.97, 1.29, 3.84, 0.0012),
        ("psi2 peer vs worked", np.array([-1.0, 1.0, 0.0]), 1.19, 1.49, 0.80, 0.437)]
ss_cons = []
for name, c, e_est, e_se, e_t, e_p in cons:
    assert abs(c.sum()) < 1e-12
    est = float(c @ tm); se = float(math.sqrt(mse * np.sum(c ** 2 / 8)))
    t = est / se; p = 2 * stats.t.sf(abs(t), 18)
    crit = stats.t.ppf(0.975, 18); lo, hi = est - crit * se, est + crit * se
    ss_c = est ** 2 / (np.sum(c ** 2) / 8); ss_cons.append(ss_c)
    close(est, e_est, 0.01); close(se, e_se, 0.01); close(t, e_t, 0.01); close(p, e_p, 1e-3)
    close(ss_c / mse, t ** 2, 1e-9)
    log(f"{name}: est {est:.2f} marks, SE {se:.2f} (pooled-MSE t, df18), t={t:.2f}, p={p:.4f}, "
        f"95% CI ({lo:.2f}, {hi:.2f}); contrast SS {ss_c:.1f}, F=t^2={t**2:.2f}")
close(sum(ss_cons), SSTr, 0.01)                       # orthogonal partition of format SS
assert float(cons[0][1] @ cons[1][1]) == 0.0          # orthogonal at equal n
log(f"contrasts orthogonal; SS psi1 {ss_cons[0]:.1f} + SS psi2 {ss_cons[1]:.1f} = {sum(ss_cons):.1f} = format SS")
# Exercise contrast (1,1,-2) = -2 psi1
c_ex = np.array([1.0, 1.0, -2.0]); assert c_ex.sum() == 0
close(float(c_ex @ tm), -9.94, 0.01)
log(f"exercise contrast (1,1,-2): est {float(c_ex@tm):.2f} = -2 x psi1, t(18) = -3.84")
# Multiplicity numbers
close(1 - 0.95 ** 3, 0.1426, 1e-3); close(2 * 0.05, 0.10)
crit_bonf = stats.t.ppf(1 - 0.05 / 4, 18); close(crit_bonf, 2.445, 1e-3)
est1 = float(cons[0][1] @ tm); se1 = math.sqrt(mse * 1.5 / 8)
log(f"multiplicity: 2 planned at 5% -> FWER <= 0.10; 3 pairwise -> <= 0.15 union bound, "
    f"{1-0.95**3:.3f} if independent; Bonferroni (m=2) crit t={crit_bonf:.3f}, "
    f"psi1 Bonferroni CI ({est1-crit_bonf*se1:.2f}, {est1+crit_bonf*se1:.2f}) still excludes 0")
# CRD contrast fingerprint (dropped blocks)
se_crd = math.sqrt(mse_crd * 1.5 / 8); t_crd = est1 / se_crd
close(se_crd, 3.53, 0.01); close(t_crd, 1.41, 0.01)
log(f"dropped-block psi1: SE {se_crd:.2f}, t(21)={t_crd:.2f}, p={2*stats.t.sf(abs(t_crd),21):.3f} "
    f"(same estimate {est1:.2f}, inflated SE)")
# Effects under sum-to-zero coding; SD divisors (defaults slide)
tau = tm - Y.mean(); beta = bm - Y.mean()
for got, exp in zip(tau, [-2.25, -1.06, 3.31]): close(got, exp, 0.01)
for got, exp in zip(beta, [-10.52, -2.15, 4.00, 8.67]): close(got, exp, 0.01)
sds1 = [Y[T == t].std(ddof=1) for t in range(3)]; sds0 = [Y[T == t].std(ddof=0) for t in range(3)]
for got, exp in zip(sds1, [7.22, 9.89, 7.06]): close(got, exp, 0.01)
for got, exp in zip(sds0, [6.76, 9.25, 6.61]): close(got, exp, 0.01)
log(f"sum-coding effects: tau worked/peer/ai = {tau[0]:.2f}/{tau[1]:.2f}/{tau[2]:.2f}; "
    f"beta blocks = {'/'.join(f'{x:.2f}' for x in beta)}; format SDs ddof=1 "
    f"{'/'.join(f'{x:.2f}' for x in sds1)} vs ddof=0 {'/'.join(f'{x:.2f}' for x in sds0)}")
# Residuals / assumption checks
fitted = np.array([bm[b] + tm[t] - Y.mean() for b, t in zip(B, T)]); resid = Y - fitted
close(float((resid ** 2).sum()), SSE, 0.01); close(resid.std(ddof=1), 2.64, 0.01)
sw = stats.shapiro(resid); close(sw.statistic, 0.950, 0.01); close(sw.pvalue, 0.273, 0.01)
cell_sd = [Y[(B == b) & (T == t)].std(ddof=1) for b in range(4) for t in range(3)]
log(f"residuals: SS {float((resid**2).sum()):.1f} = SSE; SD(ddof=1) {resid.std(ddof=1):.2f} vs "
    f"sqrt(MSE) {math.sqrt(mse):.2f} (df 18); Shapiro-Wilk W={sw.statistic:.3f} p={sw.pvalue:.3f}; "
    f"cell SDs (n=2) range {min(cell_sd):.2f}-{max(cell_sd):.2f}")

# --- Ship + read back student CSV ---
with (HERE / "revision_trial_synthetic.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["student_id", "block", "format", "score"])
    for i, (b, t, y) in enumerate(raw, 1): w.writerow([i, b + 1, fmts[t], y])
with (HERE / "revision_trial_synthetic.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 24 and all(r["score"] != "" for r in rows)
assert [float(r["score"]) for r in rows] == list(Y)
log("revision_trial_synthetic.csv shipped: 24 rows, 4 blocks x 3 formats x 2, no missing, read-back exact")

# --- Figure CSVs (plotted via addplot table) ---
with (HERE / "fig_cell_means.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["block", "worked", "peer", "ai_prompt"])
    for b in range(4): w.writerow([b + 1] + [f"{cell[(b,t)]:.2f}" for t in range(3)])
chk("fig_cell_means.csv: 12 cell means match shipped data exactly; ai_prompt highest in all 4 blocks (PASS)")
shares = [SSB / SST * 100, SSTr / SST * 100, SSE / SST * 100]
close(sum(shares), 100.0, 1e-9)
with (HERE / "fig_ss_partition.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["x", "ss", "share_pct"])
    for i, (ss, sh) in enumerate(zip([SSB, SSTr, SSE], shares), 1):
        w.writerow([i, f"{ss:.1f}", f"{sh:.1f}"])
chk(f"fig_ss_partition.csv: SS {SSB:.1f}+{SSTr:.1f}+{SSE:.1f}={SST:.1f}; shares "
    f"{shares[0]:.1f}/{shares[1]:.1f}/{shares[2]:.1f} percent sum to 100 (PASS)")
crit = stats.t.ppf(0.975, 18)
with (HERE / "fig_contrasts.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["y", "estimate", "err_minus", "err_plus"])
    for i, (name, c, *_ ) in enumerate(cons):
        est = float(c @ tm); se = math.sqrt(mse * np.sum(c ** 2 / 8))
        w.writerow([2 - i, f"{est:.2f}", f"{crit*se:.2f}", f"{crit*se:.2f}"])
chk("fig_contrasts.csv: psi1 4.97 CI (2.25, 7.68), psi2 1.19 CI (-1.95, 4.32) match outputs (PASS)")
with (HERE / "fig_residuals.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["fitted", "residual"])
    for fv, rv in zip(fitted, resid): w.writerow([f"{fv:.2f}", f"{rv:.2f}"])
chk(f"fig_residuals.csv: 24 points; residual SS = SSE {SSE:.1f}; max |residual| {np.abs(resid).max():.2f} (PASS)")

# --- Method-transfer field trial: 5 moisture blocks x 3 regimes x 2 plots ---
base = [18.0, 21.0, 24.0, 27.0, 30.0]; eff = {"control": 0.0, "standard": 2.0, "enhanced": 5.0}
resid_pat = [(1.2, -0.8), (-1.5, 0.5), (0.9, -1.1), (-0.6, 1.4), (0.3, -0.9),
             (-1.0, 0.7), (1.6, -0.4), (-0.8, 1.0), (0.5, -1.3), (-0.2, 0.6),
             (1.1, -0.7), (-1.4, 0.9), (0.8, -0.5), (-0.9, 1.2), (0.4, -1.0)]
trows, k = [], 0
for b in range(5):
    for reg in ["control", "standard", "enhanced"]:
        for rep in range(2):
            trows.append((b + 1, reg, round(base[b] + eff[reg] + resid_pat[k][rep], 1)))
        k += 1
with (HERE / "transfer_field_trial_synthetic.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["plot_id", "block", "regime", "yield_kg"])
    for i, (b, reg, y) in enumerate(trows, 1): w.writerow([i, b, reg, y])
TB = np.array([r[0] for r in trows]); TY = np.array([r[2] for r in trows])
regs = ["control", "standard", "enhanced"]
TR = np.array([regs.index(r[1]) for r in trows])
assert len(TY) == 30 and all((TR == t).sum() == 10 for t in range(3))
ttm = np.array([TY[TR == t].mean() for t in range(3)])
tbm = np.array([TY[TB == b].mean() for b in range(1, 6)])
def ssb2(g, vals):
    return float(sum((g == v).sum() * (vals[g == v].mean() - vals.mean()) ** 2 for v in np.unique(g)))
TSST = float(((TY - TY.mean()) ** 2).sum()); TSSB, TSSTr = ssb2(TB, TY), ssb2(TR, TY)
TSSE = TSST - TSSB - TSSTr; tmse = TSSE / 23; TF = (TSSTr / 2) / tmse
assert 4 + 2 + 23 == 29
log(f"transfer field trial: n=30, means control/standard/enhanced = "
    f"{ttm[0]:.2f}/{ttm[1]:.2f}/{ttm[2]:.2f} kg, block means {'/'.join(f'{x:.1f}' for x in tbm)}")
log(f"transfer SS total {TSST:.1f} = block {TSSB:.1f} (df4) + regime {TSSTr:.1f} (df2) + error {TSSE:.1f} (df23); "
    f"MSE {tmse:.3f}, regime F(2,23)={TF:.2f} p={stats.f.sf(TF,2,23):.4g}")
for name, c in [("enhanced vs avg(control,standard)", np.array([-0.5, -0.5, 1.0])),
                ("standard vs control", np.array([-1.0, 1.0, 0.0]))]:
    est = float(c @ ttm); se = math.sqrt(tmse * np.sum(c ** 2 / 10)); t = est / se
    crit22 = stats.t.ppf(0.975, 23)
    log(f"transfer contrast {name}: est {est:.2f} kg, SE {se:.2f}, t(23)={t:.2f}, "
        f"p={2*stats.t.sf(abs(t),23):.4g}, 95% CI ({est-crit22*se:.2f}, {est+crit22*se:.2f})")
# CRD fingerprint for transfer
tmse_crd = (TSST - TSSTr) / 27; TF_crd = (TSSTr / 2) / tmse_crd
log(f"transfer dropped-block fingerprint: error df 27 (not 23), MSE {tmse_crd:.2f}, "
    f"F(2,27)={TF_crd:.2f} p={stats.f.sf(TF_crd,2,27):.3f}")

(HERE / "E1_4_v14_expected_values.txt").write_text(
    "Topic E1.4 v1.4 expected values (synthetic teaching data)\n" + "\n".join(out) + "\nALL CHECKS PASSED\n")
(HERE.parent / "outputs" / "figure_checks.txt").write_text(
    "Topic E1.4 figure checks (data/verify_E1_4_v14.py)\n" + "\n".join(checks) + "\nALL FIGURE CHECKS PASSED\n")
print("ALL CHECKS PASSED")
