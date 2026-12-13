#!/usr/bin/env python3
"""Recompute every on-screen number for T6_3_video from the deck's shipped
synthetic CSVs / figure CSVs / verbatim outputs, asserting against deck
frames F1-F61 (content.tex order). Writes ../values.json.
Gated exercise/transfer answers (F69-F73) are NOT computed or used;
the B14 two-hour variant is posed unanswered and NOT computed."""
import csv, json, math, pathlib, statistics
from scipy.stats import poisson, binom, chi2

HERE = pathlib.Path(__file__).resolve()
VDIR = HERE.parents[1]
DECK = HERE.parents[4] / "fs_slides/topics/W06/T6_3"

def rows(p):
    with open(DECK / p) as f:
        return list(csv.DictReader(f))

def close(a, b, tol=5e-5):
    assert abs(a - b) <= tol, (a, b)

# --- clinic model lambda=3.2/hour (F1-F11) ---
lam = 3.2
clinic_pmf = [float(poisson.pmf(k, lam)) for k in range(12)]
fig = rows("data/fig_clinic_pmf.csv")
for k, r in enumerate(fig):
    close(clinic_pmf[k], float(r["p_body"]) + float(r["p_tail"]), 1e-6)
p0, ple2, ple5 = poisson.pmf(0, lam), poisson.cdf(2, lam), poisson.cdf(5, lam)
pge6 = poisson.sf(5, lam)
for got, deck in [(p0, 0.0408), (ple2, 0.3799), (ple5, 0.8946), (pge6, 0.1054)]:
    close(got, deck)
close(1 - ple5, pge6, 1e-12)
close(math.sqrt(lam), 1.79, 5e-3)
# illustrative AI answer (F59): 1-P(X<=6) is P(X>=7), not P(X>=6)
close(1 - poisson.cdf(6, lam), poisson.sf(6, lam), 1e-12)
assert poisson.sf(6, lam) < pge6 - 0.05

# lambda 2 vs 4 pmfs (F6)
fig24 = rows("data/fig_pmf_lambda2_lambda4.csv")
pmf2 = [float(poisson.pmf(k, 2)) for k in range(11)]
pmf4 = [float(poisson.pmf(k, 4)) for k in range(11)]
for k, r in enumerate(fig24):
    close(pmf2[k], float(r["p_lambda2"]), 1e-6)
    close(pmf4[k], float(r["p_lambda4"]), 1e-6)
close(poisson.sf(7, 4), 0.0511)

# halving the window (F12)
close(poisson.pmf(0, 1.6), 0.2019); close(poisson.sf(3, 1.6), 0.0788)

# --- Poisson approximation to binomial (F16-F28) ---
limit_pts = [(n, (1 - 2 / n) ** n) for n in (20, 200, 2000)]
for (n, val), deck in zip(limit_pts, (0.1216, 0.1340, 0.1352)):
    close(val, deck)
close(math.exp(-2), 0.1353)
figlim = {int(r["n"]): float(r["value"]) for r in rows("data/fig_limit.csv")}
for n, val in limit_pts:
    close(val, figlim[n], 1e-6)
scen = [(200, 0.01), (50, 0.10), (20, 0.25)]
approx = []
figapp = rows("data/fig_approx.csv")
for (n, p), r in zip(scen, figapp):
    exact, pois = float(binom.sf(4, n, p)), float(poisson.sf(4, n * p))
    close(exact, float(r["exact"]), 1e-6); close(pois, float(r["poisson"]), 1e-6)
    approx.append(dict(n=n, p=p, lam=n * p, exact=exact, poisson=pois,
                       error=abs(exact - pois), var_ratio=1 / (1 - p),
                       sd_ratio=1 / math.sqrt(1 - p)))
for a, deck_e, deck_p in zip(approx, (0.0517, 0.5688, 0.5852), (0.0527, 0.5595, 0.5595)):
    close(a["exact"], deck_e); close(a["poisson"], deck_p)
close(approx[0]["error"], 0.001, 5e-4); close(approx[2]["error"], 0.026, 5e-4)
close(approx[2]["var_ratio"], 1.33, 5e-3); close(approx[2]["sd_ratio"], 1.15, 5e-3)
close(approx[0]["var_ratio"], 1.01, 5e-3); close(approx[0]["sd_ratio"], 1.005, 5e-4)
# 1000 items (F27)
close(binom.sf(4, 1000, 0.002), 0.0525); close(poisson.sf(4, 2), 0.0527)

# --- overdispersion (F29-F35) ---
daily = [int(r["count"]) for r in rows("data/daily_counts_synthetic.csv")]
assert len(daily) == 20
dmean, dvar = statistics.mean(daily), statistics.variance(daily)
close(dmean, 6.1, 1e-12); close(dvar, 26.94, 5e-3); close(dvar / dmean, 4.42, 5e-3)
close(19 * dvar / dmean, 83.9, 0.05)
bins = [(0, 2), (3, 5), (6, 8), (9, 11), (12, 10**9)]
obs = [sum(a <= v <= b for v in daily) for a, b in bins]
exp = [20 * (poisson.cdf(b, 6.1) - poisson.cdf(a - 1, 6.1)) for a, b in bins]
figod = rows("data/fig_overdispersion.csv")
assert obs == [int(r["observed"]) for r in figod] == [5, 7, 3, 2, 3]
for e, r in zip(exp, figod):
    close(e, float(r["expected"]), 1e-4)
# two-rate example (F33): half lambda=1, half lambda=7
mu_mix, tau2 = 4.0, 9.0
assert mu_mix + tau2 == 13; close(13 / 4, 3.25, 1e-12)

# --- workflow: synthetic clinic hours (F40-F58) ---
raw = rows("data/clinic_hourly_synthetic.csv")
assert len(raw) == 63
calls = [int(r["calls"]) for r in raw if int(r["calls"]) != -99]
assert len(raw) - len(calls) == 3 and len(calls) == 60
lam_hat, s2 = statistics.mean(calls), statistics.variance(calls)  # ddof=1
close(lam_hat, 3.2333); close(s2, 2.8938); close(s2 / lam_hat, 0.8950)
D = 59 * s2 / lam_hat
close(D, 52.80, 5e-3); close(chi2.sf(D, 59), 0.7018)
wf = dict(rows_read=63, missing=3, n=60, lam_hat=lam_hat, var=s2,
          ratio=s2 / lam_hat, D=D, df=59, p_disp=float(chi2.sf(D, 59)),
          p0=float(poisson.pmf(0, lam_hat)), ple2=float(poisson.cdf(2, lam_hat)),
          pge6=float(poisson.sf(5, lam_hat)), half_lam=lam_hat / 2,
          half_p0=float(poisson.pmf(0, lam_hat / 2)),
          q95=int(poisson.ppf(0.95, lam_hat)))
for got, deck in [(wf["p0"], 0.0394), (wf["ple2"], 0.3730), (wf["pge6"], 0.1092),
                  (wf["half_lam"], 1.6167), (wf["half_p0"], 0.1986)]:
    close(got, deck)
assert wf["q95"] == 6
# endpoint identities shown on screen (F45/F48/F52)
close(poisson.sf(5, lam_hat), 1 - poisson.cdf(5, lam_hat), 1e-12)
assert abs(poisson.sf(6, lam_hat) - wf["pge6"]) > 0.05
# verbatim outputs carry the same headline numbers
for fn in ("outputs/poisson_clinic_r.txt", "outputs/poisson_clinic_python.txt"):
    txt = (DECK / fn).read_text()
    for needle in ("rows read: 63", "missing (-99): 3", "valid n: 60",
                   "3.2333", "2.8938", "0.8950", "52.80", "0.7018",
                   "0.0394", "0.3730", "0.1092", "1.6167", "0.1986"):
        assert needle in txt, (fn, needle)
wf["output_lines"] = ["rows 63 · missing 3 · n 60",
                      "lambda-hat 3.2333 /hour",
                      "var/mean 0.8950 · D 52.80",
                      "sf(5) = 0.1092  (= P>=6)"]

values = {
    "clinic": dict(lam=lam, pmf=clinic_pmf, p0=float(p0), ple2=float(ple2),
                   ple5=float(ple5), pge6=float(pge6), sd=math.sqrt(lam),
                   pge7=float(poisson.sf(6, lam))),
    "pmf_lambda2": pmf2, "pmf_lambda4": pmf4,
    "half": dict(lam=1.6, p0=float(poisson.pmf(0, 1.6)),
                 pge4=float(poisson.sf(3, 1.6))),
    "limit": dict(points=[list(p) for p in limit_pts], e_neg2=math.exp(-2)),
    "approx": approx,
    "items1000": dict(exact=float(binom.sf(4, 1000, 0.002)),
                      poisson=float(poisson.sf(4, 2))),
    "daily": dict(n=20, mean=dmean, var=dvar, ratio=dvar / dmean,
                  D=float(19 * dvar / dmean), obs=obs,
                  exp=[float(e) for e in exp],
                  bin_labels=["0-2", "3-5", "6-8", "9-11", "12+"]),
    "two_rate": dict(mu=mu_mix, tau2=tau2, var=13.0, ratio=3.25),
    "workflow": wf,
    "source": "deck T6_3 shipped synthetic CSVs, fig_*.csv, verbatim R/Python outputs; F1-F61",
}
(VDIR / "values.json").write_text(json.dumps(values, indent=1) + "\n")
print("compute OK: clinic pge6=%.4f approx errors=%s daily ratio=%.2f wf pge6=%.4f"
      % (pge6, [round(a["error"], 4) for a in approx], dvar / dmean, wf["pge6"]))
