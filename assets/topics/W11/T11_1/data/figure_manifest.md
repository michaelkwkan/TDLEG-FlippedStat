# Topic 11.1 figure manifest (v1.4)

All statistical figures are plotted with \addplot table from CSV files
written by data/verify_T11_1_v14.py (seed-111 dataset preserved exactly).

| Figure (slide) | Source CSV | Check |
|---|---|---|
| The Two Lines, Drawn on the Same Rows (scatter + crude/adjusted lines, legend inside south east) | data/fig_scatter_points.csv, data/fig_scatter_lines.csv | 53 points = analysed rows; adjusted line at mean prior 59.7269, intercept 58.6060 PASS |
| Crude vs Adjusted: The Slope Shrinks (ybar, bar shift=0pt, height 4.6cm) | data/fig_slopes.csv | bars 3.9495 / 2.2200 match outputs/adjusted-*.txt PASS |
| Residual on Residual (scatter + line, legend inside north west, height 4.5cm) | data/fig_fwl_points.csv, data/fig_fwl_line.csv | 53 points; slope 2.2200 = adjusted coefficient PASS |
| Missing Values by Column (ybar, bar shift=0pt, height 4.6cm) | data/fig_missing.csv | bars hours 3, prior 5, score 0; overlap row counted in both columns PASS |
| Which Rows? (TikZ reconciliation diagram, not a statistical figure) | counts asserted in verify script | 60-5-3+1=53 PASS |

No density figures (integrate-to-1 check not applicable). Bar-shift rule:
every ybar axis sets bar shift=0pt. Legends inside the plotting area and
hiding no data (checked on rendered pages).
