# Verify every number quoted in Topic 6.6 v1.4 slides. Run from topic folder.
import csv, math, random, re
from math import comb

def close(a, b, tol=5e-5):
    assert abs(a - b) < tol, (a, b)

# Dice exact + seeded runs
assert comb(6, 1) and 6 / 36 == 1 / 6
rng = random.Random(6606); hits = 0; ck = {}
for i in range(1, 2001):
    hits += rng.randint(1, 6) + rng.randint(1, 6) >= 10
    if i % 100 == 0: ck[i] = hits / i
close(ck[100], 0.110); close(ck[500], 0.166); close(ck[700], 0.1586, 1e-4)
close(ck[1000], 0.159); close(ck[2000], 0.167)
se = math.sqrt(0.159 * 0.841 / 1000); close(se, 0.0116, 1e-4)
close(0.159 - 1.96 * se, 0.136, 1e-3); close(0.159 + 1.96 * se, 0.182, 1e-3)
close((1/6 - 0.159) / se, 0.66, 0.01)
rng = random.Random(6607)
h7 = sum(rng.randint(1, 6) + rng.randint(1, 6) >= 10 for _ in range(1000))
assert h7 == 171; close(math.sqrt(0.171 * 0.829 / 1000), 0.0119, 1e-4)
# pi transfer
rng = random.Random(6616)
hp = sum((lambda a, b: a*a + b*b <= 1)(rng.random(), rng.random())
         for _ in range(10000))
assert hp == 7919
close(4 * math.sqrt(0.7919 * 0.2081 / 10000), 0.0162, 1e-4)
# Choosing B table
for s, worst, p16 in [(0.01, 2500, 1389), (0.005, 10000, 5556),
                      (0.001, 250000, 138889)]:
    assert math.ceil(0.25 / s**2) == worst
    assert math.ceil((1/6) * (5/6) / s**2) == p16
close(math.sqrt((1/6) * (5/6) / 1000), 0.0118, 1e-4)
# Rare events: B for relative SE r is (1-p)/(p r^2)
close(math.sqrt(0.98 / (1000 * 0.02)), 0.221, 1e-3)
assert math.ceil(0.98 / (0.02 * 0.01)) == 4900
assert math.ceil(0.999 / (0.001 * 0.01)) == 99900
assert math.ceil(0.999 / (0.001 * 0.0025)) == 399600
# LLN bound + AI slide
close(1 / (4 * 1000 * 0.05**2), 0.10); close(1 / (4 * 10000 * 0.05**2), 0.01)
close(math.sqrt((1/6) * (5/6) / 100), 0.0373, 1e-4)
# Shuffle data + exact referee (hypergeometric tail)
rows = list(csv.DictReader(open("data/T6_6_hk_shuffle_synthetic.csv")))
assert len(rows) == 48
assert sum(r["sex_label"] == "male" for r in rows) == 24
assert sum(int(r["shortlisted"]) for r in rows
           if r["sex_label"] == "male") == 21
assert sum(int(r["shortlisted"]) for r in rows) == 35
close(21/24 - 14/24, 7/24)
p_exact = sum(comb(35, k) * comb(13, 24 - k)
              for k in range(21, 25)) / comb(48, 24)
close(p_exact, 0.0245, 1e-4)
close(math.sqrt(0.0245 * 0.9755 / 100), 0.0155, 1e-4)
close(math.sqrt(0.0245 * 0.9755 / 10000), 0.0015, 1e-4)
# Verbatim outputs match the numbers quoted on slides
py = open("outputs/shuffle_python.txt").read()
r = open("outputs/shuffle_r.txt").read()
assert "Python 3.12.3" in py and "hits=232" in py and "phat=0.0232" in py
assert "R version 4.3.3" in r and "hits=244" in r and "phat=0.0244" in r
close(math.sqrt(0.0232 * 0.9768 / 10000), 0.00151, 1e-5)
close(abs(0.0232 - p_exact) / 0.001505, 0.86, 0.02)
close(abs(0.0244 - p_exact) / 0.001543, 0.06, 0.02)
close(1.96 * math.sqrt(2) * 0.00154, 0.0043, 1e-4)
# SD vs SE quantities
close(math.sqrt(0.0244 * 0.9756), 0.154, 1e-3)
# Var(X) hypergeometric: n=24, K=35, N=48; diff=(2X-35)/24
var_x = 24 * (35/48) * (13/48) * (24/47)
close(2 * math.sqrt(var_x) / 24, 0.130, 1e-3)
# Figure CSVs: points match seeded run; bar counts sum to B, tail = hits
fig = list(csv.DictReader(open("data/fig_running_proportion.csv")))
assert len(fig) == 20
for row in fig:
    close(float(row["phat"]), ck[int(row["B"])], 1e-6)
bars = list(csv.DictReader(open("data/fig_shuffle_x_counts.csv")))
assert sum(int(b["count"]) for b in bars) == 10000
assert sum(int(b["count"]) for b in bars if int(b["x"]) >= 21) == 232
assert len(bars) == 25 and len({b["x"] for b in bars}) == 25
# Exercises
close(74/400, 0.185); close(math.sqrt(0.185 * 0.815 / 400), 0.0194, 1e-4)
assert math.ceil(0.25 / 0.002**2) == 62500
assert math.ceil(0.16 * 0.84 / 0.002**2) == 33600
assert math.ceil(0.995 / (0.005 * 0.01)) == 19900
close(math.sqrt(0.6 * 0.4 / 2500), 0.0098, 1e-4)
p_die = 1 - (5/6)**6; close(p_die, 0.6651, 1e-4)
close(math.sqrt(p_die * (1 - p_die) / 500), 0.0211, 1e-4)
assert math.ceil(p_die * (1 - p_die) / 0.01**2) == 2228
# Method-transfer exercise: 40 files, 30 shortlisted, deal 20, hit X>=18
p_tr = sum(comb(30, k) * comb(10, 20 - k)
           for k in range(18, 21)) / comb(40, 20)
close(p_tr, 0.0324, 1e-3)
print(f"exact shuffle p={p_exact:.6f} transfer exact p={p_tr:.6f}")
print("ALL CHECKS PASSED")
