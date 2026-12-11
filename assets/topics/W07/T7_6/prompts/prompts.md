# Topic 7.6 prompts (synthetic data only, Copilot CUHK account)

## Weak prompt
Find the confidence interval for this sleep data and tell me what it means.

## Improved prompt
I am a non-statistics major analysing synthetic sleep data. The file
`data/sleep_synthetic.csv (scoped: T7_6/sleep_synthetic.csv)` has n=28 rows and one variable, `sleep_hours`
(numeric, hours, no missing-value codes). Question: what is a 95%
confidence interval for the mean, and does the procedure really cover at
95%? Please write R code (base R) and Python code (pandas, scipy, numpy)
that first print n, missing count, mean, SD, min and max, then compute a
two-sided one-sample t interval (sigma unknown, df=27; do not use a z
interval or 1.96), also print the wrong z interval for comparison, and run
a coverage simulation (B=10,000, n=28, mu=6.4, sigma=1.0, seed 7628 —
randomness is used, so a seed is needed). Name every method and default.
Give results, interpretation and assumptions separately, with no causal
language and no "95% probability the mean is in the interval" or "95% of
students" wording. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
Use only synthetic or approved open data in Copilot on the CUHK account.

## Follow-ups
- Debugging: Here is the error message [paste it]. Explain the cause and fix only that line, then rerun and show n again.
- Assumptions: Check independence and approximate normality; if they fail, suggest an alternative and rerun, showing n again.
- Cross-check: Write the same analysis in the other language, with df=27 and ddof=1 in both, so I can compare number by number.

## Method-transfer prompt (answer in self-study build)
Same structure with file `data/transfer_wait_synthetic.csv`, n=24,
`wait_minutes` in minutes, df=23, two-sided t interval, counts first,
separate results/interpretation/assumptions, forbidden probability
wording; no randomness in the interval itself, so no seed is needed
unless a coverage simulation is added.

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file],
with [n] rows; [variable] is [type/unit], missing codes are [codes/none].
My question is [interval for a mean / proportion / difference, and does
it cover?]. Please write R code (base R) and Python code (pandas, scipy)
that first print n, missing count and summaries, then compute a
[two-sided t / Wald / Wilson / exact] 95% interval with the method,
degrees of freedom and every default named (state df and ddof
explicitly), check the assumptions, and, if coverage is claimed, verify
it by exact calculation or a seeded simulation (seed only if randomness
is used). Give results, interpretation and assumptions separately, with
no causal language and no "95% probability the parameter is in the
interval" wording. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
