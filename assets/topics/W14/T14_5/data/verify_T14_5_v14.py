"""Verify Topic 14.5 v1.4 numbers; generate figure CSVs and transfer data.

Running capstone: synthetic cohort shipped as
data/capstone_synthetic.csv (240 rows, 205 complete), byte-identical to
Topic 14.1 data/capstone_synthetic.csv. Timing budget and slide rule are a suggested
design, labelled as such where introduced. Run from the topic directory:
python3 data/verify_T14_5_v14.py
"""
import pathlib, re
import numpy as np, pandas as pd
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
L, C = [], []
def log(s=""): L.append(str(s)); print(s)
def check(s): C.append(str(s)); print(s)
def close(a, b, tol=5e-4): assert abs(float(a) - float(b)) <= tol, (a, b)

def ols(d, cols=("hours", "prior")):
    X = np.column_stack([np.ones(len(d))] + [d[c].to_numpy(float) for c in cols])
    y = d["score"].to_numpy(float)
    b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b
    df = len(d) - X.shape[1]
    se = np.sqrt(np.diag((e @ e / df) * np.linalg.inv(X.T @ X)))
    tcrit = stats.t.ppf(0.975, df)
    return b, se, df, tcrit, b[1] - tcrit * se[1], b[1] + tcrit * se[1]

# --- running capstone (same cohort and model as Topic 14.1) ---
sibling = ROOT.parent / "T14_1" / "data" / "capstone_synthetic.csv"
assert sibling.exists() and sibling.read_bytes() == (DATA / "capstone_synthetic.csv").read_bytes()
d = pd.read_csv(DATA / "capstone_synthetic.csv")
assert len(d) == 240
assert d["hours"].isna().sum() == 24 and d["prior"].isna().sum() == 0
assert d["tutor"].isna().sum() == 0 and d["score"].isna().sum() == 13
assert d["holdout"].isna().sum() == 35
cc = d.dropna(subset=["hours", "prior", "tutor", "score"]); assert len(cc) == 205
b, se, df, tcrit, lo, hi = ols(cc, ("hours", "prior", "tutor"))
close(b[1], 1.4191, 1e-3); close(se[1], 0.2478, 1e-3)
close(b[2], 0.5237, 1e-3); close(b[3], 2.6922, 1e-3)
assert df == 201; close(tcrit, 1.9718, 1e-3); close(lo, 0.9305, 1e-3); close(hi, 1.9077, 1e-3)
log("capstone: rows=240 hours missing=24 prior missing=0 tutor missing=0 "
    "score missing=13 holdout blank=35 complete=205 (35 incomplete, 14.6%); "
    "byte-identical to T14_1/data/capstone_synthetic.csv")
log(f"adjusted slope hours={b[1]:.4f} SE={se[1]:.4f} t={b[1]/se[1]:.4f} df=201 "
    f"tcrit={tcrit:.4f} 95% CI=({lo:.4f}, {hi:.4f}) prior={b[2]:.4f} tutor={b[3]:.4f}")
errs = (abs(b[1] - 1.4), abs(lo - 0.9), abs(hi - 1.9))
log(f"spoken rounding: {b[1]:.4f} -> about 1.4 (error {errs[0]:.4f} <= 0.05); "
    f"CI ({lo:.4f}, {hi:.4f}) -> roughly 0.9 to 1.9 "
    f"(errors {errs[1]:.4f}, {errs[2]:.4f}, both <= 0.05)")
assert max(errs) <= 0.05 and 0 < lo and hi < 2.0 < 3.0

# --- timing / word budgets (suggested segment split) ---
secs = [30, 45, 90, 60, 45, 30]; assert sum(secs) == 300
assert 130 * 5 == 650 and 150 * 5 == 750
close(650 / 160, 4.0625); close(100 / 750, 0.1333, 1e-3)
log(f"suggested timing {secs} sums to 300 s; words 130x5=650, 150x5=750, cut 100 = 13.3%; 650 words at 160 wpm = 4.06 min")
log(f"segment words at 130 wpm: {[round(s*130/60,1) for s in secs]} sum 650")

opening = ("Should students be required to revise an extra hour? We looked "
 "at records for 240 students in this synthetic cohort; 205 had complete "
 "information. Comparing students with similar starting scores and the same "
 "tutoring status, those who revised an hour more scored about 1.4 points "
 "higher, plausibly 0.9 to 1.9 points. But nobody was assigned revision "
 "time, so this does not show requiring the hour would raise anyone's score.")
assert len(opening.split()) == 69
close(69 / 130 * 60, 31.85, 0.01); close(69 / 130, 0.5308, 1e-3)
ai_script = "Science proves an extra study hour boosts scores by 1.42 points for every student. Schools should act now."
assert len(ai_script.split()) == 18; close(18 / 130 * 60, 8.31, 0.01)
log("opening: 69 words = 0.53 min (31.8 s) at 130 wpm; illustrative AI script 18 words (8.3 s)")

# --- exercises (separate numbers from worked examples) ---
close(780 / 125, 6.24); assert 125 * 5 == 625; close(155 / 780, 0.1987, 1e-3)
close(40 / 60 * 125, 83.33, 0.01)
assert abs(2.96-3)<=0.5 and abs(1.84-1.8)<=0.05 and abs(4.18-4.2)<=0.05
log("exercise refuse (stipulated): 41 of 48 complete, slope 2.96 -> about 3, CI (1.84, 4.18) -> roughly 1.8 to 4.2")
log("exercise: 780 words at 125 wpm = 6.24 min; budget 625; cut 155 = 19.9%; 40 s at 125 wpm = 83 words")

# --- transfer dataset (new synthetic, seed 145) ---
rng = np.random.default_rng(145); n = 48
prior = rng.normal(55, 9, n)
hours = np.clip(1.5 + 0.05 * (prior - 55) + rng.normal(0, 1.2, n), 0, None)
score = 30 + 1.8 * hours + 0.5 * prior + rng.normal(0, 3.5, n)
t = pd.DataFrame({"student_id": range(1, n + 1), "hours": hours, "prior": prior, "score": score})
t.loc[[4, 17, 29], "prior"] = np.nan
t.loc[[9, 29, 38], "hours"] = np.nan
t.round(6).to_csv(DATA / "library_transfer_synthetic.csv", index=False)
tc = t.dropna(); assert len(tc) == 43
tb, tse, tdf, ttcrit, tlo, thi = ols(tc)
log(f"transfer: rows=48 hours missing=3 prior missing=3 complete=43; slope={tb[1]:.4f} "
    f"SE={tse[1]:.4f} df={tdf} 95% CI=({tlo:.4f}, {thi:.4f}) prior={tb[2]:.4f}")

# --- figure CSVs (plotted with \addplot table; no hand-typed coordinates) ---
pd.DataFrame({"x": [0, 1], "n": [205, 35]}).to_csv(DATA / "fig_denominator.csv", index=False)
rates = np.arange(100, 176, 5)
pd.DataFrame({"wpm": rates, "min650": 650 / rates, "min750": 750 / rates, "five": 5.0}).to_csv(
    DATA / "fig_word_budget.csv", index=False)
pd.DataFrame({"x": range(6), "seconds": secs}).to_csv(DATA / "fig_timing_budget.csv", index=False)
pd.DataFrame({"y": [1, 0], "est": [b[1], 1.4], "lo": [lo, 0.9], "hi": [hi, 1.9]}).to_csv(
    DATA / "fig_claim_interval.csv", index=False)
cc[["hours", "score"]].round(6).to_csv(DATA / "fig_briefing_scatter.csv", index=False)

# --- automated figure / slide checks ---
check("figure checks (Topic 14.5 v1.4):")
den = pd.read_csv(DATA / "fig_denominator.csv")
assert den["n"].sum() == 240 and list(den["n"]) == [205, 35]
check("denominator bars 205+35=240, one bar per category PASS")
wb = pd.read_csv(DATA / "fig_word_budget.csv")
row = wb[wb.wpm == 130].iloc[0]; close(row.min650, 5.0); close(row.min750, 750 / 130)
row = wb[wb.wpm == 150].iloc[0]; close(row.min750, 5.0)
check("word-budget lines: 650 words = 5.00 min at 130 wpm; 750 = 5.00 min at 150 wpm PASS")
tbcsv = pd.read_csv(DATA / "fig_timing_budget.csv")
assert tbcsv["seconds"].sum() == 300 and len(tbcsv) == 6
check("timing bars sum to 300 s, one bar per segment PASS")
ci = pd.read_csv(DATA / "fig_claim_interval.csv")
close(ci.est[0], b[1], 1e-6); close(ci.lo[0], lo, 1e-6); close(ci.hi[0], hi, 1e-6)
assert list(ci.iloc[1][["est", "lo", "hi"]]) == [1.4, 0.9, 1.9]
check("claim interval endpoints match recomputed CI; spoken row 1.4 (0.9, 1.9) PASS")
sc = pd.read_csv(DATA / "fig_briefing_scatter.csv")
assert len(sc) == 205
assert np.allclose(sc["hours"], cc["hours"], atol=1e-6) and np.allclose(sc["score"], cc["score"], atol=1e-6)
check("scatter points = 205 complete cases, match shipped data PASS")

tex = (ROOT / "content.tex").read_text() if (ROOT / "content.tex").exists() else ""
if tex:
    assert "bar shift=0pt" in tex
    for bad in ["Read:", "Source:", "SYNTHETIC", "jamovi", "instructor-to-confirm",
                "instructor still has to confirm", "PROPOSED", "Specification",
                "capstone_briefing", "2.22", "\\FSAnswer"]:
        assert bad not in tex, bad
    assert not re.search(r"\bP\.\d", tex), "hard-coded P.xx found"
    assert tex.count("\\FSID{") == tex.count("\\begin{frame}")
    check("slide guards: bar shift=0pt; no Read:/Source:/caps badge/P.xx/placeholders; FSID every frame PASS")
    for out in ["briefing-R.txt", "briefing-python.txt", "transfer-R.txt", "transfer-python.txt"]:
        p = ROOT / "outputs" / out
        assert p.exists(), out
    rtxt = (ROOT / "outputs/briefing-R.txt").read_text()
    assert "1.4191" in rtxt and "205 of 240" in rtxt
    check("outputs present; briefing outputs carry slope 1.4191 and n=205 of 240 PASS")

log("ALL CHECKS PASSED")
(DATA / "T14_5_v14_expected_values.txt").write_text("\n".join(L) + "\n")
(ROOT / "outputs").mkdir(exist_ok=True)
(ROOT / "outputs/figure_checks.txt").write_text("\n".join(C) + "\n")
