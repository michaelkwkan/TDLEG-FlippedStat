"""Assert every number in Topic 3.5 v1.4 (run from topic folder)."""
import csv, math, statistics as st

def read(path):
    return list(csv.DictReader(open(path)))

def quantile(x, p, kind):
    """R type 7 (linear, h=(n-1)p+1) and type 6 (h=(n+1)p), 1-based h."""
    x = sorted(x); n = len(x)
    h = (n - 1) * p + 1 if kind == 7 else (n + 1) * p
    lo = max(1, min(n, math.floor(h))); hi = max(1, min(n, lo + 1))
    return x[lo - 1] + (h - lo) * (x[hi - 1] - x[lo - 1])

def iqr(x, kind):
    return quantile(x, 0.75, kind) - quantile(x, 0.25, kind)

# --- shipped CSVs are exactly the slide datasets ---
scores = read("data/scores_synthetic.csv")
g1 = [int(r["score_marks"]) for r in scores if r["group"] == "group1"]
g2 = [int(r["score_marks"]) for r in scores if r["group"] == "group2"]
assert g1 == [62, 64, 65, 66, 68] and g2 == [45, 55, 65, 75, 85]
eight = [int(r["value"]) for r in read("data/eight_values.csv")]
assert eight == [1, 2, 3, 3, 5, 6, 7, 9]
bus = read("data/bus_routes_synthetic.csv")
assert len(bus) == 22 and sum(int(r["trip_min"]) == -99 for r in bus) == 2
route_a = [int(r["trip_min"]) for r in bus if r["route"] == "A" and int(r["trip_min"]) != -99]
route_b = [int(r["trip_min"]) for r in bus if r["route"] == "B" and int(r["trip_min"]) != -99]
assert route_a == [16, 18, 21, 23, 24, 24, 25, 27, 30, 32]
assert route_b == [30, 33, 36, 38, 40, 40, 42, 44, 47, 50]
exercise = [int(r["value"]) for r in read("data/exercise_values.csv")]
assert exercise == [2, 4, 4, 4, 5, 5, 7, 9]  # separate from worked examples

# --- introduction / range / IQR ---
for g, rng, iqr_halves, iqr7 in ((g1, 6, 4, 2.0), (g2, 40, 30, 20.0)):
    assert st.mean(g) == 65 and max(g) - min(g) == rng
    assert iqr(g, 6) == iqr_halves      # median-of-halves values on slides
    assert iqr(g, 7) == iqr7            # R IQR() / numpy linear default
assert st.variance(g1) == 5 and round(st.stdev(g1), 2) == 2.24
assert st.variance(g2) == 250 and round(st.stdev(g2), 2) == 15.81

# --- eight values: deviations, variance, computational formula ---
dev = [v - 4.5 for v in eight]
assert dev == [-3.5, -2.5, -1.5, -1.5, 0.5, 1.5, 2.5, 4.5]
assert sum(dev) == 0 and sum(d * d for d in dev) == 52
assert sum(v * v for v in eight) == 214 and 8 * 4.5 ** 2 == 162
assert round(st.variance(eight), 2) == 7.43 and round(st.stdev(eight), 2) == 2.73
assert st.pvariance(eight) == 6.5 and round(st.pstdev(eight), 2) == 2.55
assert max(eight) - min(eight) == 8 and iqr(eight, 7) == 3.5 and iqr(eight, 6) == 4.5
assert round(st.stdev(eight) / st.mean(eight) * 100, 1) == 60.6

# --- n-1 correction figure ---
extra = {n: (math.sqrt(n / (n - 1)) - 1) * 100 for n in (2, 4, 8, 20, 100)}
assert [round(extra[n], 1) for n in (2, 4, 8, 20, 100)] == [41.4, 15.5, 6.9, 2.6, 0.5]

# --- shifting/scaling + CV examples ---
assert 1.8 * 3 == 5.4                      # Celsius -> Fahrenheit SD
commute = read("data/commute_summary_synthetic.csv")[0]
assert int(commute["n"]) == 58
assert round(float(commute["sd_min"]) / float(commute["mean_min"]) * 100, 1) == 44.4
loan = read("data/loan50_cited_summary.csv")[0]
assert float(loan["mean_percent"]) == 11.57 and float(loan["sd_percent"]) == 5.05

# --- bus routes: absolute vs relative, buffers, IQRs ---
for route, mean, var, sd, cv, buf, i7, i6 in (
        (route_a, 24, 24.44, 4.94, 20.6, 33.9, 5.0, 7.5),
        (route_b, 40, 37.56, 6.13, 15.3, 52.3, 7.0, 9.5)):
    assert len(route) == 10 and st.mean(route) == mean and st.median(route) == mean
    assert round(st.variance(route), 2) == var and round(st.stdev(route), 2) == sd
    assert round(st.stdev(route) / mean * 100, 1) == cv
    assert round(mean + 2 * st.stdev(route), 1) == buf
    assert iqr(route, 7) == i7 and iqr(route, 6) == i6
assert st.stdev(route_b) > st.stdev(route_a)          # B more variable absolutely
assert st.stdev(route_a) / 24 > st.stdev(route_b) / 40  # A relatively

# --- exercises (separate data) ---
assert st.mean(exercise) == 5 and sum(v * v for v in exercise) == 232
assert 232 - 8 * 25 == 32
assert round(st.stdev(exercise), 2) == 2.14 and st.pstdev(exercise) == 2
assert round(0.8 * 12, 10) == 9.6                                # rescaled marks SD

# --- verbatim outputs shipped and contain headline numbers ---
for f in ["outputs/spread_measures_r.txt", "outputs/spread_measures_python.txt"]:
    t = open(f).read()
    for needle in ["22", "2.73", "2.55", "4.94", "6.13", "20.6%", "15.3%",
                   "33.9", "52.3", "60.6%"]:
        assert needle in t, (f, needle)
assert "R version 4.3.3" in open("outputs/spread_measures_r.txt").read()
assert "Python 3.12.3" in open("outputs/spread_measures_python.txt").read()

# --- figure protocol: plotted CSVs match shipped data / outputs ---
def fig(name):
    return read("data/" + name)
assert [float(r["score"]) for r in fig("fig_scores_g1.csv")] == g1
assert [float(r["score"]) for r in fig("fig_scores_g2.csv")] == g2
ri = fig("fig_range_iqr.csv")
assert float(ri[0]["range_minus"]) + float(ri[0]["range_plus"]) == 6
assert float(ri[0]["iqr_minus"]) + float(ri[0]["iqr_plus"]) == 4
assert float(ri[1]["range_minus"]) + float(ri[1]["range_plus"]) == 40
assert float(ri[1]["iqr_minus"]) + float(ri[1]["iqr_plus"]) == 30
dv = fig("fig_deviations.csv")
assert [float(r["deviation"]) for r in dv] == [-3.5, -2.5, -1.5, 0.5, 1.5, 2.5, 4.5]
assert [float(r["value"]) for r in fig("fig_eight_points.csv")] == eight
n1 = fig("fig_n1_correction.csv")
assert [round(float(r["extra_pct"]), 1) for r in n1] == [41.4, 15.5, 6.9, 2.6, 0.5]
bell = fig("fig_bell.csv")
bx = [float(r["x"]) for r in bell]; bd = [float(r["density"]) for r in bell]
area = sum((bx[i+1]-bx[i]) * (bd[i]+bd[i+1]) / 2 for i in range(len(bx)-1))
assert 0.999 < area < 1.0, area  # integrates to 1, truncated tails allowed
cvfig = [round(float(r["cv"]), 1) for r in fig("fig_cv.csv")]
assert cvfig == [15.3, 20.6, 44.4, 60.6]  # one bar per dataset, matches outputs
assert [float(r["trip"]) for r in fig("fig_bus_a.csv")] == route_a
assert [float(r["trip"]) for r in fig("fig_bus_b.csv")] == route_b
bi = fig("fig_bus_intervals.csv")
assert [round(float(r["s"]), 2) for r in bi] == [4.94, 6.13]
print("ALL CHECKS PASSED: Topic 3.5 v1.4 (incl. figure CSVs)")
