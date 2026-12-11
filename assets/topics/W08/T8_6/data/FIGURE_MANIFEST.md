# Topic 8.6 figure manifest

All figures: source script `data/verify_T8_6_v14.py` (Python 3.12.3,
scipy 1.11.4, statsmodels 0.15.0 in scratch venv /tmp/t86venv, since
system python lacks statsmodels), plotted with `\addplot table` from
the CSV named; checks in `outputs/figure_checks.txt` (26 checks, all
PASS; see that file for values). Key figures are 12.6 cm wide and
4.7 cm high; the one bar plot uses `bar shift=0pt`; no legend hides
data (series are identified by axis tick labels / annotations).

| Figure (slide) | CSV | Check |
|---|---|---|
| Quiz scores strip plot | fig_scores_A/B/C.csv | 24 points match shipped quiz data; means 64/70/67 |
| F(2,21) density, shaded 5% tail | fig_f_density.csv, fig_f_tail.csv | integral over [0,10]+tail = 1.000009; shaded tail = 0.050000 |
| Residuals by group | fig_resid_A/B/C.csv | 24 residuals, range -6 to 4, match shipped data |
| Residual QQ plot | fig_resid_qq.csv, fig_resid_qq_line.csv | 24 residuals; sorted values match residuals |
| FWER bars | fig_fwer.csv | 5%, 14.2625% (=1-0.95^3), 1.6667%; bar shift=0pt |
| Tukey simultaneous intervals | fig_tukey_intervals.csv | half-width 4.1527; endpoints match TukeyHSD / pairwise_tukeyhsd output |

Diagnostic-example figure (Stage 10, W8-I): source script
`data/verify_T8_6_diagnostic.py` (Python 3.12.3, numpy 1.26.4,
scipy 1.11.4; Welch ANOVA from its defining formula, no statsmodels),
checks in `outputs/diagnostic_checks.txt` (11 checks, all PASS).

| Figure (slide) | CSV | Check |
|---|---|---|
| Diagnostic residuals by format (funnel) | fig_diag_resid_Worksheet/Discussion/Studio.csv | 42 residuals match shipped diagnostic_formats_synthetic.csv; SDs 2.66/4.31/7.47 |
