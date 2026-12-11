# Topic 6.1 - Prompts (Prompt -> Code -> Result)

Source only: students copy the prompts from the slides (main Part B
frames and the Copy-ready prompts appendix), not from this file.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The plain-text listings on the slides are prompts/weak_prompt.txt,
prompts/improved_prompt.txt, prompts/followup_prompts.txt and
prompts/prompt_card.txt, reproduced verbatim below.

## Weak prompt (do not use)

What is the expected value? Analyse my distribution.

It names no file, no variable, no missing-value code and no method, so
the tool must guess, and its guess cannot be checked. Worse, it invites
the unweighted average of the possible values.

## Improved prompt (use this)

I am a non-statistics major analysing synthetic teaching data
about discrete random variables. The file
discrete_distributions_synthetic.csv has 14 rows and 4 columns:
distribution (categorical name), value (numeric possible value
x, with -99 meaning missing), probability (numeric p(x), with
-99 meaning missing) and unit (requests, minutes or HKD). Its
four distributions are requests_per_hour (0 to 4),
journey_extra_minutes (0, 2, 5, 10), insurance_payout_hkd
(0, 1000, 10000) and all_or_nothing_requests (0, 4).
My question is: for each distribution, is the pmf valid, and
what are E(X), Var(X) and SD(X) with units? Also compute
P(requests >= 3), P(1 < requests <= 3),
P(extra minutes >= 5), and E, Var and SD of the profit
50 + 20X for requests.
Please write R code (base R) and Python code (pandas, numpy)
that: (1) prints the number of rows and the missing-code count
first; (2) checks p(x) >= 0 and sum p(x) = 1 for every
distribution before computing anything; (3) computes
E(X) = sum x p(x) and Var(X) = sum x^2 p(x) - E(X)^2 by
weighting with p(x), never by averaging the values unweighted
and never with a sample variance function.
There is no randomness, so no seed is needed; say so. Present
computed results, interpretation and assumptions in separate
sections, with no causal language. Follow the five-clause
prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
Explain what it means and give me corrected code, showing
what changed."
2. Explain the code: "Explain each line of this code, and tell
me what every default argument does, especially why a sample
variance must not be used on the possible values here, and why
a weighted-mean helper would silently rescale an invalid pmf."
3. Check assumptions and cross-check: "Does each pmf sum to 1,
are the endpoints of P(1 < X <= 3) handled correctly, and is
the standard deviation the number reported in the original
units? Suggest a pmf bar chart with E(X) marked, in both R
and Python so I can cross-check."

## Prompt card (fill in the blanks)

I am a non-statistics major analysing [context]. The file
[file] has [n] rows; distribution is [name], value is
[possible value x, unit, missing code], probability is
[p(x), missing code] and unit is [unit]. My question is
[valid pmf? E(X), Var(X), SD(X), tail and interval
probabilities, transformed variable aX + b]. Please write R
(base R) and Python (pandas, numpy) code that prints rows and
missing-code counts first, checks p(x) >= 0 and sum p(x) = 1,
then computes E(X) = sum x p(x) and
Var(X) = sum x^2 p(x) - E(X)^2 by weighting with p(x), never
an unweighted average and never a sample variance. There is
no randomness, so no seed is needed. Separate results,
interpretation and assumptions; no causal language. Follow
the five-clause prompt contract.
