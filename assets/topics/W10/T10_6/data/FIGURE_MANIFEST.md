# Topic 10.6 figure manifest (v1.4)

| Figure (slide title) | Source script | Plotted CSVs | Check |
|---|---|---|---|
| The Rotation, Drawn | data/verify_T10_6_v14.py | fig_scatter_ordinary.csv, fig_scatter_far.csv, fig_line_without.csv, fig_line_with.csv | PASS: 9+1 plotted points equal shipped influence_synthetic.csv; line endpoints from the two OLS fits (slopes 0.937 / 0.348 asserted); legend inside upper-left, hiding no data; height 4.55cm |
| Cook's D Index Plot: One Point Dominates | data/verify_T10_6_v14.py | fig_cook_ordinary.csv, fig_cook_far.csv | PASS: one bar per observation (10 bars); bars 1-9 at true D values (max 0.208), bar 10 truncated at axis top 0.6, break stripe + "21.6 (off scale)" label inside axis; flag line at 0.5; bar shift=0pt (tools/check_bar_shift.py: 0 offending axes); height 4.5cm; no legend needed |

All figure coordinates come from script-generated CSVs via
\addplot table; no hand-typed densities, bar heights or points.
Annotated values (0.937, 0.348, 21.6, 0.5, <=0.21) match
outputs/influence_r.txt / influence_python.txt and the
expected-values file.
