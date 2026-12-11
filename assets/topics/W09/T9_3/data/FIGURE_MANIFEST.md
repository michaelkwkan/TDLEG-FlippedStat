# Topic 9.3 figure manifest (v1.4)

All statistical figures are plotted with `\addplot table` from CSVs in
`data/`, generated and asserted by `data/verify_T9_3_v14.py`
(run: `python3 data/verify_T9_3_v14.py` → ALL CHECKS PASSED).
No hand-typed coordinates, bar heights, or densities.

| Figure (slide title) | CSV | Source script | Checks |
|---|---|---|---|
| Most Failures Are Misattribution, Not Invention | `data/fig_audit12.csv` | `data/verify_T9_3_v14.py` | bars 7+3+2=12=n; one bar per category; `bar shift=0pt` on all three one-category-per-series plots; height 4.9cm; direct category labels, no legend needed |
| Verdicts by Source Type in the Check Log | `data/fig_by_type.csv` | `data/verify_T9_3_v14.py`, cross-checked against `code/citation_audit_9_3.R` / `.py` outputs | stacked totals 16+8+8+8=40=n; cell counts match verbatim outputs (journal 10/4/2, guideline 5/3/0, dataset 6/1/1, webpage 3/3/2); legend inside (north east, above the shorter stacks, hides no data); height 5.0cm |
| One Proportion, Three Named Intervals | `data/fig_ci.csv` | `data/verify_T9_3_v14.py` | estimate 0.600; error bars reproduce Wald 0.448–0.752, Wilson 0.446–0.737, exact Clopper–Pearson 0.433–0.751 as in `outputs/*.txt`; height 4.9cm; direct y labels, no legend needed |

The verification-workflow diagram is a TikZ concept diagram (no data),
so it is outside the statistical-figure protocol.
