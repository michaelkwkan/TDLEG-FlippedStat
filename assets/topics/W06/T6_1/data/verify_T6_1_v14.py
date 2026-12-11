"""Assert every number in Topic 6.1 v1.4 and generate figure CSVs.
Run from this topic folder: python3 data/verify_T6_1_v14.py"""
import csv, math
from pathlib import Path

def load(path):
    out = {}
    for r in csv.DictReader(open(path)):
        out.setdefault(r["distribution"], []).append(
            (float(r["value"]), float(r["probability"])))
    return out

def stats(pairs):
    x = [a for a, _ in pairs]; p = [b for _, b in pairs]
    assert all(q >= 0 for q in p) and abs(sum(p) - 1) < 1e-12
    mu = sum(a * q for a, q in pairs)
    ex2 = sum(a * a * q for a, q in pairs)
    var = ex2 - mu ** 2
    # direct definition must agree with shortcut
    assert abs(var - sum((a - mu) ** 2 * q for a, q in pairs)) < 1e-9
    return mu, ex2, var, math.sqrt(var)

d = load("data/discrete_distributions_synthetic.csv")
assert sum(len(v) for v in d.values()) == 14
req = d["requests_per_hour"]
assert req == [(0, .10), (1, .25), (2, .35), (3, .20), (4, .10)]
cdf, run = [], 0.0
for x, p in req:
    run += p; cdf.append(round(run, 10))
assert cdf == [0.10, 0.35, 0.70, 0.90, 1.00]
assert abs(sum(p for x, p in req if x >= 3) - 0.30) < 1e-12
assert abs(sum(p for x, p in req if 1 <= x <= 3) - 0.80) < 1e-12
assert abs(sum(p for x, p in req if 1 < x <= 3) - 0.55) < 1e-12
assert abs((cdf[3] - cdf[1]) - 0.55) < 1e-12          # F(3)-F(1)
mu, ex2, var, sd = stats(req)
assert (round(mu, 10), round(ex2, 10), round(var, 10)) == (1.95, 5.05, 1.2475)
assert abs(sd - 1.116915395) < 1e-9 and round(sd, 3) == 1.117
assert abs(50 + 20 * mu - 89) < 1e-9 and abs(400 * var - 499) < 1e-9
assert abs(20 * sd - 22.3383079) < 1e-7 and round(20 * sd, 2) == 22.34
assert sum(x for x, _ in req) / 5 == 2.00             # unweighted trap

mu_j, ex2_j, var_j, sd_j = stats(d["journey_extra_minutes"])
assert (round(mu_j, 10), round(ex2_j, 10), round(var_j, 10)) == (1.85, 9.95, 6.5275)
assert round(sd_j, 2) == 2.55
assert abs(sum(p for x, p in d["journey_extra_minutes"] if x >= 5) - 0.20) < 1e-12

mu_i, ex2_i, var_i, sd_i = stats(d["insurance_payout_hkd"])
assert abs(mu_i-120)<1e-9 and abs(ex2_i-1020000)<1e-6 and abs(var_i-1005600)<1e-6
assert round(sd_i) == 1003 and 150 - mu_i == 30

mu_z, ex2_z, var_z, sd_z = stats(d["all_or_nothing_requests"])
assert round(mu_z, 10) == 1.95 and round(var_z, 10) == 3.9975
assert round(sd_z, 2) == 2.00

e = load("data/exercise_distributions_synthetic.csv")
mu_e, ex2_e, var_e, sd_e = stats(e["exercise_x"])
assert (round(mu_e,10), round(ex2_e,10), round(var_e,10)) == (0.5, 3.5, 3.25) and round(sd_e, 3) == 1.803
assert abs(4 * mu_e - 1 - 1) < 1e-9 and abs(16 * var_e - 52) < 1e-9
cdf_e, run = [], 0.0
for x, p in e["exercise_x"]:
    run += p; cdf_e.append(round(run, 10))
assert cdf_e == [0.2, 0.7, 1.0]
assert abs(stats(e["seedlings_per_seed"])[0] - 0.8) < 1e-12

t = load("data/transfer_distribution_synthetic.csv")["typos_per_page"]
mu_t, ex2_t, var_t, sd_t = stats(t)
assert (round(mu_t, 10), round(ex2_t, 10), round(var_t, 10)) == (1.40, 5.30, 3.34)
assert round(sd_t, 3) == 1.828
assert abs(sum(p for x, p in t if x >= 3) - 0.25) < 1e-12

# shipped verbatim outputs contain the headline numbers and versions
for f, ver in [("outputs/discrete_rv_r.txt", "R version 4.3.3"),
               ("outputs/discrete_rv_python.txt", "Python 3.12.3")]:
    txt = Path(f).read_text()
    assert ver in txt
    for needle in ["rows: 14", "missing codes: 0", "E= 1.95", "Var= 1.2475",
                   "E= 1.85", "Var= 6.5275", "E= 120", "Var= 1005600",
                   "P(requests >= 3) = 0.3", "P(1 < requests <= 3) = 0.55",
                   "P(extra minutes >= 5) = 0.2", "E = 89", "Var = 499"]:
        assert needle in txt, (f, needle)

# --- Figure protocol: generate every plotted CSV here, then assert ---
tex = Path("content.tex").read_text()

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return list(csv.DictReader(open(path)))

# Fig 1+3 pmf bars (requests): one bar per category, heights = pmf, sum to 1
fig = write_csv("data/fig_requests_pmf.csv", ["x", "p"], req)
assert [(float(r["x"]), float(r["p"])) for r in fig] == req
assert abs(sum(float(r["p"]) for r in fig) - 1) < 1e-12   # mass sums to 1
assert len(fig) == 5                                        # one bar/category
assert tex.count("table[x=x,y=p,col sep=comma] {data/fig_requests_pmf.csv}") == 2
assert "$P(X=2)=0.35$" in tex                               # annotation = pmf

# Fig 2 CDF steps + left-limit (open) and at-jump (filled) markers
steps = [(-0.6, 0)] + [(x, f) for (x, _), f in zip(req, cdf)] + [(4.8, 1.0)]
fig = write_csv("data/fig_requests_cdf_steps.csv", ["x", "F"], steps)
assert [(float(r["x"]), float(r["F"])) for r in fig] == steps
left = [(x, round(f - p, 10)) for (x, p), f in zip(req, cdf)]
fig = write_csv("data/fig_requests_cdf_left.csv", ["x", "F"], left)
assert [(float(r["x"]), float(r["F"])) for r in fig] == left
at = [(x, f) for (x, _), f in zip(req, cdf)]
fig = write_csv("data/fig_requests_cdf_at.csv", ["x", "F"], at)
assert [(float(r["x"]), float(r["F"])) for r in fig] == at
jumps = [round(a[1] - b[1], 10) for a, b in zip(at, left)]
assert jumps == [p for _, p in req]                         # jump heights = pmf
for name in ["fig_requests_cdf_steps", "fig_requests_cdf_left",
             "fig_requests_cdf_at"]:
    assert f"table[x=x,y=F,col sep=comma] {{data/{name}.csv}}" in tex
assert "$F(2)=0.70$" in tex and "$F(3)=0.90$" in tex        # annotations = CDF

# Fig 3 balance-point line at E(X)=1.95 over the same pmf bars
fig = write_csv("data/fig_balance_mean.csv", ["x", "y"], [(round(mu, 10), 0), (round(mu, 10), 0.42)])
assert [float(r["x"]) for r in fig] == [1.95, 1.95]
assert "table[x=x,y=y,col sep=comma] {data/fig_balance_mean.csv}" in tex
assert "$E(X)=1.95$" in tex                                 # annotation = output


# --- v1.4 tail checks: figures, copy-ready prompts, answer frame ---
import re
assert "bar shift=0pt" in tex          # bar series carry the shift guard
for h in re.findall(r"height=([0-9.]+)cm", tex):
    assert float(h) >= 4.5, h          # key figures at least 4.5cm high
assert "addlegendentry" not in tex     # no legend hiding data in this deck
assert r"\section{Appendix: Copy-Ready Prompts}" in tex
assert "discrete_rv_prompts.md" not in tex   # prompts/*.md is source only
assert r"\ifFSselfstudy" in tex.split("fs61-transfer-answer")[0][-200:]
for name, total in [("weak_prompt.txt", 1), ("improved_prompt.txt", 25),
                    ("followup_prompts.txt", 12), ("prompt_card.txt", 14)]:
    txt = Path("prompts", name).read_text()
    assert len(txt.strip().splitlines()) == total, name
    assert txt.isascii() and "$" not in txt and "\\" not in txt, name
    assert "\u201c" not in txt and "\u201d" not in txt, name  # straight quotes
    assert tex.count("prompts/" + name) >= 2, name  # main slides + appendix

print("verify_T6_1_v14: ALL CHECKS PASSED")
print(f"requests E={mu} Var={var} SD={sd:.6f}; journey E={mu_j} Var={var_j} "
      f"SD={sd_j:.6f}; insurance E={mu_i} SD={sd_i:.3f}; Z Var={var_z}; "
      f"transfer E={mu_t} Var={var_t} SD={sd_t:.6f}")
