#!/usr/bin/env python3
"""Generate + verify all Topic 12.6 synthetic data, figure CSVs, slide numbers.
Deterministic exact-count constructions (no randomness, no seed needed).
Run: python3 data/verify_T12_6_v14.py  (from topic dir or anywhere)"""
import csv, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(HERE)
def write_csv(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
def read_csv(name):
    with open(os.path.join(HERE, name)) as f: return list(csv.DictReader(f))

# ---- 12.6.1 canteen file: 2400 dissatisfied (p=.80), 2800 satisfied (p=.40)
rows = []
for i in range(2400): rows.append([f"D{i+1:04d}", 1, 0.80, 1.25])
for i in range(2800): rows.append([f"S{i+1:04d}", 0, 0.40, 2.5])
write_csv("canteen_file_synthetic.csv",
          ["diner_id", "dissatisfied", "selection_prob", "weight"], rows)
# ---- 12.6.2 districts: n=1000 each, true rate .10, detection .80/.40, false 9/900
rows = []
for dist, det in [("A", 80), ("B", 40)]:
    for i in range(100): rows.append([f"{dist}{i+1:04d}", dist, 1, 1 if i < det else 0])
    for i in range(900): rows.append([f"{dist}{101+i:04d}", dist, 0, 1 if i < 9 else 0])
write_csv("district_labels_synthetic.csv",
          ["case_id", "district", "true_y", "labelled_y"], rows)
# ---- 12.6.3 proxy: A/B n=500, Z=1 counts 400/100, selected = Z
rows = []
for grp, z1 in [("A", 400), ("B", 100)]:
    for i in range(500):
        z = 1 if i < z1 else 0
        rows.append([f"{grp}{i+1:04d}", grp, z, z])
write_csv("proxy_rule_synthetic.csv",
          ["applicant_id", "group", "proxy_z", "selected"], rows)
# ---- 12.6.4 loop rounds from 0.60
a, loop = 0.60, [(0, 0.60)]
for t in range(1, 5):
    a = a*a / (a*a + (1-a)**2); loop.append((t, round(a, 6)))
write_csv("feedback_loop_synthetic.csv", ["round", "attention_share"], loop)
# ---- transfer: Sha Tin / Tai Po clinic survey file (new data)
# recorded file: dissatisfied 900 (p=.75), satisfied 1400 (p=.35)
rows = []
for i in range(900): rows.append([f"C{i+1:04d}", 1, 0.75, round(1/0.75, 6)])
for i in range(1400): rows.append([f"C{901+i:04d}", 0, 0.35, round(1/0.35, 6)])
write_csv("clinic_file_synthetic.csv",
          ["respondent_id", "dissatisfied", "selection_prob", "weight"], rows)

# ---- figure CSVs (plotted with \addplot table; never hand-typed)
write_csv("fig_sampling.csv", ["x", "share"], [(1, 0.30), (2, round(2400/5200, 6))])
write_csv("fig_labels.csv", ["x", "rate"],
          [(1, 0.10), (2, 0.089), (3, 0.10), (4, 0.049)])
write_csv("fig_proxy.csv", ["x", "rate"], [(1, 0.80), (2, 0.20)])
write_csv("fig_loop.csv", ["round", "share"], loop)
write_csv("fig_loop_ref.csv", ["round", "share"], [(0, 0.5), (4, 0.5)])
write_csv("fig_transfer.csv", ["x", "share"],
          [(1, round(900/2300, 6)), (2, round(1200/5200, 6))])

# ---- read back and assert every slide number
c = read_csv("canteen_file_synthetic.csv"); assert len(c) == 5200
d1 = sum(int(r["dissatisfied"]) for r in c); assert d1 == 2400
file_share = d1/len(c); assert abs(file_share - 6/13) < 1e-12
wsum = sum(float(r["weight"]) for r in c)
wshare = sum(float(r["weight"])*int(r["dissatisfied"]) for r in c)/wsum
assert abs(wsum - 10000) < 1e-9 and abs(wshare - 0.30) < 1e-12
assert 2400*1.25 == 3000 and 2800*2.5 == 7000

d = read_csv("district_labels_synthetic.csv"); assert len(d) == 2000
for dist, lab, det in [("A", 89, 0.80), ("B", 49, 0.40)]:
    g = [r for r in d if r["district"] == dist]; assert len(g) == 1000
    assert sum(int(r["true_y"]) for r in g) == 100
    assert sum(int(r["labelled_y"]) for r in g) == lab
    tp = [r for r in g if r["true_y"] == "1"]
    fp = [r for r in g if r["true_y"] == "0"]
    assert abs(sum(int(r["labelled_y"]) for r in tp)/100 - det) < 1e-12
    assert sum(int(r["labelled_y"]) for r in fp) == 9  # 1% of 900
assert abs(0.089/0.049 - 1.8163265306) < 1e-9
assert abs((0.80*0.10 + 0.01*0.90) - 0.089) < 1e-12
assert abs((0.40*0.10 + 0.01*0.90) - 0.049) < 1e-12

p = read_csv("proxy_rule_synthetic.csv"); assert len(p) == 1000
for grp, sel in [("A", 400), ("B", 100)]:
    g = [r for r in p if r["group"] == grp]; assert len(g) == 500
    assert sum(int(r["selected"]) for r in g) == sel
assert 0.80/0.20 == 4.0 and abs(400/500 - 0.80) < 1e-12  # P(A|Z=1)

shares = [s for _, s in loop]
assert shares == [0.6, 0.692308, 0.835052, 0.962447, 0.99848], shares
assert abs(0.18/(0.18+0.24) - 0.428571) < 1e-6          # exercise 1
assert abs((0.75*0.12 + 0.02*0.88) - 0.1076) < 1e-12    # exercise 2
assert abs((0.50*0.12 + 0.02*0.88) - 0.0776) < 1e-12
assert abs(0.65/0.25 - 2.6) < 1e-12                      # exercise 4
a = 0.55; a = a*a/(a*a+(1-a)**2); assert abs(a - 0.599010) < 1e-6
a = a*a/(a*a+(1-a)**2); assert abs(a - 0.690548) < 1e-6  # exercise 5
# transfer numbers
t = read_csv("clinic_file_synthetic.csv"); assert len(t) == 2300
assert sum(int(r["dissatisfied"]) for r in t) == 900
tw = sum(float(r["weight"]) for r in t)
tws = sum(float(r["weight"])*int(r["dissatisfied"]) for r in t)/tw
assert abs(900/2300 - 0.391304) < 1e-6
assert abs(tw - 5200) < 1e-3 and abs(tws - 1200/5200) < 1e-6
# reserve transfer in prose: .20*.90=.18, .20*.30=.06
assert abs(0.20*0.90 - 0.18) < 1e-12 and abs(0.20*0.30 - 0.06) < 1e-12

# ---- figure checks: bar sums / points match shipped data
checks = []
fs = read_csv("fig_sampling.csv")
assert [float(r["share"]) for r in fs] == [0.30, round(2400/5200, 6)]
checks.append("fig_sampling: 2 bars, shares 0.30 and 0.461538 = 2400/5200 PASS")
fl = read_csv("fig_labels.csv")
assert [float(r["rate"]) for r in fl] == [0.10, 0.089, 0.10, 0.049]
checks.append("fig_labels: 4 bars match district counts 100/89/100/49 per 1000 PASS")
fp_ = read_csv("fig_proxy.csv")
assert [float(r["rate"]) for r in fp_] == [0.80, 0.20]
checks.append("fig_proxy: 2 bars 400/500 and 100/500, ratio 4 PASS")
flo = read_csv("fig_loop.csv")
assert [float(r["share"]) for r in flo] == shares
checks.append("fig_loop: 5 points match feedback_loop_synthetic.csv PASS")
ft = read_csv("fig_transfer.csv")
assert abs(float(ft[0]["share"]) - 900/2300) < 1e-6
assert abs(float(ft[1]["share"]) - 1200/5200) < 1e-6
checks.append("fig_transfer: 2 bars 900/2300 and 1200/5200 PASS")

# ---- annotations match outputs/*.txt (when present)
ann = {"sampling_bias": ["5200", "0.4615", "0.3000"],
       "label_bias": ["0.089", "0.049", "0.80", "0.40"],
       "proxy_rule": ["0.80", "0.20", "4.00"],
       "feedback_loop": ["0.6923", "0.8351", "0.9624", "0.9985"],
       "transfer_check": ["2300", "0.3913", "0.2308"]}
for stem, needles in ann.items():
    for lang in ["R", "python"]:
        path = os.path.join(TOPIC, "outputs", f"{stem}_{lang}.txt")
        if os.path.exists(path):
            txt = open(path).read()
            for n in needles:
                assert n in txt, (path, n)
            checks.append(f"outputs/{stem}_{lang}.txt contains {needles} PASS")

expected = """Topic 12.6 v1.4 expected values (script-asserted, deterministic)
canteen: n=5200 dissatisfied=2400 file share=0.461538 (6/13) weighted share=0.30 weight sum=10000
labels: A true=0.10 labelled=0.089 detection=0.80; B true=0.10 labelled=0.049 detection=0.40; false=9/900 each; labelled ratio=1.8163
proxy: A selected=400/500=0.80 B=100/500=0.20 ratio=4.00 P(A|Z=1)=0.80
loop from 0.60: 0.600000 0.692308 0.835052 0.962447 0.998480
exercises: 0.428571 weights 1.3333/3.3333? see deck; labelled 0.1076 vs 0.0776; proxy ratio 2.6; loop 0.55->0.599010->0.690548
transfer clinic: n=2300 dissatisfied=900 file share=0.391304 weighted share=0.230769 weight sum=5200
"""
# fix exercise-1 weights explicitly: prevalence .20, sel .90/.30 -> weights 1/0.9, 1/0.3
assert abs(1/0.9 - 1.111111) < 1e-6 and abs(1/0.3 - 3.333333) < 1e-6
expected = expected.replace("weights 1.3333/3.3333? see deck",
                            "weights 1.1111 and 3.3333")
with open(os.path.join(HERE, "T12_6_v14_expected_values.txt"), "w") as f:
    f.write(expected)
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(checks) + "\nALL CHECKS PASSED\n")
print("\n".join(checks)); print("ALL CHECKS PASSED")
