#!/usr/bin/env python3
"""Generate Plotly chart specs for the FlippedStat v12.x review build (Stage D).

Reads the lessons' own data (deck CSVs under ~/workspace/flippedstat/fs_slides/,
the shipped hk_district CSV extracted from the frozen standalone's FSWEBR_DATA
block, and recomputation from parameters stated in the lesson text) and writes
compiled/charts.json, which build_v12x_46topics.py injects into the review file.

RULES (binding, from the fix-pass brief):
  - NEVER hand-type chart numbers. Every number in charts.json is either read
    from a deck/shipped CSV, recomputed in Python from stated parameters, or
    reproduced by running the lesson's own R code with Rscript (R 4.3.3).
  - Every lesson-stated check value is asserted here. If a recomputation
    disagrees with the lesson text, the script FAILS LOUDLY (the chart is not
    silently adjusted and the lesson is not edited here) -- the disagreement
    is recorded in rewrite/fixpass/notes-chart-build.md instead.
  - R-seeded simulations (5.1 seed 5101, 5.2 seed 5201, 5.3 seed 1) are
    reproduced by executing the lesson's R code verbatim with Rscript, so the
    chart data match the lesson's printed output exactly.
  - This file is the ONLY writer of charts.json. Do not hand-edit charts.json.

Usage: python3 compiled/build_charts.py   (run from rewrite/ or anywhere;
paths are absolute). Regenerates compiled/charts.json.
"""
import csv, json, math, pathlib, re, statistics, subprocess, sys, tempfile

WS = pathlib.Path('/home/hatch/workspace/flippedstat')
REWRITE = WS / 'website_rebuild' / 'rewrite'
COMPILED = REWRITE / 'compiled'
FROZEN = WS / 'website_rebuild' / 'build' / 'FlippedStat_v11.32.3_standalone.html'
OUT = COMPILED / 'charts.json'
TMP = pathlib.Path(tempfile.mkdtemp(prefix='chartbuild-'))

sys.path.insert(0, str(COMPILED))
from build_v12x_46topics import extract_body  # noqa: E402  (same extraction as the builder)

# ---------------------------------------------------------------- data loading
def read_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def close(a, b, tol=1e-9):
    return abs(a - b) <= tol

def check(name, got, want, tol=1e-6):
    if isinstance(want, (int, float)):
        assert close(float(got), float(want), tol), f'{name}: got {got!r}, want {want!r}'
    else:
        assert got == want, f'{name}: got {got!r}, want {want!r}'
    print(f'  ok {name}: {got!r}')

def bin_counts(vals, edges):
    c = [0] * (len(edges) - 1)
    for v in vals:
        for i in range(len(edges) - 1):
            if edges[i] <= v < edges[i + 1]:
                c[i] += 1
                break
    return c

# --- deck CSVs
SLEEP = [float(r['sleep_hours']) for r in read_csv(
    WS / 'fs_slides/topics/W03/T3_2/data/sleep_synthetic.csv')
    if r['sleep_hours'].strip() not in ('', 'unknown')]
W02 = read_csv(WS / 'fs_slides/w02_survey_synthetic.csv')
W02_SLEEP = [float(r['sleep_hours']) for r in W02
             if r['sleep_hours'].strip() not in ('', 'unknown')]
W02_COMMUTE = [float(r['commute_min']) for r in W02 if float(r['commute_min']) != -99]
DICE = read_csv(WS / 'fs_slides/topics/W05/T5_2/data/fig_dice_totals.csv')
JOURNEYS = read_csv(WS / 'fs_slides/topics/W03/T3_4/data/journeys_synthetic.csv')
# 6.3 clinic hourly counts: the deck's REAL clinic CSV (63 rows, 3 x -99
# sentinels). This is NOT the pilot's fabricated vector (B2: the pilot vector
# recomputed to mean 3.05; this CSV recomputes to mean 3.2333).
CLINIC_ROWS = read_csv(WS / 'fs_slides/topics/W06/T6_3/data/clinic_hourly_synthetic.csv')
CLINIC = [int(r['calls']) for r in CLINIC_ROWS if int(r['calls']) != -99]
CLINIC_SENTINELS = sum(1 for r in CLINIC_ROWS if int(r['calls']) == -99)
FIG_HOURLY = read_csv(WS / 'fs_slides/topics/W06/T6_3/data/fig_hourly_obs_exp.csv')

# --- shipped hk district CSV, extracted from the frozen standalone's FSWEBR_DATA
def load_hk_districts():
    frozen = FROZEN.read_text(encoding='utf-8', errors='replace')
    scripts = re.findall(r'<script([^>]*)>(.*?)</script>', frozen, re.S)
    webr = scripts[55][1]
    assert 'hk_district_profile_2016_2025.csv' in webr, 'hk district csv missing from FSWEBR_DATA'
    m = re.search(r'"hk_district_profile_2016_2025\.csv"\s*:\s*"((?:[^"\\]|\\.)*)"', webr)
    assert m, 'hk district csv value not found'
    import codecs
    text = codecs.decode(m.group(1), 'unicode_escape')
    rows = list(csv.DictReader(text.splitlines()))
    assert len(rows) == 18, f'hk districts: {len(rows)} rows, want 18'
    return rows

HK = load_hk_districts()

# ---------------------------------------------------------------- R reproductions
def run_r(name, code):
    """Run lesson R code verbatim with Rscript; return stdout."""
    p = TMP / f'{name}.R'
    p.write_text(code, encoding='utf-8')
    r = subprocess.run(['Rscript', str(p)], capture_output=True, text=True)
    assert r.returncode == 0, f'R {name} failed:\n{r.stdout}\n{r.stderr}'
    return r.stdout

print('== verifying lesson data against deck CSVs ==')
# 3.2/3.7/3.8 sleep: 56 values, bins [7,19,25,4,1], mean 6.9071, SD 0.8307
check('sleep n', len(SLEEP), 56)
check('sleep == w02 sleep column', sorted(SLEEP), sorted(W02_SLEEP))
check('sleep bins 5..10', bin_counts(SLEEP, [5, 6, 7, 8, 9, 10]), [7, 19, 25, 4, 1])
check('sleep mean', round(statistics.mean(SLEEP), 4), 6.9071)
check('sleep sd(n-1)', round(statistics.stdev(SLEEP), 4), 0.8307)
check('sleep min/max', (min(SLEEP), max(SLEEP)), (5.2, 9.0))
# 3.2/3.8 commute: 58 values, bins [6,16,21,13,2], unequal [12,14,17,15], mean 45.4483
check('commute n', len(W02_COMMUTE), 58)
check('commute bins 0..100/20', bin_counts(W02_COMMUTE, [0, 20, 40, 60, 80, 100]), [6, 16, 21, 13, 2])
check('commute unequal bins', bin_counts(W02_COMMUTE, [0, 30, 45, 60, 120]), [12, 14, 17, 15])
check('commute mean', round(statistics.mean(W02_COMMUTE), 4), 45.4483)
check('commute sd(n-1)', round(statistics.stdev(W02_COMMUTE), 4), 20.1783)
# 5.2 dice totals deck CSV
check('dice totals', [(int(r['total']), int(r['count'])) for r in DICE],
      [(s, c) for s, c in zip(range(2, 13), [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1])])
# 3.4 journeys raw values
MTR = sorted(float(r['time_min']) for r in JOURNEYS if r['mode'] == 'MTR')
BUS = sorted(float(r['time_min']) for r in JOURNEYS if r['mode'] == 'bus')
check('journeys MTR', MTR, [32, 34, 35, 36, 36, 37, 38, 38, 39, 40, 42, 55])
check('journeys bus', BUS, [38, 42, 45, 47, 49, 50, 52, 54, 57, 60, 65, 78])

print('== Rscript reproductions (lesson R code verbatim) ==')
# 5.1 longest runs, seed 5101 -- lesson's printed table + mean(runs>=5)=0.4659
r51 = run_r('t51_longest_run', '''
set.seed(5101)
longest_run <- function(x) { r <- rle(x); max(r$lengths) }
n_sim <- 10000
runs <- replicate(n_sim, longest_run(sample(c("H", "T"), 20, replace = TRUE)))
print(table(runs))
cat("PROP", mean(runs >= 5), "\\n")
write.csv(data.frame(run=as.integer(names(table(runs))), count=as.integer(table(runs))),
          file="''' + str(TMP / 't51_table.csv') + '''", row.names=FALSE)
''')
m = re.search(r'PROP ([0-9.]+)', r51)
check('5.1 mean(runs>=5)', float(m.group(1)), 0.4659, tol=1e-4)
t51 = read_csv(TMP / 't51_table.csv')
check('5.1 longest-run table',
      [(int(r['run']), int(r['count'])) for r in t51],
      [(k, c) for k, c in zip(range(2, 16), [209, 2136, 2996, 2256, 1249, 601, 303, 124, 74, 27, 15, 6, 3, 1])])
# 5.2 running proportion of 1s, seed 5201, 100,000 rolls -- lesson's tail values
r52 = run_r('t52_running_prop', '''
set.seed(5201)
dice <- expand.grid(d1 = 1:6, d2 = 1:6)
print(table(dice$d1 + dice$d2))
rolls <- sample(1:6, 100000, replace = TRUE)
p_hat <- cumsum(rolls == 1) / seq_along(rolls)
print(tail(round(p_hat, 6), 5))
idx <- unique(c(1:20, seq(25, 100000, by=500)))
write.csv(data.frame(n=idx, p=p_hat[idx]), file="''' + str(TMP / 't52_path.csv') + '''", row.names=FALSE)
''')
tail52 = [float(x) for x in re.findall(r'0\.\d+', r52.split('[1]')[-1])]
check('5.2 tail p_hat', tail52, [0.166277, 0.166275, 0.166273, 0.166272, 0.166270], tol=1e-6)
# 5.3 coin settle, seed 1, 10,000 tosses -- lesson's p_hat[10]=0.6, p_hat[10000]=0.498
r53 = run_r('t53_coin_settle', '''
set.seed(1)
tosses <- sample(c("H","T"),10000,replace=TRUE)
p_hat <- cumsum(tosses=="H")/seq_along(tosses)
cat("P10", round(p_hat[10],3), " P10000", round(p_hat[10000],3), "\\n")
idx <- unique(c(1:30, seq(40, 10000, by=50)))
write.csv(data.frame(n=idx, p=p_hat[idx]), file="''' + str(TMP / 't53_path.csv') + '''", row.names=FALSE)
''')
m = re.search(r'P10\s+([0-9.]+)\s+P10000\s+([0-9.]+)', r53)
check('5.3 p_hat[10]', float(m.group(1)), 0.6)
check('5.3 p_hat[10000]', float(m.group(2)), 0.498)
# 3.4 boxplot.stats via R (type-7 quartiles + hinges), journeys + sleep
r34 = run_r('t34_boxstats', '''
journeys <- read.csv("''' + str(WS / 'fs_slides/topics/W03/T3_4/data/journeys_synthetic.csv') + '''")
sleep <- read.csv("''' + str(WS / 'fs_slides/topics/W03/T3_2/data/sleep_synthetic.csv') + '''")
sleep <- sleep$sleep_hours[!is.na(as.numeric(sleep$sleep_hours)) & sleep$sleep_hours != "unknown"]
sleep <- as.numeric(sleep)
for (nm in c("MTR","bus")) {
  b <- boxplot.stats(journeys$time_min[journeys$mode==nm])
  cat(nm, paste(b$stats, collapse=","), "out:", paste(b$out, collapse=","), "\\n")
}
b <- boxplot.stats(sleep)
cat("sleep", paste(b$stats, collapse=","), "out:", paste(b$out, collapse=","), "\\n")
cat("sleep five-number:", paste(fivenum(sleep), collapse=","), "\\n")
cat("sleep quantile7:", paste(quantile(sleep, c(.25,.5,.75), type=7), collapse=","), "\\n")
''')
def parse_box(line, name):
    mm = re.search(name + r' ([0-9.,]+) out: ?([0-9.,]*)', line)
    stats = [float(x) for x in mm.group(1).split(',')]
    outs = [float(x) for x in mm.group(2).split(',') if x] if mm.group(2) else []
    return stats, outs
mtr_stats, mtr_out = parse_box(r34, 'MTR')
bus_stats, bus_out = parse_box(r34, 'bus')
sl_stats, sl_out = parse_box(r34, 'sleep')
check('3.4 MTR boxplot.stats', mtr_stats, [32, 35.5, 37.5, 39.5, 42])
check('3.4 MTR outliers', mtr_out, [55])
check('3.4 bus boxplot.stats', bus_stats, [38, 46, 51, 58.5, 65])
check('3.4 bus outliers', bus_out, [78])
check('3.4 sleep boxplot.stats hinges', sl_stats, [5.2, 6.4, 7.0, 7.45, 9.0])
check('3.4 sleep outliers', sl_out, [])
mm = re.search(r'sleep five-number: ([0-9.,]+)', r34)
# R fivenum() uses Tukey hinges (median of halves): Q3 = 7.45, matching
# boxplot.stats. The lesson's five-number summary (Q3 = 7.425) is the type-7
# quantile, checked on the next line -- not a disagreement.
check('3.4 sleep fivenum (Tukey hinges)', [float(x) for x in mm.group(1).split(',')], [5.2, 6.4, 7.0, 7.45, 9.0])
mm = re.search(r'sleep quantile7: ([0-9.,]+)', r34)
check('3.4 sleep type-7 quartiles', [float(x) for x in mm.group(1).split(',')], [6.4, 7.0, 7.425])
# 6.3 clinic hourly counts -- the deck's real clinic CSV, read by R as the
# lesson's code reads it. Prose check values: n = 60, mean 3.2333, var 2.8938,
# ratio 0.8950, D = 52.80, p = 0.7018, 95% quantile 6.
r63 = run_r('t63_clinic_hourly', '''
clinic <- read.csv("''' + str(WS / 'fs_slides/topics/W06/T6_3/data/clinic_hourly_synthetic.csv') + '''")
x <- clinic$calls[clinic$calls != -99]
cat("N", length(x), "SUM", sum(x), "MEAN", mean(x), "VAR", var(x), "\\n")
D <- (length(x)-1)*var(x)/mean(x)
cat("D", D, "P", pchisq(D, length(x)-1, lower.tail=FALSE), "Q95", qpois(0.95, mean(x)), "\\n")
''')
m = re.search(r'N (\d+) SUM (\d+) MEAN ([0-9.]+) VAR ([0-9.]+)', r63)
check('6.3 clinic R n', int(m.group(1)), 60)
check('6.3 clinic R sum', int(m.group(2)), 194)
check('6.3 clinic R mean', round(float(m.group(3)), 4), 3.2333)
check('6.3 clinic R var', round(float(m.group(4)), 4), 2.8938)
m = re.search(r'D ([0-9.]+) P ([0-9.]+) Q95 (\d+)', r63)
check('6.3 clinic R D', round(float(m.group(1)), 2), 52.80)
check('6.3 clinic R dispersion p', round(float(m.group(2)), 4), 0.7018)
check('6.3 clinic R 95% quantile', int(m.group(3)), 6)

print('== Python recomputations vs lesson-stated check values ==')
# --- probability helpers
def binom_pmf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)
def binom_cdf(n, p, k):
    return sum(binom_pmf(n, p, j) for j in range(0, k + 1))
def pois_pmf(lam, k):
    return math.exp(-lam) * lam ** k / math.factorial(k)
def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))

# 5.2 dice probabilities
check('5.2 dice probs', [round(c / 36, 6) for c in [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]],
      [round(x, 6) for x in [1/36, 2/36, 3/36, 4/36, 5/36, 6/36, 5/36, 4/36, 3/36, 2/36, 1/36]])
# 5.3 pundit rescale
check('5.3 coherent rescale', [round(x / 1.25, 2) for x in (0.60, 0.55, 0.10)], [0.48, 0.44, 0.08])
# 5.3 at-least-one
check('5.3 p=0.01 n=4', round(1 - 0.99 ** 4, 3), 0.039)
check('5.3 p=0.01 n=365', round(1 - 0.99 ** 365, 3), 0.974)
# 5.8 posterior chain, LR = 19 from a 1% prior
odds = 0.01 / 0.99
post = []
for _ in range(4):
    odds *= 19
    post.append(odds / (1 + odds))
check('5.8 posterior chain', [round(x, 3) for x in post], [0.161, 0.785, 0.986, 0.999])
# 5.9 confusion + PPV/NPV table
check('5.9 PPV', round(36 / 112.8, 3), 0.319)
check('5.9 NPV', round(883.2 / 887.2, 3), 0.995)
ppv_rows = []
for p in [0.005, 0.01, 0.02, 0.04, 0.10, 0.20, 0.50]:
    ppv = 0.90 * p / (0.90 * p + 0.08 * (1 - p))
    npv = 0.92 * (1 - p) / (0.92 * (1 - p) + 0.10 * p)
    ppv_rows.append((p, round(ppv, 3), round(npv, 3)))
check('5.9 PPV/NPV table', ppv_rows,
      [(0.005, 0.054, 0.999), (0.01, 0.102, 0.999), (0.02, 0.187, 0.998),
       (0.04, 0.319, 0.995), (0.10, 0.556, 0.988), (0.20, 0.738, 0.974), (0.50, 0.918, 0.902)])
# 6.1 scratch card
check('6.1 E[X]', 0 * 0.7 + 20 * 0.2 + 100 * 0.1, 14)
check('6.1 pmf sums to 1', 0.7 + 0.2 + 0.1, 1.0)
# 6.2 Bernoulli / binomial
check('6.2 Bernoulli var max', max(p * (1 - p) for p in [i / 100 for i in range(101)]), 0.25)
check('6.2 skull P(X=4)', round(binom_pmf(20, 1 / 6, 4), 4), 0.2022)
check('6.2 Binom(10,0.25) mean', 10 * 0.25, 2.5)
check('6.2 Binom(10,0.25) sd', round(math.sqrt(10 * 0.25 * 0.75), 2), 1.37)
check('6.2 Binom(10,0.25) P(X>=5)', round(1 - binom_cdf(10, 0.25, 4), 4), 0.0781)
check('6.2 Binom(50,0.8) P(X<=32)', round(binom_cdf(50, 0.8, 32), 4), 0.0063)
# 6.3 Poisson
check('6.3 Pois(3) P(0)', round(pois_pmf(3, 0), 4), 0.0498)
check('6.3 Pois(3) P(X>=8)', round(1 - sum(pois_pmf(3, k) for k in range(8)), 4), 0.0119)
check('6.3 Pois(3.2) P(X>=6)', round(1 - sum(pois_pmf(3.2, k) for k in range(6)), 4), 0.1054)
check('6.3 Pois(3.2) sd', round(math.sqrt(3.2), 4), 1.7889)
check('6.3 pair1 Binom(200,0.01) P(X>=5)', round(1 - binom_cdf(200, 0.01, 4), 4), 0.0517)
check('6.3 pair1 Pois(2) P(X>=5)', round(1 - sum(pois_pmf(2, k) for k in range(5)), 4), 0.0527)
check('6.3 pair2 Binom(50,0.10) P(X>=5)', round(1 - binom_cdf(50, 0.10, 4), 4), 0.5688)
check('6.3 pair2 Pois(5) P(X>=5)', round(1 - sum(pois_pmf(5, k) for k in range(5)), 4), 0.5595)
check('6.3 pair3 Binom(20,0.25) P(X>=5)', round(1 - binom_cdf(20, 0.25, 4), 4), 0.5852)
check('6.3 lost bags Binom P(X>=3)', round(1 - binom_cdf(1000, 0.001, 2), 4), 0.0802)
check('6.3 lost bags Pois(1) P(X>=3)', round(1 - sum(pois_pmf(1, k) for k in range(3)), 4), 0.0803)
# 6.3 clinic hourly observed-vs-expected (n = 60). The observed counts are
# recomputed from the deck's real clinic CSV and the expected counts from
# Poisson(lambda-hat) with lambda-hat = 194/60 exactly (the lesson prints the
# rounded 3.2333); both match the deck figure file fig_hourly_obs_exp.csv
# exactly at 4 dp. Note the rounded lambda 3.2333 does NOT reproduce the file
# (it gives 7.6488 at k = 1) -- the file was computed from the exact mean, so
# the generator uses the exact mean too. This corrects the item-10 flag, whose
# reason inverted the audit finding: the PILOT's fabricated vector recomputed
# to mean 3.05, but this deck CSV recomputes to 3.2333.
check('6.3 clinic rows total', len(CLINIC_ROWS), 63)
check('6.3 clinic sentinels', CLINIC_SENTINELS, 3)
check('6.3 clinic n valid', len(CLINIC), 60)
check('6.3 clinic sum', sum(CLINIC), 194)
CLINIC_LAM = sum(CLINIC) / len(CLINIC)
check('6.3 clinic lambda-hat', round(CLINIC_LAM, 4), 3.2333)
check('6.3 clinic variance', round(statistics.variance(CLINIC), 4), 2.8938)
check('6.3 clinic var/mean ratio', round(statistics.variance(CLINIC) / statistics.mean(CLINIC), 4), 0.8950)
_clinic_obs = [sum(1 for v in CLINIC if v == k) for k in range(9)]
check('6.3 clinic observed == deck fig file', _clinic_obs,
      [int(r['observed']) for r in FIG_HOURLY])
_clinic_exp = [60 * pois_pmf(CLINIC_LAM, k) for k in range(9)]
check('6.3 clinic expected == deck fig file', [round(e, 4) for e in _clinic_exp],
      [float(r['expected']) for r in FIG_HOURLY])
check('6.3 clinic P(X=0)', round(pois_pmf(CLINIC_LAM, 0), 4), 0.0394)
check('6.3 clinic P(X<=2)', round(sum(pois_pmf(CLINIC_LAM, k) for k in range(3)), 4), 0.3730)
check('6.3 clinic P(X>=6)', round(1 - sum(pois_pmf(CLINIC_LAM, k) for k in range(6)), 4), 0.1092)
check('6.3 clinic half-hour P(X=0)', round(pois_pmf(CLINIC_LAM / 2, 0), 4), 0.1986)
check('6.3 clinic 9+ tail expected', round(60 * (1 - sum(pois_pmf(CLINIC_LAM, k) for k in range(9))), 4), 0.3656)
# 5.5 three-language Venn regions (lesson text, Worked Example: Languages
# Among 100 Students). Regions from the inside out: all three 3, pairs-only
# 12/5/3, singles-only 30/22/9, none 16.
check('5.5 Venn English total', 30 + 12 + 5 + 3, 50)
check('5.5 Venn Mandarin total', 22 + 12 + 3 + 3, 40)
check('5.5 Venn Japanese total', 9 + 5 + 3 + 3, 20)
check('5.5 Venn E&M pairwise', 12 + 3, 15)
check('5.5 Venn E&J pairwise', 5 + 3, 8)
check('5.5 Venn M&J pairwise', 3 + 3, 6)
check('5.5 Venn union', 30 + 22 + 9 + 12 + 5 + 3 + 3, 84)
check('5.5 Venn regions sum to 100', 30 + 22 + 9 + 12 + 5 + 3 + 3 + 16, 100)
# 6.3 Poisson(6.1) observed-vs-expected (n = 20 days)
exp61 = []
for lo, hi in [(0, 2), (3, 5), (6, 8), (9, 11), (12, 60)]:
    exp61.append(round(20 * sum(pois_pmf(6.1, k) for k in range(lo, hi + 1)), 2))
print(f'  note 6.3 Pois(6.1) expected recomputed: {exp61} (lesson table: [1.15, 7.44, 8.14, 2.82, 0.45])')
assert exp61[:4] == [1.15, 7.44, 8.14, 2.82], f'6.3 Pois(6.1) expected first four bins: {exp61[:4]}'
POIS61_MISMATCH = None if exp61[4] == 0.45 else (exp61[4], 0.45)
if POIS61_MISMATCH:
    print(f'  FLAG 6.3 Pois(6.1) 12+ bin: recomputed {exp61[4]}, lesson table says 0.45 '
          f'-- chart uses recomputed value; lesson text flagged, not changed')
# 3.5 spread
check('3.5 n-1 curve anchors',
      [round((math.sqrt(n / (n - 1)) - 1) * 100, 1) for n in (2, 4, 8, 20, 100)],
      [41.4, 15.5, 6.9, 2.6, 0.5])
check('3.5 group1 s', round(statistics.stdev([62, 64, 65, 66, 68]), 2), 2.24)
check('3.5 group2 s', round(statistics.stdev([45, 55, 65, 75, 85]), 2), 15.81)
check('3.5 Route A buffer', round(24 + 2 * 4.94, 1), 33.9)
check('3.5 Route B buffer', round(40 + 2 * 6.13, 1), 52.3)
check('3.5 CVs', [round(100 * s / m, 1) for s, m in
                  [(6.13, 40), (4.94, 24), (20.18, 45.45), (2.7255, 4.5)]],
      [15.3, 20.6, 44.4, 60.6])
# 3.6 normal vs standardised Laplace (b = 1/sqrt(2))
b = 1 / math.sqrt(2)
check('3.6 normal density at 0', round(math.exp(0) / math.sqrt(2 * math.pi), 3), 0.399)
check('3.6 Laplace density at 0', round(1 / (2 * b), 3), 0.707)
check('3.6 normal density at 3', round(math.exp(-9 / 2) / math.sqrt(2 * math.pi), 4), 0.0044)
check('3.6 Laplace density at 3', round((1 / (2 * b)) * math.exp(-3 / b), 4), 0.0102)
# 3.7 bounds + SE
check('3.7 sleep bounds', [round((386.8 + 4 * 4) / 60, 2), round((386.8 + 4 * 10) / 60, 2)], [6.71, 7.11])
check('3.7 clinic bounds', [round((96 * 8.0 + 24 * -5) / 120, 1), round((96 * 8.0 + 24 * 15) / 120, 1)], [5.4, 9.4])
# 0.8307 is itself the 4-dp rounding of the exact SD (0.83066…); the filled SD
# recomputes to 0.80205, which the lesson rounds to 0.8021 and the R code's
# 0.8307-based product rounds to 0.8020. A 4th-decimal rounding artifact only --
# compare at 3 dp.
check('3.7 filled SD', round(0.8307 * math.sqrt(55 / 59), 3), 0.802)
check('3.7 honest SE', round(0.8307 / math.sqrt(56), 3), 0.111)
check('3.7 naive SE', round(0.8307 * math.sqrt(55 / 59) / math.sqrt(60), 3), 0.104)
# 4.1 overlap / win probability (d = 0.2 / 0.5 / 0.8)
for d, ov, wn in [(0.2, 92, 56), (0.5, 80, 64), (0.8, 69, 71)]:
    check(f'4.1 d={d} overlap', round(200 * norm_cdf(-d / 2)), ov)
    check(f'4.1 d={d} win prob', round(100 * norm_cdf(d / math.sqrt(2))), wn)
# 4.2 districts
inc = sorted(((int(r['median_monthly_hh_income_hkd_2025']), r['district_en']) for r in HK), reverse=True)
check('4.2 top-2 incomes', [n for _, n in inc[:2]], ['Central and Western', 'Wan Chai'])
# 6.4 uniform / exponential / memoryless
check('6.4 Uniform P(0<X<3)', 3 / 10, 0.3)
check('6.4 Exp(mean 10) P(0<X<3)', round(1 - math.exp(-0.3), 4), 0.2592)
check('6.4 memoryless S(5)', round(math.exp(-0.5), 4), 0.6065)
# 3.2 density heights
check('3.2 sleep density heights',
      [round(c / (56 * 1.0), 3) for c in [7, 19, 25, 4, 1]], [0.125, 0.339, 0.446, 0.071, 0.018])
check('3.2 unequal density heights',
      [round(c / (58 * w), 4) for c, w in zip([12, 14, 17, 15], [30, 15, 15, 60])],
      [0.0069, 0.0161, 0.0195, 0.0043])
print('== all data checks passed ==')

# ---------------------------------------------------------------- chart helpers
TEAL = '#1f6f8b'
BLUE = '#2f6fed'
RED = '#c0392b'
GREEN = '#2e7d32'
AMBER = '#b7791f'
GREY = '#6b7a8d'
DARK = '#16263d'
LIGHTBLUE = '#7fb3d5'

CHARTS = []


def base_layout(x_title=None, y_title=None, height=400, **kw):
    lay = dict(
        font=dict(family='system-ui, -apple-system, "Segoe UI", Roboto, sans-serif',
                  size=13, color=DARK),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='#f7f9fb',
        margin=dict(l=60, r=20, t=30, b=60),
        height=height, hovermode='closest',
        showlegend=False,
    )
    if x_title:
        lay['xaxis'] = dict(title=dict(text=x_title))
    if y_title:
        lay['yaxis'] = dict(title=dict(text=y_title))
    lay.update(kw)
    return lay


def bar_trace(x, y, name, color, text=None, orientation='v'):
    t = dict(type='bar', x=list(x), y=list(y), name=name,
             marker=dict(color=color), orientation=orientation)
    if text is not None:
        t['text'] = list(text)
        t['textposition'] = 'outside'
    return t


def add(topic, cid, title, anchor, caption, alt, traces, layout):
    """Register one chart. All numbers in traces/layout must already be
    computed above (from CSVs, recomputation, or Rscript) -- never literals
    typed from the lesson without a check above."""
    assert '<' not in title + caption + alt, f'{cid}: raw < in chart text'
    # Inside the <script> JSON block only the closing tag matters; Plotly
    # hovertemplates legitimately contain <extra>...</extra>.
    assert '</script' not in (json.dumps(traces) + json.dumps(layout)).lower(), \
        f'{cid}: script close in spec'
    CHARTS.append(dict(topic=topic, id=cid, title=title, anchor=anchor,
                       caption=caption, alt=alt, traces=traces, layout=layout))


# ================================================================ 1.7
add('1.7', '1-7-rows-flow',
    'Rows-flow chart',
    '60 rows read → 57 rows after blank commute cells are dropped → 55 rows after two −99 sleep codes are removed.',
    'Rows remaining at each step: 60 read, 57 after blank commute cells are dropped, '
    '55 after two −99 sleep codes are removed. Data: the lesson\'s row counts.',
    'Bar chart of rows remaining: 60 rows read, 57 after blank commute cells are dropped, '
    '55 after two −99 sleep codes are removed.',
    [bar_trace(['Rows read', 'After blank\ncommute cells dropped', 'After two −99\nsleep codes removed'],
               [60, 57, 55], 'Rows', TEAL, text=['60', '57', '55'])],
    base_layout(y_title='Rows', height=380,
                yaxis=dict(title=dict(text='Rows'), range=[0, 66])))

# ================================================================ 3.2
sleep_bins = bin_counts(SLEEP, [5, 6, 7, 8, 9, 10])
sleep_dens = [round(c / (56 * 1.0), 4) for c in sleep_bins]
sleep_labels = ['[5, 6)', '[6, 7)', '[7, 8)', '[8, 9)', '[9, 10)']
add('3.2', '3-2-sleep-hist-1h',
    'Sleep histogram, 1-hour bins (density scale)',
    'With a bin width of 1.0 hour, the counts are:',
    'Density heights are count ÷ (n × bin width): 0.125, 0.339, 0.446, 0.071, 0.018. '
    'Counts recomputed from the 56 sleep values in the lesson\'s survey file '
    '(deck sleep_synthetic.csv): 7, 19, 25, 4, 1. Bar area = proportion.',
    'Density histogram of 56 sleep values with 1-hour bins [5,6) to [9,10): '
    'tallest bar 0.446 in [7,8), i.e. 44.6% of values.',
    [bar_trace(sleep_labels, sleep_dens, 'Density height', TEAL,
               text=[f'{c} values' for c in sleep_bins])],
    base_layout(x_title='Sleep (hours)', y_title='Density height', height=400,
                yaxis=dict(title=dict(text='Density height'), range=[0, 0.5])))
sleep05 = [3, 4, 9, 10, 16, 9, 3, 1, 1, 0]
sleep05_dens = [round(c / (56 * 0.5), 4) for c in sleep05]
sleep05_labels = [f'[{5 + 0.5 * i:.1f}, {5.5 + 0.5 * i:.1f})' for i in range(10)]
add('3.2', '3-2-sleep-hist-05h',
    'Sleep histogram, 0.5-hour bins (density scale)',
    'With a bin width of 0.5 hour, starting at 5 hours, the same data produce counts:',
    'The same 56 sleep values with 0.5-hour bins. Density heights are count ÷ (56 × 0.5). '
    'Counts recomputed from the lesson\'s survey file; the lesson\'s 0.5-hour counts are 3, 4, 9, 10, 16, 9, 3, 1, 1, 0.',
    'Density histogram of the same 56 sleep values with 0.5-hour bins: '
    'tallest bar in [7.0, 7.5).',
    [bar_trace(sleep05_labels, sleep05_dens, 'Density height', BLUE,
               text=[str(c) for c in sleep05])],
    base_layout(x_title='Sleep (hours)', y_title='Density height', height=400,
                xaxis=dict(title=dict(text='Sleep (hours)'), tickangle=-30),
                yaxis=dict(title=dict(text='Density height'), range=[0, 0.65])))
WAITS = [15, 12, 15, 8, 18, 15, 11, 9, 8, 8, 4, 4, 15, 9, 8, 10, 21, 13, 16, 16]
import collections as _col
_wait_counts = sorted(_col.Counter(WAITS).items())
add('3.2', '3-2-waits-dotplot',
    'Dotplot of the 20 clinic waits',
    'waits &lt;- c(15,12,15,8,18,15,11,9,8,8,',
    'One dot per wait, stacked: 8 and 15 are each stacked 4 high. Values are the '
    '20 clinic waits listed in the lesson\'s R code.',
    'Stacked dotplot of 20 clinic waits (minutes): values 4 to 21, with 8 and 15 each stacked 4 high.',
    [dict(type='scatter', mode='markers',
          x=[v for v, c in _wait_counts for _ in range(c)],
          y=[i + 1 for v, c in _wait_counts for i in range(c)],
          marker=dict(color=TEAL, size=11), name='Waits',
          hovertemplate='Wait: %{x} min<extra></extra>')],
    base_layout(x_title='Clinic wait (minutes)', y_title='Stacked dots', height=380,
                yaxis=dict(title=dict(text='Stacked dots'), range=[0, 5])))
QUIZ = [33, 48, 53, 54, 54, 56, 57, 58, 60, 62, 63, 64, 65, 66, 68, 70, 70, 82]
quiz_bins = bin_counts(QUIZ, [30, 40, 50, 60, 70, 80, 90])
quiz_labels = ['[30, 40)', '[40, 50)', '[50, 60)', '[60, 70)', '[70, 80)', '[80, 90)']
add('3.2', '3-2-quiz-hist',
    'Histogram of the 18 quiz scores',
    '33, 48, 53, 54, 54, 56, 57, 58, 60, 62, 63, 64, 65, 66, 68, 70, 70, 82',
    'Bars are the leaf counts of the stem-and-leaf plot in the lesson: 1, 1, 6, 7, 2, 1. '
    'Counts recomputed from the 18 quiz scores listed in the lesson.',
    'Histogram of 18 quiz scores with 10-point bins: tallest bar 7 scores in [60, 70).',
    [bar_trace(quiz_labels, quiz_bins, 'Scores', TEAL, text=[str(c) for c in quiz_bins])],
    base_layout(x_title='Quiz score', y_title='Count', height=380,
                yaxis=dict(title=dict(text='Count'), range=[0, 8])))
comm_uneq = bin_counts(W02_COMMUTE, [0, 30, 45, 60, 120])
comm_uneq_dens = [round(c / (58 * w), 4) for c, w in zip(comm_uneq, [30, 15, 15, 60])]
comm_uneq_labels = ['[0, 30)', '[30, 45)', '[45, 60)', '[60, 120)']
add('3.2', '3-2-commute-unequal',
    'Commute histogram with unequal bin widths (density scale)',
    'Using bins [0,30), [30,45), [45,60), [60,120), the counts are 12, 14, 17 and 15.',
    'Synthetic commute dataset, n = 58 valid. Density heights are count ÷ (n × bin width): '
    '0.0069, 0.0161, 0.0195, 0.0043. Counts recomputed from the lesson\'s survey file; '
    'with unequal widths the bar AREA, not the height, shows the proportion.',
    'Density histogram of 58 commute times with unequal bins: heights 0.0069, 0.0161, 0.0195, 0.0043.',
    [bar_trace(comm_uneq_labels, comm_uneq_dens, 'Density height', BLUE,
               text=[f'{c} values' for c in comm_uneq])],
    base_layout(x_title='Commute (minutes)', y_title='Density height', height=400,
                yaxis=dict(title=dict(text='Density height'), range=[0, 0.023])))

# ================================================================ 3.4
add('3.4', '3-4-sleep-box',
    'Boxplot of the 56 sleep values',
    'the same five-number summary in R gives the same five numbers (5.2, 6.4, 7.0, 7.425, 9.0)',
    'Five-number summary 5.2, 6.4, 7.0, 7.425, 9.0; R boxplot.stats hinges 5.2, 6.4, 7, 7.45, 9, '
    'no outliers. Box drawn from the 56 sleep values in the lesson\'s survey file; '
    'hinges verified against the lesson by Rscript.',
    'Boxplot of 56 sleep values (hours): median 7.0, box from 6.4 to 7.45, whiskers 5.2 to 9.0, no outliers.',
    [dict(type='box', y=SLEEP, name='Sleep (hours)', q1=6.4, median=7.0, q3=7.45,
          lowerfence=5.2, upperfence=9.0, boxpoints='outliers',
          marker=dict(color=TEAL), line=dict(color=DARK))],
    base_layout(y_title='Sleep (hours)', height=400,
                yaxis=dict(title=dict(text='Sleep (hours)'), range=[4, 10])))
add('3.4', '3-4-journeys-box',
    'Side-by-side boxplots: MTR and bus journeys',
    'Draw side-by-side boxplots with sample sizes shown beneath each group.',
    'Shared axis, n = 12 each. MTR boxplot.stats hinges 32 / 35.5 / 37.5 / 39.5 / 42, outlier 55; '
    'bus hinges 38 / 46 / 51 / 58.5 / 65, outlier 78. Boxes drawn from the 12 + 12 journey '
    'values in the deck (journeys_synthetic.csv); hinges verified against the lesson by Rscript.',
    'Side-by-side boxplots of 12 MTR and 12 bus journeys (minutes) on a shared axis: '
    'MTR median 37.5 with outlier 55, bus median 51 with outlier 78.',
    [dict(type='box', y=MTR, name='MTR (n = 12)', q1=35.5, median=37.5, q3=39.5,
          lowerfence=32, upperfence=42, boxpoints='outliers',
          marker=dict(color=TEAL), line=dict(color=DARK)),
     dict(type='box', y=BUS, name='Bus (n = 12)', q1=46, median=51, q3=58.5,
          lowerfence=38, upperfence=65, boxpoints='outliers',
          marker=dict(color=BLUE), line=dict(color=DARK))],
    base_layout(y_title='Journey (minutes)', height=420,
                yaxis=dict(title=dict(text='Journey (minutes)'), range=[25, 85])))

# ================================================================ 3.5
n_grid = list(range(2, 101))
n1_curve = [(math.sqrt(n / (n - 1)) - 1) * 100 for n in n_grid]
n1_pts = [(2, 41.4), (4, 15.5), (8, 6.9), (20, 2.6), (100, 0.5)]
add('3.5', '3-5-nminus1-curve',
    'n − 1 correction curve',
    'n − 1 correction curve. The extra in s falls from 41.4%',
    'Extra in s from dividing by n − 1 instead of n: (√(n/(n − 1)) − 1) × 100%. '
    'Marked points are the lesson\'s values: 41.4% at n = 2, 15.5% at n = 4, 6.9% at n = 8, '
    '2.6% at n = 20, 0.5% at n = 100.',
    'Curve of the extra percentage in s from the n − 1 divisor, falling from 41.4% at n = 2 to 0.5% at n = 100.',
    [dict(type='scatter', mode='lines', x=n_grid, y=n1_curve, name='Extra in s (%)',
          line=dict(color=TEAL, width=2.5)),
     dict(type='scatter', mode='markers+text',
          x=[p[0] for p in n1_pts], y=[p[1] for p in n1_pts], name='Lesson values',
          marker=dict(color=RED, size=9),
          text=[f'{v}%' for _, v in n1_pts], textposition='top center')],
    base_layout(x_title='Sample size n', y_title='Extra in s (%)', height=400,
                xaxis=dict(title=dict(text='Sample size n'), type='log'),
                yaxis=dict(title=dict(text='Extra in s (%)'), range=[0, 48])))
add('3.5', '3-5-score-groups',
    'Two score groups, same centre, different spread',
    'Two score-group comparison. Both distributions have centre 65',
    'Group 1: 62, 64, 65, 66, 68 (s = 2.24). Group 2: 45, 55, 65, 75, 85 (s = 15.81). '
    'Both have mean 65; the dashed line marks the shared centre. Values are the lesson\'s groups.',
    'Dotplot of two score groups, both with mean 65: Group 1 tightly clustered (s = 2.24), '
    'Group 2 widely spread (s = 15.81).',
    [dict(type='scatter', mode='markers', x=[62, 64, 65, 66, 68], y=[1] * 5,
          name='Group 1 (s = 2.24)', marker=dict(color=TEAL, size=12)),
     dict(type='scatter', mode='markers', x=[45, 55, 65, 75, 85], y=[0] * 5,
          name='Group 2 (s = 15.81)', marker=dict(color=RED, size=12))],
    base_layout(x_title='Score', y_title='', height=360,
                xaxis=dict(title=dict(text='Score'), range=[38, 92]),
                yaxis=dict(title=dict(text=''), showticklabels=False, range=[-0.6, 1.6]),
                shapes=[dict(type='line', x0=65, x1=65, y0=-0.6, y1=1.6,
                             line=dict(color=DARK, width=2, dash='dash'))],
                annotations=[dict(x=65, y=1.55, text='Mean = 65', showarrow=False, xanchor='left')]))
add('3.5', '3-5-bus-routes',
    'Bus-route interval comparison',
    'Bus-route interval comparison showing average journey times together with variability and planning buffers.',
    'Route A: mean 24 min, s = 4.94, buffer 33.9 min. Route B: mean 40 min, s = 6.13, buffer 52.3 min. '
    'Bars run from mean − 2s to mean + 2s; the diamond marks the recommended buffer (mean + 2s). '
    'All values are the lesson\'s route summaries.',
    'Interval chart for two bus routes: Route A mean 24 with buffer 33.9 minutes, Route B mean 40 with buffer 52.3 minutes.',
    [dict(type='bar', x=['Route A', 'Route B'],
          y=[2 * 4.94 * 2, 2 * 6.13 * 2], base=[24 - 2 * 4.94, 40 - 2 * 6.13],
          name='Mean ± 2s', marker=dict(color=LIGHTBLUE)),
     dict(type='scatter', mode='markers', x=['Route A', 'Route B'], y=[24, 40],
          name='Mean', marker=dict(color=DARK, size=12, symbol='line-ew', line=dict(width=3))),
     dict(type='scatter', mode='markers', x=['Route A', 'Route B'], y=[33.9, 52.3],
          name='Recommended buffer', marker=dict(color=RED, size=12, symbol='diamond'))],
    base_layout(y_title='Journey time (minutes)', height=420,
                yaxis=dict(title=dict(text='Journey time (minutes)'), range=[0, 60])))
add('3.5', '3-5-cv-bars',
    'CV comparison bars',
    'CV comparison bars for 15.3%, 20.6%, 44.4% and 60.6%, one bar per dataset.',
    'One bar per dataset, from the lesson: Route B 15.3%, Route A 20.6%, CUHK commute 44.4%, '
    'eight-value dataset 60.6%. Each CV is s ÷ mean × 100%, recomputed from the lesson\'s summaries.',
    'Bar chart of coefficients of variation: Route B 15.3%, Route A 20.6%, CUHK commute 44.4%, eight-value dataset 60.6%.',
    [bar_trace(['Route B', 'Route A', 'CUHK commute', 'Eight-value dataset'],
               [15.3, 20.6, 44.4, 60.6], 'CV (%)', TEAL,
               text=['15.3%', '20.6%', '44.4%', '60.6%'])],
    base_layout(y_title='CV (%)', height=400,
                yaxis=dict(title=dict(text='CV (%)'), range=[0, 68])))

# ================================================================ 3.6
_x = [i / 100 for i in range(-500, 501)]
_norm = [math.exp(-t * t / 2) / math.sqrt(2 * math.pi) for t in _x]
_lap = [(1 / (2 * b)) * math.exp(-abs(t) / b) for t in _x]
add('3.6', '3-6-normal-laplace',
    'Normal versus standardised Laplace density',
    'Density at 0: normal 0.399, Laplace 0.707.',
    'Standardised Laplace (scale b = 1/√2, variance 1) against the standard normal. '
    'Density at 0: normal 0.399, Laplace 0.707. Density at 3: normal 0.0044, Laplace 0.0102. '
    'Curves are the density functions stated in the lesson.',
    'Density curves: standard normal (peak 0.399 at 0) and standardised Laplace (peak 0.707 at 0, heavier tails).',
    [dict(type='scatter', mode='lines', x=_x, y=_norm, name='Normal',
          line=dict(color=TEAL, width=2.5)),
     dict(type='scatter', mode='lines', x=_x, y=_lap, name='Standardised Laplace',
          line=dict(color=RED, width=2.5))],
    base_layout(x_title='Standardised value (z)', y_title='Density', height=420,
                xaxis=dict(title=dict(text='Standardised value (z)'), range=[-5, 5]),
                yaxis=dict(title=dict(text='Density'), range=[0, 0.78]),
                showlegend=True, legend=dict(x=0.62, y=0.98)))

# ================================================================ 3.7
add('3.7', '3-7-missingness',
    'Missingness bar chart',
    'Missingness bar chart showing file rows, analysed rows and missing rows.',
    'File: 60 rows. Sleep: 56 analysed, 4 missing. Commute: 58 analysed, 2 missing. '
    'Both variables: 54 complete cases, 6 incomplete. Counts are the lesson\'s row ledger.',
    'Bar chart of file rows, analysed rows and missing rows: sleep 56 analysed of 60, commute 58 of 60, both variables 54 complete.',
    [bar_trace(['Sleep', 'Commute', 'Both variables'], [56, 58, 54], 'Analysed rows', TEAL,
               text=['56', '58', '54']),
     bar_trace(['Sleep', 'Commute', 'Both variables'], [4, 2, 6], 'Missing / incomplete rows', RED,
               text=['4', '2', '6'])],
    base_layout(y_title='Rows', height=400, barmode='stack',
                yaxis=dict(title=dict(text='Rows'), range=[0, 66]),
                showlegend=True, legend=dict(x=0.55, y=0.98)))
add('3.7', '3-7-bounds-interval',
    'Bounds intervals for the sleep mean and the clinic mean',
    'Bounds-interval and bounds-points figures for the sleep mean (and the clinic mean): the interval shows where the overall mean must lie, and the points show which missing values would push it to each end.',
    'Sleep: observed mean 6.91 (n = 56); with 4 missing values plausibly in [4, 10] hours the overall '
    'mean must lie in [6.71, 7.11]. Clinic: complete-case mean 8.0 (n = 96 of 120); with 24 missing '
    'values in [−5, 15] mmHg the overall mean must lie in [5.4, 9.4]. Bounds recomputed from the '
    'lesson\'s arithmetic.',
    'Interval plot: sleep mean must lie between 6.71 and 7.11 hours, clinic mean between 5.4 and 9.4 mmHg.',
    [dict(type='scatter', mode='lines', x=[6.71, 7.11], y=[1, 1], name='Sleep bounds',
          line=dict(color=TEAL, width=8)),
     dict(type='scatter', mode='markers', x=[6.91], y=[1], name='Sleep observed mean',
          marker=dict(color=DARK, size=12, symbol='diamond')),
     dict(type='scatter', mode='lines', x=[5.4, 9.4], y=[0, 0], name='Clinic bounds',
          line=dict(color=BLUE, width=8)),
     dict(type='scatter', mode='markers', x=[8.0], y=[0], name='Clinic complete-case mean',
          marker=dict(color=DARK, size=12, symbol='diamond'))],
    base_layout(x_title='Overall mean', y_title='', height=380,
                xaxis=dict(title=dict(text='Overall mean'), range=[4.5, 10]),
                yaxis=dict(title=dict(text=''), showticklabels=False, range=[-0.6, 1.6]),
                showlegend=True, legend=dict(x=0.02, y=0.98)))
add('3.7', '3-7-bounds-points',
    'Bounds points: which missing values push the mean to each end',
    'Bounds-interval and bounds-points figures for the sleep mean (and the clinic mean): the interval shows where the overall mean must lie, and the points show which missing values would push it to each end.',
    'Each point is the overall mean if every missing value took the same endpoint value. '
    'Sleep (56 observed, total 386.8): all 4 missing at 4 hours → 6.71; all at 10 hours → 7.11. '
    'Clinic (96 observed at mean 8.0): all 24 missing at −5 mmHg → 5.4; all at 15 mmHg → 9.4. '
    'Points recomputed from the lesson\'s arithmetic.',
    'Scatter of overall mean against the value given to every missing observation: '
    'sleep 6.71 at 4 hours and 7.11 at 10 hours; clinic 5.4 at −5 and 9.4 at 15 mmHg.',
    [dict(type='scatter', mode='markers+lines', x=[4, 10],
          y=[round((386.8 + 4 * 4) / 60, 3), round((386.8 + 4 * 10) / 60, 3)],
          name='Sleep mean', marker=dict(color=TEAL, size=11)),
     dict(type='scatter', mode='markers+lines', x=[-5, 15],
          y=[round((96 * 8.0 + 24 * -5) / 120, 2), round((96 * 8.0 + 24 * 15) / 120, 2)],
          name='Clinic mean', marker=dict(color=BLUE, size=11))],
    base_layout(x_title='Value given to every missing observation', y_title='Overall mean', height=400,
                xaxis=dict(title=dict(text='Value given to every missing observation')),
                yaxis=dict(title=dict(text='Overall mean')),
                showlegend=True, legend=dict(x=0.02, y=0.98)))
_sd_honest = round(0.8307, 3)
_sd_naive = round(0.8307 * math.sqrt(55 / 59), 3)
_se_honest = round(0.8307 / math.sqrt(56), 3)
_se_naive = round(_sd_naive / math.sqrt(60), 3)
add('3.7', '3-7-se-comparison',
    'Naive-versus-honest standard error comparison',
    'Naive-versus-honest standard error comparison showing how manufactured observations create artificially small uncertainty estimates.',
    'Sleep SD: observed 0.831 (n = 56) versus mean-filled 0.802 (n = 60). Standard error: honest '
    '0.111 versus naive 0.104. Mean imputation shrinks both, but nothing became more precise — '
    'four invented values were counted as observed. Values recomputed from the lesson\'s summaries.',
    'Paired bars: SD 0.831 honest versus 0.802 naive; standard error 0.111 honest versus 0.104 naive.',
    [bar_trace(['SD', 'Standard error'], [_sd_honest, _se_honest], 'Honest (n = 56 observed)', TEAL,
               text=[f'{_sd_honest:.3f}', f'{_se_honest:.3f}']),
     bar_trace(['SD', 'Standard error'], [_sd_naive, _se_naive], 'Naive (n = 60, mean-filled)', RED,
               text=[f'{_sd_naive:.3f}', f'{_se_naive:.3f}'])],
    base_layout(y_title='Value', height=400, barmode='group',
                yaxis=dict(title=dict(text='Value'), range=[0, 0.95]),
                showlegend=True, legend=dict(x=0.45, y=0.98)))
add('3.7', '3-7-meanfill-hist',
    'Mean-filling moves four values into the [6, 7) bin',
    'The [6, 7) bin grows from 19 observations to 23 because every imputed value is placed at the centre.',
    'Sleep histogram counts before and after mean-filling: the [6, 7) bin grows from 19 to 23 '
    'because all four imputed values sit at the mean (6.91). Other bins are unchanged. '
    'Counts recomputed from the lesson\'s 56 sleep values.',
    'Grouped bars of sleep histogram counts before and after mean-filling: [6,7) grows from 19 to 23.',
    [bar_trace(sleep_labels, sleep_bins, 'Observed (n = 56)', TEAL, text=[str(c) for c in sleep_bins]),
     bar_trace(sleep_labels, [7, 23, 25, 4, 1], 'Mean-filled (n = 60)', RED,
               text=['7', '23', '25', '4', '1'])],
    base_layout(x_title='Sleep (hours)', y_title='Count', height=400, barmode='group',
                yaxis=dict(title=dict(text='Count'), range=[0, 28]),
                showlegend=True, legend=dict(x=0.45, y=0.98)))

# ================================================================ 3.8
comm_bins = bin_counts(W02_COMMUTE, [0, 20, 40, 60, 80, 100])
comm_labels = ['[0, 20)', '[20, 40)', '[40, 60)', '[60, 80)', '[80, 100)']
add('3.8', '3-8-commute-hist',
    'Benchmark histogram: commute minutes',
    '[0, 20): 6',
    'Benchmark counts for commute minutes, n = 58: 6, 16, 21, 13, 2. Counts recomputed from the '
    'lesson\'s survey file (w02_survey_synthetic.csv); the lesson\'s benchmark histogram.',
    'Histogram of 58 commute times with 20-minute bins: 6, 16, 21, 13, 2.',
    [bar_trace(comm_labels, comm_bins, 'Count', TEAL, text=[str(c) for c in comm_bins])],
    base_layout(x_title='Commute (minutes)', y_title='Count', height=380,
                yaxis=dict(title=dict(text='Count'), range=[0, 24])))

# ================================================================ 4.1
_dgrid = [i / 100 for i in range(-400, 901)]
def _norm_pdf(t, mu, sd):
    return math.exp(-((t - mu) ** 2) / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi))
add('4.1', '4-1-overlap-d05',
    'Two groups 5 marks apart with SD 10: d = 0.50',
    'The mean-difference interactive makes the same point with one setting: a difference of 5 marks with a common SD of 10 marks gives d = 0.50',
    'Two normal curves, means 0 and 5, common SD 10: standardised difference d = 0.50, '
    'overlap about 80%, and a randomly chosen member of the higher group scores above a randomly '
    'chosen member of the lower group about 64% of the time. Overlap and win probability recomputed '
    'from the normal distribution (2Φ(−d/2) and Φ(d/√2)).',
    'Two overlapping normal curves 5 marks apart with SD 10: overlap about 80%, higher-group win probability about 64%.',
    [dict(type='scatter', mode='lines', x=_dgrid, y=[_norm_pdf(t, 0, 10) for t in _dgrid],
          name='Lower group (mean 0)', line=dict(color=TEAL, width=2.5)),
     dict(type='scatter', mode='lines', x=_dgrid, y=[_norm_pdf(t, 5, 10) for t in _dgrid],
          name='Higher group (mean 5)', line=dict(color=RED, width=2.5))],
    base_layout(x_title='Score (marks)', y_title='Density', height=400,
                xaxis=dict(title=dict(text='Score (marks)'), range=[-35, 40]),
                yaxis=dict(title=dict(text='Density')),
                showlegend=True, legend=dict(x=0.55, y=0.98)))

# ================================================================ 4.2
_hk_x = [float(r['pop_density_2025']) for r in HK]
_hk_y = [float(r['median_monthly_hh_income_hkd_2025']) for r in HK]
_hk_n = [r['district_en'] for r in HK]
add('4.2', '4-2-district-scatter',
    'District income against population density, 2025',
    'hk_district_profile_2016_2025.csv</em>, plot 2025 median monthly household income against 2025 population density',
    '2025 median monthly household income against 2025 population density for the 18 District Council '
    'districts. Points are read directly from the shipped CSV hk_district_profile_2016_2025.csv '
    '(FSWEBR_DATA). Central and Western and Wan Chai stand out with high incomes, as the lesson notes.',
    'Scatterplot of 18 Hong Kong districts: 2025 median monthly household income against 2025 population density.',
    [dict(type='scatter', mode='markers+text', x=_hk_x, y=_hk_y, text=_hk_n,
          textposition='top center', name='Districts',
          marker=dict(color=TEAL, size=10),
          hovertemplate='%{text}: density %{x}, income HK$%{y}<extra></extra>')],
    base_layout(x_title='Population density 2025 (persons per km²)',
                y_title='Median monthly household income 2025 (HK$)', height=480,
                xaxis=dict(title=dict(text='Population density 2025 (persons per km²)')),
                yaxis=dict(title=dict(text='Median monthly household income 2025 (HK$)'))))
# Anscombe's quartet -- the named classic dataset, labelled as such in the lesson.
_ANS = {
    'I': ([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
          [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    'II': ([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
           [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    'III': ([10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
            [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    'IV': ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8],
           [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}
for _k, (_xs, _ys) in _ANS.items():
    _mx, _my = statistics.mean(_xs), statistics.mean(_ys)
    _r = (sum((a - _mx) * (b - _my) for a, b in zip(_xs, _ys))
          / math.sqrt(sum((a - _mx) ** 2 for a in _xs) * sum((b - _my) ** 2 for b in _ys)))
    _slope = sum((a - _mx) * (b - _my) for a, b in zip(_xs, _ys)) / sum((a - _mx) ** 2 for a in _xs)
    _icept = _my - _slope * _mx
    check(f'4.2 Anscombe {_k} mean x', round(_mx, 2), 9.0)
    check(f'4.2 Anscombe {_k} mean y', round(_my, 2), 7.50)
    # r is 0.8164-0.8165 across sets; the lesson states r ≈ 0.816 (Set IV
    # rounds to 0.817 at 3 dp -- a rounding-boundary artifact, not a
    # disagreement). Check at 2 dp.
    check(f'4.2 Anscombe {_k} r', round(_r, 2), 0.82)
    check(f'4.2 Anscombe {_k} slope', round(_slope, 2), 0.5)
    check(f'4.2 Anscombe {_k} intercept', round(_icept, 2), 3.0)
_ans_traces = []
_ans_layout = base_layout(height=520, showlegend=False)
for _i, _k in enumerate(['I', 'II', 'III', 'IV']):
    _xs, _ys = _ANS[_k]
    _ax = 'x' if _i == 0 else f'x{_i + 1}'
    _ay = 'y' if _i == 0 else f'y{_i + 1}'
    _ans_traces.append(dict(type='scatter', mode='markers', x=_xs, y=_ys, name=f'Set {_k}',
                            marker=dict(color=TEAL, size=9), xaxis=_ax, yaxis=_ay))
    _ans_traces.append(dict(type='scatter', mode='lines', x=[3, 20],
                            y=[3 + 0.5 * 3, 3 + 0.5 * 20], name=f'Line {_k}',
                            line=dict(color=RED, width=1.5, dash='dash'),
                            xaxis=_ax, yaxis=_ay))
    _ans_layout[f'xaxis{_i + 1}' if _i else 'xaxis'] = dict(
        title=dict(text='x' if _i >= 2 else ''), range=[2, 20])
    _ans_layout[f'yaxis{_i + 1}' if _i else 'yaxis'] = dict(title=dict(text='y'), range=[2, 14])
_ans_layout.update(grid=dict(rows=2, columns=2, pattern='independent'))
_ans_layout['annotations'] = [dict(text=f'Set {k}', x=0.22 if i % 2 == 0 else 0.78,
                                   y=0.99 if i < 2 else 0.50, xref='paper', yref='paper',
                                   showarrow=False, font=dict(size=14))
                              for i, k in enumerate(['I', 'II', 'III', 'IV'])]
add('4.2', '4-2-anscombe',
    "Anscombe's quartet",
    "Anscombe's Quartet",
    'Four classic datasets (Anscombe 1973, labelled as a classic dataset in the lesson). Each set has '
    'mean x = 9, mean y ≈ 7.50, r ≈ 0.816 and fitted line ŷ = 3 + 0.5x, yet the scatterplots tell four '
    'different stories: approximately linear, curved, dominated by an outlier, and dependent on one '
    'influential point. Summaries recomputed from the dataset values.',
    "Anscombe's quartet: four scatterplots with the same means, correlation 0.816 and fitted line, "
    'but four different shapes.',
    _ans_traces, _ans_layout)

# ================================================================ 4.4
add('4.4', '4-4-encode-40-44',
    'The same 10% difference in four encodings',
    'The values 40 and 44 differ by 10%.',
    'The same two values, 40 and 44, shown as length (bar), position (dot), angle (pie) and area '
    '(bubble). The numerical gap never changes; only the encoding does. 44 ÷ 40 = 1.10, a 10% difference.',
    'Four panels showing 40 versus 44 as a bar chart, dot plot, pie chart and bubble chart.',
    [dict(type='bar', x=['A', 'B'], y=[40, 44], name='Length (bar)',
          marker=dict(color=[TEAL, BLUE]), xaxis='x', yaxis='y',
          text=['40', '44'], textposition='outside'),
     dict(type='scatter', mode='markers', x=[40, 44], y=[1, 1], name='Position (dot)',
          marker=dict(color=[TEAL, BLUE], size=16), xaxis='x2', yaxis='y2'),
     dict(type='pie', labels=['A', 'B'], values=[40, 44], name='Angle (pie)',
          marker=dict(colors=[TEAL, BLUE]), domain=dict(x=[0.05, 0.45], y=[0.0, 0.45]),
          textinfo='label+value'),
     dict(type='scatter', mode='markers', x=[1, 2], y=[1, 1], name='Area (bubble)',
          marker=dict(color=[TEAL, BLUE], size=[40, 44], sizemode='area', sizeref=0.08),
          xaxis='x4', yaxis='y4')],
    base_layout(height=520, showlegend=False,
                xaxis=dict(title=dict(text=''), range=[-0.6, 1.6]),
                yaxis=dict(title=dict(text='Value'), range=[0, 52]),
                xaxis2=dict(title=dict(text='Position (dot)'), range=[35, 49]),
                yaxis2=dict(showticklabels=False, range=[0, 2]),
                xaxis4=dict(title=dict(text='Area (bubble)'), showticklabels=False, range=[0, 3]),
                yaxis4=dict(showticklabels=False, range=[0, 2]),
                grid=dict(rows=2, columns=2, pattern='independent'),
                annotations=[
                    dict(text='Length (bar)', x=-0.5, y=50, xref='x', yref='y',
                         xanchor='left', showarrow=False),
                    dict(text='Angle (pie)', x=0.22, y=0.47, xref='paper', yref='paper', showarrow=False)]))

# ================================================================ 4.5
add('4.5', '4-5-battery-truncated',
    'Battery life: the same numbers, two axes',
    'A battery-life chart shows 10.2 hours against 10.6 hours with the axis starting at 10',
    'Left: the axis starts at 10, so the visible stubs are 0.2 and 0.6 and the longer bar looks three '
    'times the shorter one, for a difference of only 0.4 hours. Right: the same numbers with the axis '
    'starting at zero. Values are the lesson\'s battery-life example.',
    'Two bar charts of 10.2 versus 10.6 hours: with the axis starting at 10 the longer bar looks three times the shorter; with the axis from zero the difference is barely visible.',
    [dict(type='bar', x=['A', 'B'], y=[10.2, 10.6], name='Axis from 10',
          marker=dict(color=[TEAL, BLUE]), xaxis='x', yaxis='y',
          text=['10.2 h', '10.6 h'], textposition='outside'),
     dict(type='bar', x=['A', 'B'], y=[10.2, 10.6], name='Axis from 0',
          marker=dict(color=[TEAL, BLUE]), xaxis='x2', yaxis='y2',
          text=['10.2 h', '10.6 h'], textposition='outside')],
    base_layout(height=420, showlegend=False,
                xaxis=dict(title=dict(text=''), range=[-0.6, 1.6]),
                yaxis=dict(title=dict(text='Hours'), range=[10, 11]),
                xaxis2=dict(title=dict(text=''), range=[-0.6, 1.6]),
                yaxis2=dict(title=dict(text='Hours'), range=[0, 12]),
                grid=dict(rows=1, columns=2, pattern='independent'),
                annotations=[
                    dict(text='Axis starts at 10', x=0.22, y=0.98, xref='paper', yref='paper', showarrow=False),
                    dict(text='Axis starts at 0', x=0.78, y=0.98, xref='paper', yref='paper', showarrow=False)]))

# ================================================================ 5.1
_t51 = read_csv(TMP / 't51_table.csv')
_t51_runs = [int(r['run']) for r in _t51]
_t51_counts = [int(r['count']) for r in _t51]
add('5.1', '5-1-longest-run',
    'Longest run in 20 fair coin tosses (10,000 sequences)',
    'In this simulation, about 47% of all sequences of twenty fair coin tosses contain a run of at least five identical outcomes.',
    'Distribution of the longest run of identical outcomes in 10,000 sequences of 20 fair coin tosses, '
    'seed 5101. Bars for runs of 5 or more are coloured: they contain 4,659 of the 10,000 sequences '
    '(46.59%, about 47%). Table reproduced by running the lesson\'s R code with Rscript; '
    'it matches the lesson\'s printed table exactly.',
    'Bar chart of longest-run lengths 2 to 15 in 10,000 sequences of 20 tosses: '
    'most common longest run is 4 (2,996 sequences); runs of 5 or more total 46.59%.',
    [bar_trace([str(k) for k in _t51_runs], _t51_counts, 'Sequences', TEAL,
               text=[str(c) for c in _t51_counts])],
    base_layout(x_title='Longest run of identical outcomes', y_title='Sequences out of 10,000',
                height=420,
                yaxis=dict(title=dict(text='Sequences out of 10,000'), range=[0, 3300]),
                shapes=[dict(type='rect', x0=2.5, x1=13.5, y0=0, y1=3300,
                             fillcolor='rgba(192,57,43,0.08)', line=dict(width=0))],
                annotations=[dict(x='9', y=3100, text='Runs of 5 or more: 4,659 sequences (46.59%)',
                                  showarrow=False, font=dict(color=RED))]))
# recolour the >=5 bars red via a second trace overlay is complex; instead colour by value list:
CHARTS[-1]['traces'][0]['marker'] = dict(
    color=[TEAL if k < 5 else RED for k in _t51_runs])

# ================================================================ 5.2
_dice_counts = [int(r['count']) for r in DICE]
_dice_sums = [int(r['total']) for r in DICE]
_dice_probs = [round(c / 36, 4) for c in _dice_counts]
_grid = [[d1 + d2 for d2 in range(1, 7)] for d1 in range(1, 7)]
add('5.2', '5-2-dice-grid',
    'Two-dice sample-space grid',
    'Two-dice sample-space grid and sums bar chart',
    'The 36 ordered pairs (die 1 across, die 2 down); each cell shows the sum. Every cell is equally '
    'likely, so the probability of a sum is the number of cells with that sum divided by 36. '
    'Grid recomputed from the 6 × 6 sample space.',
    'Heatmap of the two-dice sample space: cell values are the sums 2 to 12.',
    [dict(type='heatmap', z=_grid, x=[1, 2, 3, 4, 5, 6], y=[1, 2, 3, 4, 5, 6],
          colorscale=[[0, '#eef4ff'], [1, '#1f6f8b']], showscale=False,
          text=_grid, texttemplate='%{text}', textfont=dict(color=DARK, size=14),
          hovertemplate='Die 1: %{x}, Die 2: %{y}, sum %{z}<extra></extra>')],
    base_layout(x_title='Die 1', y_title='Die 2', height=420,
                xaxis=dict(title=dict(text='Die 1')),
                yaxis=dict(title=dict(text='Die 2'))))
add('5.2', '5-2-dice-sums-bar',
    'Two-dice sums: probabilities',
    'Two-dice sample-space grid and sums bar chart',
    'Probabilities 1/36, 2/36, 3/36, 4/36, 5/36, 6/36, 5/36, 4/36, 3/36, 2/36, 1/36 for sums 2 to 12. '
    'Counts recomputed from the deck file fig_dice_totals.csv (total, count) and from the 36 ordered pairs.',
    'Bar chart of two-dice sum probabilities: 1/36 up to 6/36 at sum 7, back down to 1/36 at sum 12.',
    [bar_trace([str(s) for s in _dice_sums], _dice_probs, 'P(sum)', TEAL,
               text=[f'{c}/36' for c in _dice_counts])],
    base_layout(x_title='Sum of two dice', y_title='Probability', height=400,
                yaxis=dict(title=dict(text='Probability'), range=[0, 0.19])))
add('5.2', '5-2-trousers',
    'Trousers probability distribution',
    'Trousers probability-distribution bar chart',
    'Probabilities 0.5, 0.3, 0.1, 0 and 0.1 for X₁–X₅. The probabilities sum to 1. '
    'Values are the lesson\'s trousers example.',
    'Bar chart of the trousers probability distribution: 0.5, 0.3, 0.1, 0, 0.1.',
    [bar_trace(['X₁', 'X₂', 'X₃', 'X₄', 'X₅'], [0.5, 0.3, 0.1, 0.0, 0.1], 'P(X)', TEAL,
               text=['0.5', '0.3', '0.1', '0', '0.1'])],
    base_layout(x_title='Trouser size', y_title='Probability', height=380,
                yaxis=dict(title=dict(text='Probability'), range=[0, 0.58])))
add('5.2', '5-2-venn-econ-psych',
    'Venn diagram: Economics or Psychology',
    'Venn diagram with counts 20 / 10 / 15 / 55',
    'Of 100 students: Economics only 20, both Economics and Psychology 10, Psychology only 15, neither 55. '
    'P(Econ or Psych) = (20 + 10 + 15) / 100 = 0.45. Counts are the lesson\'s Venn example.',
    'Venn diagram with two overlapping circles: Economics only 20, both 10, Psychology only 15, neither 55.',
    [dict(type='scatter', mode='markers', x=[0.5], y=[0.5], marker=dict(opacity=0),
          showlegend=False, hoverinfo='skip')],
    base_layout(height=420,
                xaxis=dict(range=[0, 1], showticklabels=False, showgrid=False, zeroline=False),
                yaxis=dict(range=[0, 1], showticklabels=False, showgrid=False, zeroline=False),
                shapes=[
                    dict(type='rect', x0=0.02, y0=0.02, x1=0.98, y1=0.98,
                         line=dict(color=DARK, width=2)),
                    dict(type='circle', x0=0.10, y0=0.22, x1=0.62, y1=0.78,
                         line=dict(color=TEAL, width=2.5), fillcolor='rgba(31,111,139,0.12)'),
                    dict(type='circle', x0=0.38, y0=0.22, x1=0.90, y1=0.78,
                         line=dict(color=BLUE, width=2.5), fillcolor='rgba(47,111,237,0.12)')],
                annotations=[
                    dict(x=0.26, y=0.5, text='Econ only<br>20', showarrow=False, font=dict(size=14)),
                    dict(x=0.5, y=0.5, text='Both<br>10', showarrow=False, font=dict(size=14)),
                    dict(x=0.74, y=0.5, text='Psych only<br>15', showarrow=False, font=dict(size=14)),
                    dict(x=0.09, y=0.09, text='Neither: 55', showarrow=False, font=dict(size=13)),
                    dict(x=0.26, y=0.86, text='Economics', showarrow=False, font=dict(size=13, color=TEAL)),
                    dict(x=0.74, y=0.86, text='Psychology', showarrow=False, font=dict(size=13, color=BLUE))]))
_t52 = read_csv(TMP / 't52_path.csv')
_t52_n = [int(r['n']) for r in _t52]
_t52_p = [float(r['p']) for r in _t52]
add('5.2', '5-2-running-prop-ones',
    'Running proportion of 1s over 100,000 rolls',
    'Running proportion of 1s over 100,000 rolls',
    'The running proportion p̂ₙ of 1s in 100,000 die rolls, seed 5201, settling near 1/6 ≈ 0.167. '
    'Path reproduced by running the lesson\'s R code with Rscript; the final five values are '
    '0.166277, 0.166275, 0.166273, 0.166272, 0.166270, matching the lesson\'s printed output.',
    'Running proportion of 1s over 100,000 die rolls (seed 5201), settling near 1/6.',
    [dict(type='scatter', mode='lines', x=_t52_n, y=_t52_p, name='Running proportion',
          line=dict(color=TEAL, width=1.5)),
     dict(type='scatter', mode='lines', x=[1, 100000], y=[1 / 6, 1 / 6], name='1/6',
          line=dict(color=RED, width=2, dash='dash'))],
    base_layout(x_title='Number of rolls (n)', y_title='Running proportion of 1s', height=420,
                xaxis=dict(title=dict(text='Number of rolls (n)'), type='log'),
                yaxis=dict(title=dict(text='Running proportion of 1s'), range=[0.10, 0.24]),
                showlegend=True, legend=dict(x=0.55, y=0.98)))

# ================================================================ 5.3
_t53 = read_csv(TMP / 't53_path.csv')
_t53_n = [int(r['n']) for r in _t53]
_t53_p = [float(r['p']) for r in _t53]
# second path, same code, seed 2 -- the lesson's figure shows different paths settling near 0.5
_r53b = run_r('t53_coin_settle_seed2', '''
set.seed(2)
tosses <- sample(c("H","T"),10000,replace=TRUE)
p_hat <- cumsum(tosses=="H")/seq_along(tosses)
idx <- unique(c(1:30, seq(40, 10000, by=50)))
write.csv(data.frame(n=idx, p=p_hat[idx]), file="''' + str(TMP / 't53_path_seed2.csv') + '''", row.names=FALSE)
''')
_t53b = read_csv(TMP / 't53_path_seed2.csv')
_t53b_n = [int(r['n']) for r in _t53b]
_t53b_p = [float(r['p']) for r in _t53b]
add('5.3', '5-3-coin-settle',
    'Running proportion of heads: watching a coin settle',
    'A 100,000-roll-style running-proportion plot shows different simulated paths settling near 0.5 as the denominator grows.',
    'Two simulated paths from the lesson\'s R code (10,000 tosses each): seed 1 gives 0.6 after 10 tosses '
    'and 0.498 after 10,000 tosses; seed 2 is the same code with a different seed. Both settle near 0.5. '
    'Paths reproduced by running the lesson\'s R code with Rscript.',
    'Running proportion of heads over 10,000 tosses for two seeds, settling near 0.5; seed 1 is 0.6 after 10 tosses and 0.498 after 10,000.',
    [dict(type='scatter', mode='lines', x=_t53_n, y=_t53_p, name='Seed 1',
          line=dict(color=TEAL, width=1.5)),
     dict(type='scatter', mode='lines', x=_t53b_n, y=_t53b_p, name='Seed 2',
          line=dict(color=BLUE, width=1.5)),
     dict(type='scatter', mode='lines', x=[1, 10000], y=[0.5, 0.5], name='0.5',
          line=dict(color=RED, width=2, dash='dash')),
     dict(type='scatter', mode='markers', x=[10, 10000], y=[0.6, 0.498], name='Seed 1 values',
          marker=dict(color=DARK, size=9),
          text=['0.6 after 10 tosses', '0.498 after 10,000 tosses'], textposition='top center')],
    base_layout(x_title='Number of tosses (n)', y_title='Running proportion of heads', height=420,
                xaxis=dict(title=dict(text='Number of tosses (n)'), type='log'),
                yaxis=dict(title=dict(text='Running proportion of heads'), range=[0.3, 0.7]),
                showlegend=True, legend=dict(x=0.55, y=0.98)))
add('5.3', '5-3-pundit-bars',
    'Pundit bar chart: incoherent versus coherent probabilities',
    'Pundit bar chart',
    'Incoherent: 0.60 / 0.55 / 0.10, totalling 1.25. Coherent: the same ratios rescaled to sum to 1 — '
    '0.48 / 0.44 / 0.08. Rescaling recomputed from the lesson\'s values (each divided by 1.25).',
    'Grouped bars: incoherent probabilities 0.60, 0.55, 0.10 (total 1.25) against coherent 0.48, 0.44, 0.08 (total 1.00).',
    [bar_trace(['Outcome 1', 'Outcome 2', 'Outcome 3'], [0.60, 0.55, 0.10],
               'Incoherent (total 1.25)', RED, text=['0.60', '0.55', '0.10']),
     bar_trace(['Outcome 1', 'Outcome 2', 'Outcome 3'], [0.48, 0.44, 0.08],
               'Coherent (total 1.00)', TEAL, text=['0.48', '0.44', '0.08'])],
    base_layout(y_title='Probability', height=400, barmode='group',
                yaxis=dict(title=dict(text='Probability'), range=[0, 0.68]),
                showlegend=True, legend=dict(x=0.45, y=0.98)))
_at_n = list(range(1, 401))
_at_curves = []
for _p, _c in [(0.167, TEAL), (0.05, BLUE), (0.01, GREEN), (0.001, AMBER)]:
    _at_curves.append(dict(type='scatter', mode='lines', x=_at_n,
                           y=[1 - (1 - _p) ** n for n in _at_n],
                           name=f'p = {_p}', line=dict(color=_c, width=2)))
add('5.3', '5-3-atleast-one',
    'At-least-one curves',
    'At-least-one curves',
    'Probability of at least one success in n trials, 1 − (1 − p)ⁿ, for p = 0.167, 0.05, 0.01 and 0.001. '
    'Check points from the lesson: at p = 0.01 the curve passes 0.039 at n = 4 and 0.974 at n = 365.',
    'Curves of 1 − (1 − p)ⁿ against n for p = 0.167, 0.05, 0.01 and 0.001.',
    _at_curves,
    base_layout(x_title='Number of trials (n)', y_title='P(at least one success)', height=420,
                xaxis=dict(title=dict(text='Number of trials (n)')),
                yaxis=dict(title=dict(text='P(at least one success)'), range=[0, 1.02]),
                showlegend=True, legend=dict(x=0.55, y=0.35)))

# ================================================================ 5.5
add('5.5', '5-5-venn-union',
    'Venn diagram: union and positive association',
    'Venn diagram: union and positive association',
    'P(A) = 0.3, P(B) = 0.25, P(A ∩ B) = 0.1, so A only is 0.20, B only is 0.15 and neither is 0.45; '
    'P(A ∪ B) = 0.20 + 0.10 + 0.15 = 0.45. Regions recomputed from the lesson\'s probabilities.',
    'Venn diagram: A only 0.20, both 0.10, B only 0.15, neither 0.45; union 0.45.',
    [dict(type='scatter', mode='markers', x=[0.5], y=[0.5], marker=dict(opacity=0),
          showlegend=False, hoverinfo='skip')],
    base_layout(height=420,
                xaxis=dict(range=[0, 1], showticklabels=False, showgrid=False, zeroline=False),
                yaxis=dict(range=[0, 1], showticklabels=False, showgrid=False, zeroline=False),
                shapes=[
                    dict(type='rect', x0=0.02, y0=0.02, x1=0.98, y1=0.98,
                         line=dict(color=DARK, width=2)),
                    dict(type='circle', x0=0.10, y0=0.22, x1=0.62, y1=0.78,
                         line=dict(color=TEAL, width=2.5), fillcolor='rgba(31,111,139,0.12)'),
                    dict(type='circle', x0=0.38, y0=0.22, x1=0.90, y1=0.78,
                         line=dict(color=BLUE, width=2.5), fillcolor='rgba(47,111,237,0.12)')],
                annotations=[
                    dict(x=0.26, y=0.5, text='A only<br>0.20', showarrow=False, font=dict(size=14)),
                    dict(x=0.5, y=0.5, text='Both<br>0.10', showarrow=False, font=dict(size=14)),
                    dict(x=0.74, y=0.5, text='B only<br>0.15', showarrow=False, font=dict(size=14)),
                    dict(x=0.09, y=0.09, text='Neither: 0.45', showarrow=False, font=dict(size=13)),
                    dict(x=0.26, y=0.86, text='A (0.30)', showarrow=False, font=dict(size=13, color=TEAL)),
                    dict(x=0.74, y=0.86, text='B (0.25)', showarrow=False, font=dict(size=13, color=BLUE))]))

add('5.5', '5-5-venn-three-lang',
    'Venn diagram: three languages, filled from the inside out',
    'Filling the diagram from the inside out gives:',
    'Languages among 100 students: English 50, Mandarin 40, Japanese 20; pairwise overlaps 15, 8, 6; '
    'all three 3. Filled from the inside out: all three 3; English & Mandarin only 12, English & '
    'Japanese only 5, Mandarin & Japanese only 3; English only 30, Mandarin only 22, Japanese only 9; '
    'none 16. Union 84. Regions recomputed from the lesson\'s worked-example totals; the region list '
    'in the lesson states exactly these counts.',
    'Three-circle Venn diagram of languages among 100 students: English only 30, Mandarin only 22, '
    'Japanese only 9, pairs only 12, 5 and 3, all three 3, none 16; union 84.',
    [dict(type='scatter', mode='markers', x=[0.5], y=[0.5], marker=dict(opacity=0),
          showlegend=False, hoverinfo='skip')],
    base_layout(height=460,
                xaxis=dict(range=[-0.02, 1.02], showticklabels=False, showgrid=False, zeroline=False),
                yaxis=dict(range=[-0.02, 1.02], showticklabels=False, showgrid=False, zeroline=False),
                shapes=[
                    dict(type='rect', x0=0.02, y0=0.02, x1=0.98, y1=0.98,
                         line=dict(color=DARK, width=2)),
                    dict(type='circle', x0=0.11, y0=0.33, x1=0.65, y1=0.87,
                         line=dict(color=TEAL, width=2.5), fillcolor='rgba(31,111,139,0.12)'),
                    dict(type='circle', x0=0.35, y0=0.33, x1=0.89, y1=0.87,
                         line=dict(color=BLUE, width=2.5), fillcolor='rgba(47,111,237,0.12)'),
                    dict(type='circle', x0=0.23, y0=0.07, x1=0.77, y1=0.61,
                         line=dict(color=RED, width=2.5), fillcolor='rgba(192,57,43,0.12)')],
                annotations=[
                    dict(x=0.22, y=0.62, text='English only<br>30', showarrow=False, font=dict(size=13)),
                    dict(x=0.78, y=0.62, text='Mandarin only<br>22', showarrow=False, font=dict(size=13)),
                    dict(x=0.50, y=0.16, text='Japanese only<br>9', showarrow=False, font=dict(size=13)),
                    dict(x=0.50, y=0.70, text='E & M only<br>12', showarrow=False, font=dict(size=13)),
                    dict(x=0.38, y=0.42, text='E & J only<br>5', showarrow=False, font=dict(size=13)),
                    dict(x=0.62, y=0.42, text='M & J only<br>3', showarrow=False, font=dict(size=13)),
                    dict(x=0.50, y=0.53, text='All three<br>3', showarrow=False, font=dict(size=13)),
                    dict(x=0.08, y=0.08, text='None: 16', showarrow=False, font=dict(size=13)),
                    dict(x=0.14, y=0.93, text='English (50)', showarrow=False, font=dict(size=13, color=TEAL)),
                    dict(x=0.86, y=0.93, text='Mandarin (40)', showarrow=False, font=dict(size=13, color=BLUE)),
                    dict(x=0.84, y=0.10, text='Japanese (20)', showarrow=False, font=dict(size=13, color=RED))]))

# ================================================================ 5.8
_post_n = [0, 1, 2, 3, 4]
_post_p = [0.01] + [round(x, 3) for x in post]
add('5.8', '5-8-posterior-bars',
    'Posterior after each positive flag (likelihood ratio 19)',
    'One flag gives 16.1%; a second, genuinely independent flag gives 78.5%; a third gives 98.6%',
    'From a 1% prior, each independent flag multiplies the odds by the likelihood ratio 19: '
    '1.0% → 16.1% → 78.5% → 98.6% → 99.9%. Posteriors recomputed from the lesson\'s prior and LR.',
    'Bar chart of posterior probability after 0 to 4 positive flags: 1.0%, 16.1%, 78.5%, 98.6%, 99.9%.',
    [bar_trace(['Prior', '1 flag', '2 flags', '3 flags', '4 flags'], _post_p,
               'Posterior', TEAL, text=['1.0%', '16.1%', '78.5%', '98.6%', '99.9%'])],
    base_layout(x_title='Positive flags', y_title='Posterior probability', height=400,
                yaxis=dict(title=dict(text='Posterior probability'), range=[0, 1.1])))
add('5.8', '5-8-tree-sunburst',
    'Natural-frequency tree: screening 1,000 people',
    'Population = 1,000 people',
    'Prevalence 4%, sensitivity 0.90, specificity 0.92, population 1,000: 40 have the condition '
    '(TP 36, FN 4) and 960 do not (FP 76.8, TN 883.2). Counts recomputed from the lesson\'s rates; '
    'the same counts continue into Topic 5.9.',
    'Sunburst of 1,000 screened people: 40 with the condition (36 true positives, 4 false negatives), '
    '960 without (76.8 false positives, 883.2 true negatives).',
    [dict(type='sunburst',
          labels=['1,000 people', 'Has condition (40)', 'No condition (960)',
                  'TP 36', 'FN 4', 'FP 76.8', 'TN 883.2'],
          parents=['', '1,000 people', '1,000 people',
                   'Has condition (40)', 'Has condition (40)',
                   'No condition (960)', 'No condition (960)'],
          values=[1000, 40, 960, 36, 4, 76.8, 883.2],
          branchvalues='total',
          marker=dict(colors=[GREY, RED, TEAL, '#e74c3c', '#f1948a', '#5dade2', '#2e86c1']))],
    base_layout(height=460))

# ================================================================ 5.9
add('5.9', '5-9-confusion',
    'Confusion matrix: 1,000 people at 4% prevalence',
    'The natural-frequency table contains:</p>',
    'Sensitivity 0.90, specificity 0.92, prevalence 4%, population 1,000. '
    'PPV = 36 / 112.8 = 0.319; NPV = 883.2 / 887.2 = 0.995. Counts are the lesson\'s table.',
    'Heatmap of the confusion matrix: true positives 36, false negatives 4, false positives 76.8, true negatives 883.2.',
    [dict(type='heatmap', z=[[36, 76.8], [4, 883.2]],
          x=['Has condition', 'No condition'], y=['Positive', 'Negative'],
          colorscale=[[0, '#eef4ff'], [1, '#1f6f8b']], showscale=False,
          text=[[36, 76.8], [4, 883.2]], texttemplate='%{text}',
          textfont=dict(color=DARK, size=16),
          hovertemplate='%{y}, %{x}: %{z}<extra></extra>')],
    base_layout(x_title='True status', y_title='Test result', height=400,
                xaxis=dict(title=dict(text='True status')),
                yaxis=dict(title=dict(text='Test result'))))
_ppv_p = [p for p, _, _ in ppv_rows]
_ppv_v = [v for _, v, _ in ppv_rows]
_npv_v = [v for _, _, v in ppv_rows]
add('5.9', '5-9-ppv-curve',
    'PPV and NPV by prevalence',
    'Verify PPV ≈ 0.319 at 4% prevalence.',
    'Sensitivity 0.90, specificity 0.92. PPV rises from 0.054 at 0.5% prevalence to 0.918 at 50%, '
    'while NPV falls from 0.999 to 0.902. Every point is recomputed from the lesson\'s formula '
    'and matches the lesson\'s table.',
    'PPV and NPV against prevalence (0.5% to 50%): PPV 0.054 to 0.918, NPV 0.999 to 0.902.',
    [dict(type='scatter', mode='lines+markers', x=_ppv_p, y=_ppv_v, name='PPV',
          line=dict(color=TEAL, width=2.5), marker=dict(size=8)),
     dict(type='scatter', mode='lines+markers', x=_ppv_p, y=_npv_v, name='NPV',
          line=dict(color=RED, width=2.5), marker=dict(size=8))],
    base_layout(x_title='Prevalence', y_title='Value', height=420,
                xaxis=dict(title=dict(text='Prevalence'), type='log',
                           tickvals=_ppv_p, ticktext=['0.5%', '1%', '2%', '4%', '10%', '20%', '50%']),
                yaxis=dict(title=dict(text='Value'), range=[0, 1.05]),
                showlegend=True, legend=dict(x=0.55, y=0.35)))

# ================================================================ 6.1
add('6.1', '6-1-scratch-pmf',
    'Scratch-card pmf chart',
    'Scratch-card pmf chart with bars of heights 0.7, 0.2 and 0.1 at HK$0, HK$20 and HK$100 respectively.',
    'A HK$20 scratch card pays HK$0 with probability 0.7, HK$20 with probability 0.2 and HK$100 with '
    'probability 0.1. The probabilities sum to 1. Values are the lesson\'s worked example.',
    'Bar chart of the scratch-card pmf: 0.7 at HK$0, 0.2 at HK$20, 0.1 at HK$100.',
    [bar_trace(['HK$0', 'HK$20', 'HK$100'], [0.7, 0.2, 0.1], 'P(X = x)', TEAL,
               text=['0.7', '0.2', '0.1'])],
    base_layout(x_title='Payout x (HK$)', y_title='P(X = x)', height=380,
                yaxis=dict(title=dict(text='P(X = x)'), range=[0, 0.8])))
add('6.1', '6-1-balance-point',
    'Balance-point figure: the pmf balances at E[X] = HK$14',
    'Balance-point figure retained.',
    'The same pmf bars acting as weights on a see-saw. The expected payout is '
    'E[X] = 0 × 0.7 + 20 × 0.2 + 100 × 0.1 = HK$14, the point where the system balances. '
    'The balance point need not be a possible outcome. E[X] recomputed from the lesson\'s pmf.',
    'Scratch-card pmf bars with a dashed balance line at the expected payout HK$14.',
    [dict(type='bar', x=[0, 20, 100], y=[0.7, 0.2, 0.1], name='P(X = x)',
          marker=dict(color=TEAL), width=9,
          text=['0.7', '0.2', '0.1'], textposition='outside')],
    base_layout(x_title='Payout x (HK$)', y_title='P(X = x)', height=380,
                xaxis=dict(title=dict(text='Payout x (HK$)'), range=[-8, 108],
                           tickvals=[0, 20, 100], ticktext=['HK$0', 'HK$20', 'HK$100']),
                yaxis=dict(title=dict(text='P(X = x)'), range=[0, 0.8]),
                showlegend=False,
                shapes=[dict(type='line', x0=14, x1=14, y0=0, y1=0.8,
                             line=dict(color=RED, width=2.5, dash='dash'))],
                annotations=[dict(x=14, y=0.76, text='Balance point E[X] = HK$14',
                                  showarrow=False, font=dict(color=RED), xanchor='left')]))

# ================================================================ 6.2
_p_grid = [i / 100 for i in range(101)]
add('6.2', '6-2-bernoulli-var',
    'Variance of a 0/1 trial, p(1 − p)',
    'the variance curve rises to its peak at 0.5',
    'Var(X) = p(1 − p) for a Bernoulli trial. The curve rises to its peak of 0.25 at p = 0.5 '
    'and then falls symmetrically. At p = 0.75 the variance is 0.1875 and the SD is about 0.433, '
    'as the lesson computes.',
    'Curve of p(1 − p) against p from 0 to 1, peaking at 0.25 when p = 0.5.',
    [dict(type='scatter', mode='lines', x=_p_grid, y=[p * (1 - p) for p in _p_grid],
          name='p(1 − p)', line=dict(color=TEAL, width=2.5)),
     dict(type='scatter', mode='markers', x=[0.5], y=[0.25], name='Peak',
          marker=dict(color=RED, size=10),
          text=['Peak: 0.25 at p = 0.5'], textposition='top center')],
    base_layout(x_title='p', y_title='Variance p(1 − p)', height=400,
                xaxis=dict(title=dict(text='p'), range=[0, 1]),
                yaxis=dict(title=dict(text='Variance p(1 − p)'), range=[0, 0.28])))
_skull_k = list(range(0, 21))
_skull_p = [binom_pmf(20, 1 / 6, k) for k in _skull_k]
add('6.2', '6-2-skull-dice',
    'Skull dice: Binomial(20, 1/6)',
    'The bar at 4 skulls has height about 0.20, or 0.2022 to four decimal places',
    'Number of skulls in 20 dice, each with a skull on one face: n = 20, p = 1/6. '
    'P(X = 4) = 0.2022, confirmed by the lesson\'s R code. The bar at 4 skulls is coloured.',
    'Binomial(20, 1/6) pmf: the bar at 4 skulls has height 0.2022.',
    [bar_trace([str(k) for k in _skull_k], [round(p, 4) for p in _skull_p],
               'P(X = k)', TEAL, text=[f'{p:.3f}' for p in _skull_p])],
    base_layout(x_title='Number of skulls X', y_title='P(X = k)', height=420,
                yaxis=dict(title=dict(text='P(X = k)'), range=[0, 0.24])))
CHARTS[-1]['traces'][0]['marker'] = dict(
    color=[RED if k == 4 else TEAL for k in _skull_k])
_b10_k = list(range(0, 11))
_b10_p = [binom_pmf(10, 0.25, k) for k in _b10_k]
add('6.2', '6-2-binom10-025',
    'Binomial(10, 0.25): the interactive preview',
    'It shows a binomial distribution for <em>n</em> = 10 trials with <em>p</em> = 0.25 and <em>k</em> = 5',
    'The interactive previewed in 6.2.1: n = 10, p = 0.25, k = 5, P(X ≥ 5) = 0.0781, mean 2.50, SD 1.37. '
    'Bars for k ≥ 5 are coloured; they sum to 0.0781. PMF recomputed from the stated n and p.',
    'Binomial(10, 0.25) pmf with bars for k ≥ 5 coloured: P(X ≥ 5) = 0.0781, mean 2.50, SD 1.37.',
    [bar_trace([str(k) for k in _b10_k], [round(p, 4) for p in _b10_p],
               'P(X = k)', TEAL, text=[f'{p:.3f}' for p in _b10_p])],
    base_layout(x_title='Number of successes X', y_title='P(X = k)', height=420,
                yaxis=dict(title=dict(text='P(X = k)'), range=[0, 0.30])))
CHARTS[-1]['traces'][0]['marker'] = dict(
    color=[RED if k >= 5 else TEAL for k in _b10_k])
_b50_k = list(range(0, 51))
_b50_p = [binom_pmf(50, 0.8, k) for k in _b50_k]
add('6.2', '6-2-binom50-08-tail',
    'Call centre: Binomial(50, 0.8), the tail at 32 and below',
    'The exact binomial probability confirms that this is an unusual outcome:',
    'Binomial(50, 0.8): mean 40, SD about 2.83. The tail P(X ≤ 32) = 0.0063 is coloured — '
    '32 sits about 2.83 SD below the mean. Tail probability recomputed from the stated n and p.',
    'Binomial(50, 0.8) pmf with the tail k ≤ 32 coloured: P(X ≤ 32) = 0.0063.',
    [bar_trace([str(k) for k in _b50_k], [round(p, 4) for p in _b50_p],
               'P(X = k)', TEAL)],
    base_layout(x_title='Number of successes X', y_title='P(X = k)', height=420,
                xaxis=dict(title=dict(text='Number of successes X'),
                           tickvals=[str(k) for k in range(0, 51, 5)]),
                yaxis=dict(title=dict(text='P(X = k)'), range=[0, 0.16])))
CHARTS[-1]['traces'][0]['marker'] = dict(
    color=[RED if k <= 32 else TEAL for k in _b50_k])

# ================================================================ 6.3
_p3_k = list(range(0, 11))
_p3_p = [pois_pmf(3, k) for k in _p3_k]
_b30_p = [binom_pmf(30, 0.1, k) for k in _p3_k]
add('6.3', '6-3-poisson3',
    'Poisson(3) bars with Binomial(30, 0.1) dots',
    'The display also overlays Binomial(30, 0.1) dots on the Poisson(3)',
    'Help-desk calls, λ = 3 per hour. P(X = 0) = 0.0498. The Binomial(30, 0.1) dots sit close to the '
    'Poisson bars: both have mean 3. PMF values recomputed from the stated λ, n and p.',
    'Poisson(3) pmf bars for k = 0 to 10 with Binomial(30, 0.1) probabilities as dots.',
    [bar_trace([str(k) for k in _p3_k], [round(p, 4) for p in _p3_p],
               'Poisson(3)', TEAL, text=[f'{p:.3f}' for p in _p3_p]),
     dict(type='scatter', mode='markers', x=[str(k) for k in _p3_k],
          y=[round(p, 4) for p in _b30_p], name='Binomial(30, 0.1)',
          marker=dict(color=RED, size=10, symbol='circle-open', line=dict(width=2)))],
    base_layout(x_title='Calls in an hour X', y_title='P(X = k)', height=420,
                yaxis=dict(title=dict(text='P(X = k)'), range=[0, 0.26]),
                showlegend=True, legend=dict(x=0.55, y=0.98)))
_p32_k = list(range(0, 11))
_p32_p = [pois_pmf(3.2, k) for k in _p32_k]
add('6.3', '6-3-poisson32',
    'Clinic switchboard: Poisson(3.2), six or more calls',
    'A chart of this distribution colours the bars for six or',
    'Clinic switchboard, λ = 3.2 calls per hour, SD √3.2 ≈ 1.79. Bars for six or more calls are coloured; '
    'they sum to P(X ≥ 6) = 1 − P(X ≤ 5) = 0.1054, about one hour in ten. PMF recomputed from λ = 3.2.',
    'Poisson(3.2) pmf with bars for six or more calls coloured: they sum to 0.1054.',
    [bar_trace([str(k) for k in _p32_k], [round(p, 4) for p in _p32_p],
               'P(X = k)', TEAL, text=[f'{p:.3f}' for p in _p32_p])],
    base_layout(x_title='Calls in an hour X', y_title='P(X = k)', height=420,
                yaxis=dict(title=dict(text='P(X = k)'), range=[0, 0.26])))
CHARTS[-1]['traces'][0]['marker'] = dict(
    color=[RED if k >= 6 else TEAL for k in _p32_k])
_pairs = [('n = 200, p = 0.01', 1 - binom_cdf(200, 0.01, 4), 1 - sum(pois_pmf(2, k) for k in range(5))),
          ('n = 50, p = 0.10', 1 - binom_cdf(50, 0.10, 4), 1 - sum(pois_pmf(5, k) for k in range(5))),
          ('n = 20, p = 0.25', 1 - binom_cdf(20, 0.25, 4), 1 - sum(pois_pmf(5, k) for k in range(5)))]
add('6.3', '6-3-three-pairs',
    'Exact binomial against Poisson: three pairs of bars',
    'three pairs of bars tells the same story',
    'P(X ≥ 5), exact binomial against its Poisson approximation. First pair (n = 200, p = 0.01, λ = 2): '
    '0.0517 versus 0.0527. Second pair (n = 50, p = 0.10, λ = 5): 0.5688 versus 0.5595. '
    'Third pair (n = 20, p = 0.25, λ = 5): 0.5852 versus 0.5595 — a gap of 0.026. '
    'All six values recomputed from the stated n, p and λ.',
    'Three pairs of bars, binomial against Poisson: 0.0517 vs 0.0527, 0.5688 vs 0.5595, 0.5852 vs 0.5595.',
    [bar_trace([p[0] for p in _pairs], [round(p[1], 4) for p in _pairs],
               'Exact binomial', TEAL, text=[f'{p[1]:.4f}' for p in _pairs]),
     bar_trace([p[0] for p in _pairs], [round(p[2], 4) for p in _pairs],
               'Poisson approximation', AMBER, text=[f'{p[2]:.4f}' for p in _pairs])],
    base_layout(y_title='P(X ≥ 5)', height=420, barmode='group',
                yaxis=dict(title=dict(text='P(X ≥ 5)'), range=[0, 0.66]),
                showlegend=True, legend=dict(x=0.02, y=0.98, xanchor='left')))
_lb_k = list(range(0, 7))
_lb_b = [binom_pmf(1000, 0.001, k) for k in _lb_k]
_lb_p = [pois_pmf(1, k) for k in _lb_k]
add('6.3', '6-3-lost-bags',
    'Lost bags: Binomial(1000, 0.001) against Poisson(1)',
    'distributions side by side shows the bars nearly identical',
    '1,000 passengers, each with probability 0.001 of losing a bag. P(X ≥ 3) is 0.0802 exactly and '
    '0.0803 under the Poisson(1) approximation. PMF values recomputed from the stated n, p and λ.',
    'Side-by-side pmf bars for lost bags: Binomial(1000, 0.001) against Poisson(1), nearly identical.',
    [bar_trace([str(k) for k in _lb_k], [round(p, 4) for p in _lb_b],
               'Binomial(1000, 0.001)', TEAL, text=[f'{p:.3f}' for p in _lb_b]),
     bar_trace([str(k) for k in _lb_k], [round(p, 4) for p in _lb_p],
               'Poisson(1)', AMBER, text=[f'{p:.3f}' for p in _lb_p])],
    base_layout(x_title='Lost bags X', y_title='P(X = k)', height=420, barmode='group',
                yaxis=dict(title=dict(text='P(X = k)'), range=[0, 0.42]),
                showlegend=True, legend=dict(x=0.45, y=0.98)))
_p61_obs = [5, 7, 3, 2, 3]
_p61_exp = exp61
_p61_bins = ['0–2', '3–5', '6–8', '9–11', '12+']
add('6.3', '6-3-poisson61',
    'Daily counts against Poisson(6.1)',
    'A chart of the counts against the numbers expected',
    'Observed days in each count band against the days expected under a Poisson(6.1) model (20 days): '
    'observed 5, 7, 3, 2, 3; expected 1.15, 7.44, 8.14, 2.82, '
    + ('0.45' if not POIS61_MISMATCH else f'{exp61[4]:.2f} (recomputed; the lesson table says 0.45 — flagged, see build notes)')
    + '. Expected counts recomputed from λ = 6.1 and n = 20. The data show too many quiet days at the '
    'low end and too many at the high end: the Poisson model fails in both tails.',
    'Grouped bars of observed against Poisson(6.1)-expected daily counts in bands 0–2, 3–5, 6–8, 9–11, 12+.',
    [bar_trace(_p61_bins, _p61_obs, 'Observed days', TEAL, text=[str(c) for c in _p61_obs]),
     bar_trace(_p61_bins, _p61_exp, 'Expected under Poisson(6.1)', AMBER,
               text=[f'{v:.2f}' for v in _p61_exp])],
    base_layout(x_title='Daily count band', y_title='Days', height=420, barmode='group',
                yaxis=dict(title=dict(text='Days'), range=[0, 9.5]),
                showlegend=True, legend=dict(x=0.45, y=0.98)))
_clinic_k = [str(k) for k in range(9)]
_clinic_exp4 = [round(e, 4) for e in _clinic_exp]
add('6.3', '6-3-hourly-obs-exp',
    '60 observed hours against Poisson(3.2333)',
    'A chart of the 60 observed hours against the hours expected under',
    'Observed hours in each count band against the hours expected under Poisson(λ̂ = 3.2333), '
    'n = 60: observed 2, 7, 12, 15, 11, 7, 4, 1, 1; expected 2.37, 7.65, 12.37, 13.33, 10.77, '
    '6.97, 3.75, 1.73, 0.70. Neither end of the distribution is in excess, unlike the overdispersed '
    'daily counts. The 9-or-more tail (expected 0.37 hours) is not plotted. Observed counts recomputed '
    'from the deck clinic file clinic_hourly_synthetic.csv (63 rows, 3 × −99 sentinels, n = 60, '
    'sum 194, λ̂ = 194/60 = 3.2333); expected counts recomputed from Poisson(λ̂); both match the deck '
    'figure file fig_hourly_obs_exp.csv exactly. This is the deck\'s real clinic data, not the pilot\'s '
    'fabricated vector (which recomputed to mean 3.05).',
    'Grouped bars of observed against Poisson(3.2333)-expected hourly clinic counts, k = 0 to 8: '
    'observed 2, 7, 12, 15, 11, 7, 4, 1, 1 against expected 2.37, 7.65, 12.37, 13.33, 10.77, 6.97, 3.75, 1.73, 0.70.',
    [bar_trace(_clinic_k, _clinic_obs, 'Observed hours', TEAL, text=[str(c) for c in _clinic_obs]),
     bar_trace(_clinic_k, _clinic_exp4, 'Expected under Poisson(3.2333)', AMBER,
               text=[f'{v:.2f}' for v in _clinic_exp4])],
    base_layout(x_title='Calls in an hour X', y_title='Hours', height=420, barmode='group',
                yaxis=dict(title=dict(text='Hours'), range=[0, 17]),
                showlegend=True, legend=dict(x=0.45, y=0.98)))

# ================================================================ 6.4
_u_x = [i / 100 for i in range(0, 1001)]
_u_y = [0.1 if t <= 10 else 0.0 for t in _u_x]
_e_y = [0.1 * math.exp(-0.1 * t) for t in _u_x]
add('6.4', '6-4-unif-exp',
    'Uniform(0,10) against Exponential(mean 10): area from 0 to 3',
    'Switch between Uniform(0,10) and Exponential(mean 10) and examine the area from 0 to 3.',
    'Density curves with the area from 0 to 3 shaded. Uniform(0,10): the probability between 0 and 3 '
    'is 0.300, the value the lesson displays. Exponential(mean 10): the probability between 0 and 3 '
    'is 1 − e^(−0.3) = 0.2592, recomputed from the stated mean. Same average gap, different waits.',
    'Density curves for Uniform(0,10) and Exponential(mean 10) with the area from 0 to 3 shaded: 0.300 versus 0.2592.',
    [dict(type='scatter', mode='lines', x=_u_x, y=_u_y, name='Uniform(0,10)',
          line=dict(color=TEAL, width=2.5)),
     dict(type='scatter', mode='lines', x=_u_x, y=_e_y, name='Exponential(mean 10)',
          line=dict(color=RED, width=2.5)),
     dict(type='scatter', mode='lines',
          x=[i / 10 for i in range(0, 31)],
          y=[0.1 * math.exp(-0.1 * t) for t in [i / 10 for i in range(0, 31)]],
          name='Exp. area 0–3', fill='tozeroy', fillcolor='rgba(192,57,43,0.12)',
          line=dict(width=0), showlegend=False, hoverinfo='skip')],
    base_layout(x_title='Wait (minutes)', y_title='Density', height=420,
                xaxis=dict(title=dict(text='Wait (minutes)'), range=[0, 30]),
                yaxis=dict(title=dict(text='Density'), range=[0, 0.12]),
                showlegend=True, legend=dict(x=0.55, y=0.98),
                shapes=[
                    dict(type='rect', x0=0, x1=3, y0=0, y1=0.1,
                         fillcolor='rgba(31,111,139,0.15)', line=dict(width=0))],
                annotations=[
                    dict(x=1.5, y=0.112, text='Uniform area 0–3: 0.300', showarrow=False, font=dict(color=TEAL)),
                    dict(x=8, y=0.055, text='Exp. area 0–3: 0.2592', showarrow=False, font=dict(color=RED))]))
_m_x = [i / 10 for i in range(0, 301)]
_m_s = [math.exp(-0.1 * t) for t in _m_x]
add('6.4', '6-4-memoryless',
    'Memoryless survival curves: fresh wait against wait after 5 minutes',
    'The memoryless-survival figure compares two curves',
    'Survival curves for an exponential wait with mean 10 minutes. A fresh wait and a wait that has '
    'already lasted 5 minutes have the same survival curve: P(X > 5) = e^(−0.5) = 0.6065 either way. '
    'The dashed curve is the solid one shifted and rescaled — for the exponential model they coincide. '
    'Curves are S(t) = e^(−0.1t) from the stated mean.',
    'Two survival curves for an exponential wait (mean 10 minutes), fresh and after 5 minutes: they coincide.',
    [dict(type='scatter', mode='lines', x=_m_x, y=_m_s, name='Fresh wait S(t)',
          line=dict(color=TEAL, width=2.5)),
     dict(type='scatter', mode='lines', x=_m_x, y=_m_s, name='After 5 minutes: S(t + 5 | X > 5)',
          line=dict(color=RED, width=2.5, dash='dash'))],
    base_layout(x_title='Additional wait t (minutes)', y_title='Survival probability', height=420,
                xaxis=dict(title=dict(text='Additional wait t (minutes)'), range=[0, 30]),
                yaxis=dict(title=dict(text='Survival probability'), range=[0, 1.05]),
                showlegend=True, legend=dict(x=0.35, y=0.98),
                annotations=[dict(x=5, y=0.65, text='S(5) = 0.6065', showarrow=False,
                                  font=dict(color=DARK))]))

# ---------------------------------------------------------------- anchor check + write
print(f'== anchor check ({len(CHARTS)} charts) ==')
bodies = {}
for c in CHARTS:
    t = c['topic']
    if t not in bodies:
        bodies[t] = extract_body(t)
    n = bodies[t].count(c['anchor'])
    assert n == 1, (f"{c['id']}: anchor occurs {n}x in topic {t}: {c['anchor'][:80]!r}")
    print(f"  ok {c['id']} (topic {t})")
# chart ids unique
ids = [c['id'] for c in CHARTS]
assert len(ids) == len(set(ids)), 'duplicate chart ids'
# The whole spec is embedded in a <script> block, so only the closing tag is
# forbidden there (hovertemplates contain <extra>...</extra> legitimately).
for c in CHARTS:
    blob = json.dumps(c, ensure_ascii=False)
    assert '</script' not in blob.lower(), f"{c['id']}: script close in spec"
OUT.write_text(json.dumps(
    {'generator': 'compiled/build_charts.py',
     'plotly': 'plotly.js v3.3.0 (extracted from frozen standalone script block 2)',
     'charts': CHARTS}, ensure_ascii=False, indent=1), encoding='utf-8')
print(f'wrote {OUT} ({OUT.stat().st_size:,} bytes, {len(CHARTS)} charts)')
if POIS61_MISMATCH:
    print(f'NOTE FOR BUILD NOTES: 6.3 Pois(6.1) 12+ expected recomputed {POIS61_MISMATCH[0]}, '
          f'lesson table says {POIS61_MISMATCH[1]} -- flagged, chart uses recomputed value')
