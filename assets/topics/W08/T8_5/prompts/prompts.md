# Topic 8.5 prompts (Copilot, CUHK account; synthetic data only)

Source copy of the copy-ready plain-text prompts shown on the slides
(including the "Copy-ready prompts" appendix). Keep in sync with
content.tex; students copy from the slides.

## 1. Goodness of fit (formats_synthetic.csv)
I am a non-statistics major analysing a synthetic survey. The file
formats_synthetic.csv has 4 rows (one per revision format A-D) and
variables format (category) and count (number of students, total n=200, no
missing-value codes). Question: are the four formats equally popular?
Please write R code (base R) and Python code (pandas, scipy) that first
print the number of rows, missing cells and total n, then run a chi-square
goodness-of-fit test against equal probabilities, print expected counts
and Pearson and adjusted residuals, and check the expected-count
condition. Give computed results, interpretation and assumptions in
separate sections, with no causal language. Name every method and default
you use. There is no randomness, so no seed is needed. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Are the formats equally popular? Give me the p-value."
Improved: the prompt above (data dictionary, method, code, checks,
separate interpretation, named defaults).

Follow-ups: (a) "Explain each line of this code." (b) "The expected
counts are all 50; what would change if one format had expected count
3?" (c) "Write the same analysis in Python so I can cross-check."

## 2. Independence (study_mode_synthetic.csv, transport_synthetic.csv (scoped: T8_5/transport_synthetic.csv))
I am a non-statistics major analysing synthetic data. The file
study_mode_synthetic.csv has 3 rows (Online, In-person, Hybrid) and
variables mode (category), pass and fail (counts, 100 students per row,
n=300, no missing codes). Question: is pass/fail associated with study
mode? Please write R code (base R) and Python code (pandas, scipy) that
print rows, missing cells and total n first, run Pearson's chi-square test
of independence, print expected counts and adjusted residuals, report
Cramer's V from the uncorrected X-squared statistic, and check expected
counts. State whether Yates' correction was applied and why. Separate
results, interpretation and assumptions; no causal language, because
students chose their mode. There is no randomness, so no seed is needed.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies. Then repeat for the
2x2 file transport_synthetic.csv (scoped: T8_5/transport_synthetic.csv) (Rainy/Dry by MTR/Bus, n=200), showing
Yates' correction on and off.

Weak version: "Is there a relationship between mode and passing?"
Follow-ups: (a) paste an error message and ask for a fix with an
explanation; (b) "Check the assumptions and suggest an alternative test
if they fail."; (c) "Produce a publication-quality plot of row
percentages with expected rates marked."

## 3. Fisher exact (pilot_trial_synthetic.csv)
I am a non-statistics major analysing a synthetic pilot trial. The file
pilot_trial_synthetic.csv has 2 rows (Treatment, Control) and variables
group, success and failure (counts 8/2 versus 3/7, n=20, no missing
codes); two expected counts are below 5. Question: is success associated
with group? Please write R code (base R fisher.test) and Python code
(scipy fisher_exact, statsmodels Table2x2) that print rows, missing cells
and total n first, give the two-sided Fisher exact p-value with its
definition, the odds ratio with an exact conditional confidence interval
in R and a Wald confidence interval in Python (labelled as such), and
Pearson's chi-square test with Yates' correction on and off for
comparison. Separate results, interpretation and assumptions; no causal
claim beyond the pilot design. There is no randomness, so no seed is
needed. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Is the treatment significant?"
Follow-ups: (a) "Why do the Wald and exact intervals disagree about 1?"
(b) "Explain each line." (c) "What sample size would make the interval
half as wide on the log scale? Show the calculation, labelled as
planning arithmetic, not a result."

## Prompt card (Topic 8.5)
I am a non-statistics major analysing [synthetic/open] data in [file],
with [n] rows; [var1] is [type/unit], [var2] is [type/unit], and missing
codes are [codes/none]. My question is [question]. Please write R code
(base R) and Python code (pandas, scipy[, statsmodels]) to run
[goodness-of-fit / independence / Fisher exact] that first prints
rows, missing cells and total n, sets a seed only if simulation is
used (otherwise states that no seed is needed), prints expected
counts and residuals, states Yates' correction on or off and the
exact-test definition, and reports [risk difference / odds ratio /
Cramer's V] with a named interval method. Give results,
interpretation and assumptions separately, with no causal language
unless the design supports it. The five-clause prompt contract
(Topic 1.9) applies.
