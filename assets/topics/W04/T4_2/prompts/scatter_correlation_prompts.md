# Topic 4.2 - Prompts: Scatter and Correlation (4.2.1-4.2.4)

Source copy only: students copy every prompt complete from the slides (body and Copy-ready prompts appendix). Synthetic teaching data only; Copilot on the CUHK account, after the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9).

## Weak prompt (do not use)

> Plot study hours against score and tell me the correlation and whether studying works.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. File study_hours_synthetic.csv (scoped: T4_2/study_hours_synthetic.csv) has 45 rows and 3 columns: group (categorical: A, B, C tutorial group), study_hours (numeric, self-reported hours per week) and score (numeric, test score in marks); there are no missing values and no missing-value codes. My question is: do students who report more study hours tend to score higher, how strong and what shape is the association, and does it differ by tutorial group? Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the missing count for each variable and the group sizes first; (2) reports the means, standard deviations (stating the denominator) and quartiles (stating the quantile convention) of both variables; (3) computes the Pearson correlation pooled and within each group and the Spearman correlation pooled, naming the function and method used; (4) counts the points in the four quadrants split at the two means; (5) recomputes the pooled correlation without the two extreme points (1.2 hours, 43 marks) and (7.2 hours, 85 marks), reporting both values; and (6) checks two constructed cases, the parabola y = 25 - (x-5)^2 at x = 0, 0.5, ..., 10 and y = x^2 at x = 1, ..., 10, reporting Pearson and Spearman for each. Also describe the scatterplot by direction, form, strength and unusual points before quoting any correlation. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language, because the hours were self-reported and not assigned. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed." A subtler bug needs no error message: correlating a sorted score column against unsorted hours silently pairs the wrong students and changes every within-group correlation, so we check that each row stays intact.
2. Explain the code: "Explain each line of this code, and tell me what every default does - especially which correlation method cor() and .corr() use by default, which denominator the standard deviation uses, and which quantile convention the quartiles use."
3. Check assumptions: "Is Pearson's r a fair summary here? What would Spearman's rho, the subgroup correlations and the scatterplot add, and what may I still not claim?" A good answer reports direction, form, strength and unusual points, and refuses causal language.
4. Cross-check: "Produce the scatterplot coloured by tutorial group in both R and Python so I can cross-check, and explain any difference between the two plots." The subgroup figure earlier in this topic is that plot, redrawn in TikZ from the same data.

## Prompt card (fill in the blanks and reuse)

> I am analysing [synthetic / approved open] data. File [name] has [n] rows: [x variable] (numeric, [units]) and [y variable] (numeric, [units]), plus [group variable, if any]; missing values are coded [code / none]. My question is: [association question, no causal verb unless the design supports it]. Write R code ([packages]) and Python code ([packages]) that: (1) prints n, missing counts and group sizes first; (2) describes the scatterplot by direction, form, strength and unusual points before any number; (3) reports means, standard deviations (denominator stated) and quartiles (convention stated); (4) computes Pearson r pooled and within groups and Spearman rho, naming function and method; (5) recomputes r without [named unusual points], reporting both values. State the seed, or say there is no randomness so no seed is needed. Separate results, interpretation and assumptions; no causal language unless the design supports it. Follow the five-clause prompt contract pasted above.
