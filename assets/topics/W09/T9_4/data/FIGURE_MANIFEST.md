# Topic 9.4 figure manifest (v1.4)

All statistical figures are plotted with `\addplot table` from CSVs
written by `data/verify_T9_4_v14.py` (run from the topic folder).
No hand-typed coordinates. Checks are asserted in that script.

| Figure (slide title) | Source CSV(s) | Check |
|---|---|---|
| Screened Versus Kept, by Source Role | `data/fig_scan_screened.csv`, `data/fig_scan_kept.csv` (from `data/source_scan_synthetic.csv`) | screened counts sum to 18, kept counts sum to 3, one kept per role; grouped bars (2 series x 3 categories), legend inside |
| Pilot Waits: Distribution and Mean | `data/fig_wait_hist.csv`, `data/fig_wait_mean_line.csv` (from `data/pilot_waits_synthetic.csv`) | 2-minute bin counts sum to valid n = 34; mean line at 6.71 min; legend inside, height 5.2cm |
| Pilot Waits: Mean by Period | `data/fig_period_mean_peak.csv`, `data/fig_period_mean_off.csv` | means 8.71 (peak) and 4.71 (off-peak) min, n = 17 each; one-category-per-series bars with `bar shift=0pt`, legend inside, height 5.2cm |

The narrowing funnel is a TikZ concept diagram, not a statistical
figure, so no CSV applies. No density figures occur, so the
density-integral check is not applicable.
