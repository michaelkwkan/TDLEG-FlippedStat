# Topic 6.2 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> What is the chance 5 students attend? Analyse my data.

It states neither n nor p, does not say whether "5" means exactly, at most
or at least five, and names no file or missing-value code, so the tool must
guess — and its guess cannot be checked.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data about
> attendance at an optional tutorial. The file
> `tutorial_attendance_synthetic.csv` has 12 rows and 2 columns:
> `student_id` (integer) and `attended` (integer indicator: 1 = attended,
> 0 = did not attend, -9 = missing; unit: students). Assume the model
> X ~ Bin(12, 0.4), where p = 0.4 is an assumed value, not estimated from
> the file. My questions are: what are P(X=5), P(X<=3), P(X>=5), the 90th
> percentile, and the mean, variance and standard deviation? Please write
> R code (base R: dbinom, pbinom, qbinom) and Python code
> (scipy.stats.binom) that: (1) prints the number of rows and the missing
> count first; (2) computes each quantity, naming which function gives a
> single probability and which gives a cumulative probability; (3) checks
> the binomial assumptions — fixed n, two outcomes, independence, constant
> p — and states which of these cannot be verified from the file. There is
> no randomness, so no seed is needed; say so. Present computed results,
> interpretation and assumptions in separate sections, with no causal
> language, and do not report the variance as the standard deviation.
> Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing what changed."
2. "Explain each line, and tell me what every default argument does —
   especially whether the cumulative probability includes its endpoint, and
   why the survival function takes 4 rather than 5."
3. "The students are friends who may decide together whether to attend.
   Which binomial condition does that threaten, and what would happen to
   the spread?"
4. "Recompute P(X=5) by hand from the probability mass function and compare
   it with the function output."

## Method-transfer exercise (answer in self-study build)

Modify the improved prompt for 15 library study-room bookings, each used
independently with assumed probability 0.6 (X ~ Bin(15, 0.6)): ask for
P(X>=12), the mean and the standard deviation in R and Python, explain one
default/assumption difference, and finish with a one-sentence C.R.O.S.S.
audit. Expected: P(X>=12) ≈ 0.0905 via `1 - pbinom(11, 15, 0.6)` /
`binom.sf(11, 15, 0.6)`; mean 9; SD ≈ 1.897.

## Prompt card (fill in the blanks)

> I am a non-statistics major analysing [context] data [synthetic]. The
> file [file] has [n] rows; [indicator] is [1 = success, 0 = failure,
> missing code, unit]. Assume X ~ Bin([n], [p]) with p [assumed / estimated
> — say which]. My questions are P(X=[k]), P(X<=[k]), P(X>=[k]), the [q]th
> percentile, and the mean, variance and standard deviation. Please write R
> (base R: dbinom, pbinom, qbinom) and Python (scipy.stats.binom) code that
> prints rows and missing counts first, names single versus cumulative
> functions, and checks fixed n, two outcomes, independence and constant p,
> stating what the file cannot verify. No randomness, so no seed is needed.
> Separate results, interpretation and assumptions; no causal language;
> never report the variance as the standard deviation. Follow the
> five-clause prompt contract.
