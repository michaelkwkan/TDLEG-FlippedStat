# Topic 7.5 prompts (Copilot, CUHK account; synthetic data only)

Five-clause prompt contract (Spec v3.5 §3.3): include it, or point to
Topic 1.9, in every prompt below.

## 1. Commute estimators and their simulation (commute_synthetic.csv (scoped: T7_5/commute_synthetic.csv))
I am a non-statistics major using Copilot on my CUHK account, with
synthetic data only. `commute_synthetic.csv (scoped: T7_5/commute_synthetic.csv)` has 25 rows; `student_id`
is an integer ID and `commute_min` is a numeric one-way commute time in
minutes; a blank cell is the only missing code, and there are none.
Question: estimate the population mean mu and compare the rules Xbar,
the median, shrinkage 0.8*Xbar+8, s2 with divisor n-1 and s2 with
divisor n (estimating sigma^2). Please write R code (base R) and Python
code (numpy, pandas) that first print rows, missing cells and n, state
every divisor argument explicitly, then simulate from
Normal(mu=42, sigma=12) with n=25, B=20000 repetitions and seed 7505
(randomness is used, so the seed matters), reporting simulated bias,
variance and MSE as averages over the B repetitions beside the exact
theory. Check the iid/normal assumptions of the simulation model. Give
results, interpretation and assumptions separately, with no causal
language, and do not call any estimator "best" without naming the
criterion and the mu range. [Five-clause contract applies.]

Weak version: "Simulate point estimators and tell me which is best."
Improved: the prompt above (data dictionary, formulas, model, seed,
named divisors, exact theory, separate interpretation).

Follow-ups: (a) paste the exact error message and ask for a fix with an
explanation; (b) "Repeat with a right-skewed population with the same
mu and sigma; which rankings survive?"; (c) "Write the same analysis in
the other language, with every divisor explicit, so I can cross-check."

Shipped code: code/commute_estimators.R/.py, code/simulate_estimators.R/.py
(actually run: R 4.3.3, Python 3.12.3, numpy 1.26.4, pandas 2.1.4).
Verbatim outputs: outputs/commute-R.txt, outputs/commute-python.txt,
outputs/simulate-R.txt, outputs/simulate-python.txt.

## 2. Method transfer (transfer_synthetic.csv (scoped: T7_5/transfer_synthetic.csv))
Modify prompt 1 for `transfer_synthetic.csv (scoped: T7_5/transfer_synthetic.csv)` (16 rows, `queue_min` in
minutes, no missing codes), shrinkage 0.75*Xbar+2.5 toward a prior guess
of 10 minutes, teaching model sigma=4; run both languages, explain the
R/NumPy divisor-default difference, price exact MSE at mu=11 and mu=16,
and finish with a one-sentence C.R.O.S.S. audit. Answer in the
self-study build (Exercises III).

## Prompt card (Topic 7.5)
I am a non-statistics major analysing [synthetic/open] data in [file],
with [n] rows; [variable] is [type/unit], missing codes are
[codes/none]. My question is to estimate [parameter] and compare the
rules [each estimator as a formula, divisors stated]. Please write R
code (base R) and Python code (numpy, pandas) that first print rows,
missing cells and n, state every divisor/default explicitly, set seed
[value] if anything is simulated (otherwise state that no seed is
needed), report simulated bias, variance and MSE beside exact theory,
and check [assumptions]. Give results, interpretation and assumptions
separately, with no causal language unless the design supports it, and
do not call any estimator "best" without the criterion and the
parameter range. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
