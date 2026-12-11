#!/usr/bin/env python3
"""Verify every number/figure for Topic E1.14 v1.4. Synthetic data only.

Generates shipped CSVs + figure CSVs, reads them back, asserts slide
numbers: proportional allocation, non-response weights, Cronbach alpha
(raw and standardised), block randomisation balance (seed 20261210),
transfer exercise, and scoped source lint.
"""
import csv, itertools, math, re
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
out = []
def log(s): out.append(s); print(s)
def close(a, b, tol=5e-3): assert abs(a - b) < tol, (a, b)

# --- Sampling frame: N=1200, n=240, respondents 168 (preserved) ---
fac = ["Arts", "Business", "Engineering", "Science"]
N_h = [300, 360, 240, 300]; n_h = [60, 72, 48, 60]; resp = [45, 50, 36, 37]
assert sum(N_h) == 1200 and sum(n_h) == 240 and sum(resp) == 168
assert [round(240 * x / 1200) for x in N_h] == n_h  # 20% each stratum
rates = [r / n for r, n in zip(resp, n_h)]
weights = [n / r for r, n in zip(resp, n_h)]
close(sum(resp) / 240, 0.70, 1e-9)
for got, want in zip(rates, [0.750, 0.694, 0.750, 0.617]): close(got, want, 1e-3)
for got, want in zip(weights, [1.333, 1.440, 1.333, 1.622]): close(got, want, 1e-3)
close(sum(r * w for r, w in zip(resp, weights)), 240.0, 1e-9)
log("frame: N=1200 (300/360/240/300), n=240 allocation 60/72/48/60 (20% each); "
    "respondents 45/50/36/37 = 168/240 = 70.0%; rates 75.0/69.4/75.0/61.7%; "
    "weights 1.333/1.440/1.333/1.622; weighted respondents sum to 240.0")
with (HERE / "strata_frame_synthetic.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["faculty", "population_Nh", "sampled_nh", "respondents"])
    for row in zip(fac, N_h, n_h, resp): wr.writerow(row)
with (HERE / "strata_frame_synthetic.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))
assert [r["faculty"] for r in rows] == fac
assert [int(r["sampled_nh"]) for r in rows] == n_h
log("strata_frame_synthetic.csv shipped and read back exact (4 rows)")

# --- Stipulated alpha example (preserved): k=5, mean r=0.40 ---
close(5 * 0.40 / (1 + 4 * 0.40), 2.0 / 2.6, 1e-12)
close(2.0 / 2.6, 0.77, 5e-3)
log("stipulated standardised alpha: k=5, mean r=0.40 -> 2.0/2.6 = 0.769 -> 0.77")

# --- Pilot questionnaire: 40 respondents, 5 items scored 1-5 ---
rng = np.random.default_rng(20261210)
lat = rng.normal(0, 1, 40); cols = []
for off, noise in [(0.2, 0.8), (0.0, 0.9), (-0.1, 0.85), (0.1, 1.0), (-0.2, 0.9)]:
    cols.append(np.clip(np.round(3.2 + off + 0.75 * lat
                                 + rng.normal(0, noise, 40)), 1, 5).astype(int))
X = np.array(cols).T
assert X.shape == (40, 5) and X.min() >= 1 and X.max() <= 5
def alpha_raw(M):
    k = M.shape[1]
    return k / (k - 1) * (1 - M.var(0, ddof=1).sum() / M.sum(1).var(ddof=1))
def alpha_std(M):
    k = M.shape[1]; C = np.corrcoef(M, rowvar=False)
    rbar = (C.sum() - k) / (k * (k - 1))
    return rbar, k * rbar / (1 + (k - 1) * rbar)
a_raw = alpha_raw(X); rbar, a_std = alpha_std(X)
close(a_raw, 0.724, 1e-3); close(rbar, 0.346, 1e-3); close(a_std, 0.726, 1e-3)
# ddof cancels in raw alpha when used consistently; mixing divisors does not
a_ddof0 = 5 / 4 * (1 - X.var(0, ddof=0).sum() / X.sum(1).var(ddof=0))
close(a_ddof0, a_raw, 1e-12)
means = X.mean(0)
for got, want in zip(means, [3.48, 3.60, 3.45, 3.58, 3.33]): close(got, want, 1e-2)
log(f"pilot items: 40x5, means {'/'.join(f'{m:.2f}' for m in means)}, "
    f"raw alpha {a_raw:.3f}, mean inter-item r {rbar:.3f}, standardised "
    f"alpha {a_std:.3f}; ddof=0 consistently gives identical raw alpha")
with (HERE / "pilot_items_synthetic.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["respondent_id", "q1", "q2", "q3", "q4", "q5"])
    for i, row in enumerate(X, 1): wr.writerow([i, *row.tolist()])
with (HERE / "pilot_items_synthetic.csv").open(newline="") as f:
    prows = list(csv.DictReader(f))
assert len(prows) == 40
assert np.array([[int(r[f"q{j}"]) for j in range(1, 6)] for r in prows]).tolist() == X.tolist()
log("pilot_items_synthetic.csv shipped and read back exact (40 rows, no missing)")

# --- Block randomisation: blocks of 4 (2A2B) within faculty, seed pinned ---
seqs = sorted(set(itertools.permutations("AABB")))
assert len(seqs) == 6
assert ["".join(s) for s in seqs] == ["AABB", "ABAB", "ABBA", "BAAB", "BABA", "BBAA"]
rng = np.random.default_rng(20261210); seq = []
for n in n_h:
    for _ in range(n // 4):
        seq.extend(rng.permutation(["A", "A", "B", "B"]).tolist())
assert len(seq) == 240 and seq.count("A") == seq.count("B") == 120
assert all(seq[i:i+4].count("A") == 2 for i in range(0, 240, 4))
starts = [0, 60, 132, 180]
for s, n in zip(starts, n_h):
    assert seq[s:s+n].count("A") == n // 2
cum = np.cumsum([1 if s == "A" else -1 for s in seq])
assert abs(cum).max() <= 2 and cum[-1] == 0
first12 = "".join(seq[:12]); assert first12 == "ABBABAABBAAB", first12
log("block randomisation (Python default_rng seed 20261210): 60 blocks of 4, "
    "every block 2A/2B, each faculty half A, total 120/120, cumulative "
    f"A-minus-B within +/-2, first 12 assignments {first12}; 6 sequences per block")
with (HERE / "fig_balance.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["enrolment_order", "cum_A_minus_B"])
    for i, c in enumerate(cum, 1): wr.writerow([i, int(c)])
deleted = [alpha_raw(np.delete(X, i, 1)) for i in range(5)]
for got, want in zip(deleted, [0.706, 0.676, 0.616, 0.687, 0.694]): close(got, want, 1e-3)
close(1 / 0.40, 2.500, 1e-12)
log("follow-ups: alpha if item deleted q1-q5 = 0.706/0.676/0.616/0.687/0.694 "
    "(q3 carries most); Science at 40% response would weight 2.500")
log("fig_balance.csv: 240 plotted points match the generated sequence; max |cum| = 2 (PASS)")

# --- Figure CSVs ---
with (HERE / "fig_allocation.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["faculty_x", "sampled"])
    for i, n in enumerate(n_h, 1): wr.writerow([i, n])
assert sum(n_h) == 240
log("fig_allocation.csv: bars 60/72/48/60 sum to n=240, one bar per faculty (PASS)")
with (HERE / "fig_response.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["faculty_x", "response_rate_pct", "weight"])
    for i, (r, w) in enumerate(zip(rates, weights), 1):
        wr.writerow([i, f"{100*r:.1f}", f"{w:.3f}"])
log("fig_response.csv: response rates 75.0/69.4/75.0/61.7% match respondents/sampled (PASS)")
with (HERE / "fig_item_means.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["item_x", "mean_score"])
    for i, m in enumerate(means, 1): wr.writerow([i, f"{m:.3f}"])
log("fig_item_means.csv: 5 item means match pilot_items_synthetic.csv (PASS)")

# --- Exercises + transfer ---
assert [round(180 * x / 900) for x in (450, 270, 180)] == [90, 54, 36]
log("exercise allocation: N=900 strata 450/270/180, n=180 -> 90/54/36 (20% each)")
# Transfer: hostel sleep survey, N=800 strata 200/300/300, n=160; pilot 30x4
assert [round(160 * x / 800) for x in (200, 300, 300)] == [40, 60, 60]
rng = np.random.default_rng(714); lat = rng.normal(0, 1, 30); cols = []
for off in [0.1, 0.0, -0.1, 0.2]:
    cols.append(np.clip(np.round(3.1 + off + 0.7 * lat
                                 + rng.normal(0, 0.9, 30)), 1, 5).astype(int))
Y = np.array(cols).T
ta = alpha_raw(Y); trbar, ta_std = alpha_std(Y)
close(ta, 0.748, 1e-3); close(trbar, 0.429, 1e-3); close(ta_std, 0.751, 1e-3)
with (HERE / "transfer_hostel_pilot_synthetic.csv").open("w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["respondent_id", "s1", "s2", "s3", "s4"])
    for i, row in enumerate(Y, 1): wr.writerow([i, *row.tolist()])
with (HERE / "transfer_hostel_pilot_synthetic.csv").open(newline="") as f:
    trows = list(csv.DictReader(f))
assert len(trows) == 30
log(f"transfer hostel survey: allocation 40/60/60 from 200/300/300 (n=160 of "
    f"N=800); pilot 30x4 raw alpha {ta:.3f}, mean r {trbar:.3f}, "
    f"standardised alpha {ta_std:.3f}; 40 blocks of 4 give 80/80")

# --- Source guards (scoped lint) ---
tex = (TOPIC / "content.tex").read_text()
main = (TOPIC / "main.tex").read_text()
assert "\\FSVersion}{v1.4}" in main and "planned" not in main
for bad in ["Read:", "Source:", "\\FSSource", "jamovi", "SYNTHETIC",
            "\\tiny", "\\scriptsize", "\\resizebox", "1.25"]:
    assert bad not in tex, bad
assert not re.search(r"P\.\d", tex), "hard-coded P.xx"
assert "E1.LO4" in tex and tex.count("\\FSPredict") >= 5
assert tex.count("\\begin{frame}") == tex.count("\\FSID{"), \
    (tex.count("\\begin{frame}"), tex.count("\\FSID{"))
assert tex.count("bar shift=0pt") >= tex.count("ybar") >= 1
heights = [float(h) for h in re.findall(r"height=([0-9.]+)cm", tex)]
assert heights and min(heights) >= 4.5, heights
for needle in ["60/72/48/60", "70.0", "0.77", "lstinputlisting",
               "outputs/design_audit_r.txt", "outputs/design_audit_python.txt",
               "Copy-Ready Prompts Appendix", "Credits and Data Sources",
               "\\ifFSselfstudy", "invented"]:
    assert needle in tex, needle
log(f"source guards PASS: frames={tex.count(chr(92)+'begin{frame}')}, "
    f"figure heights {heights} cm (all >= 4.5), bar shift=0pt on every ybar, "
    "no Read:/Source:/P.xx/jamovi/planned hours")
log("ALL CHECKS PASSED")
(HERE / "E1_14_v14_expected_values.txt").write_text("\n".join(out) + "\n")
