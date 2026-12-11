# Topic 6.3 prompts: Poisson counts and rare events

Use Copilot with your CUHK account. Synthetic or approved open data only.
Paste the five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) before the improved prompt.

## Weak prompt (do not use)

> Are the clinic calls Poisson? What is the chance of 6 or more? Analyse my data.

It names no file, no variable, no missing-value code, no window and no tail
definition, so the tool must guess — and the commonest guess to get wrong is
whether P(X >= 6) subtracts P(X <= 5) or P(X <= 6).

## Improved prompt

> I am a non-statistics major analysing synthetic teaching data about clinic
> switchboard calls. The file `clinic_hourly_synthetic.csv` has 63 rows and 2
> columns: `hour_id` (integer) and `calls` (count of calls in one hour,
> integer, -99 = missing). My questions: is a Poisson model defensible for
> these hourly counts, what is lambda-hat, and under Poisson(lambda-hat) what
> are P(X=0), P(X<=2), P(X>=6), the half-hour P(X=0) with lambda rescaled for
> the shorter window, and the 95% quantile? Write R code (base R:
> dpois/ppois/qpois) and Python code (pandas, numpy, scipy.stats.poisson)
> that: (1) prints rows, missing count and valid n first; (2) reports mean,
> variance and variance/mean, and the Fisher dispersion statistic
> (n-1)s^2/mean with its chi-square-approximation upper-tail p-value, naming
> the method; (3) computes the probabilities above, stating exactly which
> endpoint each cumulative function includes. There is no randomness in this
> calculation, so no seed is needed; say so. Check the constant-rate,
> independence and overdispersion assumptions and say what the code cannot
> check. Separate results, interpretation and assumptions; no causal
> language. Follow the five-clause prompt contract pasted above.

Shipped code: `code/poisson_clinic.R`, `code/poisson_clinic.py`
(AI-generated code, checked by running; R 4.3.3, Python 3.12.3).
Verbatim outputs: `outputs/poisson_clinic_r.txt`,
`outputs/poisson_clinic_python.txt`.

## Follow-up prompts

- Debugging: "Here is the error message I got: [paste it]. Explain what it
  means and give me corrected code, showing what changed." Watch for a mean
  dragged down by -99 codes, or a variance that differs between R and Python
  because of `ddof`.
- Explain the endpoints: "Explain each line, and for every cumulative or
  survival function state exactly which counts are included. Which line
  computes P(X>=6), and what would change if the argument were 6 instead of
  5?"
- Check assumptions: "What would constant rate and independence look like in
  these data, and what can this file not tell you about them? What changes if
  the hours include both rush hours and quiet hours?"
- Plot it: "Draw observed hours against Poisson(lambda-hat) expected hours,
  in both R and Python so I can cross-check."
- Cross-check by hand: "Recompute lambda-hat from the counts, and recompute
  P(X>=6) from the probability mass function by summing P(X=0) to P(X=5) and
  subtracting from 1. Do they match the code output to four decimals?"

## Method-transfer exercise

Modify the improved prompt for `data/transfer_printer_synthetic.csv`
(printer jams per day, 40 days, no missing-value code), run the generated
code in both R and Python, report n, mean, variance, variance/mean,
P(X=0) and P(X>=3) under Poisson(lambda-hat), name one default or endpoint
difference between the languages, and finish with a one-sentence C.R.O.S.S.
audit. (Answer in the self-study build.)

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context]. The file [file] has [N]
> rows; [count variable] is a count per [window: hour/day/area] with
> [missing code] meaning missing. My questions are: is a Poisson model
> defensible, what is lambda-hat per [window], and what are P(X=[k]),
> P(X<=[k]) and P(X>=[k]), with lambda rescaled if the window changes?
> Please write R (base R: dpois/ppois/qpois) and Python (pandas, numpy,
> scipy.stats.poisson) code that prints rows, missing count and valid n
> first, then mean, variance, variance/mean and the named Fisher dispersion
> test (chi-square approximation), and states exactly which endpoint each
> cumulative/survival function includes. If the task involves randomness,
> set seed [seed]; otherwise state that no seed is needed. Check constant
> rate, independence and overdispersion, and say what the code cannot check.
> Separate results, interpretation and assumptions; no causal language.
> Follow the five-clause prompt contract.
