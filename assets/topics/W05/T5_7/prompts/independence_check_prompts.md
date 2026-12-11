# Topic 5.7 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
The prompts below are reproduced copy-ready on the slides and in the
deck's Copy-ready prompts appendix; this file is the source only.

## Weak prompt (do not use)

> Are route and early arrival independent? Analyse my data.

It names no file, no variables, no denominators and no method, so the tool
must guess which rates to compare — and may compare raw counts, swap the
conditioning event, or add a causal claim.

## Improved prompt (use this)

> I am a non-statistics major checking independence in synthetic
> teaching data about a morning commute. The file
> hk_commute_synthetic.csv has 2 rows and 3 columns: route
> (categorical: MTR, other), early (count arriving before 9
> a.m.) and late (count not arriving before 9 a.m.); there are
> no missing values and no missing-value code. Let A be
> travelling by MTR and B be arriving early. My question is: do
> the proportions in this table satisfy the product rule for
> independence? Please write R code (base R) and Python code
> (pandas, numpy) that: (1) prints the number of rows and the
> missing count first; (2) prints the table, row totals, column
> totals and grand total; (3) computes the early-arrival rate in
> each row with its denominator, the joint proportion P(A and
> B), the product P(A)P(B), and the expected count in every cell
> under independence (row total x column total / grand total).
> Do not run a chi-squared test; this is a descriptive check of
> the table. There is no randomness, so no seed is needed; say
> so. Present computed results, interpretation and assumptions
> in separate sections, with no causal language: do not claim
> that the MTR causes, or does not affect, early arrival. Follow
> the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it].
   Explain what it means and give me corrected code, showing
   what changed."
2. Explain the code: "Explain each line of this code, and tell
   me what every default argument does - especially row/column
   orientation in R matrices and axis in pandas. What would
   chisq.test in R and chi2_contingency in scipy do by default
   about Yates' correction if I later asked for a test?"
3. Check assumptions: "Check the assumptions: what would I
   need before claiming independence in a population, rather
   than in this table? What else should I report?"
4. Cross-check: "Produce a bar chart of the early-arrival rate
   in each row, with the overall rate marked, in both R and
   Python so I can cross-check."

## Prompt card (fill in the blanks)

> I am a non-statistics major checking independence in
> [context]. The file [file] has [n] rows; [row variable] is
> [type, levels] and [column variable / counts] are [type, unit,
> missing code]. Let A be [event] and B be [event]. My question
> is: do the proportions in this table satisfy the product rule?
> Please write R (base R) and Python (pandas, numpy) code that
> prints n and missing counts first, then the table,
> row/column/grand totals, the rate of B in each row with
> denominators, the joint proportion, the product of the
> separate proportions, and expected counts under independence.
> No test unless I ask for one by name. Separate results,
> interpretation and assumptions; no causal language. Follow the
> five-clause prompt contract.
