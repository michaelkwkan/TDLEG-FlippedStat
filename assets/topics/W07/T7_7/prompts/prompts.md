# Topic 7.7 prompts (Copilot, CUHK account; synthetic data only)

Five-clause prompt contract (Topic 1.4; revisited in Topic 1.9): include it, or point to it, in
every prompt below.

## 1. Mercury t interval (fish_mercury_synthetic.csv)
I am a non-statistics major analysing a laboratory sample (synthetic data).
The file `fish_mercury_synthetic.csv` has 20 rows and variables `fillet_id`
(identifier) and `mercury_ppm` (numeric, parts per million, no missing-value
codes). Question: what is a 95% one-sample t interval for the population
mean? Please write R code (base R) and Python code (pandas, scipy) that first
print rows and missing values, then n, mean, sample SD, standard error, the t
critical value and the interval, naming `conf.level` in R and the confidence
level, degrees of freedom, `loc` and `scale` in scipy. Also give the 90%
interval. Separate results, interpretation and assumptions, with no causal
language and no claim about real fish. The five-clause prompt contract
(Topic 1.9) applies. There is no randomness, so no seed is needed.

Weak version: "Give me the confidence interval."
Follow-ups: (a) paste the exact error message and ask for a fix with an
explanation; (b) "Check the skewness and the largest value; if conditions
look poor, say what you would report instead and rerun"; (c) "Write the same
analysis in Python so I can cross-check, stating ddof and the skewness
definition."

## 2. Conditions check (fish_mercury_synthetic.csv)
I am a non-statistics major analysing the same laboratory sample (synthetic
data) in `fish_mercury_synthetic.csv` (20 rows; `mercury_ppm` numeric in ppm,
no missing-value codes). Question: are the conditions for a one-sample t
interval plausible? Please write R code (base R) and Python code (pandas,
scipy) that first print rows and missing values, then the mean, median,
sample SD, range, quartiles, skewness with its exact definition, and the
largest value in SDs above the mean. State what the code cannot check
(independence). Separate results, interpretation and assumptions. The
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies. There is no randomness, so
no seed is needed.

## 3. Robustness simulation (seed 7707)
I am a non-statistics major studying when a nominal 95% one-sample t interval
keeps its coverage. Please write R code (base R) and Python code (numpy,
scipy) that simulate 20,000 samples of sizes n=10 and n=40 from N(0,1),
Exp(1) and LogNormal(0,1), using seed 7707 in each language, and print the
proportion of intervals containing the true mean in each case. State the true
means, the t critical values used, and the Monte Carlo standard error.
Separate results, interpretation and assumptions; make no claim about any
real population. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

## Method-transfer exercise (library_loan_synthetic.csv)
Modify prompt 1 for `library_loan_synthetic.csv` (18 rows, `loan_days` in
days), run both languages, explain one default/assumption difference, and
finish with a one-sentence C.R.O.S.S. audit. Answer in the self-study build.

## Prompt card (Topic 7.7)
I am a non-statistics major analysing [synthetic/open] data in [file], with
[n] rows; [variable] is numeric in [unit], missing codes are [codes/none].
My question is a [level]% one-sample t interval for the population mean.
Please write R code (base R) and Python code (pandas, scipy) that first print
rows and missing values, then n, mean, sample SD (state ddof), standard
error, critical value and interval (state conf.level in R and level, df, loc,
scale in scipy), and check conditions (median, quartiles, skewness with its
definition, largest value; state that independence cannot be checked from the
file). Set a seed only if simulation is used, otherwise state that no seed is
needed. Give results, interpretation and assumptions separately, with no
causal language unless the design supports it. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.
