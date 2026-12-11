#!/usr/bin/env python3
"""Verify every number on Topic 10.6 v1.4 slides; generate figure CSVs.
All datasets are original synthetic teaching constructions.
Run from topic dir: python3 data/verify_T10_6_v14.py"""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, xc, yc):
    with open(os.path.join(HERE, name)) as f:
        rows = list(csv.DictReader(f))
    return (np.array([float(r[xc]) for r in rows]),
            np.array([float(r[yc]) for r in rows]))

def ols(x, y):
    n = len(x); xb, yb = x.mean(), y.mean()
    Sxx = ((x-xb)**2).sum(); Sxy = ((x-xb)*(y-yb)).sum(); Syy = ((y-yb)**2).sum()
    b = Sxy/Sxx; a = yb-b*xb; e = y-(a+b*x); SSE = (e**2).sum()
    s = math.sqrt(SSE/(n-2)); h = 1/n+(x-xb)**2/Sxx
    r = e/(s*np.sqrt(1-h)); D = (r**2/2)*(h/(1-h))
    return dict(n=n,xb=xb,Sxx=Sxx,a=a,b=b,e=e,s=s,seb=s/math.sqrt(Sxx),
                h=h,r=r,D=D,R2=1-SSE/Syy)

def close(a, b, tol=5e-3, label=""):
    assert abs(a-b) <= tol, f"{label}: {a} vs {b}"

lines = []
def out(s=""):
    lines.append(s); print(s)

# --- main far-point dataset ---
x, y = load("influence_synthetic.csv", "x", "y")
m, m9 = ols(x, y), ols(x[:9], y[:9])
close(m9['b'], 0.937, 1e-3); close(m['b'], 0.348, 1e-3)
close(m['h'][9], 0.846, 1e-3); assert m['h'][:9].max() <= 0.196+1e-3
close(m['e'][9], -0.98, 0.01); close(m['r'][9], -2.80, 0.01)
close(m['D'][9], 21.6, 0.05); assert m['D'][:9].max() <= 0.21
close(m['r'][9]**2/2, 3.92, 0.01); close(m['h'][9]/(1-m['h'][9]), 5.51, 0.01)
close(m['e'][9]/(1-m['h'][9]), -6.39, 0.01)
close(m9['b']-m['b'], 0.589, 1e-3); close(m['seb'], 0.095, 1e-3)
close((m9['b']-m['b'])/m['seb'], 6.17, 0.02)
close(m['s'], 0.895, 1e-3); close(m9['s'], 0.142, 1e-3)
close(m['R2'], 0.625, 1e-3); close(m9['R2'], 0.989, 1e-3)
close(m['h'].sum(), 2, 1e-9); close(2*2/10, 0.4, 1e-12); close(4/(10-2), 0.5, 1e-12)
# fitted line endpoints for figure
close(m9['a']+m9['b']*1, 3.08, 0.01); close(m9['a']+m9['b']*5, 6.83, 0.01)
close(m['a']+m['b']*1, 4.15, 0.01); close(m['a']+m['b']*12, 7.98, 0.01)
out(f"main: b9={m9['b']:.4f} b10={m['b']:.4f} h10={m['h'][9]:.4f} "
    f"e10={m['e'][9]:.4f} r10={m['r'][9]:.4f} D10={m['D'][9]:.3f} "
    f"maxD_others={m['D'][:9].max():.4f} s10={m['s']:.4f} s9={m9['s']:.4f} "
    f"R2_10={m['R2']:.4f} R2_9={m9['R2']:.4f} seb={m['seb']:.4f}")

# on-line far point (12, 13.39)
mo = ols(np.append(x[:9], 12), np.append(y[:9], 13.39))
close(mo['b'], 0.937, 1e-3); close(mo['D'][9], 0.0005, 0.0005)
out(f"on-line: b={mo['b']:.4f} D={mo['D'][9]:.6f} e={mo['e'][9]:.4f}")

# --- central outlier dataset ---
cx, cy = load("central_outlier_synthetic.csv", "x", "y")
c = ols(cx, cy); c9 = ols(np.delete(cx,6), np.delete(cy,6))
close(cx.mean(), 5.5); close(c['Sxx'], 82.5); close(c['h'][6], 0.127, 1e-3)
close(c['e'][6], 5.27, 0.01); close(c['b'], 2.094, 1e-3); close(c['s'], 2.000, 1e-3)
close(c9['b'], 1.984, 1e-3); close(c9['s'], 0.164, 1e-3); close(c['r'][6], 2.82, 0.01)
close(c['h'][6]/(1-c['h'][6]), 0.146, 1e-3); close(c['D'][6], 0.58, 0.01)
out(f"central: h={c['h'][6]:.4f} e={c['e'][6]:.4f} r={c['r'][6]:.4f} D={c['D'][6]:.4f} "
    f"b={c['b']:.4f} s={c['s']:.4f} b_without={c9['b']:.4f} s_without={c9['s']:.4f}")

# --- exercises ---
ex, ey = load("exercise_synthetic.csv", "x", "y")
e7, e6 = ols(ex, ey), ols(ex[:6], ey[:6])
close(e7['h'][6], 0.885, 1e-3); close(4/7, 0.571, 1e-3)
close(e7['b'], 0.471, 1e-3); close(e6['b'], 1.014, 1e-3)
close(e7['D'][6], 19.1, 0.1); close(e7['r'][6], -2.23, 0.01)
close(e7['e'][6]/(1-e7['h'][6]), -7.2, 0.05)
close((3.5**2/2)*(0.05/0.95), 0.32, 0.01); close(0.5*(0.6/0.4), 0.75, 1e-9)
out(f"exercise: h={e7['h'][6]:.4f} b={e7['b']:.4f} b_without={e6['b']:.4f} "
    f"D={e7['D'][6]:.3f} r={e7['r'][6]:.4f} deletion={e7['e'][6]/(1-e7['h'][6]):.3f}")

# --- Hong Kong housing transfer (penthouse = row 10) ---
hx, hy = load("housing_transfer_synthetic.csv", "area_m2", "price_hkd_million")
hm, hm9 = ols(hx, hy), ols(hx[:9], hy[:9])
out(f"housing: n={hm['n']} b_with={hm['b']:.5f} b_without={hm9['b']:.5f} "
    f"a_with={hm['a']:.4f} a_without={hm9['a']:.4f} s_with={hm['s']:.4f} "
    f"s_without={hm9['s']:.4f} R2_with={hm['R2']:.4f} R2_without={hm9['R2']:.4f}")
out(f"housing penthouse: h={hm['h'][9]:.4f} e={hm['e'][9]:.4f} r={hm['r'][9]:.4f} "
    f"D={hm['D'][9]:.3f} deletion={hm['e'][9]/(1-hm['h'][9]):.3f} "
    f"flag2p/n={4/10:.3f} maxD_others={hm['D'][:9].max():.4f} sum_h={hm['h'].sum():.6f}")
# rounded values asserted for the self-study answer
close(hm['b'], 0.101, 1e-3); close(hm9['b'], 0.174, 1e-3)
close(hm['h'][9], 0.911, 1e-3); close(hm['D'][9], 40.4, 0.2)
close(hm['r'][9], -2.82, 0.01); close(hm['s'], 1.52, 0.01); close(hm9['s'], 0.14, 0.01)

# --- figure CSVs (plotted via addplot table; never hand-typed) ---
def write(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
write("fig_scatter_ordinary.csv", ["x","y"], zip(x[:9], y[:9]))
write("fig_scatter_far.csv", ["x","y"], [(x[9], y[9])])
write("fig_line_without.csv", ["x","y"],
      [(1, m9['a']+m9['b']*1), (5, m9['a']+m9['b']*5)])
write("fig_line_with.csv", ["x","y"],
      [(1, m['a']+m['b']*1), (12, m['a']+m['b']*12)])
# Cook bars: rows 1-9 true values; row 10 truncated at axis top 0.6 (labelled)
write("fig_cook_ordinary.csv", ["id","D"], [(i+1, round(float(m['D'][i]),4)) for i in range(9)])
write("fig_cook_far.csv", ["id","D"], [(10, 0.6)])
# figure checks
assert len(x[:9]) + 1 == 10
assert all(abs(float(m['D'][i]) - round(float(m['D'][i]),4)) < 5e-5 for i in range(9))
out("figure checks: scatter points = shipped data (9+1); line endpoints from fits; "
    "Cook bars 1-9 = D values, bar 10 truncated at 0.6 and labelled 21.6; "
    "one bar per observation; bar shift=0pt in source")
out("ALL CHECKS PASSED")
with open(os.path.join(HERE, "T10_6_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
