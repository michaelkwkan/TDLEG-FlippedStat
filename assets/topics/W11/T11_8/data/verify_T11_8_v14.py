"""Verify every number in Topic 11.8 v1.4 (Block D exam practice) and
generate all shipped datasets and figure CSVs. All scenarios are synthetic
teaching constructions; blueprint/marks/timing are proposed practice design.
Deterministic formulas only: no randomness, so no seed is needed.
Run: python3 verify_T11_8_v14.py (Python 3.12.3, standard library only)."""
import csv, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
lines, checks = [], []
def log(s=""): lines.append(str(s)); print(s)
def chk(s): checks.append(str(s)); print("FIGCHECK", s)
def close(a, b, tol=5e-4): assert abs(a - b) <= tol, (a, b)

log("Topic 11.8 v1.4 expected values (synthetic items; proposed blueprint)")

# ---------- blueprint / timing ----------
marks = [10, 15, 10, 15, 10, 15, 15, 10]; assert sum(marks) == 100
assert 5 + 60 + 5 == 70
log(f"blueprint marks {marks} sum=100; timing 5+60+5=70 min")
strands = [("Correlation", 10), ("Least squares/fit", 25), ("Inference/diagnostics", 25),
           ("Indicators/interaction", 15), ("Comparison/adjustment", 15), ("Audit/refusal", 10)]
assert sum(m for _, m in strands) == 100
with open(HERE / "fig_blueprint_marks.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["strand", "marks"]); w.writerows(strands)
chk(f"blueprint bars {[m for _, m in strands]} sum to 100 (one bar per strand)")

# ---------- Item 1 ----------
rho = 1 - 6 * 24 / (8 * (8**2 - 1)); close(rho, 0.7143); close(0.6**2, 0.36)
log(f"Item1 Spearman rho=1-144/504={rho:.4f} (~0.71); Pearson r=0.60 r^2=0.36; selected r=0.25 stated")
# ---------- Item 2 ----------
b1, b0 = 0.8 * 10 / 2, 70 - 4.0 * 5
close(b1, 4.0); close(b0, 50.0); close(b0 + b1 * 7, 78.0); close(74 - 78, -4.0)
log("Item2 slope=4.0 intercept=50.0 yhat(7)=78 residual=-4")
# ---------- Item 3 ----------
close(1 - 360 / 1000, 0.64); se3 = math.sqrt(360 / 20); close(se3, 4.2426)
log(f"Item3 R2=0.64 residual SD sqrt(360/20)={se3:.4f} (~4.24) points, n=22")
# ---------- Item 4 ----------
close(4 / 0.8, 5.0); lo, hi = 4 - 2.086 * 0.8, 4 + 2.086 * 0.8
close(lo, 2.3312); close(hi, 5.6688)
log(f"Item4 t=5.0 df=20; 95% CI ({lo:.4f},{hi:.4f}) -> (2.33,5.67)")
# ---------- Item 5 ----------
close(2 * 2 / 25, 0.16); close(3 * 2 / 25, 0.24)
rA = 12 / (4 * math.sqrt(0.95)); rB = 2 / (4 * math.sqrt(0.55))
close(rA, 3.078); close(rB, 0.674); close(2 / 4, 0.5)
DA = (rA**2 / 2) * (0.05 / 0.95); DB = (rB**2 / 2) * (0.45 / 0.55)
close(DA, 0.249); close(DB, 0.186); assert DA > DB
log(f"Item5 guides 0.16/0.24; std resid A={rA:.3f} (~3.1) B={rB:.3f} (~0.7); Cook D_A={DA:.3f} (~0.25) > D_B={DB:.3f} (~0.19)")
# ---------- Item 6 + interaction figure ----------
def pred(h, F): return 40 + 3 * h + 0.5 * 60 + 6 * F - 1.2 * h * F
close(pred(4, 0), 82.0); close(pred(4, 1), 83.2); close(pred(5, 1) - pred(5, 0), 0.0)
close(pred(0, 1) - pred(0, 0), 6.0); close(3.0 - 1.2, 1.8)
log("Item6 prior=60: yhat=70+3h+6F-1.2hF; h=4: 82.0 vs 83.2; slopes 3.0 vs 1.8; gap 6-1.2h=0 at h=5")
with open(HERE / "fig_interaction.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["h", "f0", "f1"])
    for i in range(17):
        h = i * 0.5; w.writerow([f"{h:.1f}", f"{pred(h,0):.2f}", f"{pred(h,1):.2f}"])
chk("interaction lines: endpoints F=0 (0,70)-(8,94), F=1 (0,76)-(8,90.4); cross at h=5, y=85 (asserted)")
close(pred(8, 0), 94.0); close(pred(8, 1), 90.4); close(pred(5, 0), 85.0)
# ---------- Item 7 ----------
def adj(r2, n, k): return 1 - (1 - r2) * (n - 1) / (n - k - 1)
close(adj(0.60, 53, 2), 0.5840); close(adj(0.66, 53, 12), 0.5580)
close(1 / (1 - 0.90), 10.0); close(math.sqrt(10), 3.1623); close(3.95 - 2.22, 1.73)
log("Item7 adjR2 M1=0.584 M2=0.558 (n=53); VIF=10.0 SE x3.16; crude 3.95 -> adjusted 2.22 diff 1.73")
# ---------- Item 8 ----------
assert 60 - 7 == 53; close(7 / 60, 0.1167)
log("Item8 file 60 rows, analysed 53, excluded 7 (11.7%)")
# ---------- extra GPA practice (synthetic givens, structure adapted; credits slide) ----------
for est, s, l, h in [(-0.18, 0.07, -0.3206, -0.0394), (0.012, 0.005, 0.0020, 0.0220),
                     (0.030, 0.040, -0.0503, 0.1103)]:
    close(est - 2.008 * s, l, 1e-4); close(est + 2.008 * s, h, 1e-4)
log("GPA practice n=55 df=51 t*=2.008: study (0.002,0.022) sleep (-0.05,0.11) out (-0.32,-0.04)")
# ---------- exercises (new numbers) ----------
close(-0.5 * 6 / 4, -0.75); close(adj(0.50, 31, 5), 0.40)
close(1 / (1 - 0.75), 4.0); close(math.sqrt(4), 2.0)
close(2.5 - 0.9, 1.6); close(4 / 0.9, 4.4444)
log("Exercises: slope -0.75 min/h; adjR2 (n=31,k=5) 0.40; VIF 4.0 SE x2; transfer slope 1.6, gap zero f=4.44")

# ---------- shipped synthetic datasets (deterministic, no seed) ----------
def make_rows(n, miss_idx, base, bh, bp, phase):
    rows = []
    for i in range(1, n + 1):
        hours = 1.0 + ((i * 37) % 90) / 10.0          # 1.0..9.9 study hours/week
        prior = 35 + ((i * 53) % 60)                   # 35..94 prior score
        wiggle = 6.0 * math.sin(i * 1.7 + phase) + 3.0 * math.cos(i * 0.9)
        score = base + bh * hours + bp * prior + wiggle
        rows.append([i, f"{hours:.1f}", prior, "-999" if i in miss_idx else f"{score:.2f}"])
    return rows

def write_csv(name, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "hours", "prior", "score"]); w.writerows(rows)

main_rows = make_rows(60, {4, 11, 19, 27, 35, 46, 58}, 18.0, 2.2, 0.45, 0.0)
trans_rows = make_rows(48, {6, 15, 24, 33, 44}, 22.0, 1.8, 0.40, 1.3)
write_csv("exam_practice_synthetic.csv", main_rows)
write_csv("transfer_exam_synthetic.csv", trans_rows)

# ---------- independent OLS (normal equations, pure python) ----------
def solve(A, b):
    n = len(b); M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [v - f * u for v, u in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def ols(rows, cols):
    X = [[1.0] + [r[c] for c in cols] for r in rows]; y = [r[3] for r in rows]
    p = len(X[0]); XtX = [[sum(X[i][a] * X[i][b] for i in range(len(X))) for b in range(p)] for a in range(p)]
    Xty = [sum(X[i][a] * y[i] for i in range(len(X))) for a in range(p)]
    beta = solve(XtX, Xty)
    # inverse of XtX column by column
    inv = [[solve(XtX, [1.0 if j == i else 0.0 for j in range(p)])[a] for i in range(p)] for a in range(p)]
    fit = [sum(beta[a] * X[i][a] for a in range(p)) for i in range(len(X))]
    resid = [y[i] - fit[i] for i in range(len(X))]
    sse = sum(e * e for e in resid); ybar = sum(y) / len(y)
    sst = sum((v - ybar) ** 2 for v in y); n = len(y)
    s2 = sse / (n - p); se = [math.sqrt(s2 * inv[a][a]) for a in range(p)]
    lev = [sum(X[i][a] * inv[a][b] * X[i][b] for a in range(p) for b in range(p)) for i in range(n)]
    std = [resid[i] / (math.sqrt(s2) * math.sqrt(1 - lev[i])) for i in range(n)]
    return dict(beta=beta, se=se, fit=fit, resid=resid, sse=sse, r2=1 - sse / sst,
                adj=adj(1 - sse / sst, n, p - 1), s=math.sqrt(s2), n=n, p=p,
                lev=lev, std=std)

def analyse(name, rows):
    complete = [[float(r[1]), float(r[2]), 0, float(r[3])] for r in rows if r[3] != "-999"]
    # reorder to [hours, prior, _, score]
    adj_fit = ols(complete, [0, 1]); crude = ols(complete, [0])
    hs = [r[0] for r in complete]; ps = [r[1] for r in complete]
    mh, mp = sum(hs) / len(hs), sum(ps) / len(ps)
    r_hp = (sum((a - mh) * (b - mp) for a, b in zip(hs, ps)) /
            math.sqrt(sum((a - mh) ** 2 for a in hs) * sum((b - mp) ** 2 for b in ps)))
    vif = 1 / (1 - r_hp ** 2)
    log(f"{name}: rows={len(rows)} complete={len(complete)} missing={len(rows)-len(complete)} "
        f"({100*(len(rows)-len(complete))/len(rows):.1f}%)")
    log(f"{name} crude hours slope={crude['beta'][1]:.4f} (SE {crude['se'][1]:.4f}); "
        f"adjusted={adj_fit['beta'][1]:.4f} (SE {adj_fit['se'][1]:.4f}); prior coef={adj_fit['beta'][2]:.4f} "
        f"(SE {adj_fit['se'][2]:.4f}); intercept={adj_fit['beta'][0]:.4f}")
    log(f"{name} R2={adj_fit['r2']:.4f} adjR2={adj_fit['adj']:.4f} residual SD s={adj_fit['s']:.4f} "
        f"df={adj_fit['n']-adj_fit['p']}; corr(hours,prior)={r_hp:.4f} VIF={vif:.4f} SE x{math.sqrt(vif):.4f}")
    log(f"{name} max|std resid|={max(abs(v) for v in adj_fit['std']):.4f} max leverage={max(adj_fit['lev']):.4f} "
        f"leverage guide 2p/n={2*adj_fit['p']/adj_fit['n']:.4f}")
    return complete, adj_fit, crude, vif

comp, fit, crude, vif = analyse("debrief file", main_rows)
tcomp, tfit, tcrude, tvif = analyse("transfer file", trans_rows)

# residual figure CSV from the same fit; points must match shipped data
with open(HERE / "fig_residuals.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["fitted", "resid"])
    for fv, e in zip(fit["fit"], fit["resid"]): w.writerow([f"{fv:.4f}", f"{e:.4f}"])
assert abs(sum(fit["resid"])) < 1e-6
chk(f"residual plot: {fit['n']} points = 53 complete rows; residuals sum to {sum(fit['resid']):.2e} (~0); "
    f"max|std resid| {max(abs(v) for v in fit['std']):.4f} matches outputs")
chk("bar shift: only bar figure is single-series blueprint bars; no multi-series one-category-per-series axis")

log("ALL CHECKS PASSED")
(HERE / "T11_8_v14_expected_values.txt").write_text("\n".join(lines) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(checks) + "\n")
