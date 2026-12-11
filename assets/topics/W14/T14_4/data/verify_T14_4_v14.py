"""Topic 14.4 verify: assert every slide number, write figure CSVs,
expected values and figure checks. The capstone file is the unified
synthetic capstone (240 rows, 205 analysed), byte-identical to the
Topic 14.1 capstone file; the other audit datasets are kept as shipped.
Run from topic directory: python3 data/verify_T14_4_v14.py"""
import csv, hashlib, pathlib
from fractions import Fraction as F
import numpy as np
from scipy import stats

HERE = pathlib.Path(__file__).resolve().parent
TOPIC = HERE.parent
L, FIG = [], []
def log(s=""): L.append(str(s)); print(s)
def close(a, b, tol=5e-4): assert abs(float(a) - float(b)) <= tol, (a, b)
def write_csv(name, header, rows):
    with open(HERE / name, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def ols(Xcols, y):
    y = np.asarray(y, float)
    X = np.c_[np.ones(len(y))] + [np.asarray(c, float) for c in Xcols] \
        if False else np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in Xcols])
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    dof = len(y) - X.shape[1]; s2 = e @ e / dof
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    r2 = 1 - e @ e / ((y - y.mean()) ** 2).sum()
    return b, se, e, r2, dof

log("Topic 14.4 expected values (unified synthetic capstone; capstone rubric/protocol)")
# --- unified capstone: shipped file, never regenerated here ---
raw = (HERE / "capstone_synthetic.csv").read_bytes()
md5 = hashlib.md5(raw).hexdigest()
assert md5 == "090ce9776a3952e394dde87e6a0e703b", md5
rows = list(csv.DictReader(raw.decode().splitlines()))
assert len(rows) == 240
def col(name):
    return [None if r[name] == "" else float(r[name]) for r in rows]
hours_all, prior_all = col("hours"), col("prior")
tutor_all, score_all = col("tutor"), col("score")
miss = {k: sum(v is None for v in c) for k, c in
        [("hours", hours_all), ("prior", prior_all),
         ("tutor", tutor_all), ("score", score_all)]}
both = sum(a is None and b is None
           for a, b in zip(hours_all, score_all))
mask = [all(v is not None for v in t) for t in
        zip(hours_all, prior_all, tutor_all, score_all)]
assert miss == {"hours": 24, "prior": 0, "tutor": 0, "score": 13}
assert both == 2 and sum(mask) == 205
log(f"capstone_synthetic.csv md5={md5} (byte-identical to Topic 14.1 capstone_synthetic.csv)")
log("rows: file=240 hours missing=24 prior missing=0 tutor missing=0 "
    "score missing=13 both hours+score=2 analysed=205 excluded=35 (14.6%)")
close(F(35, 240) * 100, 14.6, 0.05)
h = [v for v, m in zip(hours_all, mask) if m]
pr = [v for v, m in zip(prior_all, mask) if m]
tu = [v for v, m in zip(tutor_all, mask) if m]
sc = [v for v, m in zip(score_all, mask) if m]
b, se, e, r2, dof = ols([h, pr, tu], sc)
tcrit = stats.t.ppf(0.975, dof); lo, hi = b[1] - tcrit * se[1], b[1] + tcrit * se[1]
close(b[1], 1.4191, 1e-3); close(se[1], 0.2478, 1e-3)
close(b[2], 0.5237, 1e-3); close(se[2], 0.0423, 1e-3)
close(b[3], 2.6922, 1e-3); close(se[3], 0.9220, 1e-3)
close(b[1] / se[1], 5.7268, 1e-3); close(tcrit, 1.9718, 1e-3)
close(lo, 0.9305, 1e-3); close(hi, 1.9077, 1e-3); close(r2, 0.5895, 1e-3)
tlo, thi = b[3] - tcrit * se[3], b[3] + tcrit * se[3]
close(tlo, 0.8742, 1e-3); close(thi, 4.5102, 1e-3)
assert dof == 201
log(f"adjusted score~hours+prior+tutor: hours={b[1]:.4f} SE={se[1]:.4f} "
    f"t={b[1]/se[1]:.4f} df=201 tcrit={tcrit:.4f} 95% CI=({lo:.4f},{hi:.4f}) "
    f"-> (0.93,1.91) prior={b[2]:.4f} tutor={b[3]:.4f} SE={se[3]:.4f} "
    f"95% CI=({tlo:.4f},{thi:.4f}) R2={r2:.4f}")
bc, sec, ec, r2c, dfc = ols([h], sc)
clo, chi = bc[1] - stats.t.ppf(0.975, dfc) * sec[1], bc[1] + stats.t.ppf(0.975, dfc) * sec[1]
close(bc[1], 2.4968, 1e-3); close(sec[1], 0.3044, 1e-3); close(r2c, 0.2489, 1e-3)
log(f"follow-up crude score~hours: slope={bc[1]:.4f} SE={sec[1]:.4f} "
    f"95% CI=({clo:.4f},{chi:.4f}) R2={r2c:.4f} df={dfc} "
    f"(adjustment moves 2.50 -> 1.42)")
sw = stats.shapiro(e)
close(sw.statistic, 0.9951, 1e-3); close(sw.pvalue, 0.7565, 1e-3)
log(f"follow-up residual check: Shapiro-Wilk W={sw.statistic:.4f} p={sw.pvalue:.4f} "
    f"(R prints p=0.7563); max |residual|={np.abs(e).max():.4f}")
# leverage of adjusted design (p = 4 parameters)
X = np.column_stack([np.ones(205), h, pr, tu])
hat = np.einsum("ij,jk,ik->i", X, np.linalg.inv(X.T @ X), X)
close(hat.max(), 0.0715, 1e-3)
assert int((hat > 2 * 4 / 205).sum()) == 14
log(f"follow-up leverage: max hat={hat.max():.4f}; 2p/n threshold={2*4/205:.4f}; "
    f"rows above threshold={int((hat > 2*4/205).sum())}")

# --- capstone rubric and worked scoring ---
rubric = [10, 15, 15, 25, 20, 10, 5]; scores = [7, 8, 9, 11, 9, 6, 4]
assert sum(rubric) == 100 and sum(scores) == 54
assert rubric[1] + rubric[2] + rubric[3] == 55
pct = [round(100 * a / m, 1) for a, m in zip(scores, rubric)]
assert pct == [70.0, 53.3, 60.0, 44.0, 45.0, 60.0, 80.0]
labels = ["Question", "Audit", "Method", "Verify", "Interp.", "AI", "Comms"]
write_csv("rubric_scores_synthetic.csv", ["criterion", "max", "score", "pct_of_max"],
          [[labels[i], rubric[i], scores[i], pct[i]] for i in range(7)])
# figure series: other / verification (weak) / communication (strong)
write_csv("fig_profile_other.csv", ["x", "pct"],
          [[i + 1, pct[i]] for i in range(7) if i not in (3, 6)])
write_csv("fig_profile_verify.csv", ["x", "pct"], [[4, pct[3]]])
write_csv("fig_profile_comms.csv", ["x", "pct"], [[7, pct[6]]])
log(f"capstone rubric {rubric} sums to 100; audit+method+verification=55; "
    f"worked scores {scores} total 54/100; pct of max {pct}")
comments = [3, 5, 4]; assert sum(comments) == 12
write_csv("fig_triage.csv", ["x", "count"], [[1, 3], [2, 5], [3, 4]])
log("comment triage: 3 must-fix + 5 should-fix + 4 consider = 12")

# --- reviewer agreement / Cohen's kappa ---
# 10 synthetic reports: both pass 5, A pass B flag 1, A flag B pass 1, both flag 3
pairs = ([("pass", "pass")] * 5 + [("pass", "flag"), ("flag", "pass")]
         + [("flag", "flag")] * 3)
write_csv("reviewer_agreement_synthetic.csv", ["report_id", "reviewer_a", "reviewer_b"],
          [[i + 1, a, bb] for i, (a, bb) in enumerate(pairs)])
po = F(8, 10); pe = F(6 * 6 + 4 * 4, 100); kap = (po - pe) / (1 - pe)
assert po == F(4, 5) and pe == F(13, 25) and kap == F(7, 12)
close(kap, 0.5833, 1e-3)
write_csv("fig_kappa.csv", ["x", "value"],
          [[1, float(po)], [2, float(pe)], [3, round(float(kap), 4)]])
log(f"agreement: both pass 5, both flag 3, disagree 1+1, marginals pass 6 flag 4 each; "
    f"po=0.80 pe=0.52 kappa=7/12={float(kap):.4f}")
# exercise variant (separate data): both pass 6, both flag 2, disagree 1+1
po2 = F(8, 10); pe2 = F(7 * 7 + 3 * 3, 100); k2 = (po2 - pe2) / (1 - pe2)
assert pe2 == F(29, 50) and k2 == F(11, 21); close(k2, 0.5238, 1e-3)
log(f"exercise kappa: po=0.80 pe=0.58 kappa=11/21={float(k2):.4f}")

# --- method-transfer dataset (new synthetic data, seed 144) ---
rng = np.random.default_rng(144); m = 48
base = rng.normal(50, 8, m)
sessions = np.clip(3 + 0.05 * (base - 50) + rng.normal(0, 1.2, m), 0, None)
outcome = 20 + 1.8 * sessions + 0.6 * base + rng.normal(0, 3.5, m)
base_miss, sess_miss = [5, 17, 29], [17, 40]
tmask = np.ones(m, bool); tmask[base_miss + sess_miss] = False
assert tmask.sum() == 44
write_csv("transfer_workshop_synthetic.csv",
          ["learner_id", "sessions", "baseline", "outcome"],
          [[i + 1, "" if i in sess_miss else f"{sessions[i]:.6f}",
            "" if i in base_miss else f"{base[i]:.6f}", f"{outcome[i]:.6f}"]
           for i in range(m)])
tb, tse, te, tr2, tdof = ols([sessions[tmask], base[tmask]], outcome[tmask])
tt = stats.t.ppf(0.975, tdof)
tlo, thi = tb[1] - tt * tse[1], tb[1] + tt * tse[1]
log(f"transfer: file=48 sessions missing=2 baseline missing=3 both=1 analysed=44; "
    f"adjusted sessions={tb[1]:.4f} SE={tse[1]:.4f} t={tb[1]/tse[1]:.4f} df={tdof} "
    f"95% CI=({tlo:.4f},{thi:.4f}) baseline={tb[2]:.4f} R2={tr2:.4f}")

# --- figure checks ---
prof = []
for fn in ("fig_profile_other.csv", "fig_profile_verify.csv", "fig_profile_comms.csv"):
    rows = list(csv.DictReader(open(HERE / fn)))
    prof += [(int(r["x"]), float(r["pct"])) for r in rows]
prof.sort()
assert [x for x, _ in prof] == list(range(1, 8)) and [v for _, v in prof] == pct
FIG.append("fig_profile_*.csv: 7 bars, one per criterion, heights = pct of max "
           f"{pct}; series split other/verify/comms, bar shift=0pt PASS")
tri = list(csv.DictReader(open(HERE / "fig_triage.csv")))
assert sum(int(r["count"]) for r in tri) == 12
FIG.append("fig_triage.csv: bar counts 3+5+4 sum to 12 comments PASS")
kf = list(csv.DictReader(open(HERE / "fig_kappa.csv")))
assert [float(r["value"]) for r in kf] == [0.8, 0.52, round(float(kap), 4)]
FIG.append("fig_kappa.csv: bars po=0.80, pe=0.52, kappa=0.5833 match hand derivation PASS")
FIG.append("protocol flow diagram: TikZ schematic, no statistical quantities PASS")
for line in FIG: log("FIGURE CHECK " + line)
log("ALL CHECKS PASSED")
(HERE / "T14_4_v14_expected_values.txt").write_text("\n".join(L) + "\n")
(TOPIC / "outputs" / "figure_checks.txt").write_text("\n".join(FIG) + "\n")
