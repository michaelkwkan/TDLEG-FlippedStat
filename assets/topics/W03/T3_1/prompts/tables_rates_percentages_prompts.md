# Topic 3.1 — Prompts (Prompt → Code → Result)

Synthetic teaching data (plus reconstructed aggregate IMS loans counts) only.
Use your CUHK Copilot account. Paste the five-clause prompt contract
(Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What percentage applied individually? Analyse my data.

It names no file, no variable and no denominator, so the tool must guess
whether the share is of all loans, of renters or of individual applicants —
and its guess cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major analysing teaching data about categorical
> summaries. Files: `survey_synthetic.csv (scoped: T3_1/survey_synthetic.csv)` (60 rows; `student_id` integer,
> `faculty` categorical, `year_group` categorical, `satisfaction_high`
> yes/no; missing coded as blank or "missing");
> `loans_reconstructed_counts.csv` (6 rows of counts; `application_type`,
> `homeownership` categorical, `count` integer); `rates_synthetic.csv`
> (`district`, `cases` count, `residents` count); `changes_synthetic.csv`
> (`group`, `before_pct`, `after_pct` in percent). Questions: (1) frequency
> and relative-frequency table for `faculty`, denominator all 60 students;
> (2) cross-tabulation of application type by homeownership with margins;
> (3) row percentages (denominator: each row total) *and* column percentages
> (denominator: each column total), each labelled, plus
> P(rent | individual) and P(individual | rent) with denominators named in
> words; (4) rates per 1,000 residents for districts A and B and the pooled
> rate; (5) percentage-point versus relative change for each group. Write R
> code (base R) and Python code (pandas) that print row counts and missing
> counts first, check that row and column percentages sum to 100, and state
> every default that chooses a denominator. No randomness, so no seed is
> needed; say so. Separate results, interpretation and assumptions; no
> causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Name the denominator: "For the rent-individual cell, print both
   conditional percentages with the denominator in words." Output gains the
   labelled lines "3496 / 8505 = 41.1 % of individual applicants" and
   "3496 / 3858 = 90.6 % of renters".
2. Add checks: "Print the row and column sums of each percentage panel."
   Output gains "check row % sums: 100 99.9" (99.9 is rounding) and
   "check column % sums: 100 100 100".
3. Explain the defaults: "Explain what `margin` in R and `normalize` in
   pandas each do, and what happens if I omit them." Surfaces the
   joint-proportion (R) and raw-count (pandas) defaults.

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; [var1] is [type, categories, missing code] and [var2] is [type]. My
> questions are [frequency / relative frequency with denominator ... /
> cross-tabulation / row percentages (denominator: each row total) / column
> percentages (denominator: each column total) / rate per 1,000 at risk /
> percentage-point versus relative change]. Please write R (base R) and
> Python (pandas) code that prints n and missing counts first, labels every
> denominator in words, checks that percentage panels sum to 100, and states
> what `margin` / `normalize` defaults would do if omitted. No randomness,
> so no seed is needed. Separate results, interpretation and assumptions; no
> causal language. Follow the five-clause prompt contract.
