"""Assert every number in Topic 5.8 v1.4 (run from topic folder).

Also generates the plotted figure CSVs (figure protocol): every statistical
figure is plotted with \\addplot table from a CSV written here, from the same
shipped data as the slide numbers.
"""
import csv, re
from fractions import Fraction as F

def rows(path):
    return list(csv.DictReader(open(path)))

def close(a, b, tol=5e-4):
    return abs(a - b) < tol

tex = open("content.tex").read()

# --- factory (5.8.1/5.8.2) ---
fac = rows("data/factory_synthetic.csv")
prior = [float(r["prior"]) for r in fac]
like = [float(r["p_defect_given_machine"]) for r in fac]
assert prior == [0.50, 0.30, 0.20] and like == [0.02, 0.04, 0.07]
assert close(sum(prior), 1.0, 1e-12)
joint = [p * l for p, l in zip(prior, like)]
assert all(close(j, e, 1e-12) for j, e in zip(joint, [0.010, 0.012, 0.014]))
total = sum(joint); assert close(total, 0.036, 1e-12)
post = [j / total for j in joint]
assert [round(x, 3) for x in post] == [0.278, 0.333, 0.389]
assert close(sum(post), 1.0, 1e-12)
# natural frequencies per 1000
assert [round(1000 * p) for p in prior] == [500, 300, 200]
assert [round(1000 * j) for j in joint] == [10, 12, 14]
assert F(14, 36) == F(7, 18) and round(14 / 36, 3) == 0.389
# odds form M3 vs M1
assert close(prior[2] / prior[0], 0.40, 1e-12)
assert close(like[2] / like[0], 3.5, 1e-12)
assert close(post[2] / post[0], 1.40, 1e-9)
# AI error slide: transposed conditional P(D|M3)=0.07 reported as P(M3|D),
# whose correct value is post[2]=0.389 (asserted above); colleague exercise
assert close(like[2], 0.07, 1e-12) and not close(like[2], post[2], 1e-3)
assert close(0.28 + 0.33 + 0.49, 1.10, 1e-12)
assert close(0.49 / 0.28, 1.75, 1e-12)

# --- spam + boxes (other_examples) ---
oth = rows("data/other_examples_synthetic.csv")
for scen, exp_total, exp_post0 in [("spam", 0.31, 0.774), ("boxes", 0.40, 0.75)]:
    g = [r for r in oth if r["scenario"] == scen]
    j = [float(r["prior"]) * float(r["likelihood"]) for r in g]
    assert close(sum(float(r["prior"]) for r in g), 1.0, 1e-12)
    assert close(sum(j), exp_total, 1e-12)
    assert round(j[0] / sum(j), 3) == exp_post0
# spam counts per 1000: 240 spam-word, 70 genuine-word
assert round(240 / 310, 3) == 0.774
# boxes counts per 1000: 600/400 trials, 300/100 red
assert 300 / 400 == 0.75

# --- Hong Kong trips (worked example + Part B) ---
hk = rows("data/hk_trips_synthetic.csv")
hprior = [float(r["prior"]) for r in hk]
hlike = [float(r["p_late_given_mode"]) for r in hk]
assert hprior == [0.55, 0.30, 0.15] and hlike == [0.04, 0.12, 0.20]
assert close(sum(hprior), 1.0, 1e-12)
hjoint = [p * l for p, l in zip(hprior, hlike)]
assert all(close(j, e, 1e-12) for j, e in zip(hjoint, [0.022, 0.036, 0.030]))
assert close(sum(hjoint), 0.088, 1e-12)
hpost = [j / sum(hjoint) for j in hjoint]
assert [round(x, 3) for x in hpost] == [0.250, 0.409, 0.341]
assert [round(1000 * p) for p in hprior] == [550, 300, 150]
assert [round(1000 * j) for j in hjoint] == [22, 36, 30]
assert round(36 / 88, 3) == 0.409 and 22 / 88 == 0.250
# wrong answer: normalising late rates alone
wrong = [l / sum(hlike) for l in hlike]
assert [round(x, 3) for x in wrong] == [0.111, 0.333, 0.556]
assert close(sum(wrong), 1.0, 1e-12)
# follow-up sensitivity: East Rail late rate 0.08
sjoint = [0.55 * 0.08, 0.036, 0.030]
assert all(close(j, e, 1e-12) for j, e in zip(sjoint, [0.044, 0.036, 0.030]))
assert close(sum(sjoint), 0.110, 1e-12)
assert [round(j / sum(sjoint), 3) for j in sjoint] == [0.400, 0.327, 0.273]

# --- verbatim outputs contain headline numbers + versions actually used ---
for f in ["outputs/bayes_hk_r.txt", "outputs/bayes_hk_python.txt"]:
    t = open(f).read()
    for needle in ["rows in file: 3", "missing values: 0", "prior sum: 1.000",
                   "0.022 0.036 0.030", "P(late): 0.088",
                   "0.250 0.409 0.341", "22 36 30"]:
        assert needle in t, (f, needle)
assert "R version 4.3.3" in open("outputs/bayes_hk_r.txt").read()
assert "Python 3.12.3" in open("outputs/bayes_hk_python.txt").read()
# output slides include the files verbatim (lstinputlisting, no hand typing)
assert r"\lstinputlisting[basicstyle=\ttfamily\small]{outputs/bayes_hk_r.txt}" in tex
assert r"\lstinputlisting[basicstyle=\ttfamily\small]{outputs/bayes_hk_python.txt}" in tex

# --- Figure protocol: generate plotted CSVs, then assert against data ---
def write_csv(path, header, data):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)
    return rows(path)

# Fig 1 factory prior vs posterior: 3 categories, each series sums to 1
fig = write_csv("data/fig_factory_prior_posterior.csv",
                ["position", "prior", "posterior"],
                [(i + 1, f"{prior[i]:.3f}", f"{post[i]:.3f}") for i in range(3)])
assert [int(r["position"]) for r in fig] == [1, 2, 3]          # one bar/category
assert close(sum(float(r["prior"]) for r in fig), 1.0, 1e-9)   # priors sum to 1
assert close(sum(float(r["posterior"]) for r in fig), 1.0, 1e-3)  # posteriors sum to 1 (3dp)
assert [float(r["posterior"]) for r in fig] == [0.278, 0.333, 0.389]
assert "table[x=position,y=prior,col sep=comma] {data/fig_factory_prior_posterior.csv}" in tex
assert "table[x=position,y=posterior,col sep=comma] {data/fig_factory_prior_posterior.csv}" in tex

# Fig 2 Hong Kong prior vs posterior (redrawn from R/Python output)
fig = write_csv("data/fig_hk_prior_posterior.csv",
                ["position", "prior", "posterior"],
                [(i + 1, f"{hprior[i]:.3f}", f"{hpost[i]:.3f}") for i in range(3)])
assert [int(r["position"]) for r in fig] == [1, 2, 3]
assert close(sum(float(r["prior"]) for r in fig), 1.0, 1e-9)
assert close(sum(float(r["posterior"]) for r in fig), 1.0, 1e-9)
assert [float(r["posterior"]) for r in fig] == [0.250, 0.409, 0.341]
# annotated/plotted values match outputs/*.txt
assert "0.250 0.409 0.341" in open("outputs/bayes_hk_r.txt").read()
assert "table[x=position,y=prior,col sep=comma] {data/fig_hk_prior_posterior.csv}" in tex
assert "table[x=position,y=posterior,col sep=comma] {data/fig_hk_prior_posterior.csv}" in tex
assert "redrawn from R/Python output" in tex
# no hand-typed bar coordinates anywhere
assert "coordinates {" not in tex

# --- v1.4 lint ---
assert not re.search(r"P\.\d", tex), "hard-coded P.xx remains"
for banned in ["SYNTHETIC", "Read:", "Source:", "instructor", "planned"]:
    assert banned not in tex, banned
assert tex.count(r"\FSPredict") == 7          # one per section incl. authentic case
assert r"\FSLO{W5.3" in tex
assert ("Copy-ready" in tex or "Copy-Ready" in tex) or (r"\begin{fsprompt}" in tex and r"\begin{fspromptcard}" in tex)
assert "Credits and Data Sources" in tex and r"\IMSlic" in tex
assert "jamovi" not in tex.lower()
labels = re.findall(r"label=(fs58-[^,\]}]+)", tex)
assert len(labels) == len(set(labels))  # appendix frames may be unlabelled
print("FIGURE CHECKS PASSED: factory + HK prior/posterior bars, 3 categories each, "
      "each series sums to 1, annotations match outputs")
print("ALL CHECKS PASSED: Topic 5.8 v1.4")
