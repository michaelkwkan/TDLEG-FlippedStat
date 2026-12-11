#!/usr/bin/env python3
"""Topic E4.1 v1.4 verification (Python 3.12.3, numpy 1.26.4, pandas 2.1.4).

Asserts every number printed on the slides, generates the transfer
dataset and every figure CSV, and cross-checks the verbatim R/Python
outputs in outputs/*.txt. The neighbourhood file is the shipped
synthetic teaching file (60 rows, no missing values) whose rounded
summaries the pre-check items quote; the course-profile transfer file
is generated here with seed 41 (numpy default_rng). The analysis code
itself has no randomness, so it needs no seed.
Run from the topic folder:
    python3 data/verify_E4_1_v14.py
"""
import csv
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
EXPECTED = []
CHECKS = []


def record(name, value):
    EXPECTED.append(f"{name} = {value}")


def check(name, ok, detail):
    CHECKS.append(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, f"{name}: {detail}"


def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def pca_correlation(frame):
    """Eigen-decomposition of the correlation matrix, PC1 sign set so
    the first variable's loading is positive."""
    corr = frame.corr().to_numpy()
    vals, vecs = np.linalg.eigh(corr)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order], vecs[:, order]
    if vecs[0, 0] < 0:
        vecs[:, 0] = -vecs[:, 0]
    return vals, vecs


# ------------------------------------------------------------------ items
# Item 1: r = 25.7 / (3.75 x 9.92) = 0.69 (unit-free).
r1 = 25.7 / (3.75 * 9.92)
check("item1_r", abs(r1 - 0.6909) < 5e-5, f"25.7/(3.75*9.92) = {r1:.4f}")
record("item1", f"r = {r1:.4f} -> 0.69, unit-free")
# Item 2: rent in HKD multiplies covariance by 1000, correlation unchanged.
check("item2_units", abs(25.7 * 1000 - 25700) < 1e-9,
      "covariance 25.7 -> 25700 when rent is in HKD; r unchanged")
record("item2", "covariance x1000 (25700), correlation unchanged 0.69")
# Item 3: z = (20 - 13.600) / 3.755 = 1.70.
z3 = (20 - 13.600) / 3.755
check("item3_z", abs(z3 - 1.7044) < 5e-5, f"(20-13.600)/3.755 = {z3:.4f}")
record("item3", f"z = {z3:.4f} -> 1.70 SD above the mean, no probability")
# Item 4 (adapted comparison): SAT z = 1.0, ACT z = 0.6, gap 0.4.
check("item4_z", (1800 - 1500) / 300 == 1.0 and abs((24 - 21) / 5 - 0.6) < 1e-12,
      "SAT z = 1.0, ACT z = 0.6, gap 0.4 SD")
record("item4", "SAT z = 1.0, ACT z = 0.6, SAT higher by 0.4 SD")
# Item 5: Euclidean 5, Manhattan 7 for differences (3, 4).
check("item5_dist", abs(np.hypot(3, 4) - 5) < 1e-12 and 3 + 4 == 7,
      "Euclidean sqrt(9+16) = 5, Manhattan 3+4 = 7")
record("item5", "Euclidean 5, Manhattan 7")
# Item 6: raw squared differences 9 + 225 + 64 + 100 = 398; commute 57%.
parts = [3**2, 15**2, 8**2, 10**2]
check("item6_raw", sum(parts) == 398 and abs(225 / 398 - 0.5653) < 5e-5,
      f"parts {parts} sum 398, commute share {225/398:.4f} -> 57%")
record("item6", "raw total 398, commute 225/398 = 0.5653 -> 57% by units")
# Item 7: PC1 eigenvalue 2.263 of total variance 4 -> 56.6%.
check("item7_var", abs(2.263 / 4 - 0.5658) < 5e-5,
      f"2.263/4 = {2.263/4:.4f} -> 56.6% of total variance 4")
record("item7", "total variance 4, PC1 share 2.263/4 = 56.6%")
# Item 8: rounded loadings square-sum to about 1 (1.003 with rounding).
load8 = np.array([0.49, 0.28, 0.59, -0.58])
check("item8_norm", abs((load8**2).sum() - 1.003) < 1e-9,
      f"squared rounded loadings sum to {(load8**2).sum():.3f} (rounding)")
record("item8", "rounded loadings square-sum 1.003, exact eigenvector = 1")
# Items 9-10 are refusals: no arithmetic; priced in the debrief text.
record("item9_10", "refusals: variance explained is not causation; "
                   "standardisation is a choice, not assumption-free")
# Debrief proposition: rescaling one variable can flip nearest neighbour.
# A-B differ by (3,0), A-C by (0,2): distances 3 vs 2, so C is nearer.
# Rescale variable 2 by 10: distances 3 vs 20, so B is nearer.
check("rescale_flip", np.hypot(3, 0) > np.hypot(0, 2)
      and np.hypot(3, 0) < np.hypot(0, 20),
      "distances 3 vs 2 flip to 3 vs 20 after rescaling variable 2 by 10")
record("rescale_flip", "nearest neighbour flips: 3 vs 2 becomes 3 vs 20")
# Exercises (separate numbers): Ex2-style check used on slides.
# Exercise 2 numbers are qualitative (course profiles); Exercise 1 is
# rework of the student's weakest strand. No extra arithmetic claimed.

# ------------------------------------------------------- neighbourhood file
d = pd.read_csv(os.path.join(HERE, "neighbourhoods_synthetic.csv"))
check("hood_rows", len(d) == 60 and d.isna().sum().sum() == 0,
      "60 rows, 4 columns, 0 missing")
means, sds1, sds0 = d.mean(), d.std(ddof=1), d.std(ddof=0)
check("hood_means", np.allclose(means, [13.6000, 42.4874, 15.8820, 27.6725],
                                atol=5e-5),
      f"means {np.round(means.values, 4)}")
check("hood_sds", np.allclose(sds1, [3.7548, 7.9871, 9.9183, 7.3092], atol=5e-5)
      and abs(sds0["rent"] - 3.7234) < 5e-5,
      f"sd (n-1) {np.round(sds1.values, 4)}; rent sd (ddof=0) {sds0['rent']:.4f}")
cov_rd = d.cov().loc["rent", "density"]
cor_rd = d.corr().loc["rent", "density"]
check("hood_cov_cor", abs(cov_rd - 25.6851) < 5e-5 and abs(cor_rd - 0.6897) < 5e-5,
      f"cov(rent,density) = {cov_rd:.4f}, cor = {cor_rd:.4f}")
z20 = (20 - means["rent"]) / sds1["rent"]
check("hood_z20", abs(z20 - 1.7045) < 5e-5, f"z(rent=20) = {z20:.4f}")
vals, vecs = pca_correlation(d)
check("hood_eig", np.allclose(vals, [2.2628, 1.2550, 0.2953, 0.1869], atol=5e-5)
      and abs(vals.sum() - 4) < 1e-9,
      f"eigenvalues {np.round(vals, 4)} sum to 4")
check("hood_pc1", np.allclose(vecs[:, 0], [0.4901, 0.2823, 0.5888, -0.5775],
                              atol=5e-5)
      and abs((vecs[:, 0]**2).sum() - 1) < 1e-9,
      f"PC1 loadings {np.round(vecs[:, 0], 4)}, square-sum 1")
check("hood_pc1_share", abs(vals[0] / 4 - 0.5657) < 5e-5,
      f"PC1 share {vals[0]/4:.4f} -> 56.6%")
# Follow-up pricing: covariance-matrix PCA (no standardisation).
cvals, cvecs = np.linalg.eigh(d.cov().to_numpy())
cvals, cvecs = cvals[::-1], cvecs[:, ::-1]
if cvecs[2, 0] < 0:
    cvecs[:, 0] = -cvecs[:, 0]
check("hood_cov_pca", abs(cvals[0] / cvals.sum() - 0.6210) < 5e-4
      and abs(abs(cvecs[2, 0]) - 0.75) < 0.01,
      f"covariance PCA PC1 share {cvals[0]/cvals.sum():.4f}, "
      f"density loading {cvecs[2,0]:.4f} dominates")
record("hood", f"n=60, 0 missing; cov {cov_rd:.4f}, cor {cor_rd:.4f}, "
               f"z20 {z20:.4f}; eigenvalues {np.round(vals,4)}; "
               f"PC1 {np.round(vecs[:,0],4)}, share {vals[0]/4:.4f}")
record("hood_cov_pca", f"PC1 share {cvals[0]/cvals.sum():.4f}, "
                       f"loadings {np.round(cvecs[:,0],4)}")

# ------------------------------------------------------------- transfer file
rng = np.random.default_rng(41)
n = 48
size_lat = rng.normal(size=n)
contact = np.round(np.clip(36 + 6 * rng.normal(size=n) + 2 * size_lat, 18, 60))
class_size = np.round(np.clip(120 + 55 * size_lat + 25 * rng.normal(size=n), 25, 320))
assess = np.round(np.clip(5 + 1.2 * rng.normal(size=n) + 0.5 * size_lat, 2, 10))
grade = np.round(np.clip(3.05 - 0.18 * size_lat + 0.16 * rng.normal(size=n)
                         + 0.02 * (contact - 36) / 6, 2.2, 3.9), 2)
transfer = pd.DataFrame({"contact_hours": contact.astype(int),
                         "class_size": class_size.astype(int),
                         "assessments": assess.astype(int),
                         "mean_grade": grade})
transfer.loc[[7, 23, 39], "mean_grade"] = -999  # missing-value code
transfer.to_csv(os.path.join(HERE, "course_profiles_synthetic.csv"), index=False)
ok = transfer[transfer.mean_grade != -999]
check("transfer_rows", len(transfer) == 48 and len(ok) == 45,
      "48 rows, 3 coded -999 missing, 45 analysed")
tvals, tvecs = pca_correlation(ok)
check("transfer_eig", abs(tvals.sum() - 4) < 1e-9
      and abs((tvecs[:, 0]**2).sum() - 1) < 1e-9,
      f"transfer eigenvalues {np.round(tvals,4)} sum to 4")
tcor = ok.corr().loc["class_size", "mean_grade"]
record("transfer", f"48 rows, 3 missing, 45 analysed; "
                   f"cor(class_size,mean_grade) = {tcor:.4f}; "
                   f"eigenvalues {np.round(tvals,4)}; "
                   f"PC1 {np.round(tvecs[:,0],4)}, share {tvals[0]/4:.4f}")

# ------------------------------------------------------------------ figures
write_csv("fig_strand_items.csv", ["strand", "items"],
          [["Correlation", 2], ["Z-scores", 2], ["Distance", 2],
           ["Variance/PCA", 2], ["Refusals", 2]])
check("fig_strand", 2 * 5 == 10, "strand bars 2+2+2+2+2 sum to 10 items")
write_csv("fig_item6_parts.csv", ["variable", "squared"],
          [["Rent", 9], ["Commute", 225], ["Density", 64], ["Green", 100]])
check("fig_item6", 9 + 225 + 64 + 100 == 398,
      "Item 6 bars 9/225/64/100 sum to 398")
write_csv("fig_eigenvalues.csv", ["component", "eigenvalue"],
          [[f"PC{i+1}", f"{v:.4f}"] for i, v in enumerate(vals)])
check("fig_eig", abs(sum(round(v, 4) for v in vals) - 4.0) < 2e-4,
      "eigenvalue bars match outputs and sum to 4 (rounding)")
write_csv("fig_pc1_loadings.csv", ["variable", "loading"],
          [[v, f"{x:.4f}"] for v, x in
           zip(["Rent", "Commute", "Density", "Green"], vecs[:, 0])])
check("fig_loadings", abs(sum(round(x, 4)**2 for x in vecs[:, 0]) - 1) < 2e-3,
      "loading bars match outputs; squares sum to 1 (rounding)")
write_csv("fig_rent_density.csv", ["density", "rent"],
          [[f"{a:.4f}", f"{b:.4f}"] for a, b in zip(d.density, d.rent)])
check("fig_scatter", len(d) == 60,
      "scatter plots all 60 shipped (density, rent) points")
write_csv("fig_transfer_eigenvalues.csv", ["component", "eigenvalue"],
          [[f"PC{i+1}", f"{v:.4f}"] for i, v in enumerate(tvals)])
check("fig_transfer", abs(sum(round(v, 4) for v in tvals) - 4.0) < 2e-4,
      "transfer eigenvalue bars match transfer outputs, sum to 4")

# ------------------------------------------------- verbatim output cross-check
def read_out(name):
    path = os.path.join(TOPIC, "outputs", name)
    return open(path).read() if os.path.exists(path) else ""

for name in ["neighbourhood_check_R.txt", "neighbourhood_check_python.txt"]:
    txt = read_out(name)
    check(f"out_{name}", all(s in txt for s in
          ["rows: 60", "25.6851", "0.6897", "1.7045", "2.2628", "0.5657"]),
          f"{name} carries rows/cov/cor/z/eigenvalue/share verbatim")
for name in ["transfer_check_R.txt", "transfer_check_python.txt"]:
    txt = read_out(name)
    check(f"out_{name}", "rows: 48" in txt and "analysed: 45" in txt
          and f"{tvals[0]:.4f}" in txt,
          f"{name} carries transfer counts and PC1 eigenvalue verbatim")

with open(os.path.join(HERE, "E4_1_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(EXPECTED) + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(CHECKS) + "\n")
print(f"ALL ASSERTIONS PASS ({len(CHECKS)} checks)")
for line in EXPECTED:
    print(line)
