#!/usr/bin/env python3
"""Recompute T5_8 values from deck 5.8 shipped CSVs; assert vs verbatim
R/Python outputs and figure CSVs. Deck read in full 2026-12-13 (85 content
frames + titlepage; data/code/outputs/prompts read). Gated exercise and
self-study answers (F62-F71) not used or revealed. B13 missing-hypothesis
variant is an EXTENSION posed unanswered, not computed here."""
import csv, json, pathlib
from fractions import Fraction as F
V = pathlib.Path(__file__).resolve().parent.parent
DECK = pathlib.Path("/home/hatch/workspace/flippedstat/fs_slides/topics/W05/T5_8")

def rows(name):
    return list(csv.DictReader(open(DECK / "data" / name)))

def close(a, b, tol=1e-12):
    return abs(a - b) < tol

def block(prior, like, exp_joint, exp_total, exp_post):
    assert close(sum(prior), 1.0)
    joint = [p * l for p, l in zip(prior, like)]
    assert all(close(j, e) for j, e in zip(joint, exp_joint)), joint
    total = sum(joint)
    assert close(total, exp_total)
    post = [j / total for j in joint]
    assert [round(x, 3) for x in post] == exp_post, post
    assert close(sum(post), 1.0)
    return joint, total, post

# Factory (F1-F17, F24, F27-F28, F32-F33, F75-F76)
fac = rows("factory_synthetic.csv")
fprior = [float(r["prior"]) for r in fac]
flike = [float(r["p_defect_given_machine"]) for r in fac]
assert fprior == [0.50, 0.30, 0.20] and flike == [0.02, 0.04, 0.07]
fjoint, ftotal, fpost = block(fprior, flike, [0.010, 0.012, 0.014], 0.036,
                              [0.278, 0.333, 0.389])
assert [round(1000 * p) for p in fprior] == [500, 300, 200]
assert [round(1000 * j) for j in fjoint] == [10, 12, 14]
assert F(10, 36) == F(5, 18) and F(12, 36) == F(1, 3) and F(14, 36) == F(7, 18)
assert close(fprior[2] / fprior[0], 0.40) and close(flike[2] / flike[0], 3.5)
assert close(fpost[2] / fpost[0], 1.40, 1e-9)          # odds form F16-F17
assert close(1 - fpost[2], 0.611111111111, 1e-9)       # others 61.1% (F14)
assert round(100 * (1 - fpost[2]), 1) == 61.1
# transposed conditional (F24/F32): likelihood 0.07 is not posterior 0.389
assert close(flike[2], 0.07) and not close(flike[2], fpost[2], 1e-3)
# authentic case W5-4 (F75-F76): 93% = 1 - P(D|M3), no misconception gives it
assert close(1 - flike[2], 0.93)
fig = rows("fig_factory_prior_posterior.csv")
assert [float(r["prior"]) for r in fig] == fprior
assert [float(r["posterior"]) for r in fig] == [0.278, 0.333, 0.389]

# Spam transfer, two hypotheses (F18, F30-F31)
oth = rows("other_examples_synthetic.csv")
spam = [r for r in oth if r["scenario"] == "spam"]
sprior = [float(r["prior"]) for r in spam]
slike = [float(r["likelihood"]) for r in spam]
assert sprior == [0.30, 0.70] and slike == [0.80, 0.10]
sjoint, stotal, spost = block(sprior, slike, [0.24, 0.07], 0.31, [0.774, 0.226])
assert [round(1000 * j) for j in sjoint] == [240, 70]
assert round(240 / 310, 3) == 0.774
# boxes rows exist in CSV but belong to gated Exercise I (F63/F68): not used.

# Hong Kong synthetic trips (F34-F61); invented numbers, not real statistics
hk = rows("hk_trips_synthetic.csv")
hprior = [float(r["prior"]) for r in hk]
hlike = [float(r["p_late_given_mode"]) for r in hk]
assert hprior == [0.55, 0.30, 0.15] and hlike == [0.04, 0.12, 0.20]
hjoint, htotal, hpost = block(hprior, hlike, [0.022, 0.036, 0.030], 0.088,
                              [0.250, 0.409, 0.341])
assert [round(1000 * p) for p in hprior] == [550, 300, 150]
assert [round(1000 * j) for j in hjoint] == [22, 36, 30]
assert 22 / 88 == 0.25 and round(36 / 88, 3) == 0.409
fig = rows("fig_hk_prior_posterior.csv")
assert [float(r["prior"]) for r in fig] == hprior
assert [float(r["posterior"]) for r in fig] == [0.250, 0.409, 0.341]
# wrong answer: normalising late rates alone (F41, F60-F61) sums to 1 anyway
wrong = [l / sum(hlike) for l in hlike]
assert [round(x, 3) for x in wrong] == [0.111, 0.333, 0.556]
assert close(sum(wrong), 1.0)
# sensitivity follow-up (F57): East Rail late rate 0.08 flips the ranking
sjoint2, stotal2, spost2 = block(hprior, [0.08, 0.12, 0.20],
                                 [0.044, 0.036, 0.030], 0.110,
                                 [0.400, 0.327, 0.273])
assert spost2[0] > spost2[1] > spost2[2] and hpost[1] > hpost[2] > hpost[0]

# Verbatim outputs asserted, never hand-typed into values (F52-F54)
for fn in ("bayes_hk_r.txt", "bayes_hk_python.txt"):
    txt = (DECK / "outputs" / fn).read_text()
    for needle in ("rows in file: 3", "missing values: 0", "prior sum: 1.000",
                   "0.022 0.036 0.030", "P(late): 0.088",
                   "0.250 0.409 0.341", "22 36 30"):
        assert needle in txt, (fn, needle)
assert "R version 4.3.3" in (DECK / "outputs/bayes_hk_r.txt").read_text()
assert "Python 3.12.3" in (DECK / "outputs/bayes_hk_python.txt").read_text()

values = {
  "factory": {"prior": fprior, "like": flike,
              "joint": [round(j, 3) for j in fjoint], "total": round(ftotal, 3),
              "posterior": [round(x, 3) for x in fpost],
              "per1000": [500, 300, 200], "defective": [10, 12, 14],
              "defective_total": 36, "others_pct": 61.1,
              "prior_odds_m3_m1": 0.40, "likelihood_ratio_m3_m1": 3.5,
              "posterior_odds_m3_m1": 1.40, "transposed_claim": 0.07,
              "implausible_fake": 0.93},
  "spam": {"prior": sprior, "like": slike,
           "joint": [round(j, 2) for j in sjoint], "total": round(stotal, 2),
           "posterior": [round(x, 3) for x in spost],
           "word_counts": [240, 70], "word_total": 310},
  "hk": {"prior": hprior, "like": hlike,
         "joint": [round(j, 3) for j in hjoint], "total": round(htotal, 3),
         "posterior": [round(x, 3) for x in hpost],
         "per1000": [550, 300, 150], "late": [22, 36, 30], "late_total": 88,
         "wrong_normalised": [round(x, 3) for x in wrong],
         "sensitivity_joint": [round(j, 3) for j in sjoint2],
         "sensitivity_total": round(stotal2, 3),
         "sensitivity_posterior": [round(x, 3) for x in spost2]},
  "workflow": {"rows": 3, "missing": 0, "prior_sum": 1.000,
               "excel_joint": "=B2*C2", "excel_total": "=SUM(D2:D4)",
               "excel_posterior": "=D2/$D$5"},
  "source": "deck 5.8 v1.4 content.tex read in full (85 content frames + "
            "titlepage; data/code/outputs/prompts read); factory/spam/HK "
            "recomputed from shipped synthetic CSVs, asserted vs figure CSVs "
            "and verbatim R/Python outputs; gated exercise/self-study "
            "answers (F62-F71) not used; B13 missing-hypothesis variant "
            "EXTENSION, unanswered",
}
(V / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("T5_8 verify OK", values["factory"], values["hk"])
