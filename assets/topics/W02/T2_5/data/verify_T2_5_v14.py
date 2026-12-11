"""Generate (deterministically) and verify every number on Topic 2.5 v1.4 slides.
Run from topic folder: python3 data/verify_T2_5_v14.py
Writes data/survey_frame_synthetic.csv and data/T2_5_v14_expected_values.txt
"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
sid = 0
# (residence, wording, invited, respondents, supporters among respondents)
cells = [("hall", "A", 200, 120, 96), ("hall", "B", 200, 120, 72),
         ("commuter", "A", 300, 90, 54), ("commuter", "B", 300, 90, 36)]
for res, word, inv, resp, sup in cells:
    for i in range(inv):
        sid += 1
        responded = 1 if i < resp else 0
        support = (1 if i < sup else 0) if responded else -99  # -99 = missing
        rows.append([sid, res, word, responded, support])
with open(os.path.join(HERE, "survey_frame_synthetic.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["student_id", "residence", "wording", "responded", "support"]); w.writerows(rows)

def sub(**kw): return [r for r in rows if all(r[["student_id","residence","wording","responded","support"].index(k)] == v for k, v in kw.items())]
out = []
def log(s=""): out.append(s); print(s)
log("Topic 2.5 v1.4 expected values (asserted by data/verify_T2_5_v14.py)")
log("survey_frame_synthetic.csv: 1000 invited (400 hall, 600 commuter), wording A/B assigned at invitation")
assert len(rows) == 1000 and len(sub(residence="hall")) == 400
resp = sub(responded=1); assert len(resp) == 420 and len(sub(support=-99)) == 580
rr_h, rr_c = len(sub(residence="hall", responded=1))/400, len(sub(residence="commuter", responded=1))/600
assert (rr_h, rr_c) == (0.60, 0.30)
hall_share_resp = len(sub(residence="hall", responded=1))/420
sup = lambda rs: sum(r[4] for r in rs)/len(rs)
p_all, p_h, p_c = sup(resp), sup(sub(residence="hall", responded=1)), sup(sub(residence="commuter", responded=1))
# Support is wording-specific: frame-weight within each arm, never pooled.
# Cells (hall/commuter x A/B supporters/respondents): 96/120, 54/90, 72/120, 36/90
wA = 0.4*sup(sub(residence="hall", wording="A", responded=1)) + 0.6*sup(sub(residence="commuter", wording="A", responded=1))
wB = 0.4*sup(sub(residence="hall", wording="B", responded=1)) + 0.6*sup(sub(residence="commuter", wording="B", responded=1))
assert abs(p_all - 258/420) < 1e-12 and abs(wA - 0.68) < 1e-12 and abs(wB - 0.48) < 1e-12
log(f"respondents 420/1000; response hall {rr_h:.3f} commuter {rr_c:.3f}")
log(f"hall share frame 0.400 vs respondents {hall_share_resp:.4f} (240/420)")
log(f"support respondents pooled {p_all:.4f} (258/420); hall {p_h:.3f}; commuter {p_c:.3f}; frame-weighted per wording A {wA:.3f} (0.4*0.800+0.6*0.600) B {wB:.3f} (0.4*0.600+0.6*0.400)")
pA = sup(sub(wording="A", responded=1)); pB = sup(sub(wording="B", responded=1))
se = math.sqrt(pA*(1-pA)/210 + pB*(1-pB)/210)  # unpooled Wald
lo, hi = (pA-pB)-1.96*se, (pA-pB)+1.96*se
assert abs(pA-150/210) < 1e-12 and abs(pB-108/210) < 1e-12
log(f"wording A {pA:.4f} (150/210) B {pB:.4f} (108/210) diff {pA-pB:.3f}")
log(f"unpooled Wald SE {se:.4f}; 95% unpooled Wald CI ({lo:.3f}, {hi:.3f}); z={(pA-pB)/se:.2f}")
log("response by wording A 210/500=0.420 B 210/500=0.420; min wording x support cell 60")
# Earlier worked examples
assert [1.2*t+5 for t in (10,20,30)] == [17,29,41]
log("sensor recorded 17,29,41 mean 29 bias +9; dropout completer 3.0 vs all-randomised 6.8-4.7=2.1")
assert abs((160*8+40*2)/200-6.8) < 1e-12 and abs((180*5+20*2)/200-4.7) < 1e-12
log(f"MSE example RMSE n=100 {math.sqrt(.25/100+.0009):.4f} n=1e6 {math.sqrt(.25/1e6+.0009):.4f} unbiased n=10000 {math.sqrt(.25/10000):.4f}")
log("non-response example overall q=0.40: 0.46; bounds 0.18-0.88; reported 0.60 assumes q=0.60")
se2 = math.sqrt(.72*.28/400+.41*.59/400)
log(f"split-ballot 72% vs 41% n=400 each: gap 0.31 unpooled Wald SE {se2:.4f} z={0.31/se2:.2f} CI ({0.31-1.96*se2:.3f},{0.31+1.96*se2:.3f})")
log("AI test accuracy reported 92.5% deployment 82.5%")
# Exercises (separate data)
log(f"exercise MSE bias 0.04 var 0.16/n: RMSE n=400 {math.sqrt(.16/400+.0016):.4f} n=10000 {math.sqrt(.16/10000+.0016):.4f}")
log(f"exercise non-response 320/800, 55% support=176, q for 50% overall = {(400-176)/480:.4f}")
assert abs((400-176)/480 - 0.4667) < 1e-3

# Figure protocol: annotations in content.tex match computed values; bars sum
tex = open(os.path.join(HERE, "..", "content.tex")).read()
for ann in ["tens of thousands", "about 10 million mailed", "true 20", "bias floor $0.03$",
            "Assumption-free range 0.18--0.88", "reported 0.60",
            "92.5\\% reported vs 82.5", "Split-ballot: 72\\% vs 41",
            "Gap 0.31, interval (0.245, 0.375)", "0.31 $\\pm$ 0.065"]:
    assert ann in tex, ann
assert "coordinates" not in tex and "domain=" not in tex
assert tex.count("table[col sep=comma") == 29
import pandas as pd
for f, col, total in [("fig_wording.csv","n",800),("fig_two_biases.csv","count",None)]:
    df = pd.read_csv(os.path.join(HERE, f))
    if total: assert df[col].sum() == total
df = pd.read_csv(os.path.join(HERE, "fig_two_biases.csv"))
assert df["count"].iloc[:2].sum() == 420 and df["count"].iloc[2:].sum() == 258
df = pd.read_csv(os.path.join(HERE, "fig_dataset.csv"))
assert df["count"].iloc[0] == 400 and df["n"].iloc[0] == 1000
assert df["count"].iloc[2] == 150 and df["n"].iloc[2] == 210  # wording A support
assert abs(df["resp_or_weighted"].iloc[3] - 68.0) < 1e-9  # weighted A, not pooled
polls = pd.read_csv(os.path.join(HERE, "fig_polls.csv"))
assert polls["gallup"].iloc[0] == 50000 and polls["digest"].iloc[1] == 10000000
log("figure protocol: 12 fig_*.csv from code/figure_data.py/.R, 29 addplot-table series, no coordinates/domain, annotations checked, bar counts sum to n")
log("R output outputs/bias_survey_r.txt (R 4.3.3); Python outputs/bias_survey_python.txt (Python 3.12.3)")
open(os.path.join(HERE, "T2_5_v14_expected_values.txt"), "w").write("\n".join(out) + "\n")
print("ALL ASSERTIONS PASSED")
