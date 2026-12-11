# Topic 9.1 figure manifest (v1.4)

| Figure (slide title) | CSV plotted with `\addplot table` | Source script | Automated check |
|---|---|---|---|
| Debrief: Means With Intervals | `data/fig_trial_means.csv` | `data/make_figure_data.py` | PASS: means 5.2/7.1/7.8 match slide |
| The ANOVA Tail, Drawn | `data/fig_f_density.csv`, `data/fig_f_tail.csv` | `data/make_figure_data.py` | PASS: density area 0.9995; tail p=0.0203 |
| Pairwise Differences, Drawn | `data/fig_trial_diffs.csv` | `data/make_figure_data.py` | PASS: diffs/CIs from verified summaries |
| Raw Versus Holm-Adjusted p-Values | `data/fig_trial_pvalues.csv` | `data/make_figure_data.py` | PASS: Holm >= raw for every pair |
| Responder Percentages by Arm | `data/fig_trial_responders.csv` | `data/make_figure_data.py` | PASS: counts sum 73/120; bar shift=0pt |
| The Chi-Square Tail, Drawn | `data/fig_chi2_density.csv`, `data/fig_chi2_tail.csv` | `data/make_figure_data.py` | PASS: density area 0.9995; tail p=0.0336 |
| Hong Kong Revision: Means With Intervals | `data/fig_hk_means.csv` | `data/make_figure_data.py` | PASS: means 4.8/6.0/6.4 match slide |
| Hong Kong Revision: Pass Percentages | `data/fig_hk_pass.csv` | `data/make_figure_data.py` | PASS: counts sum 56/90; bar shift=0pt |

Full check output: `outputs/figure_checks.txt`. No hand-typed
coordinates: every plotted point comes from the CSVs above, generated
from the shipped synthetic datasets by the same script family that
verifies the slide numbers (`data/verify_T9_1_v14.py`). Diagram frames
(design, flowchart, protocol, family, C.R.O.S.S. ladder) are native
TikZ with no statistical coordinates. Key statistical figures are at
least 4.5 cm tall; legends sit inside the plotting area.
