#!/usr/bin/env python3
"""Generate/assert every number + figure CSV for Topic 10.8 v1.4.
All datasets original synthetic teaching constructions; outlier/leverage/
influence definitions and report-with-and-without discipline adapted from
IMS2 Ch.7 (Credits slide + docs/SOURCES.md only). No randomness, no seed."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); out = []
def p(s=""): print(s); out.append(s)
def close(a, b, t=5e-4): assert abs(a - b) <= t, (a, b)
def write(name, rows):
    with open(os.path.join(H, name), "w", newline="") as f: csv.writer(f).writerows(rows)
def ols(x, y):
    n = len(x); xb = sum(x)/n; yb = sum(y)/n
    sxx = sum((v-xb)**2 for v in x); sxy = sum((u-xb)*(v-yb) for u, v in zip(x, y))
    syy = sum((v-yb)**2 for v in y); b = sxy/sxx; a = yb - b*xb
    fit = [a + b*v for v in x]; e = [v - f for v, f in zip(y, fit)]; sse = sum(v*v for v in e)
    h = [1/n + (v-xb)**2/sxx for v in x]
    D = [ee*ee/(2*sse/(n-2)) * hh/(1-hh)**2 for ee, hh in zip(e, h)]  # Cook's D, p=2
    return dict(n=n, xb=xb, yb=yb, sxx=sxx, sxy=sxy, syy=syy, a=a, b=b, fit=fit, e=e,
                sse=sse, se=math.sqrt(sse/(n-2)), r2=1-sse/syy,
                r=sxy/math.sqrt(sxx*syy), adj=1-(sse/(n-2))/(syy/(n-1)), h=h, D=D)

# --- 10.8.1 study file: n=12, line exactly 45 + 3.5x, R2 = 0.9487 ---
SX = [1,2,2,3,4,4,5,5,6,7,8,9]; SY = [48,50,55,53,60,58,64,62,69,68,75,74]
S = ols(SX, SY)
write("study_synthetic.csv", [["student","hours","score"]] +
      [[i+1, x, y] for i, (x, y) in enumerate(zip(SX, SY))])
close(S["a"], 45.0, 1e-9); close(S["b"], 3.5, 1e-9); close(S["r2"], 0.9487, 5e-5)
close(3.5/100, 0.035, 1e-12); close(3.5/60, 0.0583, 5e-5)
p(f"study n=12 a={S['a']:.4f} b={S['b']:.4f} R2={S['r2']:.4f} r={S['r']:.4f} s_e={S['se']:.4f}")
p("rescale: y/100 slope 0.035 proportion/h (=3.5 pp/h); 60x slope 0.0583 points/min; R2 0.9487 both")
write("fig_study.csv", [["x","y"]] + [[x, y] for x, y in zip(SX, SY)])
write("fig_study_line.csv", [["x","fit"],[1, f"{S['a']+S['b']:.4f}"],[9, f"{S['a']+9*S['b']:.4f}"]])

# --- 10.8.2/10.8.3 audit file: 10 base sessions + extreme row (20,4) ---
AX = list(range(1, 11)) + [20]; AY = [2.1,2.9,4.2,4.8,6.1,6.9,8.2,8.8,10.1,10.9,4]
write("audit_synthetic.csv", [["session","referrals","wait_10min"]] +
      [[i+1, x, y] for i, (x, y) in enumerate(zip(AX, AY))])
B = ols(AX[:10], AY[:10]); A = ols(AX, AY); AL = ols(AX, AY[:10] + [21])
close(B["a"], 1.0467, 5e-5); close(B["b"], 0.9915, 5e-5); close(B["r2"], 0.9974, 5e-5)
close(A["a"], 5.0556, 5e-5); close(A["b"], 0.1785, 5e-5); close(A["r2"], 0.1002, 5e-5)
close(A["adj"], 0.0002, 5e-5); close(A["xb"], 6.82, 5e-3); close(A["yb"], 6.27, 5e-3)
close(A["h"][10], 0.7259, 5e-5); close(A["fit"][10], 5.056 + 0.1785*20, 5e-3)  # unrounded check
close(A["fit"][10], 8.6257, 5e-5); close(A["e"][10], -4.6257, 5e-5); close(A["D"][10], 11.8856, 5e-5)
assert max(range(11), key=lambda i: A["D"][i]) == 10
close((A["b"]-B["b"])/B["b"], -0.82, 5e-3)
close(AL["b"], 0.9974, 5e-5); close(AL["r2"], 0.9992, 5e-5); close(AL["h"][10], A["h"][10], 1e-12)
p(f"base n=10 a={B['a']:.4f} b={B['b']:.4f} R2={B['r2']:.4f}")
p(f"with row n=11 a={A['a']:.4f} b={A['b']:.4f} R2={A['r2']:.4f} adjR2={A['adj']:.4f} "
  f"xbar={A['xb']:.4f} ybar={A['yb']:.4f} slope change {(A['b']-B['b'])/B['b']*100:.1f}%")
p(f"row11 h={A['h'][10]:.4f} fitted={A['fit'][10]:.4f} (5.056+0.1785x20 unrounded) "
  f"e={A['e'][10]:.4f} CookD={A['D'][10]:.4f} maxD row=11")
p(f"aligned (20,21): b={AL['b']:.4f} R2={AL['r2']:.4f} h={AL['h'][10]:.4f}")
p(f"rescale audit slope to minutes: {60*A['b']:.4f} min per referral, R2 unchanged {A['r2']:.4f}")
write("fig_audit_base.csv", [["x","y"]] + [[x, y] for x, y in zip(AX[:10], AY[:10])])
write("fig_audit_extreme.csv", [["x","y"],[20,4]])
write("fig_audit_aligned.csv", [["x","y"],[20,21]])
write("fig_line_without.csv", [["x","fit"],[1, f"{B['a']+B['b']:.4f}"],[10, f"{B['a']+10*B['b']:.4f}"]])
write("fig_line_with.csv", [["x","fit"],[1, f"{A['a']+A['b']:.4f}"],[20, f"{A['a']+20*A['b']:.4f}"]])
write("fig_line_aligned.csv", [["x","fit"],[1, f"{AL['a']+AL['b']:.4f}"],[20, f"{AL['a']+20*AL['b']:.4f}"]])
write("fig_cook.csv", [["row","cook_d","leverage"]] +
      [[i+1, f"{d:.4f}", f"{h:.4f}"] for i, (d, h) in enumerate(zip(A["D"], A["h"]))])
p("cook D by row: " + " ".join(f"{d:.3f}" for d in A["D"]))
p("leverage by row: " + " ".join(f"{h:.3f}" for h in A["h"]))

# --- 10.8.3 reversed regression on the same audit file ---
R = ols(AY, AX)
close(R["a"], 3.2965, 5e-5); close(R["b"], 0.5614, 5e-5)
close(A["b"]*R["b"], A["r2"], 1e-12); close(1/A["b"], 5.6021, 5e-5)
close(1/0.1785, 5.60, 5e-3); close((1/A["b"])/R["b"], 1/A["r2"], 1e-9); close(1/A["r2"], 9.978, 5e-4)
close(-R["a"]/R["b"], -5.8716, 5e-5); close(1/R["b"], 1.7812, 5e-5)
close(1/0.95, 1.05, 5e-3)
p(f"reversed x on y: a={R['a']:.4f} b_xy={R['b']:.4f} product={A['b']*R['b']:.4f}=R2 "
  f"1/b_yx={1/A['b']:.4f} (1/0.1785=5.60) factor 1/R2={1/A['r2']:.3f}")
p(f"redrawn reversed line: y={-R['a']/R['b']:.4f}+{1/R['b']:.4f}x on domain 3.3:10.6; "
  f"at R2=0.95 factor={1/0.95:.4f}")
write("fig_audit_all.csv", [["x","y"]] + [[x, y] for x, y in zip(AX, AY)])
write("fig_means.csv", [["x","y"],[f"{A['xb']:.4f}", f"{A['yb']:.4f}"]])
write("fig_line_reversed.csv", [["x","fit"],
      [3.3, f"{-R['a']/R['b'] + 3.3/R['b']:.4f}"], [10.6, f"{-R['a']/R['b'] + 10.6/R['b']:.4f}"]])

# --- exercises (new numbers, separate from worked examples) ---
close(2.4/100, 0.024, 1e-12); close(2.4/60, 0.04, 1e-12)          # Ex1 slope 2.4, R2 0.81
close(0.6*10/2, 3.0, 1e-12); close(0.6*2/10, 0.12, 1e-12)         # Ex2
close(3.0*0.12, 0.36, 1e-12); close(1/0.36, 2.8, 5e-2)
close(1/0.42, 2.3810, 5e-5); close(0.31/0.42, 0.7381, 5e-5); close(1/0.31, 3.2258, 5e-5)  # Ex5
p("exercises: Ex1 0.024 proportion/h, 0.04 points/min, R2 0.81; Ex2 b_yx=3.0 b_xy=0.12 "
  "product 0.36 factor 2.78; Ex5 1/0.42=2.38 true b_xy=0.31/0.42=0.738 factor 3.23")

# --- method transfer: library visits -> books, far row (24,6) ---
TX = list(range(1, 13)) + [24]; TY = [3.2,3.8,5.1,5.7,7.0,7.6,8.9,9.5,10.8,11.4,12.7,13.3,6.0]
write("transfer_library_synthetic.csv", [["member","visits","books"]] +
      [[i+1, x, y] for i, (x, y) in enumerate(zip(TX, TY))])
T = ols(TX, TY); TW = ols(TX[:12], TY[:12]); TR = ols(TY, TX)
close(T["a"], 6.2623, 5e-5); close(T["b"], 0.2313, 5e-5); close(T["r2"], 0.1724, 5e-5)
close(TW["a"], 2.1227, 5e-5); close(TW["b"], 0.9427, 5e-5); close(TW["r2"], 0.9972, 5e-5)
close(T["h"][12], 0.6899, 5e-5); close(T["e"][12], -5.8130, 5e-5); close(T["D"][12], 12.1969, 5e-5)
close(TR["b"], 0.7453, 5e-5); close(T["b"]*TR["b"], T["r2"], 1e-12)
close(1/T["b"], 4.3238, 5e-5); close(T["b"]/12, 0.0193, 5e-5)
p(f"transfer n=13 a={T['a']:.4f} b={T['b']:.4f} books/visit R2={T['r2']:.4f}; "
  f"without row13 a={TW['a']:.4f} b={TW['b']:.4f} R2={TW['r2']:.4f}")
p(f"transfer row13 h={T['h'][12]:.4f} e={T['e'][12]:.4f} CookD={T['D'][12]:.4f}; "
  f"b_xy={TR['b']:.4f} product={T['b']*TR['b']:.4f} 1/b={1/T['b']:.4f}; dozen slope={T['b']/12:.4f}")

# --- figure checks: plotted points match shipped data; lines from fits ---
assert len(SX) == 12 and len(AX) == 11 and len(TX) == 13
assert abs(sum(A["h"]) - 2) < 1e-9, "leverages sum to p=2"
p(f"figure checks: study points 12=shipped, audit points 10+1=shipped, "
  f"leverages sum {sum(A['h']):.4f}=p, Cook bars 11 rows max row 11, "
  f"line endpoints from fitted a,b (no hand-typed coordinates)")
p("ALL CHECKS PASSED")
with open(os.path.join(H, "T10_8_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
