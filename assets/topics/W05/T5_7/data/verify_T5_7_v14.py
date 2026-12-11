"""Assert every number in Topic 5.7 v1.4 (run from topic folder).

Also generates every plotted figure CSV (figure protocol): the bar-chart
rates are computed here from the shipped workshop tables, never hand-typed
into the .tex, and are plotted with \\addplot table.
"""
import csv
from fractions import Fraction as F

def table(path, cols):
    rows = list(csv.DictReader(open(path)))
    return [[int(r[c]) for c in cols] for r in rows]

def checks(tab):
    rt = [sum(r) for r in tab]
    ct = [sum(tab[i][j] for i in range(len(tab))) for j in range(len(tab[0]))]
    n = sum(rt)
    return rt, ct, n

# --- workshop table: independent ---
w = table("data/workshop_independent_synthetic.csv", ["pass", "fail"])
assert w == [[96, 64], [144, 96]]
rt, ct, n = checks(w)
assert (rt, ct, n) == ([160, 240], [240, 160], 400)
assert F(w[0][0], rt[0]) == F(3, 5) and F(w[1][0], rt[1]) == F(3, 5)   # 0.60, 0.60
assert F(w[0][0], n) == F(24, 100)                                    # joint 0.24
assert F(rt[0], n) * F(ct[0], n) == F(24, 100)                        # product 0.24
assert F(w[0][1], n) == F(16, 100)                                    # complement joint 0.16
assert F(rt[0], n) * F(ct[1], n) == F(16, 100)                        # 0.40 x 0.40

# --- workshop table: dependent, same margins ---
d = table("data/workshop_dependent_synthetic.csv", ["pass", "fail"])
assert d == [[112, 48], [128, 112]]
rt2, ct2, n2 = checks(d)
assert (rt2, ct2, n2) == (rt, ct, n)                                  # same margins
assert F(d[0][0], rt2[0]) == F(7, 10)                                 # 0.70
assert abs(d[1][0] / rt2[1] - 0.5333333) < 1e-6                       # approx 0.53
assert F(d[0][0], n2) == F(28, 100)                                   # joint 0.28
assert F(d[0][0], n2) - F(rt2[0], n2) * F(ct2[0], n2) == F(4, 100)    # exceeds by 0.04

# --- coin, die, pairwise, sensors, exercises (small_examples.csv) ---
sm = {(r["example"], r["quantity"]): float(r["value"])
      for r in csv.DictReader(open("data/small_examples.csv"))}
assert sm[("coin_two_tosses", "P_A_and_B")] == 0.25 == 0.5 * 0.5
assert abs(sm[("die_even_multiple3", "P_E_and_M")] - 1 / 6) < 1e-12
assert abs(sm[("die_even_multiple3", "P_E")] * sm[("die_even_multiple3", "P_M")] - 1 / 6) < 1e-12
# three coin events: pairwise 1/4 each, triple 0 != 1/8
assert F(1, 4) == F(1, 2) * F(1, 2) and F(0) != F(1, 8)
p = sm[("sensors", "P_each_fails")]
assert abs(p * p - 0.0004) < 1e-12 and abs(1 - p * p - 0.9996) < 1e-12
assert abs(2 * p * (1 - p) - 0.0392) < 1e-12
assert abs(sm[("backup_exercise", "P_each_fails")] ** 3 - 0.001) < 1e-12
pa, pb = sm[("exercise_1", "P_A")], sm[("exercise_1", "P_B")]
assert abs(pa * pb - 0.15) < 1e-12 and abs(pa + pb - pa * pb - 0.65) < 1e-12

# --- smokers by synthetic hall: expected counts under independence ---
s = list(csv.DictReader(open("data/smokers_by_hall_synthetic.csv")))
assert [r["hall"] for r in s] == ["hall_a", "hall_b", "hall_c"]
sizes = [int(r["hall_size"]) for r in s]
smokers = [int(r["smokers"]) for r in s]
assert sizes == [4373, 4736, 4912] and smokers == [223, 279, 609]
assert sum(sizes) == 14021 and sum(smokers) == 1111
assert abs(sum(smokers) / sum(sizes) - 0.079) < 0.0005                 # about 7.9%
expected = [sz * sum(smokers) / sum(sizes) for sz in sizes]
for got, want in zip(expected, [346.5, 375.3, 389.2]):
    assert abs(got - want) < 0.05, (got, want)
assert abs(sum(expected) - 1111) < 1e-9
for obs, sz, want in zip(smokers, sizes, [5.1, 5.9, 12.4]):
    assert abs(100 * obs / sz - want) < 0.05

# --- Hong Kong commute table (Part B data) ---
c = table("data/hk_commute_synthetic.csv", ["early", "late"])
assert c == [[270, 90], [180, 60]]
rt3, ct3, n3 = checks(c)
assert (rt3, ct3, n3) == ([360, 240], [450, 150], 600)
assert F(c[0][0], rt3[0]) == F(3, 4) and F(c[1][0], rt3[1]) == F(3, 4)  # 0.75, 0.75
assert F(c[0][0], n3) == F(45, 100)                                    # joint 0.45
assert F(rt3[0], n3) * F(ct3[0], n3) == F(45, 100)                     # 0.60 x 0.75
exp_c = [[rt3[i] * ct3[j] / n3 for j in range(2)] for i in range(2)]
assert exp_c == [[270.0, 90.0], [180.0, 60.0]]                         # expected = observed
assert abs(270 / 360 - 0.75) < 1e-12                                   # hand check / Excel B2

# --- verbatim outputs shipped contain the headline numbers ---
for f in ["outputs/independence_check_r.txt", "outputs/independence_check_python.txt"]:
    t = open(f).read()
    for needle in ["rows in file: 2", "missing values: 0", "grand total: 600",
                   "0.75", "joint P(MTR and early): 0.45",
                   "no randomness, so no seed is needed"]:
        assert needle in t, (f, needle)
assert "R version 4.3.3" in open("outputs/independence_check_r.txt").read()
assert "Python 3.12.3" in open("outputs/independence_check_python.txt").read()
# Python floating-point product, annotated on slides, not hidden
assert "0.44999999999999996" in open("outputs/independence_check_python.txt").read()

# --- Figure protocol: generate plotted CSVs from the shipped tables ---
tex = open("content.tex").read()

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        wtr = csv.writer(f); wtr.writerow(header); wtr.writerows(rows)
    return list(csv.DictReader(open(path)))

# Row-rate bar chart: one bar per row/category in each panel; rates from counts.
for name, tab, rates in [("independent", w, [0.60, 0.60]),
                         ("dependent", d, [0.70, 128 / 240])]:
    rows = [(i + 1, tab[i][0] / sum(tab[i])) for i in range(2)]
    fig = write_csv(f"data/fig_row_rates_{name}.csv", ["position", "pass_rate"], rows)
    assert len(fig) == 2                                               # one bar per category
    assert [float(r["pass_rate"]) for r in fig] == rates               # plotted = data
    assert sum(sum(r) for r in tab) == 400                             # counts sum to n
    assert (f"table[x=position,y=pass_rate,col sep=comma] "
            f"{{data/fig_row_rates_{name}.csv}}") in tex
# Overall-rate reference line (0.60) as a plotted table, not hand coordinates.
overall = ct[0] / n
assert overall == 0.60
fig = write_csv("data/fig_overall_rate.csv", ["x", "overall_rate"],
                [(0.4, overall), (2.6, overall)])
assert [float(r["overall_rate"]) for r in fig] == [0.60, 0.60]
assert tex.count("table[x=x,y=overall_rate,col sep=comma] {data/fig_overall_rate.csv}") == 2
assert "coordinates {" not in tex                                      # no hand coordinates
# Venn panel is a schematic (areas not to scale, stated on slide); its labels
# are the workshop probabilities asserted above: P(A)=0.40, P(B)=0.60, joint 0.24.
assert F(rt[0], n) == F(40, 100) and F(ct[0], n) == F(60, 100)
for needle in ["$0.24$", "independent: $P(A\\cap B)=0.40\\times0.60$",
               "not drawn to scale"]:
    assert needle in tex, needle

print("verify_T5_7_v14: all assertions passed")
print(f"smokers by synthetic hall, expected counts: {[round(e, 1) for e in expected]}")
