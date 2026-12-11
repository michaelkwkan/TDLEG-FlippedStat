"""Assert every number in Topic 3.3 v1.4 (run from topic folder)."""
import csv, statistics as s
from scipy.stats import trim_mean
rows = list(csv.DictReader(open("data/commute_synthetic.csv")))
x = [int(r["commute_min"]) for r in rows if int(r["commute_min"]) != -99]
assert len(rows) == 13 and len(x) == 12 and sum(x) == 390
assert s.mean(x) == 32.5 and s.median(x) == 27.5
assert trim_mean(x, 0.1) == 29.7  # floor(0.1*12)=1 removed per end
assert s.mode([r["transport_mode"] for r in rows]) == "MTR"
h = list(csv.DictReader(open("data/halls_synthetic.csv")))
w = sum(int(r["residents"]) * float(r["mean_sleep_h"]) for r in h) / 250
assert w == 6.7 and s.mean([6.5, 7.5]) == 7.0
j = [int(r["vitamin_c_mg"]) for r in csv.DictReader(open("data/assays_synthetic.csv"))]
assert j == [42, 45, 46, 47, 58] and sum(j) == 238
assert s.mean(j) == 47.6 and s.mean(sorted(j)[1:-1]) == 46.0
dpop = [int(r["population_thousands"]) for r in csv.DictReader(open("data/districts_synthetic.csv"))]
assert len(dpop) == 20 and max(dpop) == 360 and sorted(dpop)[-2] == 130
assert s.mean(dpop) == 61.65 and s.median(dpop) == 39.0
assert trim_mean(dpop, 0.1) == 44.0  # floor(0.1*20)=2 removed per end
small = [1, 2, 3, 3, 5, 6, 7, 9]
assert s.mean(small) == 4.5 and s.median(small) == 4 and s.mode(small) == 3
assert s.median([4, 6, 7, 8, 10]) == 7
ex = [2, 3, 3, 4, 8, 16]
assert s.mean(ex) == 6 and s.median(ex) == 3.5 and s.mode(ex) == 3
assert s.mean(sorted(ex)[1:-1]) == 4.5
assert (30 * 68 + 10 * 80) / 40 == 71
# outputs shipped verbatim contain the headline numbers
for f in ["outputs/centre_measures_r.txt", "outputs/centre_measures_python.txt"]:
    t = open(f).read()
    for needle in ["32.5", "27.5", "29.7", "6.7"]:
        assert needle in t, (f, needle)
assert "R version 4.3.3" in open("outputs/centre_measures_r.txt").read()
assert "Python 3.12.3" in open("outputs/centre_measures_python.txt").read()
# --- Figure protocol: generate every plotted CSV here, then assert against data ---
from collections import Counter
tex = open("content.tex").read()

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return list(csv.DictReader(open(path)))

# p22 mode chart: counts over the full numeric support 1..9 (gaps 4 and 8 kept)
balance = [int(r["value"]) for r in csv.DictReader(open("data/small_examples.csv"))
           if r["dataset"] == "balance"]
assert balance == small and len(balance) == 8
counts = Counter(balance)
mode_rows = [(v, counts.get(v, 0)) for v in range(1, 10)]
fig = write_csv("data/fig_mode_counts.csv", ["value", "count"], mode_rows)
assert [int(r["value"]) for r in fig] == list(range(1, 10))          # every tick 1-9
assert sum(int(r["count"]) for r in fig) == 8 == len(balance)        # bars sum to n
assert [(int(r["value"]), int(r["count"])) for r in fig if int(r["count"]) == 0] == [(4, 0), (8, 0)]
hl = write_csv("data/fig_mode_highlight.csv", ["value", "count"],
               [(s.mode(balance), counts[s.mode(balance)])])
assert [(int(r["value"]), int(r["count"])) for r in hl] == [(3, 2)]
assert "xtick={1,2,3,4,5,6,7,8,9}" in tex and tex.count("bar shift=0pt") >= 2
assert "table[x=value,y=count,col sep=comma] {data/fig_mode_counts.csv}" in tex
assert "table[x=value,y=count,col sep=comma] {data/fig_mode_highlight.csv}" in tex
assert "mode $=3$" in tex                                            # annotation = mode

# p32 hall bars: group means + pooled (weighted) mean, annotations match
hall_rows = [(1, float(h[0]["mean_sleep_h"])), (2, float(h[1]["mean_sleep_h"])), (3, w)]
fig = write_csv("data/fig_halls_means.csv", ["position", "mean_sleep_h"], hall_rows)
assert [float(r["mean_sleep_h"]) for r in fig] == [6.5, 7.5, 6.7]
assert "table[x=position,y=mean_sleep_h,col sep=comma] {data/fig_halls_means.csv}" in tex
for needle in ["$6.5$ ($n=200$)", "$7.5$ ($n=50$)", "$6.7$, not $7.0$"]:
    assert needle in tex, needle

# p36 sensitivity: marked point at x12=25 from sensitivity_base; annotation off the mean line
base = [int(r["value"]) for r in csv.DictReader(open("data/small_examples.csv"))
        if r["dataset"] == "sensitivity_base"]
assert sum(base) == 74 and len(base) == 11
mean25 = (sum(base) + 25) / 12; median25 = s.median(base + [25])
assert mean25 == 8.25 and median25 == 7
fig = write_csv("data/fig_sensitivity_point.csv", ["added", "mean", "median"],
                [(25, mean25, median25)])
assert [(float(r["added"]), float(r["mean"]), float(r["median"])) for r in fig] == [(25, 8.25, 7)]
assert "table[x=added,y=mean,col sep=comma] {data/fig_sensitivity_point.csv}" in tex
assert "table[x=added,y=median,col sep=comma] {data/fig_sensitivity_point.csv}" in tex
assert "ytick={6,8,10,12}" in tex                                    # decluttered y-ticks
import re
m = re.search(r"at \(axis cs:([\d.]+),([\d.]+)\) \{\$x_\{12\}=25\$: mean \$8\.25\$\}", tex)
assert m, "x12 annotation not found"
ax, ay = float(m.group(1)), float(m.group(2))
assert ay - (sum(base) + ax) / 12 > 0.8, "annotation sits on the mean line"
assert "median $7$" in tex

# p39 stacked dot plot: greedy stacking (sep 2.0 min > dot diameter ~1.4 min at plot scale)
levels, stacked = [], []
for v in sorted(x):
    for i, last in enumerate(levels):
        if v - last >= 2.0:
            levels[i] = v; stacked.append((v, i + 1)); break
    else:
        levels.append(v); stacked.append((v, len(levels)))
typical = [(v, lv) for v, lv in stacked if v <= 40]                  # slide: two long trips
long_trip = [(v, lv) for v, lv in stacked if v > 40]
assert [v for v, _ in long_trip] == [48, 75] and len(typical) == 10
for path, rows in [("data/fig_commute_dotplot_typical.csv", typical),
                   ("data/fig_commute_dotplot_long.csv", long_trip)]:
    fig = write_csv(path, ["commute_min", "stack"], rows)
    assert [(int(r["commute_min"]), int(r["stack"])) for r in fig] == rows
    assert f"table[x=commute_min,y=stack,col sep=comma] {{{path}}}" in tex
plotted = sorted(v for v, _ in typical + long_trip)
assert plotted == sorted(x) and len(plotted) == 12                   # all 12 points, = shipped data
assert len(set(stacked)) == 12                                       # no two dots share a spot
assert "median $27.5$" in tex and "mean $32.5$" in tex               # annotations = outputs
print("FIGURE CHECKS PASSED: mode bars sum 8 over 1-9; 12 commute points stacked; annotations match")
print("ALL CHECKS PASSED: Topic 3.3 v1.4")
