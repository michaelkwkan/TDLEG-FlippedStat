#!/usr/bin/env python3
"""Generate/assert every number and figure CSV for Topic 10.7 v1.4.

All datasets are original synthetic teaching constructions. IMS2-adapted
framing (least squares, slope/intercept, R-squared, residual checks,
guided-practice format) is credited only on the deck Credits slide and
in docs/SOURCES.md. No Bruce et al. material is used.
Run from the topic directory: python3 data/verify_T10_7_v14.py
"""
import csv, math, os

H = os.path.dirname(os.path.abspath(__file__))
TOPIC = os.path.dirname(H)
out, figchecks = [], []

def p(s=""):
    print(s); out.append(s)

def fc(s):
    figchecks.append(s)

def close(a, b, t=5e-4):
    assert abs(a - b) <= t, (a, b)

def write(name, rows):
    with open(os.path.join(H, name), "w", newline="") as f:
        csv.writer(f).writerows(rows)

def ols(x, y):
    n = len(x); xb = sum(x) / n; yb = sum(y) / n
    sxx = sum((v - xb) ** 2 for v in x)
    sxy = sum((u - xb) * (v - yb) for u, v in zip(x, y))
    syy = sum((v - yb) ** 2 for v in y)
    b = sxy / sxx; a = yb - b * xb
    fit = [a + b * v for v in x]; e = [v - f for v, f in zip(y, fit)]
    sse = sum(v * v for v in e); s = math.sqrt(sse / (n - 2))
    return dict(n=n, xb=xb, yb=yb, sxx=sxx, sxy=sxy, syy=syy, a=a, b=b,
                fit=fit, e=e, sse=sse, s=s, r2=1 - sse / syy,
                r=sxy / math.sqrt(sxx * syy),
                adj=1 - (sse / (n - 2)) / (syy / (n - 1)),
                seb=s / math.sqrt(sxx),
                sea=s * math.sqrt(1 / n + xb ** 2 / sxx))

# ---- main lab data: 12 synthetic students, no missing values ----
X = [1, 2, 2, 3, 4, 4, 5, 5, 6, 7, 8, 9]
Y = [48, 50, 55, 53, 60, 58, 64, 62, 69, 68, 75, 74]
S = ols(X, Y)
write("revision_quiz_synthetic.csv",
      [["student", "hours", "score"]] +
      [[i + 1, x, y] for i, (x, y) in enumerate(zip(X, Y))])
close(S["xb"], 4.6667); close(S["yb"], 61.3333)
close(S["sxx"], 68.6667); close(S["sxy"], 240.3333); close(S["syy"], 886.6667)
close(S["a"], 45.0, 1e-9); close(S["b"], 3.5, 1e-9)
close(S["sse"], 45.50, 1e-9); close(S["r2"], 0.9487); close(S["r"], 0.9740)
close(S["adj"], 0.9436); close(S["s"], 2.1331)
close(S["seb"], 0.2574); close(S["b"] / S["seb"], 13.60, 0.005)
close(S["sea"], 1.3499); close(S["a"] / S["sea"], 33.34, 0.005)
for got, want in zip(S["e"], [-0.5, -2, 3, -2.5, 1, -1, 1.5, -0.5, 3, -1.5, 2, -2.5]):
    close(got, want, 1e-9)
assert min(S["e"]) == -2.5 and max(S["e"]) == 3.0
assert abs(sum(S["e"])) < 1e-9 and abs(sum(u * v for u, v in zip(X, S["e"]))) < 1e-9
close(S["a"] + 6 * S["b"], 66.0, 1e-9); close(S["a"] + 9 * S["b"], 76.5, 1e-9)
close(S["a"] + 12 * S["b"], 87.0, 1e-9); close(S["a"] + 2 * S["b"], 52.0, 1e-9)
close(55 - 52.0, 3.0, 1e-9)                      # guided residual (worked rows)
close(S["r2"] * 100, 94.87, 0.005)               # 94.9% of variation
rev = ols(Y, X)["b"]; close(rev, 0.2711); close(1 / 3.5, 0.2857)
close(S["b"] * rev, S["r2"], 1e-9)
close(100 * S["b"] / S["yb"], 5.71, 0.005)       # slope as % of mean score
p(f"main n=12 xbar={S['xb']:.4f} ybar={S['yb']:.4f} Sxx={S['sxx']:.4f} "
  f"Sxy={S['sxy']:.4f} Syy={S['syy']:.4f}")
p(f"a={S['a']:.4f} b={S['b']:.4f} SE(a)={S['sea']:.4f} t_a={S['a']/S['sea']:.2f} "
  f"SE(b)={S['seb']:.4f} t_b={S['b']/S['seb']:.2f}")
p(f"SSE={S['sse']:.2f} s={S['s']:.4f} R2={S['r2']:.4f} adjR2={S['adj']:.4f} "
  f"r={S['r']:.4f} resid range [{min(S['e'])}, {max(S['e'])}] sum e=0 sum xe=0")
p(f"pred x=0:{S['a']:.1f} x=2:{S['a']+2*S['b']:.1f} x=6:{S['a']+6*S['b']:.1f} "
  f"x=9:{S['a']+9*S['b']:.1f} x=12:{S['a']+12*S['b']:.1f} (extrapolation)")
p(f"reversed slope x on y={rev:.4f} 1/3.5={1/3.5:.4f} product={S['b']*rev:.4f}=R2 "
  f"slope as % of ybar={100*S['b']/S['yb']:.2f}%")

# discrepancy-log tolerances (Copilot rounded vs reproduced)
for name, cop, rep, tol in [("intercept", 45.0, S["a"], 0.05),
                            ("slope", 3.5, S["b"], 0.005),
                            ("R2", 0.949, S["r2"], 0.001),
                            ("resid SD", 2.13, S["s"], 0.01),
                            ("pred6", 66, S["a"] + 6 * S["b"], 0.1)]:
    assert abs(cop - rep) <= tol, name
p("discrepancy log: all five Copilot rounded values within stated tolerances")

# stipulated seedling transfer (worked example, summary only)
close(0.42 * 6, 2.52, 1e-9)
p("stipulated seedlings: slope 0.42 cm per h/day, R2=0.81, "
  "8 vs 2 h/day predicted difference 2.52 cm")

# ---- figure CSVs (plotted via addplot table; checks asserted) ----
write("fig_scatter.csv", [["hours", "score"]] + [[x, y] for x, y in zip(X, Y)])
write("fig_line.csv", [["hours", "fit"]],
      )
with open(os.path.join(H, "fig_line.csv"), "a", newline="") as f:
    w = csv.writer(f)
    w.writerow([1, f"{S['a'] + S['b']:.4f}"])       # line drawn 1..9 only
    w.writerow([9, f"{S['a'] + 9 * S['b']:.4f}"])
write("fig_residuals.csv", [["hours", "resid"]] +
      [[x, f"{e:.4f}"] for x, e in zip(X, S["e"])])
write("fig_zero.csv", [["hours", "zero"], [0, 0], [10, 0]])
assert len(X) == 12 and sum(1 for _ in X) == S["n"]
fc(f"fig_scatter.csv: 12 points match revision_quiz_synthetic.csv PASS")
fc(f"fig_line.csv: endpoints (1,{S['a']+S['b']:.2f}) (9,{S['a']+9*S['b']:.2f}); "
   f"no segment beyond observed x range 1-9 PASS")
fc(f"fig_residuals.csv: 12 residuals match fit, range -2.5 to 3.0, sum 0 PASS")
fc(f"fig_zero.csv: zero reference line PASS")
fc("bar plots: none in this topic, so bar shift check is vacuous PASS")
fc("legends: none; in-plot annotations checked visually not to hide points")

# ---- exercises: separate synthetic class (new data, not the worked rows) ----
EX = [1, 1, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8, 8]
EY = [54, 57, 58, 61, 59, 64, 62, 66, 69, 70, 68, 73, 76, 74]
E = ols(EX, EY)
write("exercise_class_synthetic.csv",
      [["student", "hours", "score"]] +
      [[i + 1, x, y] for i, (x, y) in enumerate(zip(EX, EY))])
close(E["a"], 52.1379); close(E["b"], 2.8741); close(E["r2"], 0.9636)
close(E["s"], 1.3631); close(E["yb"], 65.0714)
close(E["a"] + 5 * E["b"], 66.5084)              # predict at 5 h
close(E["a"] + 3 * E["b"], 60.7602)              # fitted at 3 h
close(59 - (E["a"] + 3 * E["b"]), -1.7602)       # residual of 59-mark student
erev = ols(EY, EX)["b"]; close(erev, 0.3353); close(1 / E["b"], 0.3479)
close(E["b"] * erev, E["r2"], 1e-9)
close(100 * E["b"] / E["yb"], 4.42, 0.005)
close(E["a"] + 12 * E["b"], 86.6274)             # extrapolation beyond 1-8
p(f"exercise n=14 a={E['a']:.4f} b={E['b']:.4f} R2={E['r2']:.4f} s={E['s']:.4f} "
  f"ybar={E['yb']:.4f} pred5={E['a']+5*E['b']:.2f} fit3={E['a']+3*E['b']:.2f} "
  f"resid(3h,59)={59-(E['a']+3*E['b']):.2f}")
p(f"exercise reversed slope={erev:.4f} 1/b={1/E['b']:.4f} product={E['b']*erev:.4f} "
  f"slope as % of ybar={100*E['b']/E['yb']:.2f}% pred12={E['a']+12*E['b']:.2f} (extrapolation)")

# ---- method-transfer dataset: bean seedlings, light -> height ----
TX = [2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8]
TY = [4.6, 5.9, 5.2, 6.8, 6.1, 7.6, 6.7, 8.4, 7.5, 9.1, 8.2, 9.8]
T = ols(TX, TY)
write("transfer_seedlings_synthetic.csv",
      [["seedling", "light_hours", "height_cm"]] +
      [[i + 1, x, y] for i, (x, y) in enumerate(zip(TX, TY))])
close(T["a"], 3.0794); close(T["b"], 0.8158); close(T["r2"], 0.9329)
close(T["adj"], 0.9262); close(T["s"], 0.4266)
tmx = max(range(len(TX)), key=lambda i: abs(T["e"][i]))
assert TX[tmx] == 7; close(abs(T["e"][tmx]), 0.5899)
p(f"transfer n=12 a={T['a']:.4f} b={T['b']:.4f} cm per h/day s={T['s']:.4f} "
  f"R2={T['r2']:.4f} adjR2={T['adj']:.4f} largest|e|={abs(T['e'][tmx]):.4f} at light=7")

# ---- shipped outputs must contain the asserted headline values ----
def read_out(name):
    with open(os.path.join(TOPIC, "outputs", name)) as f:
        return f.read()

for name, needles in [
    ("fit_interpret_r.txt", ["45.0000", "3.5000", "0.9487", "2.1331", "66.00"]),
    ("fit_interpret_python.txt", ["45.0000", "3.5000", "0.9487", "2.1331", "66.00"]),
    ("reproduce_audit_r.txt", ["0.2711", "5.71", "within tolerance"]),
    ("reproduce_audit_python.txt", ["0.2711", "5.71", "within tolerance"]),
]:
    txt = read_out(name)
    for nd in needles:
        assert nd in txt, (name, nd)
p("outputs/*.txt contain asserted headline values (checked verbatim)")

p("ALL CHECKS PASSED")
with open(os.path.join(H, "T10_7_v14_expected_values.txt"), "w") as f:
    f.write("\n".join(out) + "\n")
os.makedirs(os.path.join(TOPIC, "outputs"), exist_ok=True)
with open(os.path.join(TOPIC, "outputs", "figure_checks.txt"), "w") as f:
    f.write("\n".join(figchecks) + "\n")
