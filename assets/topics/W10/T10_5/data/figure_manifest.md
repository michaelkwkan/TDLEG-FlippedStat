# Topic 10.5 figure manifest (v1.4)

All figures are TikZ/PGFPlots `\addplot table` from CSVs written by
`data/verify_T10_5_v14.py`; no hand-typed coordinates. Checks in that
script: residuals sum to zero, one plotted point per data row, figure
CSVs re-read and matched to the fitted models, annotated values match
`outputs/*.txt`. No bar charts, so the bar-shift rule does not apply
(checked with tools/check_bar_shift.py). Legends sit inside the axes
(curve and log-salary scatters, lower right, hiding no points); key figures are 4.5--4.6 cm tall.

| Figure | Source CSV | Source script | Check |
|---|---|---|---|
| Healthy residuals vs fitted | fig_healthy_residuals.csv | verify_T10_5_v14.py | pass |
| Funnel residuals vs fitted | fig_funnel_residuals.csv | verify_T10_5_v14.py | pass |
| Curvature scatter + line | fig_curve_scatter.csv | verify_T10_5_v14.py | pass |
| Curvature residual arc | fig_curve_residuals.csv | verify_T10_5_v14.py | pass |
| Log-salary scatter + line | fig_log_salary.csv | verify_T10_5_v14.py | pass |
