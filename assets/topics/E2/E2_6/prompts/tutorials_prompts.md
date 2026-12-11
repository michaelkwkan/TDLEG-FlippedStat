# Topic E2.6 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.4); synthetic or approved open data only.

## Weak prompt (do not use)

Which tutorial programme is better? Analyse this data and tell me which one to expand.

## Improved prompt (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset comparing two tutorial programmes. The file 'tutorials_synthetic.csv' (scoped: E2_6/tutorials_synthetic.csv) has 480 rows and 4 columns: 'student_id' (1 to 480), 'programme' (A or B, 240 students each), 'prior_band' (high or low, measured before the programme started) and 'passed' (1 for pass, 0 for fail); there are no missing-value codes. Students chose their programme, so it was not randomised. My question is: which programme is associated with higher pass rates once prior band is taken into account, and does the pooled answer agree?

Please write R code (base R) and Python code (pandas, statsmodels) that: (1) prints rows, programme-by-band counts and missing cells first; (2) prints pass counts and rates pooled and within each band; (3) prints the crude odds ratio (A versus B), stratum odds ratios, and Mantel-Haenszel common odds ratio with 95 percent Robins-Breslow-Greenland interval; (4) prints the Cochran-Mantel-Haenszel test with and without continuity correction, naming each program's default, plus a Breslow-Day homogeneity check; (5) fixes row and column order explicitly (A versus B, pass before fail). There is no randomness, so no seed is needed. Present results, interpretation and assumptions separately. State whether crude and adjusted conclusions agree; if not, explain using group composition. No causal language: programme was not randomised. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my error message: [paste it]. Explain it, give corrected code showing what changed, and check whether row or column order flipped the odds ratio to its reciprocal.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R correct in mantelhaen.test and the ordering that xtabs and crosstab choose.'
3. 'Check assumptions: stratum odds ratios are 2.25 and 1.71 and one cell has only 4 students. Is one common odds ratio defensible, and what else should I report?'
4. 'Produce a bar chart of pass rates by programme within each band and pooled, in both R and Python so I can cross-check, and mark the group sizes.'
5. 'Rewrite the interpretation in one sceptical-reader sentence: programme not randomised, prior band measured first, interval not just point estimate.'

## Method-transfer prompt (bus routes; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset comparing two bus routes. The file 'transfer_bus_synthetic.csv' has 400 rows and 4 columns: 'trip_id' (1 to 400), 'route' (X or Y, 200 trips each), 'period' (peak or offpeak) and 'on_time' (1 for on time, 0 for late); there are no missing-value codes. Trips were observed, not randomised. My question is: which route is associated with higher on-time rates once period is taken into account, and does the pooled answer agree?

Please write R code (base R) and Python code (pandas, statsmodels) that: (1) prints the number of rows, the route-by-period counts and missing cells first; (2) prints on-time counts and rates pooled and within each period; (3) prints the crude odds ratio (X versus Y), the two stratum odds ratios, and the Mantel-Haenszel common odds ratio with a 95 percent Robins-Breslow-Greenland confidence interval, naming one default that differs between R and Python; (4) prints the Cochran-Mantel-Haenszel test with and without the continuity correction. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not use causal language. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset comparing [group 1] with [group 2]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([level 1] or [level 2], [n] each), '[stratum]' ([levels], measured before [group] could act) and '[outcome]' (1 for [event], 0 otherwise); missing codes are [codes/none]. [How groups were formed; randomised or not.] My question is: which group is associated with higher [outcome] rates once [stratum] is taken into account, and does the pooled answer agree?

Please write R code (base R) and Python code (pandas, statsmodels) that: (1) prints the number of rows, the group-by-stratum counts and missing cells first; (2) prints event counts and rates pooled and within each stratum; (3) prints the crude odds ratio ([group 1] versus [group 2]), the stratum odds ratios, and the Mantel-Haenszel common odds ratio with a 95 percent Robins-Breslow-Greenland confidence interval; (4) prints the Cochran-Mantel-Haenszel test with and without the continuity correction, naming which is each program's default, and a homogeneity check; (5) fixes the row and column order explicitly. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. State whether the crude and adjusted conclusions agree, and if not, explain using group composition. Use causal language only if the design licenses it. Follow the five-clause prompt contract pasted above.
