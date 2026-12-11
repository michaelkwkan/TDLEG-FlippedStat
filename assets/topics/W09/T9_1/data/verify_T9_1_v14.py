#!/usr/bin/env python3
"""Verify every number on Topic 9.1 v1.4 slides (synthetic data only).
Reads the shipped CSVs, asserts group summaries, recomputes ANOVA,
Welch+Holm, chi-square, unpooled-Wald risk differences, the Hong Kong
revision example, the cycling method-transfer referee values and the
exercise answers. Writes T9_1_v14_expected_values.txt beside itself.
Run: python3 data/verify_T9_1_v14.py  (Python 3.12.3, scipy 1.11.4)
"""
import csv, math, statistics
from collections import defaultdict
from pathlib import Path
from scipy import stats

HERE = Path(__file__).resolve().parent
OUT = []
def log(s=""): OUT.append(str(s)); print(s)
def close(a, b, tol=5e-4, label=""):
    assert abs(a - b) <= tol, f"{label}: {a} vs {b}"
    return a

def load(fn, gcol, vcol, rcol):
    rows = list(csv.DictReader(open(HERE / fn)))
    vals, resp = defaultdict(list), defaultdict(int)
    for r in rows:
        vals[r[gcol]].append(float(r[vcol])); resp[r[gcol]] += int(r[rcol])
    keys = list(vals)
    return keys, [statistics.mean(vals[k]) for k in keys], \
        [statistics.stdev(vals[k]) for k in keys], \
        [len(vals[k]) for k in keys], [resp[k] for k in keys], len(rows)

def holm(p):
    order = sorted(range(len(p)), key=lambda i: p[i])
    out, run = [0] * len(p), 0
    for rank, i in enumerate(order):
        run = max(run, (len(p) - rank) * p[i]); out[i] = min(1.0, run)
    return out

def analyse(name, means, sds, ns, resp):
    k, N = len(means), sum(ns)
    grand = sum(n * m for n, m in zip(ns, means)) / N
    ssb = sum(n * (m - grand) ** 2 for n, m in zip(ns, means))
    ssw = sum((n - 1) * s * s for n, s in zip(ns, sds))
    F = (ssb / (k - 1)) / (ssw / (N - k)); pF = stats.f.sf(F, k - 1, N - k)
    log(f"{name}: grand={grand:.4f} SSB={ssb:.2f} SSW={ssw:.2f} "
        f"F({k-1},{N-k})={F:.4f} p={pF:.4f} eta2={ssb/(ssb+ssw):.4f}")
    pairs = [(1, 0), (2, 0), (2, 1)]; raw = []
    for i, j in pairs:
        d = means[i] - means[j]
        vi, vj = sds[i] ** 2 / ns[i], sds[j] ** 2 / ns[j]
        se = math.sqrt(vi + vj)
        df = (vi + vj) ** 2 / (vi ** 2 / (ns[i] - 1) + vj ** 2 / (ns[j] - 1))
        t = d / se; pp = 2 * stats.t.sf(abs(t), df); raw.append(pp)
        crit = stats.t.ppf(0.975, df)
        log(f"{name} Welch {i}-{j}: diff={d:+.2f} 95% CI "
            f"({d-crit*se:+.2f},{d+crit*se:+.2f}) t={t:.3f} df={df:.1f} p={pp:.4f}")
    log(f"{name} Welch Holm p: {[round(x,4) for x in holm(raw)]}")
    tot = sum(resp)
    chi2 = sum((r - n * tot / N) ** 2 / (n * tot / N)
               + ((n - r) - n * (N - tot) / N) ** 2 / (n * (N - tot) / N)
               for r, n in zip(resp, ns))
    log(f"{name} chi2(2)={chi2:.4f} p={stats.chi2.sf(chi2,2):.4f} "
        f"expected responders/arm={[round(n*tot/N,2) for n in ns]}")
    raw2 = []
    for i, j in pairs:
        pa, pb = resp[i] / ns[i], resp[j] / ns[j]; d = pa - pb
        se = math.sqrt(pa * (1 - pa) / ns[i] + pb * (1 - pb) / ns[j])
        pp = 2 * stats.norm.sf(abs(d / se)); raw2.append(pp)
        log(f"{name} risk diff {i}-{j} (unpooled Wald): {d:+.3f} "
            f"95% CI ({d-1.96*se:+.3f},{d+1.96*se:+.3f}) p={pp:.4f}")
    log(f"{name} risk-diff Holm p: {[round(x,4) for x in holm(raw2)]}")
    for m, s, n in zip(means, sds, ns):
        half = stats.t.ppf(0.975, n - 1) * s / math.sqrt(n)
        log(f"{name} mean {m:.1f} 95% CI ({m-half:.2f},{m+half:.2f})")
    return F, pF, raw, chi2, raw2

log("Topic 9.1 v1.4 expected values (all data synthetic)")
keys, m, s, n, r, N = load("trial_synthetic.csv", "arm", "improvement", "responder")
assert keys == ["A", "B", "C"] and N == 120 and n == [40] * 3 and r == [18, 26, 29]
for a, b in zip(m, [5.2, 7.1, 7.8]): close(a, b, 1e-3, "trial mean")
for a, b in zip(s, [4.0, 4.2, 4.5]): close(a, b, 1e-3, "trial sd")
F, pF, raw, chi2, raw2 = analyse("trial", m, s, n, r)
close(F, 4.0304); close(pF, 0.0203); close(chi2, 6.7852)
close(holm(raw)[0], 0.0832); close(holm(raw)[1], 0.0235)
close(holm(raw2)[0], 0.1329); close(holm(raw2)[1], 0.0278)
close(min(holm(raw + raw2)), 0.0469, 1e-3, "six-family")
log(f"trial one family of six: smallest Holm p={min(holm(raw+raw2)):.4f}")

keys, m, s, n, r, N = load("hk_revision_synthetic.csv", "format", "score_gain", "passed")
assert N == 90 and n == [30] * 3 and r == [14, 20, 22]
for a, b in zip(m, [4.8, 6.0, 6.4]): close(a, b, 1e-3, "hk mean")
for a, b in zip(s, [3.6, 3.8, 4.0]): close(a, b, 1e-3, "hk sd")
F, pF, raw, chi2, raw2 = analyse("hk_revision", m, s, n, r)
close(F, 1.4378); close(pF, 0.2430); close(chi2, 4.9160)
close(holm(raw2)[1], 0.0854)

keys, m, s, n, r, N = load("hk_cycling_transfer_synthetic.csv", "plan", "speed_gain", "target_met")
assert N == 75 and n == [25] * 3 and r == [10, 15, 13]
F, pF, raw, chi2, raw2 = analyse("cycling_transfer", m, s, n, r)
close(F, 1.9178); close(pF, 0.1544); close(holm(raw)[0], 0.1477)
close(chi2, 2.0270)

# Exercises (new numbers, separate from worked examples)
log(f"exercise1 Holm of raw 0.030/0.004/0.400: "
    f"{[round(x,3) for x in holm([0.030,0.004,0.400])]}")
assert holm([0.030, 0.004, 0.400]) == [0.06, 0.012, 0.4]
se = math.sqrt(36 / 30 + 36 / 30); t = 3 / se
close(t, 1.9365); close(2 * stats.t.sf(t, 58), 0.0577)
log(f"exercise3 Welch: SE={se:.3f} t(58)={t:.2f} p={2*stats.t.sf(t,58):.4f}")
log("ALL ASSERTIONS PASSED")
(HERE / "T9_1_v14_expected_values.txt").write_text("\n".join(OUT) + "\n")
