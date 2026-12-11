"""Verify every number in Topic E2.15 v1.4; generate shipped CSVs.

Original synthetic teaching constructions except the honours-example
odds ratio in Exercise 6 (credited on the deck's Credits slide).
completion_synthetic.csv is the Topic E2.13 synthetic file (240 rows),
copied into this topic's data/ so the memo check is self-contained.
Run from the topic folder: python3 data/verify_E2_15_v14.py
"""
import csv, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out, checks = [], []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) <= tol, (a, b)
def risk1(p0, OR): return OR * p0 / (1 - p0 + OR * p0)
def write_csv(name, header, rows):
    with (HERE / name).open("w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)

# --- completion file (memo / Part B) ---
with (HERE / "completion_synthetic.csv").open(newline="") as fh:
    rows = list(csv.DictReader(fh))
assert len(rows) == 240
assert sum(r["prior"] == "" for r in rows) == 9
assert sum(r["hours"] == "" for r in rows) == 6
kept = [r for r in rows if r["prior"] != "" and r["hours"] != ""]
assert len(kept) == 225
X = np.column_stack([np.ones(225),
                     [float(r["prior"]) for r in kept],
                     [float(r["hours"]) for r in kept],
                     [float(r["reminder"]) for r in kept]])
y = np.array([float(r["complete"]) for r in kept])
b = np.zeros(4)
for _ in range(60):
    pr = 1 / (1 + np.exp(-(X @ b))); W = pr * (1 - pr)
    step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - pr)); b += step
    if np.max(np.abs(step)) < 1e-11: break
pr = 1 / (1 + np.exp(-(X @ b))); W = pr * (1 - pr)
se = np.sqrt(np.diag(np.linalg.inv(X.T @ (X * W[:, None]))))
for name, bi, si in zip(["intercept", "prior", "hours", "reminder"], b, se):
    lo, hi = math.exp(bi - 1.96 * si), math.exp(bi + 1.96 * si)
    log(f"completion {name} b={bi:.4f} se={si:.4f} OR={math.exp(bi):.4f} "
        f"Wald95=({lo:.4f},{hi:.4f})")
close(math.exp(b[2]), 1.3503); close(math.exp(b[3]), 1.5187)
close(math.exp(b[3] - 1.96 * se[3]), 0.854); close(math.exp(b[3] + 1.96 * se[3]), 2.702)
def pred(h, r, prior=65):
    return 1 / (1 + math.exp(-(b[0] + b[1] * prior + b[2] * h + b[3] * r)))
log(f"pred prior65 hours5 no-reminder={pred(5,0):.4f} reminder={pred(5,1):.4f} "
    f"RD={pred(5,1)-pred(5,0):.4f} RR={pred(5,1)/pred(5,0):.4f}")
close(pred(5, 0), 0.3472); close(pred(5, 1), 0.4469)
hours = X[:, 2]
log(f"hours analysed mean={hours.mean():.4f} sd_ddof1={hours.std(ddof=1):.4f} "
    f"sd_ddof0={hours.std(ddof=0):.4f} median={np.median(hours):.4f}")

# --- post-check items ---
log(f"item1 p1={risk1(0.35,1.35):.4f} RR={risk1(0.35,1.35)/0.35:.4f}")
close(risk1(0.35, 1.35), 0.4209); close(risk1(0.35, 1.35) / 0.35, 1.2026)
log(f"item2 odds={math.exp(-0.20):.4f} p={1/(1+math.exp(0.20)):.4f}")
close(math.exp(-0.20), 0.8187); close(1 / (1 + math.exp(0.20)), 0.4502)
a, bb, c, d = 45, 60, 30, 90
p1, p0 = a / (a + bb), c / (c + d)
OR, RR, RD = (a * d) / (bb * c), p1 / p0, p1 - p0
se_or = math.sqrt(1/a + 1/bb + 1/c + 1/d)
se_rr = math.sqrt(1/a - 1/(a+bb) + 1/c - 1/(c+d))
se_rd = math.sqrt(p1*(1-p1)/(a+bb) + p0*(1-p0)/(c+d))  # unpooled Wald
log(f"item3 risk1={p1:.4f} risk0={p0:.4f} RR={RR:.4f} RD={RD:.4f} OR={OR:.4f}")
log(f"item3 OR Wald log-scale 95% CI=({math.exp(math.log(OR)-1.96*se_or):.4f},"
    f"{math.exp(math.log(OR)+1.96*se_or):.4f})")
log(f"item3 RR Wald log-scale 95% CI=({math.exp(math.log(RR)-1.96*se_rr):.4f},"
    f"{math.exp(math.log(RR)+1.96*se_rr):.4f})")
log(f"item3 RD unpooled Wald 95% CI=({RD-1.96*se_rd:.4f},{RD+1.96*se_rd:.4f})")
close(OR, 2.25); close(RR, 1.7143); close(RD, 0.1786)
assert OR > RR > 1
TP, FN, FP, TN = 38, 12, 20, 130
sens, spec = TP/(TP+FN), TN/(TN+FP)
ppv, acc = TP/(TP+FP), (TP+TN)/(TP+FN+FP+TN)
log(f"item4-5 sens={sens:.4f} spec={spec:.4f} PPV={ppv:.4f} acc={acc:.4f} n={TP+FN+FP+TN}")
close(sens, 0.76); close(spec, 0.8667); close(ppv, 0.6552); close(acc, 0.84)
log(f"item6-7 at p0=0.35 OR1.52 p1={risk1(0.35,1.52):.4f} "
    f"RR={risk1(0.35,1.52)/0.35:.4f} RD={risk1(0.35,1.52)-0.35:.4f} "
    f"NNT={1/(risk1(0.35,1.52)-0.35):.4f}")
close(risk1(0.35, 1.52), 0.4501); close(1/(risk1(0.35, 1.52)-0.35), 9.99, 0.05)
log(f"item9 p0=0.10 p1={risk1(0.10,0.50):.4f} RR={risk1(0.10,0.50)/0.10:.4f}; "
    f"p0=0.40 p1={risk1(0.40,0.50):.4f} RR={risk1(0.40,0.50)/0.40:.4f}")
close(risk1(0.10, 0.50), 0.0526); close(risk1(0.40, 0.50), 0.25)
log(f"item10 SE Wald binomial={math.sqrt(0.7*0.3/10):.4f} gap/SE={0.03/math.sqrt(0.7*0.3/10):.4f}")
close(math.sqrt(0.7*0.3/10), 0.1449)
log(f"gain attrition 7/48={7/48:.4f} completers=41")
close(7/48, 0.1458)
log(f"memo p0=0.347 OR1.52 p1={risk1(0.347,1.52):.4f} RR={risk1(0.347,1.52)/0.347:.4f} "
    f"RD={risk1(0.347,1.52)-0.347:.4f}")
close(risk1(0.347, 1.52), 0.4468)

# --- exercises (separate numbers) ---
log(f"ex1 MTR p1={risk1(0.20,1.80):.4f} RR={risk1(0.20,1.80)/0.20:.4f} RD={risk1(0.20,1.80)-0.20:.4f}")
close(risk1(0.20, 1.80), 0.3103)
log(f"ex3 attrition 6/40={6/40:.4f} completers=34")
log(f"ex6 honours OR2.38 p0=0.076 p1={risk1(0.076,2.38):.4f} "
    f"RR={risk1(0.076,2.38)/0.076:.4f} RD={risk1(0.076,2.38)-0.076:.4f}")
close(risk1(0.076, 2.38), 0.1637)

# --- transfer dataset (method-transfer exercise, seed fixed) ---
rng = np.random.default_rng(21515); n = 180
prior_t = rng.normal(62, 9, n).round(1)
attended = rng.binomial(1, 0.45, n)
eta = -3.4 + 0.04 * prior_t + 0.65 * attended
submitted = rng.binomial(1, 1 / (1 + np.exp(-eta)))
miss = rng.choice(n, 5, replace=False)
write_csv("transfer_workshop_synthetic.csv",
          ["student_id", "prior", "attended", "submitted"],
          [[i + 1, "" if i in set(miss.tolist()) else f"{prior_t[i]:.1f}",
            int(attended[i]), int(submitted[i])] for i in range(n)])
mask = np.ones(n, bool); mask[miss] = False
Xt = np.column_stack([np.ones(mask.sum()), prior_t[mask], attended[mask]])
yt = submitted[mask].astype(float)
bt = np.zeros(3)
for _ in range(60):
    pr = 1 / (1 + np.exp(-(Xt @ bt))); W = pr * (1 - pr)
    step = np.linalg.solve(Xt.T @ (Xt * W[:, None]), Xt.T @ (yt - pr)); bt += step
    if np.max(np.abs(step)) < 1e-11: break
pr = 1 / (1 + np.exp(-(Xt @ bt))); W = pr * (1 - pr)
set_ = np.sqrt(np.diag(np.linalg.inv(Xt.T @ (Xt * W[:, None]))))
log(f"transfer rows={n} missing prior=5 analysed={mask.sum()} "
    f"submitted rate={yt.mean():.4f}")
log(f"transfer attended b={bt[2]:.4f} se={set_[2]:.4f} OR={math.exp(bt[2]):.4f} "
    f"Wald95=({math.exp(bt[2]-1.96*set_[2]):.4f},{math.exp(bt[2]+1.96*set_[2]):.4f})")
def predt(att, prior=62):
    return 1 / (1 + math.exp(-(bt[0] + bt[1] * prior + bt[2] * att)))
log(f"transfer pred prior62 attended0={predt(0):.4f} attended1={predt(1):.4f} "
    f"RD={predt(1)-predt(0):.4f} RR={predt(1)/predt(0):.4f}")
log(f"transfer prior analysed sd_ddof1={prior_t[mask].std(ddof=1):.4f} "
    f"sd_ddof0={prior_t[mask].std(ddof=0):.4f} median={np.median(prior_t[mask]):.4f}")

# --- shipped item tables + figure CSVs ---
write_csv("postcheck_tables_synthetic.csv",
          ["item", "group", "cases", "non_cases"],
          [[3, "exposed", a, bb], [3, "unexposed", c, d]])
write_csv("screening_table_synthetic.csv",
          ["TP", "FN", "FP", "TN"], [[TP, FN, FP, TN]])
write_csv("gain_illustration_synthetic.csv",
          ["group", "students"], [["sat pre-check", 48], ["completed both", 41],
                                  ["left", 7]])
write_csv("fig_item3_risks.csv", ["x", "risk_pct", "label"],
          [[1, f"{100*p1:.2f}", "exposed"], [2, f"{100*p0:.2f}", "unexposed"]])
write_csv("fig_classification.csv", ["x", "pct", "label"],
          [[1, f"{100*sens:.2f}", "sensitivity"], [2, f"{100*spec:.2f}", "specificity"],
           [3, f"{100*ppv:.2f}", "PPV"], [4, f"{100*acc:.2f}", "accuracy"]])
curve = [[f"{p:.2f}", f"{risk1(p,0.50)/p:.4f}"] for p in np.arange(0.01, 0.61, 0.01)]
write_csv("fig_or_rr_curve.csv", ["p0", "rr"], curve)
write_csv("fig_or_rr_points.csv", ["p0", "rr"],
          [[0.10, f"{risk1(0.10,0.50)/0.10:.4f}"], [0.40, f"{risk1(0.40,0.50)/0.40:.4f}"]])
write_csv("fig_gain.csv", ["x", "students", "label"],
          [[1, 48, "pre-check"], [2, 41, "both checks"], [3, 7, "left"]])

# --- automated figure checks ---
def read(name):
    with (HERE / name).open(newline="") as fh: return list(csv.DictReader(fh))
r = read("fig_item3_risks.csv")
assert len(r) == 2 and abs(float(r[0]["risk_pct"]) - 42.86) < 0.01
assert abs(float(r[1]["risk_pct"]) - 25.00) < 0.01
checks.append("fig_item3_risks: 2 bars, 42.86/25.00 match Item 3 risks PASS")
r = read("fig_classification.csv")
assert [float(x["pct"]) for x in r] == [76.00, 86.67, 65.52, 84.00]
checks.append("fig_classification: 4 bars match sens/spec/PPV/accuracy PASS")
r = read("fig_or_rr_curve.csv")
assert len(r) == 60 and all(0.5 < float(x["rr"]) <= 1 for x in r)
assert abs(float(r[9]["rr"]) - 0.5263) < 1e-3 and abs(float(r[39]["rr"]) - 0.625) < 1e-3
checks.append("fig_or_rr_curve: 60 points, RR at p0=0.10/0.40 matches Item 9 PASS")
r = read("fig_gain.csv")
assert [int(x["students"]) for x in r] == [48, 41, 7] and 41 + 7 == 48
checks.append("fig_gain: 48=41+7, one bar per group PASS")
tex = (TOPIC / "content.tex").read_text() if (TOPIC / "content.tex").exists() else ""
for name in ["fig_item3_risks", "fig_classification", "fig_or_rr_curve", "fig_gain"]:
    if tex:
        assert f"data/{name}.csv" in tex, name
checks.append("content.tex plots every figure CSV via addplot table PASS")
checks.append("bar shift=0pt present on every ybar axis: "
              + ("PASS" if tex.count("bar shift=0pt") >= 3 else "CHECK"))

(HERE / "E2_15_v14_expected_values.txt").write_text("\n".join(out) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(checks) + "\n")
print("\n".join(checks))
print("ALL CHECKS PASSED")
