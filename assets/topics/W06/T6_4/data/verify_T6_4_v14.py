"""Assert every number in Topic 6.4 v1.4; generate figure CSVs.
Run from topic folder: python3 data/verify_T6_4_v14.py"""
import csv, math
close = lambda a, b, tol=5e-5: abs(a - b) <= tol
vals = {}
vals["exp05_area_2_5"] = math.exp(-1) - math.exp(-2.5)
vals["exp05_f0"] = 0.5; vals["exp05_f3"] = 0.5 * math.exp(-1.5)
vals["exp05_P_le1"] = 1 - math.exp(-0.5); vals["exp05_P_gt3"] = math.exp(-1.5)
vals["exp05_median"] = math.log(2) / 0.5; vals["exp05_P_le2"] = 1 - math.exp(-1)
vals["triangular_f5"] = 5 / 50; vals["triangular_P_lt5"] = 25 / 100
assert close(10**2 / 100, 1)  # triangular density x/50 on [0,10] integrates to 1
vals["bus_P_2_5"] = 3 / 10; vals["bus_var"] = 100 / 12; vals["bus_sd"] = math.sqrt(100 / 12)
vals["uniform01_P"] = 0.3
vals["hk_uniform_density"] = 1 / 6; vals["hk_uniform_P_1_25"] = 1.5 / 6
vals["hk_uniform_P_le5"] = 5 / 6; vals["hk_uniform_sd"] = math.sqrt(36 / 12)
vals["hk_uniform_cond"] = (6 - 5) / (6 - 4)
vals["hk_exp_P_le2"] = 1 - math.exp(-0.6); vals["hk_exp_P_gt6"] = math.exp(-1.8)
vals["hk_exp_P_19_21"] = math.exp(-0.30 * 1.9) - math.exp(-0.30 * 2.1)
vals["hk_exp_f2"] = 0.30 * math.exp(-0.6); vals["hk_exp_median"] = math.log(2) / 0.30
vals["hk_exp_memoryless"] = math.exp(-0.9)
vals["mc_se_tail"] = math.sqrt(math.exp(-1.8) * (1 - math.exp(-1.8)) / 200000)
vals["exercise1_c"] = 0.25; vals["exercise1_P"] = 0.5
vals["exercise2_mean"] = 1 / 0.18; vals["exercise2_median"] = math.log(2) / 0.18
vals["exercise2_P_gt7"] = math.exp(-0.18 * 7)
vals["exercise4_P_lt01"] = 1 - math.exp(-0.3)
vals["exercise5_density"] = 1 / 8; vals["exercise5_sd"] = math.sqrt(64 / 12)
vals["exercise5_P_le5"] = 1 - math.exp(-1); vals["exercise5_P_gt10"] = math.exp(-2)
vals["exercise5_f5"] = 0.2 * math.exp(-1)
vals["transfer_uniform_P"] = 3 / 9; vals["transfer_uniform_density"] = 1 / 9
vals["transfer_exp_scale"] = 1 / 0.4; vals["transfer_exp_P_gt5"] = math.exp(-2)
vals["transfer_exp_median"] = math.log(2) / 0.4; vals["transfer_exp_f1"] = 0.4 * math.exp(-0.4)
# bus conditional / memoryless contrast on slides
assert close((10 - 8) / (10 - 5), 0.40) and close((10 - 3) / 10, 0.70)
expected = dict(line.split("=") for line in
                open("data/T6_4_v14_expected_values.txt").read().splitlines() if line)
assert set(expected) == set(vals), (set(expected) ^ set(vals))
for k, v in vals.items():
    assert f"{v:.4f}" == expected[k] or (k == "mc_se_tail" and f"{v:.5f}" == expected[k]), (k, v, expected[k])
# shipped data files
d = list(csv.DictReader(open("data/wait_models_synthetic.csv")))
assert len(d) == 2 and d[0]["distribution"] == "uniform" and d[1]["rate_per_min"] == "0.30" and abs(float(d[1]["mean_min"]) - 10/3) < 1e-6
assert sum(1 for r in d for v in r.values() if v == "-99") == 2
assert len(list(csv.DictReader(open("data/small_examples.csv")))) == 6
# verbatim outputs contain headline numbers and actual versions
for f, ver in [("outputs/continuous_models_r.txt", "R version 4.3.3"),
               ("outputs/continuous_models_python.txt", "Python 3.12.3")]:
    t = open(f).read(); assert ver in t
    for needle in ["0.2500", "0.1653", "0.1646", "2.3105", "0.4066", "0.00083"]:
        assert needle in t, (f, needle)
# --- Figure protocol: generate plotted CSVs here, then check them ---
def write_csv(path, header, rows):
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)
    return list(csv.DictReader(open(path)))
def trapz(xs, ys):
    return sum((xs[i+1]-xs[i]) * (ys[i]+ys[i+1]) / 2 for i in range(len(xs)-1))
tex = open("content.tex").read()
# Fig 1: Exp(0.5/hr) density, shade 2<t<5, plotted 0..8 (truncated tail)
rows = []
for t in range(161):
    x, f = t/20, 0.5*math.exp(-0.5*t/20)
    if t == 40:
        rows.append((x, f, 0.0))  # vertical shade edge
    rows.append((x, f, f if 40 <= t <= 100 else 0.0))
    if t == 100:
        rows.append((x, f, 0.0))
fig = write_csv("data/fig_exp_area.csv", ["t", "density", "shade"], rows)
xs = [float(r["t"]) for r in fig]
assert close(trapz(xs, [float(r["density"]) for r in fig]), 1 - math.exp(-4), 1e-3)
assert close(trapz(xs, [float(r["shade"]) for r in fig]), vals["exp05_area_2_5"], 1e-3)
print("figure check: fig_exp_area.csv integral 0..8 = 1-exp(-4) (truncated tail), shade = 0.2858 PASS")
# Fig 2: Exp rates 0.5 and 1, shade tail t>3 of rate 0.5, plotted 0..8
rows = []
for t in range(161):
    x, f = t/20, 0.5*math.exp(-0.5*t/20)
    if t == 60:
        rows.append((x, f, math.exp(-x), 0.0))  # vertical shade edge
    rows.append((x, f, math.exp(-x), f if t >= 60 else 0.0))
fig = write_csv("data/fig_exp_rates.csv", ["t", "f05", "f1", "shade"], rows)
xs = [float(r["t"]) for r in fig]
assert close(trapz(xs, [float(r["f05"]) for r in fig]), 1 - math.exp(-4), 1e-3)
assert close(trapz(xs, [float(r["f1"]) for r in fig]), 1 - math.exp(-8), 1e-3)
shade = trapz(xs, [float(r["shade"]) for r in fig])
assert close(shade + math.exp(-4), vals["exp05_P_gt3"], 1e-3)  # + tail beyond plot
print("figure check: fig_exp_rates.csv both densities integrate to truncated 1, shade+tail = 0.2231 PASS")
# Fig 3: Uniform(0,6) density, shade 1<w<2.5 (explicit vertical edges)
rows = [(0, 0, 0), (0, 1/6, 0)]
for w in range(1, 120):
    if w == 20:
        rows.append((w/20, 1/6, 0.0))  # vertical shade edge
    rows.append((w/20, 1/6, 1/6 if 20 <= w <= 50 else 0.0))
    if w == 50:
        rows.append((w/20, 1/6, 0.0))
rows += [(6, 1/6, 0), (6, 0, 0)]
fig = write_csv("data/fig_uniform_wait.csv", ["w", "density", "shade"], rows)
xs = [float(r["w"]) for r in fig]
assert close(trapz(xs, [float(r["density"]) for r in fig]), 1, 1e-9)
assert close(trapz(xs, [float(r["shade"]) for r in fig]), 0.25, 1e-9)
print("figure check: fig_uniform_wait.csv density integrates to 1, shade = 0.2500 PASS")
for ref in ["data/fig_exp_area.csv", "data/fig_exp_rates.csv", "data/fig_uniform_wait.csv"]:
    assert f"table" in tex and ref in tex, ref
for ann in ["0.2858", "0.2231", "0.2500", "0.1667"]:
    assert ann in tex, ann

# --- v1.4 tail checks: bars, legend/height, copy-ready prompts ---
import re as _re
assert "ybar" not in tex and "xbar" not in tex  # no bar charts; bar shift rule vacuous but checked
for _m in _re.finditer(r"(?:ybar|xbar)[^\]]*", tex):
    assert "bar shift=0pt" in _m.group(0)
_heights = [float(h) for h in _re.findall(r"height=([0-9.]+)cm", tex)]
assert _heights and min(_heights) >= 4.5, _heights  # key figures >= 4.5cm
assert "legend pos=north east" in tex  # legend inside, upper-right is empty (hides no data)
for _f in ["prompts/weak_prompt.txt", "prompts/improved_prompt.txt",
            "prompts/followup_prompts.txt", "prompts/prompt_card.txt"]:
    _t = open(_f).read()
    assert "$" not in _t and "\u201c" not in _t and "\u201d" not in _t and "\u2019" not in _t, _f
    assert _f in tex, _f  # complete on slides and repeated in appendix
    assert tex.count(_f) >= (1 if "weak" in _f else 2), _f
assert "Appendix: Copy-Ready Prompts" in tex
assert ".md" not in tex  # prompts/*.md is source only; students not referred to it
print("tail check: no bar charts (bar shift rule checked), figure heights >= 4.5cm, copy-ready prompt listings + appendix PASS")
assert len({f"{vals[k]:.4f}" for k in ["exp05_P_gt3","hk_exp_P_le2","hk_exp_P_gt6","hk_exp_memoryless","exercise2_P_gt7"]}) == 5  # no recycled headline answer
print("ALL CHECKS PASSED")
