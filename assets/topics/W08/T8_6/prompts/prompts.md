# Topic 8.6 prompts: one-way ANOVA, assumptions, Tukey follow-up

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
(This file is the prompt source; students copy prompts from the slides.)

## Five-clause prompt contract (verbatim, Topic 1.4; revisited in Topic 1.9)

> 1. Use only the attached file. Before any analysis, report the rows and
>    columns you read and the missing values in each column.
> 2. Show the code or formula for every number. If you did not execute code,
>    say so.
> 3. Separate computed results, interpretation and assumptions.
> 4. Do not use causal language unless the design assigned the treatment. Do
>    not introduce thresholds, sources or figures that are not in the file or
>    this prompt.
> 5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

> Do ANOVA on my data and tell me which groups are significantly different.

It names no file, variables, missing-value rule, method (classic or
Welch), assumption checks or multiplicity adjustment.

## Improved prompt 1: ANOVA and assumption checks

> I am a non-statistics major analysing synthetic teaching data in
> Copilot (CUHK account); use only this synthetic file. The file
> quiz_formats_synthetic.csv has 24 rows and 3 columns: student_id
> (integer), format (category A, B or C, 8 students each) and score
> (numeric, quiz marks out of 100, no missing-value codes; a blank
> would mean missing). My question is: do the three revision formats
> have equal population mean scores? Please write R code (base R) and
> Python code (pandas, scipy, statsmodels) that first prints the rows,
> missing cells and group sizes, then runs the classic pooled-variance
> one-way ANOVA F test and Welch's ANOVA (unequal variances), naming
> each method. Also check the assumptions: Shapiro-Wilk test on the
> residuals, Brown-Forsythe Levene test (median-centred) and Bartlett
> test for equal variances, and state that independence can only be
> checked from the design. There is no randomness, so no seed is
> needed; say so. Give computed results, interpretation and
> assumptions in separate sections, with no causal language unless
> random assignment is stated. Follow the five-clause prompt contract
> pasted above.

Shipped code: `code/anova.R`, `code/anova.py`. Verbatim outputs:
`outputs/anova-R.txt`, `outputs/anova-python.txt` (R 4.3.3; Python
3.12.3, scipy 1.11.4, statsmodels 0.15.0 in a scratch venv).

## Improved prompt 2: Tukey follow-up

> I am a non-statistics major analysing synthetic teaching data in
> Copilot (CUHK account); use only this synthetic file. The file
> quiz_formats_synthetic.csv has 24 rows: student_id (integer),
> format (category A, B or C, 8 students each) and score (numeric,
> quiz marks, no missing-value codes). The classic one-way ANOVA
> rejected equal means (F = 6.63 on 2 and 21 df, p = 0.0059). My
> question is: which pairs of formats differ, controlling the
> familywise error rate at 5 percent? Please write R code (base R)
> and Python code (pandas, scipy, statsmodels) that first prints the
> rows and missing cells, then computes Tukey HSD simultaneous 95
> percent intervals for all three pairs and, for comparison,
> Bonferroni-adjusted pooled t-tests and the unadjusted pooled
> t-tests, naming each method and stating the sign convention of
> each difference. There is no randomness, so no seed is needed; say
> so. Give computed results, interpretation and assumptions in
> separate sections, with no causal language. Follow the five-clause
> prompt contract pasted above.

Shipped code: `code/tukey.R`, `code/tukey.py`. Verbatim outputs:
`outputs/tukey-R.txt`, `outputs/tukey-python.txt`.

## Follow-up prompts

> Follow-up 1 (assumptions): "The Shapiro-Wilk p-value for the
> residuals is 0.042. Does that overturn the ANOVA conclusion?
> Rerun with Welch's ANOVA and tell me what changes and what does
> not."
> Follow-up 2 (method choice): "Now replace Tukey HSD with
> Bonferroni-adjusted pooled t-tests, then with unadjusted pooled
> t-tests. Show all three adjusted p-values side by side and explain
> why they differ."
> Follow-up 3 (debug): "Here is the error message I got: [paste it].
> Explain what it means, show the corrected code, and state whether
> any number changed. Also confirm the factor level order, so B-A
> really means B minus A."

## Method-transfer exercise prompt (canteen queues)

Modify improved prompt 1 for `canteen_queue_synthetic.csv (scoped: T8_6/canteen_queue_synthetic.csv)` (30 rows;
outlet North/Middle/South with n = 12/12/6; wait_min numeric minutes,
no missing codes): name Welch's ANOVA as primary because group sizes
and variances are unequal, keep the classic test as a sensitivity
check, and replace pooled Tukey intervals with Bonferroni-adjusted
Welch t-tests. Shipped code: `code/transfer.R`, `code/transfer.py`;
verbatim outputs: `outputs/transfer-R.txt`, `outputs/transfer-python.txt`.
Answer in the self-study build only.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [synthetic/approved open]
> data in Copilot (CUHK account); use only this file. The file
> [file] has [n] rows; [group] is a category with levels [levels,
> sizes] and [response] is numeric in [units], with missing codes
> [codes/none]. My question is: do the group population means
> differ, and if so which pairs differ? Please write R code (base R)
> and Python code (pandas, scipy, statsmodels) that first prints
> rows, missing cells and group sizes, then runs [classic pooled
> one-way ANOVA / Welch ANOVA] and [Tukey HSD / Bonferroni-adjusted
> Welch t-tests], naming every method and default. Check residuals
> (Shapiro-Wilk), equal variances (Brown-Forsythe Levene, Bartlett)
> and state that independence comes from the design. There is no
> randomness, so no seed is needed; say so. Separate results,
> interpretation and assumptions; no causal language unless the
> design supports it. Follow the five-clause prompt contract.
