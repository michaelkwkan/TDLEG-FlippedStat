#!/usr/bin/env python3
"""Recompute every number shown in T6_5_video from deck 6.5 inputs.
Asserts against shipped synthetic CSV, figure CSVs, expected-values file
and verbatim Python/R outputs (read-only; deck verify script not run).
Gated exercise/transfer answers (F83-F86) are NOT used or computed.
Extension B15 (sigma doubled) is posed unanswered, not computed here."""
import csv, json, math, pathlib, statistics
ROOT = pathlib.Path(__file__).resolve().parents[4]
DECK = ROOT / "fs_slides/topics/W06/T6_5"
VDIR = pathlib.Path(__file__).resolve().parent.parent
ND = statistics.NormalDist()
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
phi = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
r4 = lambda x: round(x, 4)

# shipped synthetic scores
rows = list(csv.DictReader(open(DECK / "data/exam_scores_synthetic.csv")))
scores_all = [float(r["score_marks"]) for r in rows]
scores = [s for s in scores_all if s != -99]
assert len(rows) == 13 and len(scores) == 12 and scores_all.count(-99) == 1
mean = statistics.fmean(scores); sd1 = statistics.stdev(scores)
sd0 = statistics.pstdev(scores)
assert (round(mean, 2), round(sd1, 2), round(sd0, 2)) == (64.67, 15.85, 15.17)
assert max(scores) == 98
top_z = (98 - mean) / sd1
theo_top = ND.inv_cdf((12 - 0.5) / 12)
assert (round(top_z, 2), round(theo_top, 2)) == (2.10, 1.73)

# exam model N(65, 8^2), illustrative
z78 = (78 - 65) / 8
assert z78 == 1.625 and r4(1 - Phi(z78)) == 0.0521 and r4(Phi(z78)) == 0.9479
assert r4(phi(0)) == 0.3989 and Phi(0) == 0.5
emp = [round((Phi(k) - Phi(-k)) * 100, 2) for k in (1, 2, 3)]
assert emp == [68.27, 95.45, 99.73], emp
assert r4(Phi(1.96)) == 0.9750 and r4(Phi(-1.96)) == 0.0250
assert r4(Phi(-2.33)) == 0.0099
# symmetry identity checked numerically (weighted-area / mirror check)
for z in (0.5, 1.0, 1.625, 1.96, 2.33):
    assert abs(Phi(-z) - (1 - Phi(z))) < 1e-12
# shaded tail area by numeric integration vs analytic (area, not height)
N = 200000; a, b = 1.625, 8.0; h = (b - a) / N
area = h * (0.5 * phi(a) + sum(phi(a + i * h) for i in range(1, N)) + 0.5 * phi(b))
assert abs(area - (1 - Phi(1.625))) < 1e-6, area

# quantiles: forwards/backwards pair must invert
z90 = ND.inv_cdf(0.90); x90 = 65 + 8 * z90
assert round(z90, 4) == 1.2816 and round(x90, 2) == 75.25
assert abs(Phi(z90) - 0.90) < 1e-9
assert round(65 + 8 * ND.inv_cdf(0.10), 2) == 54.75  # bottom-decile trap
assert (round(65 - 1.96 * 8, 1), round(65 + 1.96 * 8, 1)) == (49.3, 80.7)

# transfers (illustrative / synthetic-invented as labelled in deck)
bolts = 2 * (1 - Phi(2)); assert r4(bolts) == 0.0455 and round(1 / bolts) == 22
assert r4(Phi((0 - 0.08) / 0.16)) == 0.3085
mei_z, jun_z = (620 - 500) / 100, (79 - 70) / 10
assert (mei_z, jun_z) == (1.2, 0.9)
assert r4(Phi(mei_z)) == 0.8849 and r4(Phi(jun_z)) == 0.8159

# binomial approximation Binomial(100, 0.5), boundary bar owns [59.5, 60.5]
exact = sum(math.comb(100, k) * 0.5 ** 100 for k in range(60, 101))
corr = 1 - Phi((59.5 - 50) / 5); uncorr = 1 - Phi((60 - 50) / 5)
assert (r4(exact), r4(corr), r4(uncorr)) == (0.0284, 0.0287, 0.0228)
assert round((exact - uncorr) / exact * 100) == 20
assert r4(1 - Phi(0.2)) == 0.4207  # illustrative AI claim rounds to 0.42
# skewed check Binomial(40, 0.1): exact vs corrected approximation
ex40 = sum(math.comb(40, k) * 0.1 ** k * 0.9 ** (40 - k) for k in range(0, 2))
ap40 = Phi((1.5 - 4) / math.sqrt(40 * 0.1 * 0.9))
assert (r4(ex40), r4(ap40)) == (0.0805, 0.0938)

# model versus shipped data
mid_obs = sum(1 for s in scores if 57 < s < 73) / 12
above_obs = sum(1 for s in scores if s > 78) / 12
below_obs = sum(1 for s in scores if s < 57) / 12
assert (round(mid_obs * 100, 1), round(above_obs * 100, 1),
        round(below_obs * 100, 1)) == (41.7, 16.7, 33.3)
assert round(sd1 / 8, 2) == 1.98
p_tail = 1 - Phi(1.625)
p_ge2 = 1 - (1 - p_tail) ** 12 - 12 * p_tail * (1 - p_tail) ** 11
assert round(p_ge2, 3) == 0.127  # tail count alone not decisive (deck F56)

# figure CSVs agree with recomputation
qq = list(csv.DictReader(open(DECK / "data/fig_qq_points.csv")))
assert len(qq) == 12 and float(qq[-1]["score"]) == 98
assert abs(float(qq[-1]["sample_z"]) - top_z) < 1e-4
assert abs(float(qq[-1]["theo"]) - theo_top) < 1e-4
bars = list(csv.DictReader(open(DECK / "data/fig_binomial_bars.csv")))
assert len(bars) == 31 and abs(sum(float(r["prob"]) for r in bars) - 0.998210) < 1e-5
for r in bars:
    k = int(r["k"])
    assert abs(float(r["prob"]) - math.comb(100, k) * 0.5 ** 100) < 1e-6
tail = list(csv.DictReader(open(DECK / "data/fig_stdnormal_tail.csv")))
assert float(tail[0]["z"]) == 1.625

# verbatim outputs + expected-values file
py = (DECK / "outputs/normal_calculations_python.txt").read_text()
rr = (DECK / "outputs/normal_calculations_r.txt").read_text()
for s in ("rows read: 13", "missing (-99): 1", "valid n: 12",
          "mean = 64.67 marks, sd (ddof=1) = 15.85 marks",
          "numpy default std (ddof=0) = 15.17 marks",
          "P(X > 78) = 0.0521", "P(57 < X < 73) = 0.6827",
          "90th percentile = 75.25 marks", "exact P(X >= 60) = 0.0284",
          "corrected approx = 0.0287", "uncorrected approx = 0.0228",
          "top score 98: sample z = 2.10, theo = 1.73"):
    assert s in py, s
for s in ("mean = 64.67 marks, sd = 15.85 marks", "P(X > 78) = 0.0521",
          "90th percentile = 75.25 marks", "exact P(X >= 60) = 0.0284"):
    assert s in rr, s
exp = (DECK / "data/T6_5_v14_expected_values.txt").read_text()
assert "ALL CHECKS PASSED" in exp and "P(Z>1.625) = 0.052081" in exp

values = {
 "exam": {"mu": 65, "sigma": 8, "score": 78, "z": z78,
          "tail": r4(1 - Phi(z78)), "below": r4(Phi(z78)),
          "phi0": r4(phi(0)), "middle_57_73": r4(Phi(1) - Phi(-1))},
 "empirical": {"within_1sd_pct": emp[0], "within_2sd_pct": emp[1],
               "within_3sd_pct": emp[2], "phi_196": r4(Phi(1.96)),
               "phi_neg_233": r4(Phi(-2.33))},
 "quantile": {"z90": round(z90, 4), "x90": round(x90, 2), "median": 65,
              "central95": [49.3, 80.7], "bottom_decile_trap": 54.75},
 "bolts": {"outside": r4(bolts), "one_in": 22},
 "returns": {"p_losing": 0.3085},
 "tests": {"mei_z": mei_z, "mei_pct": r4(Phi(mei_z)),
           "jun_z": jun_z, "jun_pct": r4(Phi(jun_z))},
 "binomial": {"n": 100, "p": 0.5, "mean": 50, "var": 25, "sd": 5,
              "exact_ge60": r4(exact), "corrected_59_5": r4(corr),
              "uncorrected_60": r4(uncorr),
              "bar_probs": [round(math.comb(100, k) * 0.5 ** 100, 6)
                            for k in range(35, 66)]},
 "skewed": {"exact_le1": r4(ex40), "corrected_approx": r4(ap40)},
 "workflow": {"rows": 13, "missing": 1, "valid_n": 12,
              "mean": round(mean, 2), "sd_ddof1": round(sd1, 2),
              "sd_ddof0": round(sd0, 2),
              "output_lines": ["rows read: 13", "missing (-99): 1",
                               "valid n: 12",
                               "P(X > 78) = 0.0521",
                               "90th percentile = 75.25 marks"]},
 "model_data": {"model_middle_pct": 68.3, "obs_middle_pct": 41.7,
                "model_above_pct": 5.2, "obs_above_pct": 16.7,
                "model_below_pct": 15.9, "obs_below_pct": 33.3,
                "sd_ratio": round(sd1 / 8, 2), "p_ge2_above": round(p_ge2, 3),
                "scores": [int(s) for s in scores]},
 "qq": {"points": [[float(r["theo"]), float(r["sample_z"])] for r in qq],
        "top_score": 98, "top_z": round(top_z, 2), "theo_top": round(theo_top, 2)},
 "audit": {"ai_sd_claim": 50, "ai_tail_claim": 0.42, "true_sd": 5},
 "source": "deck T6_5 data/exam_scores_synthetic.csv + fig CSVs; F1-F75, F87, F90-F91; gated F83-F86 not used",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("values.json written; all assertions passed")
