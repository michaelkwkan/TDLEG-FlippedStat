#!/usr/bin/env python3
"""Canonical v1.4 verify for Topic 9.7.
Merges retired verify_T9_6_T9_7.py (9.7 part), verify_T9_7_v13.py numeric
checks and verify_T9_7_v14.py guards, updated for the 15:36 amendments
(no Read/Source/citation slides) and figure protocol (CSV coordinates).
Figure checks proper live in verify_T9_7_figures.py.
"""
import pathlib
import math
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def pearson(x, y):
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) *
                    sum((b - my) ** 2 for b in y))
    return num / den


def ranks(v):
    """Average (mid) ranks, smallest = 1."""
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(x, y):
    return pearson(ranks(x), ranks(y))



def slope(x, y):
    mx, my = st.mean(x), st.mean(y)
    return (sum((a - mx) * (b - my) for a, b in zip(x, y)) /
            sum((a - mx) ** 2 for a in x))

def write_expected(name):
    # exactly one trailing newline, LF endings, regardless of prior content
    text = "\n".join(out).rstrip("\r\n") + "\n"
    with open(os.path.join(HERE, name), "w", newline="\n") as f:
        f.write(text)

# ------------------------------------------------------------- 9.7.1 Pearson
x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 4, 6]
mx, my = st.mean(x), st.mean(y)
assert (mx, my) == (3, 4)
sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
sxx = sum((a - mx) ** 2 for a in x)
syy = sum((b - my) ** 2 for b in y)
assert (sxy, sxx, syy) == (9, 10, 10)
close(pearson(x, y), 0.9, 1e-12)
close(sxy / sxx, 0.9, 1e-12)                 # slope b = Sxy/Sxx
# slope identity b = r * s_y/s_x (sample SDs, ratio cancels n-1)
close(pearson(x, y) * st.stdev(y) / st.stdev(x), 0.9, 1e-12)
# affine invariance: r(2x+3, -y+10) = -r(x, y)
close(pearson([2 * a + 3 for a in x], [-b + 10 for b in y]), -0.9, 1e-12)
p("9.7.1 worked r=0.9 Sxy/Sxx/Syy=9/10/10 slope0.9 affine sign flip ok")

# ------------------------------------------------------------ 9.7.2 Spearman
xh = [2, 4, 4, 6, 8, 8, 10]          # study hours, ties at 4 and 8
ys = [50, 55, 60, 60, 70, 75, 80]    # scores, tie at 60
assert ranks(xh) == [1.0, 2.5, 2.5, 4.0, 5.5, 5.5, 7.0]
assert ranks(ys) == [1.0, 2.0, 3.5, 3.5, 5.0, 6.0, 7.0]
rho = spearman(xh, ys)
close(rho, 0.963, 5e-4)
close(pearson(xh, ys), 0.967, 5e-4)
d2 = sum((a - b) ** 2 for a, b in zip(ranks(xh), ranks(ys)))
close(d2, 2.0, 1e-12)
naive = 1 - 6 * d2 / (7 * (7 ** 2 - 1))     # no-ties shortcut, misapplied
close(naive, 0.964, 5e-4)
assert abs(naive - rho) > 5e-4               # shortcut is NOT exact with ties
# no-ties shortcut derivation check on a tie-free example
xn, yn = [1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5]
d2n = sum((a - b) ** 2 for a, b in zip(ranks(xn), ranks(yn)))
assert d2n == 6
close(spearman(xn, yn), 1 - 6 * d2n / (6 * (6 ** 2 - 1)), 1e-12)
close(spearman(xn, yn), 0.829, 5e-4)
# rank sums: average ranks still sum to n(n+1)/2 even with ties
close(sum(ranks(xh)), 7 * 8 / 2, 1e-12)
close(sum(ranks(ys)), 7 * 8 / 2, 1e-12)
p("9.7.2 rho=0.963 r=0.967 sumd2=2 naive-shortcut=0.964 (not exact);",
  "no-tie check rho=0.829")

# ---------------------------------------------------------- 9.7.3 nonlinearity
xp = list(range(-5, 6))
yp = [v * v for v in xp]                       # exact parabola y = x^2
close(pearson(xp, yp), 0.0, 1e-12)
close(spearman(xp, yp), 0.0, 1e-12)
xm = list(range(1, 9))
ym = [math.log(v) for v in xm]                 # strictly increasing, curved
close(spearman(xm, ym), 1.0, 1e-12)
close(pearson(xm, ym), 0.959, 5e-4)
# transfer: saturating dose-response, strictly increasing
xd = [0, 1, 2, 4, 8, 16]
yd = [10, 18, 24, 30, 34, 36]
close(spearman(xd, yd), 1.0, 1e-12)
close(pearson(xd, yd), 0.826, 5e-4)
p("9.7.3 parabola r=0 rho=0; log r=0.959 rho=1; dose r=0.826 rho=1")

# ----------------------------------------------------- 9.7.4 restriction range
def restricted_r(rho_u, u):
    """Model-based restricted correlation, selection directly on X,
    u = SD(X restricted)/SD(X unrestricted) in (0,1]."""
    return u * rho_u / math.sqrt(1 - rho_u ** 2 + u ** 2 * rho_u ** 2)


for u, expect in [(1.0, 0.600), (0.8, 0.514), (0.6, 0.410),
                  (0.5, 0.351), (0.4, 0.287)]:
    close(restricted_r(0.6, u), expect, 5e-4)
close(restricted_r(0.8, 0.5), 0.555, 5e-4)
# attenuation is strict for 0<|rho|<1, u<1; sign preserved
assert 0 < restricted_r(0.6, 0.5) < 0.6
close(restricted_r(-0.6, 0.5), -restricted_r(0.6, 0.5), 1e-12)
# inverse correction recovers rho from r_r and u (algebra check)
rr, u = restricted_r(0.6, 0.5), 0.5
close((rr / u) / math.sqrt(1 - rr ** 2 + rr ** 2 / u ** 2), 0.6, 1e-12)
close((0.35/0.5)/math.sqrt(1-0.35**2+0.35**2/0.25), 0.60, 5e-3)  # Ex.4
# synthetic admissions-style scatter (applicants60_synthetic.csv) (seeded construction,
# coordinates rounded to 1 dp as plotted; values below are for the
# PLOTTED coordinates)
pts = [(49.0, 57.7), (48.8, 49.4), (48.7, 57.2), (57.6, 66.3), (49.7, 56.5),
       (59.0, 75.2), (54.4, 57.1), (44.4, 56.8), (46.1, 50.0), (36.9, 51.3),
       (31.7, 47.0), (68.8, 74.9), (43.4, 60.9), (43.1, 47.5), (59.6, 71.6),
       (46.9, 49.8), (69.3, 83.4), (46.6, 64.8), (54.5, 61.5), (57.2, 62.7),
       (54.5, 63.4), (42.2, 55.2), (60.0, 67.1), (46.7, 47.4), (43.0, 60.9),
       (53.2, 53.4), (55.6, 67.7), (46.7, 66.0), (68.6, 68.4), (52.0, 56.5),
       (54.8, 63.6), (36.1, 49.3), (68.2, 84.6), (44.2, 57.0), (49.3, 47.1),
       (39.5, 39.1), (49.9, 51.8), (57.7, 68.6), (46.0, 62.9), (57.7, 74.3),
       (47.8, 47.4), (54.4, 58.6), (39.1, 55.2), (34.6, 34.2), (58.5, 60.2),
       (48.0, 61.2), (58.5, 64.6), (55.3, 70.4), (56.5, 60.9), (36.5, 42.5),
       (52.6, 69.2), (42.9, 45.6), (56.9, 73.5), (72.9, 79.3), (35.7, 51.3),
       (52.5, 60.1), (67.0, 68.6), (47.8, 52.4), (61.0, 64.2), (53.6, 68.1)]
restr = [q for q in pts if q[0] >= 55]
assert len(pts) == 60 and len(restr) == 20
r_full = pearson([q[0] for q in pts], [q[1] for q in pts])
r_restr = pearson([q[0] for q in restr], [q[1] for q in restr])
close(r_full, 0.816, 5e-4)
close(r_restr, 0.610, 5e-4)
sd_full = st.pstdev([q[0] for q in pts])
sd_restr = st.pstdev([q[0] for q in restr])
close(sd_full, 9.26, 5e-3)
close(sd_restr, 5.39, 5e-3)
close(sd_restr / sd_full, 0.58, 5e-3)
# plotted coordinates must match the shipped CSV (figure protocol)
import csv as _csv
with open(os.path.join(HERE, "applicants60_synthetic.csv"), newline="") as _f:
    _rows = list(_csv.DictReader(_f))
assert [(float(r["entrance_x"]), float(r["performance_y"])) for r in _rows] == pts
p("9.7.4 formula rho=0.6: u=1/0.8/0.6/0.5/0.4 ->",
  "0.600/0.514/0.410/0.351/0.287; inverse recovers 0.6;",
  "synthetic scatter n=60 r=0.816, x>=55 n=20 r=0.610,",
  "SDx 9.26->5.39 (u=0.58)")

# -------------------------------------------------------------- 9.7.5 outliers
xb = list(range(1, 11))
yb = [5, 7, 4, 8, 6, 9, 5, 8, 7, 6]
close(pearson(xb, yb), 0.267, 5e-4)
close(spearman(xb, yb), 0.264, 5e-4)
xa, ya = xb + [25], yb + [30]                  # far point, aligned
close(pearson(xa, ya), 0.903, 5e-4)
close(spearman(xa, ya), 0.450, 5e-4)
xo, yo = xb + [25], yb + [0]                   # far point, opposed
close(pearson(xo, yo), -0.642, 5e-4)
close(spearman(xo, yo), -0.055, 5e-4)
# leave-one-out change for the aligned point
close(pearson(xa, ya) - pearson(xb, yb), 0.636, 5e-4)
close(spearman(xa, ya) - spearman(xb, yb), 0.186, 5e-4)
# exercise data
xe, ye = [2, 4, 6, 8, 10], [3, 5, 4, 8, 9]
close(pearson(xe, ye), 0.916, 5e-4)
close(spearman(xe, ye), 0.900, 5e-4)
p("9.7.5 base r=0.267 rho=0.264; +(25,30) r=0.903 rho=0.450",
  "(dr=+0.636, drho=+0.186); +(25,0) r=-0.642 rho=-0.055;",
  "exercise r=0.916 rho=0.900")


# HK energy transfer: 10 synthetic summer days
temp = [28.5, 29.2, 30.1, 30.8, 31.5, 32.2, 33.0, 33.6, 34.4, 35.1]
dem = [68, 74, 72, 81, 79, 88, 86, 93, 91, 99]
close(pearson(temp, dem), 0.963, 5e-4)
close(slope(temp, dem), 4.35, 5e-3)
intercept = st.mean(dem) - slope(temp, dem) * st.mean(temp)
close(intercept, -55.48, 5e-3)
p("9.7 energy SYNTHETIC n=10 r=0.963 slope=4.35/degC",
  "fit 4.35x-55.48")

# Football transfer: 8 synthetic teams, counter-attacking first team
poss = [38, 43, 46, 49, 52, 55, 58, 64]
pts = [44, 31, 38, 42, 47, 50, 54, 57]
close(pearson(poss, pts), 0.813, 5e-4)
close(spearman(poss, pts), 0.857, 5e-4)
close(pearson(poss[1:], pts[1:]), 0.975, 5e-4)
p("9.7 football SYNTHETIC n=8 r=0.813 rho=0.857;",
  "without counter-attacking team r=0.975")

# Typhoon transport transfer: 8 ordinary days + 1 typhoon day
rain = [0, 2, 4, 7, 10, 14, 20, 28]
delay = [4, 3, 7, 6, 11, 10, 16, 19]
close(pearson(rain, delay), 0.970, 5e-4)
close(spearman(rain, delay), 0.929, 5e-4)
close(pearson(rain + [95], delay + [55]), 0.997, 5e-4)
close(spearman(rain + [95], delay + [55]), 0.950, 5e-4)
p("9.7 transport SYNTHETIC 8 days r=0.970 rho=0.929;",
  "+typhoon (95mm,55min) r=0.997 rho=0.950")

# Restriction curve plotted points, rho = 0.6
for u, expect in [(0.2, 0.148), (0.3, 0.220), (0.4, 0.287), (0.5, 0.351),
                  (0.6, 0.410), (0.7, 0.465), (0.8, 0.514), (0.9, 0.559),
                  (1.0, 0.600)]:
    close(u * 0.6 / math.sqrt(1 - 0.36 + u * u * 0.36), expect, 5e-4)
# Dose-response straight-line fit drawn dashed
xd, yd = [0, 1, 2, 4, 8, 16], [10, 18, 24, 30, 34, 36]
close(slope(xd, yd), 1.375, 5e-4)
close(st.mean(yd) - slope(xd, yd) * st.mean(xd), 18.23, 5e-3)
p("9.7 restriction curve rho=0.6 plotted points ok;",
  "dose fit 18.23+1.375x")


# --- v1.4 guards (amended: no Read/Source/citation slides, badge, plain titles)
import csv, re
def read_norm(path):
    # robust to CRLF and to missing/extra trailing newlines
    return pathlib.Path(path).read_bytes().decode("utf-8").replace("\r\n", "\n").rstrip("\n") + "\n"
for name, n in [("heat_demand_synthetic.csv",10),("typhoon_transport_synthetic.csv",9),
 ("football_synthetic.csv",8),("applicants60_synthetic.csv",60),
 ("base_cloud_synthetic.csv",12),("ties_synthetic.csv",7),
 ("hand_example_synthetic.csv",5),("dose_response_synthetic.csv",6)]:
    rows=[r for r in csv.reader(read_norm(os.path.join(HERE,name)).splitlines()) if r]
    assert len(rows)-1 == n, (name, len(rows)-1)
    p(f"dataset {name} rows={n}")
tex = read_norm(os.path.join(HERE, "..", "content.tex"))
assert not re.search(r"P\.\d", tex), "hard-coded P.xx remains"
for banned in ["Instructor to add", "SYNTHETIC", "Thorndike", "Sackett",
               r"\FSReading", r"\FSSource", "Read:"]:
    assert banned not in tex, banned
assert not re.search(r"\{B[1-7]:", tex), "B-label title remains"
assert "bivariate normality" in tex and "efficient" in tex
frames = tex.count(r"\begin{frame}"); fsids = tex.count(r"\FSID{")
assert frames == fsids and frames > 0, (frames, fsids)
for macro in (r"\FSKey{", r"\FSConcept{", r"\FSGood{", r"\FSWarn{", r"\FSNum{"):
    assert tex.count(macro) >= 5, macro
T = os.path.join(HERE, "..")
for f in ["code/correlation_9_7.R","code/correlation_9_7.py",
          "outputs/correlation_9_7_R.txt","outputs/correlation_9_7_python.txt",
          "prompts/prompts_9_7.md"]:
    assert os.path.exists(os.path.join(T,f)), f
rout = read_norm(os.path.join(T,"outputs/correlation_9_7_R.txt"))
pyout = read_norm(os.path.join(T,"outputs/correlation_9_7_python.txt"))
# outputs reach slides verbatim via \lstinputlisting, so tokens need not be
# literal in content.tex; assert the listing inclusion instead.
assert "lstinputlisting" in tex and "correlation_9_7_R.txt" in tex
assert "lstinputlisting" in tex and "correlation_9_7_python.txt" in tex
for token in ["0.9630159","7.828e-06","0.9515152"]:
    assert token in rout, token
for token in ["0.9630159008999812","0.8158860746188136","0.9032965058739733"]:
    assert token in pyout, token
p(f"frames={frames} FSID={fsids}; outputs match slide text; no P.xx/Source/citations")

p("ALL CHECKS PASSED")
write_expected("T9_7_v14_expected_values.txt")
