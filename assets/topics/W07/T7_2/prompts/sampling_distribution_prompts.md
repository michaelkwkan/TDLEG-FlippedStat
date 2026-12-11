# Topic 7.2 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Simulate some sample means and tell me the standard error. Analyse my data.

It names no file, no variable, no population and no seed, so the tool must
guess and its guess cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data about student
> commutes. The file `commute_sample_synthetic.csv` has 60 rows and 3 columns:
> `student_id` (integer), `commute_min` (numeric, minutes, with -99 meaning
> missing) and `transport_mode` (categorical: MTR, bus, minibus, walk). My
> questions are: what are the sample mean and the estimated standard error of
> the mean in this file, and does a simulation agree with the theory
> SE(xbar) = sigma/sqrt(n)? Please write R code (base R) and Python code
> (pandas, numpy) that: (1) prints the number of rows and the missing count
> first; (2) computes xbar, s and estimated SE = s/sqrt(n) from the valid
> rows; (3) simulates B = 10,000 samples of size n = 25 from a gamma
> population with mu = 45 and sigma = 20 minutes, using seed 7202 because the
> simulation is random, and reports the mean and standard deviation of the
> 10,000 sample means beside the theory values 45 and 20/sqrt(25);
> (4) tabulates SE = 20/sqrt(n) at n = 25, 100, 400 and SE(phat) at
> p = 0.16, n = 800; and (5) states the assumptions it is making, especially
> random sampling and independence. Present computed results, interpretation
> and assumptions in separate sections, with no causal language. Follow the
> five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "The standard deviation of my sample means came out near 20,
   not 4. Here is my code: [paste it]. Explain what went wrong and give me
   corrected code, showing what changed."
2. "Explain each line of this code, and tell me what every default argument
   does — especially `ddof` in Python and the n-1 in R's `sd()`."
3. "What design assumptions does estimated SE = s/sqrt(n) need here, and what
   would clustering do to the true standard error?"
4. "Recompute the standard error in Excel as
   `=STDEV.S(range)/SQRT(COUNT(range))` and compare it with R and Python."

## Method-transfer exercise

Modify the improved prompt for `library_wait_synthetic.csv` (48 rows;
`seat_search_min` numeric, minutes, -99 = missing). Run both languages;
report rows, missing count, valid n, xbar, s and estimated SE; project the
standard error at four times the valid n; explain one default or assumption
difference; finish with a one-sentence C.R.O.S.S. audit. (Answer in the
self-study build.)

## Prompt card (fill in the blanks)

> I am a [role] analysing [context]. The file [file] (synthetic data) has [n]
> rows; [var] is [type, unit, missing code]. My questions are [xbar and
> estimated SE = s/sqrt(n) in this file / does simulation match
> sigma/sqrt(n)?]. Please write R (base R) and Python (pandas, numpy) code
> that prints rows and missing counts first, computes xbar, s (state the n-1
> convention) and the estimated standard error, simulates B = [repeats]
> samples of size n = [size] from [population, mu, sigma] with seed [seed]
> because the simulation is random, reports the mean and standard deviation
> of the sample means beside the theory values, and states its design
> assumptions. Separate results, interpretation and assumptions; no causal
> language unless the design supports it. Follow the five-clause prompt
> contract.
