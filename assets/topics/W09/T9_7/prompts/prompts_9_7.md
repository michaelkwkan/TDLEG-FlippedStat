# Topic 9.7 prompts (synthetic data only, Copilot CUHK account)

Source copy of the copy-ready plain-text prompt and prompt card shown on
the slides (including the "Copy-ready prompts" appendix). Keep in sync
with content.tex; students copy from the slides.

## Weak prompt
Is there a relationship?

## Improved prompt
I am a non-statistics major analysing synthetic teaching data only. The
file is heat_demand_synthetic.csv with n=10 rows; temp_c is numeric
temperature in degrees C and demand_index is a numeric index; there are no
missing-value codes. Question: how strong is the linear and the monotone
association? Please write R code (base R) and Python code (pandas, scipy,
matplotlib) that first prints n and missing counts and plots the data
(there is no randomness, so no seed is needed), checks linearity and
outliers, then computes Pearson's r and Spearman's rho with tests. Report
computed results, interpretation and assumptions in separate sections,
with no causal language. I paste the five-clause prompt contract from
Topic 1.9 with this prompt.

## Follow-ups
- Debugging: Here is the error message [paste it]. Explain the cause and fix only that line, then rerun and show n again.
- Explain each line of this code, naming every default argument.
- Check linearity, outliers and restricted range; suggest an alternative coefficient if the assumptions fail, with reasons.
- Write the same analysis in Python so I can cross-check the R output number by number.

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file] with
[n] rows; [var1] is [type, unit], [var2] is [type, unit], and missing
codes are [codes]. Please write R code (base R) and Python code (pandas,
scipy) that prints n and missing counts first, plots the data, states
whether a seed is needed (only if randomness is used), checks linearity,
outliers, ties and restricted range, then computes Pearson's r and
Spearman's rho with tests and intervals, naming every default. Separate
results, interpretation and assumptions; no causal language. [Paste the
five-clause contract.]
