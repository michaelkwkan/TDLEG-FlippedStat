# Topic 8.7 figure manifest

Statistical figures are plotted with `\addplot table` from CSVs written by
`data/verify_T8_7_v14.py` (Python 3.12.3, scipy 1.11.4, numpy 1.26.4);
checks are in `outputs/figure_checks.txt` (28 checks, all PASS).
Key figures are at least 4.5 cm high; the bar plot uses `bar shift=0pt`
(one category per series); legends sit inside the plotting area and hide
no data.

| Figure (slide) | Source | Check |
|---|---|---|
| Decision tree: Design, Outcome, Groups | Non-statistical TikZ diagram (hand-drawn boxes/arrows, no data) | Zoom-checked on rendered page: no overlapping boxes or clipped labels |
| The Pairing, Pictured: Each Commuter Twice | `data/fig_commute_scatter.csv`, `data/fig_identity.csv` from `data/verify_T8_7_v14.py` | 26 points match shipped `commute_paired_synthetic.csv`; identity line endpoints (28,28)-(58,58); 20 of 26 below line |
| The Cost of Ignoring Pairing, in Numbers | `data/fig_se_paired.csv`, `data/fig_se_independent.csv` (also `fig_se_compare.csv`) from `data/verify_T8_7_v14.py` | Bar heights SE 1.2649 (paired) and 2.8284 (independent) match expected values; `bar shift=0pt` |
