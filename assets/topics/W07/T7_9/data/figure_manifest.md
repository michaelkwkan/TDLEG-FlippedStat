# Topic 7.9 figure manifest

All figures: source script `data/verify_T7_9_v14.py` (Python 3.12.3,
scipy 1.11.4, numpy 1.26.4, pandas 2.1.4), plotted with
`\addplot table` from the CSV named; checks in
`outputs/figure_checks.txt` (all PASS; see that file for values).
Key figures are 12.8 cm wide and at least 4.5 cm high; bar plots use
`bar shift=0pt`; no legend hides data (row labels are axis tick labels).

| Figure (slide) | CSV | Check |
|---|---|---|
| Tutorial scores strip plot | fig_tutorial_scores.csv, fig_tutorial_means.csv | 54 points match shipped scores |
| Welch vs pooled intervals | fig_welch_pooled_intervals.csv | endpoints match outputs/welch-*.txt |
| Welch t density, shaded tails | fig_welch_t_density.csv, fig_welch_t_left.csv, fig_welch_t_right.csv | density integrates to 1; tails = p = 0.0844 |
| Separate group-mean intervals | fig_group_mean_cis.csv | A/B endpoints; overlap asserted |
| Overlap counterexample | fig_overlap_counterexample.csv | separate overlap, difference excludes 0 |
| Completion rates | fig_completion_rates.csv | bars 42/35 from 84/200, 63/180; counts sum n = 380 |
| Completion difference intervals | fig_completion_diff.csv | Wald/Newcombe/Yates endpoints vs outputs |
| Boundary difference intervals | fig_boundary_diff.csv | Wald vs Newcombe for 0/40 vs 8/40 |
| Before-after scatter | fig_paired_before_after.csv, fig_identity.csv | 18 points match shipped pairs |
| Paired differences | fig_paired_differences.csv, fig_paired_interval.csv, fig_paired_mean_line.csv | 18 differences; CI matches outputs/paired-*.txt |
