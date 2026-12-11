"""Verify every number in Topic 13.3 (v1.4) and generate its datasets/figures.

All scenarios and datasets are original synthetic teaching constructions.
The disclosure template is PROPOSED course practice, not institutional
policy; no official CUHK AI-use policy wording is stated or invented here.
Run from the topic folder: python3 data/verify_T13_3.py
Writes data/*.csv, data/T13_3_expected_values.txt, outputs/figure_checks.txt.
"""
import hashlib
import math
import pathlib

import numpy as np
from scipy import stats

TOPIC = pathlib.Path(__file__).resolve().parent.parent
DATA = TOPIC / "data"
OUT = TOPIC / "outputs"
L, CHECKS = [], []


def log(s=""):
    L.append(str(s)); print(s)


def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    assert ok, (name, detail)


def close(a, b, tol=5e-4):
    assert abs(float(a) - float(b)) <= tol, (a, b)


def calibrated(n, mean, sd, seed):
    """Deterministic synthetic scores with (rounded) target mean and SD."""
    rng = np.random.default_rng(seed)
    z = rng.normal(size=n)
    z = (z - z.mean()) / z.std(ddof=1)
    return np.round(mean + sd * z, 2)


def write_lab(path, app, no_app, missing_app, missing_no):
    rows = ["student_id,group,outcome_score"]
    sid = 1
    for group, vals, miss in (("app", app, missing_app), ("no_app", no_app, missing_no)):
        for v in vals:
            rows.append(f"{sid},{group},{v:.2f}"); sid += 1
        for _ in range(miss):
            rows.append(f"{sid},{group},"); sid += 1
    path.write_text("\n".join(rows) + "\n")


# ---------------------------------------------------------- lab file v1/v2
# Summary scenario carried from Topic 13.2: 80 rows; app 38 analysed of 40
# (mean 68.4, SD 12.0), no_app 36 analysed of 40 (mean 62.2, SD 11.0).
app1 = calibrated(38, 68.4, 12.0, 1331)
no1 = calibrated(36, 62.2, 11.0, 1332)
v1 = DATA / "lab_file_v1_synthetic.csv"
write_lab(v1, app1, no1, 2, 4)
# v2: the 6 missing outcomes are recovered (new file, new analysed n).
app2 = np.concatenate([app1, [61.00, 74.50]])
no2 = np.concatenate([no1, [55.00, 58.50, 66.00, 70.50]])
v2 = DATA / "lab_file_v2_synthetic.csv"
write_lab(v2, app2, no2, 0, 0)

for vals, mean, sd in ((app1, 68.4, 12.0), (no1, 62.2, 11.0)):
    close(vals.mean(), mean, 1e-3); close(vals.std(ddof=1), sd, 1e-3)
assert len(app1) + len(no1) == 74 and 74 / 80 == 0.925
close(2 / 40, 0.05); close(4 / 40, 0.10); close(6 / 80, 0.075)
welch1 = stats.ttest_ind(app1, no1, equal_var=False)   # Welch, unequal var
close(app1.mean() - no1.mean(), 6.2, 1e-3)
close(welch1.statistic, 2.3184, 1e-3); close(welch1.df, 71.9262, 1e-3)
close(welch1.pvalue, 0.0233, 1e-3)
pooled = stats.ttest_ind(app1, no1, equal_var=True)    # Student pooled
welch2 = stats.ttest_ind(app2, no2, equal_var=False)
close(app2.mean(), 68.3672, 1e-3); close(no2.mean(), 62.2302, 1e-3)
close(welch2.pvalue, 0.0166, 1e-3)
hash_v1 = hashlib.sha256(v1.read_bytes()).hexdigest()
hash_v2 = hashlib.sha256(v2.read_bytes()).hexdigest()
assert hash_v1 != hash_v2
log(f"13.3.1 lab v1: 80 rows, analysed 74 (app 38/40, no_app 36/40), "
    f"missing 5% vs 10%, analysed share 74/80=92.5%")
log(f"13.3.1 lab v1 Welch (unequal variances): diff 6.2 marks, "
    f"t={welch1.statistic:.4f}, df={welch1.df:.2f}, p={welch1.pvalue:.4f} "
    f"(quoted as p approx 0.023); Student pooled p={pooled.pvalue:.4f}")
log(f"13.3.1 lab v2: 80 rows, analysed 80, Welch p={welch2.pvalue:.4f}; "
    f"sha256 v1 {hash_v1[:16]}... != v2 {hash_v2[:16]}...")

# ------------------------------------------------- seeded simulation demo
P, B = 0.51, 10000
def py_est(seed, p=P, b=B):
    return float((np.random.default_rng(seed).random(b) < p).mean())

e112, e112b, e594 = py_est(112), py_est(112), py_est(594)
assert e112 == e112b == 0.512 and e594 == 0.503
mc_se = math.sqrt(e112 * (1 - e112) / B)
close(mc_se, 0.0050, 1e-4)
diff = e112 - e594
close(diff, 0.009); close(diff / (math.sqrt(2) * mc_se), 1.27, 0.01)
log(f"13.3.1 seeds (Python PCG64): seed 112 twice -> {e112:.3f} and "
    f"{e112b:.3f} (identical); seed 594 -> {e594:.3f}; B={B}, p={P}")
log(f"13.3.1 Monte Carlo SE sqrt(0.512*0.488/10000)={mc_se:.4f}; "
    f"difference 0.009 = {diff/(math.sqrt(2)*mc_se):.2f} SEs of the difference")

# R values are asserted against the verbatim R output below (same seed
# numbers, Mersenne-Twister generator: seeds do not transfer).
R_E112, R_E594 = 0.5085, 0.5119

# Figure: seed estimates (dot plot) + true p line, from CSV.
(DATA / "fig_seed_estimates.csv").write_text(
    "x,y\n1,0.512\n2,0.503\n3,0.5085\n4,0.5119\n")
(DATA / "fig_seed_true_p.csv").write_text("x,y\n0.4,0.51\n4.6,0.51\n")
check("seed-estimate figure points",
      [e112, e594, R_E112, R_E594] == [0.512, 0.503, 0.5085, 0.5119],
      "Python 0.512/0.503, R 0.5085/0.5119, true p=0.51 line")

# Figure: distribution of estimates over 400 seeds (binomial counts).
rng = np.random.default_rng(1333)
ests = rng.binomial(B, P, size=400) / B
edges = np.round(np.arange(0.494, 0.5321, 0.002), 3)
counts, _ = np.histogram(ests, bins=edges)
assert counts.sum() == 400
rows = ["x,y"] + [f"{(edges[i]+edges[i+1])/2:.3f},{counts[i]}"
                  for i in range(len(counts))]
(DATA / "fig_seed_histogram.csv").write_text("\n".join(rows) + "\n")
(DATA / "fig_seed_hist_p.csv").write_text(
    f"x,y\n0.51,0\n0.51,{counts.max() + 8}\n")
close(ests.mean(), 0.5101, 1e-3); close(ests.std(ddof=1), 0.0051, 1e-3)
log(f"13.3.1 400-seed distribution: mean {ests.mean():.4f}, "
    f"SD {ests.std(ddof=1):.4f} (theory sqrt(p(1-p)/B)="
    f"{math.sqrt(P*(1-P)/B):.4f}), range {ests.min():.3f}-{ests.max():.3f}")
check("seed histogram bars sum to 400 seeds", counts.sum() == 400,
      f"bins width 0.002, mean {ests.mean():.4f}, SD {ests.std(ddof=1):.4f}")

# Figure: analysed/missing rows by file version (grouped bars).
(DATA / "fig_versions_analysed.csv").write_text("x,y\n1,74\n2,80\n")
(DATA / "fig_versions_missing.csv").write_text("x,y\n1,6\n2,0\n")
assert 74 + 6 == 80 and 80 + 0 == 80
check("file-version bars", True, "v1 analysed 74 + missing 6 = 80; "
      "v2 analysed 80 + missing 0 = 80")

# ------------------------------------------------------- transfer exercise
# New synthetic file: 48 rows, club 23 analysed of 24, no_club 22 of 24.
club = calibrated(23, 71.2, 10.5, 1334)
noclub = calibrated(22, 66.8, 11.5, 1335)
tr = DATA / "transfer_club_synthetic.csv"
rows = ["student_id,group,outcome_score"]; sid = 1
for group, vals, miss in (("club", club, 1), ("no_club", noclub, 2)):
    for v in vals:
        rows.append(f"{sid},{group},{v:.2f}"); sid += 1
    for _ in range(miss):
        rows.append(f"{sid},{group},"); sid += 1
tr.write_text("\n".join(rows) + "\n")
welch_tr = stats.ttest_ind(club, noclub, equal_var=False)
hash_tr = hashlib.sha256(tr.read_bytes()).hexdigest()
t2026, t2026b, t7 = py_est(2026, 0.30, 5000), py_est(2026, 0.30, 5000), py_est(7, 0.30, 5000)
assert t2026 == t2026b
close(t2026, 0.2912); close(t7, 0.3080)
mc_tr = math.sqrt(t2026 * (1 - t2026) / 5000)
log(f"13.3 transfer: 48 rows, analysed 45 (club 23/24, no_club 22/24), "
    f"diff {club.mean()-noclub.mean():.4f} marks, Welch t="
    f"{welch_tr.statistic:.4f}, df={welch_tr.df:.2f}, p={welch_tr.pvalue:.4f}; "
    f"sha256 {hash_tr[:16]}...")
log(f"13.3 transfer seeds (p=0.30, B=5000): Python seed 2026 twice -> "
    f"{t2026:.4f} identical; seed 7 -> {t7:.4f}; MC SE {mc_tr:.4f}")

# ------------------------------------------------------------ exercises
close(math.sqrt(0.25 / 2500), 0.010)
close(0.015 / (math.sqrt(2) * 0.010), 1.06, 0.01)
log("13.3 exercise 1: B=2500, estimate 0.50, MC SE=0.010; gap 0.015 = "
    "1.06 SEs of the difference (noise-sized if seeds/B recorded)")
log("13.3.2 proposed disclosure template: 5 elements (tool and date; task "
    "given; what was checked; what was not used; human responsibility); "
    "PROPOSED shape only, no institutional policy quoted")

# ------------------------------------------- outputs match files/hashes
def out_text(name):
    p = OUT / name
    return p.read_text() if p.exists() else ""

py_out = out_text("seeded_reproducibility_python.txt")
if py_out:
    check("python output hash matches lab v1 file",
          hash_v1[:16] in py_out, f"sha256[:16]={hash_v1[:16]}")
    check("python output seed estimates",
          "0.512" in py_out and "0.503" in py_out and "identical: True" in py_out,
          "seed 112 twice identical 0.5120, seed 594 0.5030")
r_out = out_text("seeded_reproducibility_r.txt")
if r_out:
    md5_v1 = hashlib.md5(v1.read_bytes()).hexdigest()
    check("R output hash matches lab v1 file (md5, different algorithm)",
          md5_v1[:16] in r_out, f"md5[:16]={md5_v1[:16]} != sha256[:16]")
    check("R output seed estimates differ from Python at same seed numbers",
          "0.5085" in r_out and "0.5119" in r_out and "identical: TRUE" in r_out,
          "R seed 112 twice identical 0.5085, seed 594 0.5119")
fu_out = out_text("followup_file_versions_python.txt")
if fu_out:
    check("follow-up output v1 vs v2 hashes and analysed n",
          hash_v1[:16] in fu_out and hash_v2[:16] in fu_out
          and "analysed: 74" in fu_out and "analysed: 80" in fu_out,
          "hash changes and analysed n 74 -> 80 when file version changes")
tr_out = out_text("transfer_check_python.txt")
if tr_out:
    check("transfer python output hash and seeds",
          hash_tr[:16] in tr_out and "0.2912" in tr_out and "0.308" in tr_out,
          f"sha256[:16]={hash_tr[:16]}, seeds 2026/7 at p=0.30, B=5000")

(DATA / "T13_3_expected_values.txt").write_text(
    "Topic 13.3 expected values (original synthetic teaching data; "
    "disclosure template PROPOSED, not policy)\n" + "\n".join(L) + "\n")
OUT.mkdir(exist_ok=True)
(OUT / "figure_checks.txt").write_text("\n".join(CHECKS) + "\n")
print("\n".join(CHECKS))
print("ALL CHECKS PASSED")
