#!/usr/bin/env python3
"""Verify every number in Topic E2.13 (v1.4); generate shipped CSVs.

Completion file: original synthetic construction, seed 213, regenerated
exactly as in topics/E2/data/verify_E2_13_E2_15.py and asserted byte-identical
to topics/E2/data/completion_synthetic.csv when that file is present.
Honours warm-up coefficients (-2.4998 + 0.8668 honours) are as reported in
IMS2 Ch. 9, credited only on the Credits slide and in docs/SOURCES.md.
Transfer file: original synthetic construction, seed 7213.
Run from anywhere: python3 data/verify_E2_13_v14.py
"""
import csv, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
OUT, CHECKS = [], []
def log(s): OUT.append(s); print(s)
def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}: {name} -- {detail}")
    assert ok, (name, detail)
def close(a, b, tol=5e-4): assert abs(a - b) < tol, (a, b)
def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def fit_logit(X, y):
    b = np.zeros(X.shape[1])
    for _ in range(80):
        pr = 1 / (1 + np.exp(-(X @ b))); W = pr * (1 - pr)
        step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - pr))
        b += step
        if np.max(np.abs(step)) < 1e-12: break
    pr = 1 / (1 + np.exp(-(X @ b))); W = pr * (1 - pr)
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ (X * W[:, None]))))
    return b, se

# --- Main completion file, seed 213 (preserved) ---------------------------
rng = np.random.default_rng(213); n = 240
prior = rng.normal(65, 10, n).round(1)
hours = np.clip(rng.gamma(4, 1.2, n), 0.2, 10).round(1)
rem = rng.binomial(1, 0.5, n)
eta = -4.6 + 0.045 * prior + 0.28 * hours + 0.55 * rem
y = rng.binomial(1, 1 / (1 + np.exp(-eta)))
mp = rng.choice(n, 9, replace=False); mh = rng.choice(n, 6, replace=False)
assert len(set(mp) & set(mh)) == 0
mask = np.ones(n, bool); mask[mp] = False; mask[mh] = False
rows = [[i + 1, "" if i in set(mp.tolist()) else f"{prior[i]:.1f}",
         "" if i in set(mh.tolist()) else f"{hours[i]:.1f}",
         int(rem[i]), int(y[i])] for i in range(n)]
write_csv("completion_synthetic.csv",
          ["student_id", "prior", "hours", "reminder", "complete"], rows)
shared = HERE.parent.parent / "data" / "completion_synthetic.csv"
if shared.exists():
    check("completion CSV identical to shared E2 file",
          (HERE / "completion_synthetic.csv").read_bytes().replace(b"\r\n",b"\n") == shared.read_bytes().replace(b"\r\n",b"\n"),
          "seed 213 regeneration matches topics/E2/data/completion_synthetic.csv")
with (HERE / "completion_synthetic.csv").open(newline="") as f:
    back = list(csv.DictReader(f))
assert len(back) == 240
assert sum(r["prior"] == "" for r in back) == 9
assert sum(r["hours"] == "" for r in back) == 6
kept = [r for r in back if r["prior"] != "" and r["hours"] != ""]
assert len(kept) == 225
log(f"completion: rows=240 missing prior=9 hours=6 analysed={len(kept)}")
X = np.column_stack([np.ones(225), prior[mask], hours[mask], rem[mask]])
yy = y[mask].astype(float)
log(f"completion analysed={yy.mean():.4f} crude no-reminder="
    f"{yy[X[:,3]==0].mean():.4f} (n={(X[:,3]==0).sum()}) reminder="
    f"{yy[X[:,3]==1].mean():.4f} (n={(X[:,3]==1).sum()})")
close(yy.mean(), 0.4044); close(yy[X[:,3]==0].mean(), 0.3583)
close(yy[X[:,3]==1].mean(), 0.4571)
assert (X[:,3]==0).sum() == 120 and (X[:,3]==1).sum() == 105
b, se = fit_logit(X, yy)
for name, bi, si in zip(["intercept","prior","hours","reminder"], b, se):
    log(f"fit {name} b={bi:.4f} se={si:.4f} OR={math.exp(bi):.4f} z={bi/si:.3f}")
close(b[0], -4.9203); close(b[1], 0.0429); close(b[2], 0.3003); close(b[3], 0.4179)
close(se[0], 1.057, 2e-3); close(se[1], 0.014, 2e-3)
close(se[2], 0.0707); close(se[3], 0.2939)
close(math.exp(b[1]), 1.0438); close(math.exp(b[2]), 1.3503)
close(math.exp(b[3]), 1.5187)
lo, hi = math.exp(b[3] - 1.96*se[3]), math.exp(b[3] + 1.96*se[3])
log(f"reminder OR Wald 95% CI=({lo:.4f},{hi:.4f})")
close(lo, 0.8537, 2e-3); close(hi, 2.7017, 2e-3)
def pred(h, r, p0=65):
    e = b[0] + b[1]*p0 + b[2]*h + b[3]*r
    return 1 / (1 + math.exp(-e))
for h in (2, 5, 8):
    log(f"pred prior65 hours={h} no-rem={pred(h,0):.4f} rem={pred(h,1):.4f} "
        f"RD={pred(h,1)-pred(h,0):.4f} RR={pred(h,1)/pred(h,0):.4f}")
close(pred(2,0), 0.1776, 2e-3); close(pred(2,1), 0.2467, 2e-3)
close(pred(5,0), 0.3472); close(pred(5,1), 0.4469)
close(pred(8,0), 0.5671, 2e-3); close(pred(8,1), 0.6653, 2e-3)
close(pred(5,1)/pred(5,0), 1.287, 2e-3)
eta65 = b[0] + b[1]*65 + b[2]*5; eta75 = b[0] + b[1]*75 + b[2]*5
log(f"eta prior65 h5={eta65:.4f} with-reminder={eta65+b[3]:.4f} "
    f"prior75 h5={eta75:.4f} p75={1/(1+math.exp(-eta75)):.4f}")
close(eta65, -0.6312); close(eta65 + b[3], -0.2134, 2e-3)
close(eta75, -0.2024); close(1/(1+math.exp(-eta75)), 0.4496)
log(f"OR 3h={math.exp(3*b[2]):.4f} OR 4h(exercise)={math.exp(4*b[2]):.4f} "
    f"OR prior20pts={math.exp(20*b[1]):.4f}")
close(math.exp(3*b[2]), 2.462, 0.01); close(math.exp(4*b[2]), 3.324, 0.01)
close(math.exp(20*b[1]), 2.36, 0.01)

# --- IMS honours warm-up (credited at deck end only) ----------------------
p0 = 1/(1+math.exp(2.4998)); p1 = 1/(1+math.exp(2.4998-0.8668))
log(f"IMS honours logit=-2.4998+0.8668*honours p0={p0:.4f} p1={p1:.4f} "
    f"OR={math.exp(0.8668):.4f} RR={p1/p0:.4f} RD={p1-p0:.4f}")
close(p0, 0.0759); close(p1, 0.1634); close(math.exp(0.8668), 2.3793)
close(p1/p0, 2.15, 0.01); close(p1-p0, 0.0875, 2e-3)

# --- Exercise / transfer-in-deck numbers ----------------------------------
def risk1(base, OR): return OR*base/(1-base+OR*base)
log(f"MTR OR1.80 baseline0.20 p1={risk1(0.20,1.80):.4f} RR={risk1(0.20,1.80)/0.20:.4f}")
close(risk1(0.20,1.80), 0.3103); close(risk1(0.20,1.80)/0.20, 1.5517, 2e-3)
log(f"clinic OR0.60 baseline0.30 p1={risk1(0.30,0.60):.4f} "
    f"RD={risk1(0.30,0.60)-0.30:.4f} RR={risk1(0.30,0.60)/0.30:.4f}")
close(risk1(0.30,0.60), 0.2045); close(risk1(0.30,0.60)/0.30, 0.6818, 2e-3)

# --- Method-transfer file, seed 7213 --------------------------------------
rng = np.random.default_rng(7213); n = 200
base = rng.normal(60, 12, n).round(1)
practice = np.clip(rng.gamma(3, 1.5, n), 0, 12).round(1)
sms = rng.binomial(1, 0.5, n)
eta = -3.8 + 0.035*base + 0.22*practice + 0.45*sms
ty = rng.binomial(1, 1/(1+np.exp(-eta)))
mb = rng.choice(n, 7, replace=False); mpr = rng.choice(n, 5, replace=False)
assert len(set(mb) & set(mpr)) == 0
tmask = np.ones(n, bool); tmask[mb] = False; tmask[mpr] = False
trows = [[i+1, "" if i in set(mb.tolist()) else f"{base[i]:.1f}",
          "" if i in set(mpr.tolist()) else f"{practice[i]:.1f}",
          int(sms[i]), int(ty[i])] for i in range(n)]
write_csv("transfer_workshop_synthetic.csv",
          ["student_id","baseline","practice","sms","attend"], trows)
with (HERE / "transfer_workshop_synthetic.csv").open(newline="") as f:
    tback = list(csv.DictReader(f))
assert len(tback) == 200
assert sum(r["baseline"] == "" for r in tback) == 7
assert sum(r["practice"] == "" for r in tback) == 5
tkept = [r for r in tback if r["baseline"] != "" and r["practice"] != ""]
assert len(tkept) == 188
Xt = np.column_stack([np.ones(188), base[tmask], practice[tmask], sms[tmask]])
yt = ty[tmask].astype(float)
log(f"transfer: rows=200 missing baseline=7 practice=5 analysed=188 "
    f"attend={yt.mean():.4f} crude no-sms={yt[Xt[:,3]==0].mean():.4f} "
    f"(n={(Xt[:,3]==0).sum()}) sms={yt[Xt[:,3]==1].mean():.4f} (n={(Xt[:,3]==1).sum()})")
close(yt.mean(), 0.3883); close(yt[Xt[:,3]==0].mean(), 0.3542, 2e-3)
close(yt[Xt[:,3]==1].mean(), 0.4239, 2e-3)
tb, tse = fit_logit(Xt, yt)
for name, bi, si in zip(["intercept","baseline","practice","sms"], tb, tse):
    log(f"transfer fit {name} b={bi:.4f} se={si:.4f} OR={math.exp(bi):.4f} z={bi/si:.3f}")
close(tb[0], -2.6663, 2e-3); close(tb[1], 0.0153, 2e-3)
close(tb[2], 0.2351, 2e-3); close(tb[3], 0.3230, 2e-3)
tlo, thi = math.exp(tb[3]-1.96*tse[3]), math.exp(tb[3]+1.96*tse[3])
log(f"transfer sms OR Wald 95% CI=({tlo:.4f},{thi:.4f})")
close(math.exp(tb[3]), 1.3812, 2e-3); close(tlo, 0.7439, 2e-3); close(thi, 2.5644, 2e-3)
def tpred(h, r, p0=60):
    e = tb[0] + tb[1]*p0 + tb[2]*h + tb[3]*r
    return 1/(1+math.exp(-e))
for h in (2, 5):
    log(f"transfer pred baseline60 practice={h} no-sms={tpred(h,0):.4f} "
        f"sms={tpred(h,1):.4f} RD={tpred(h,1)-tpred(h,0):.4f}")
close(tpred(2,0), 0.2176, 2e-3); close(tpred(2,1), 0.2775, 2e-3)
close(tpred(5,0), 0.3602, 2e-3); close(tpred(5,1), 0.4374, 2e-3)

# --- Figure CSVs (plotted with addplot table) ------------------------------
write_csv("fig_ims_honours.csv", ["group", "p"],
          [[0, f"{p0:.4f}"], [1, f"{p1:.4f}"]])
check("IMS bars", abs(p0-0.0759) < 5e-4 and abs(p1-0.1634) < 5e-4,
      f"p0={p0:.4f} p1={p1:.4f} from logit -2.4998+0.8668 honours")
crude0, crude1 = yy[X[:,3]==0].mean(), yy[X[:,3]==1].mean()
write_csv("fig_crude_predicted.csv", ["bar", "pct"],
          [[0, f"{100*crude0:.2f}"], [1, f"{100*crude1:.2f}"],
           [2, f"{100*pred(5,0):.2f}"], [3, f"{100*pred(5,1):.2f}"]])
check("crude/predicted bars sum check",
      abs(crude0-43/120) < 1e-9 and abs(crude1-48/105) < 1e-9,
      f"crude 43/120={100*crude0:.1f}% 48/105={100*crude1:.1f}%; "
      f"predicted prior65 h5 {100*pred(5,0):.1f}% vs {100*pred(5,1):.1f}%")
curve = []
for i in range(41):
    h = i * 0.25
    curve.append([f"{h:.2f}", f"{pred(h,0):.4f}", f"{pred(h,1):.4f}"])
write_csv("fig_curves.csv", ["hours", "p_no", "p_rem"], curve)
pts = [[h, f"{pred(h,0):.4f}", f"{pred(h,1):.4f}"] for h in (2, 5, 8)]
write_csv("fig_curve_points.csv", ["hours", "p_no", "p_rem"], pts)
check("curve endpoints and grid points",
      abs(pred(0,0)-0.1060) < 2e-3 and abs(pred(10,1)-0.7838) < 2e-3,
      f"h0 {pred(0,0):.4f}/{pred(0,1):.4f} h10 {pred(10,0):.4f}/{pred(10,1):.4f}; "
      "grid points match prediction table")
check("curve monotone, reminder above",
      all(float(curve[i][1]) < float(curve[i+1][1]) for i in range(40)) and
      all(float(r[2]) > float(r[1]) for r in curve),
      "41 rows, hours 0 to 10 by 0.25, both series increasing")
log(f"curve h=0 no-rem={pred(0,0):.4f} rem={pred(0,1):.4f} "
    f"h=10 no-rem={pred(10,0):.4f} rem={pred(10,1):.4f}")

(HERE / "E2_13_expected_values.txt").write_text("\n".join(OUT) + "\n")
(HERE.parent / "outputs" / "figure_checks.txt").write_text(
    "\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
print("ALL CHECKS PASSED")
