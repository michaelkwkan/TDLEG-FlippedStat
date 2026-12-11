# Topic 10.1 figure manifest

All figures: source script `data/verify_T10_1_v14.py` (Python 3.12.3,
numpy 1.26.4, pandas 2.1.4, scipy 1.11.4), plotted with
`\addplot table` from the CSV named; checks in
`outputs/figure_checks.txt` (29 checks, all PASS).
Key figures are 12.2 cm wide and 4.6–4.9 cm high; legends inside the
plotting area and hiding no data; no bar plots in this topic.

| Figure (slide) | CSV | Check |
|---|---|---|
| Data and fitted line | fig_scatter_points.csv, fig_scatter_line.csv, fig_scatter_residual.csv | 12 points = shipped study data; line endpoints on a+bx (a=39.9545, b=3.4685); residual segment at x=6 |
| Bent mean, straight fit | fig_bent_points.csv, fig_bent_line.csv | sign run --++++++--- asserted; line a=40.4545, b=4.2364 |
| Equal spread vs fan panels | fig_equal_points.csv, fig_fan_points.csv, fig_panel_line.csv | equal panel \|residual\| in 3–4; fan max \|residual\| 5 (x≤4) vs 13 (x≥7) |
| Normal slices | fig_slice_line.csv, fig_slice_3p0.csv, fig_slice_6p5.csv, fig_slice_10p0.csv | each density integrates to 0.9973 over ±3σ (σ=6, truncated tail); centres 50.36/62.50/74.64 |
| Residuals plotted | fig_residuals.csv, fig_zero_line.csv | residuals = y − fitted; signs +-+--+-++-+-; sum to zero |
| Delivery transfer | fig_transfer_points.csv, fig_transfer_line.csv | 14 points = shipped transfer data; line a=4.9341, b=3.3231 |
