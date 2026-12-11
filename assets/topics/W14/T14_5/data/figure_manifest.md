# Topic 14.5 figure manifest

All figures: source script `data/verify_T14_5_v14.py` (Python 3.12.3,
scipy 1.11.4, numpy 1.26.4, pandas 2.1.4), plotted with
`\addplot table` from the CSV named; checks in
`outputs/figure_checks.txt` (all PASS; see that file for values).
Key figures are 12.6 cm wide and 4.6 cm high; bar plots use
`bar shift=0pt`; the only legend (word-budget lines) sits inside the
plotting area where it hides no data.

| Figure (slide) | CSV | Check |
|---|---|---|
| Denominator bars | fig_denominator.csv | bars 205 + 35 = 240, one bar per category |
| Claim-budget intervals | fig_claim_interval.csv | written endpoints match outputs/briefing-*.txt CI; spoken row 1.4 (0.9, 1.9) |
| Word-budget lines | fig_word_budget.csv | 650 words = 5.00 min at 130 wpm; 750 = 5.00 min at 150 wpm |
| Suggested timing budget | fig_timing_budget.csv | six segment bars sum to 300 s |
| Finding scatter | fig_briefing_scatter.csv | 205 points match complete cases in shipped cohort |
