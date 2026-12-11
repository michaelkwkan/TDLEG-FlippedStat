# Topic 6.8 prompts (debrief only — practice and post-check are AI-free)

## Weak prompt
"Check my Block B answers and tell me the right values."
(No inputs, no code, no event definitions: any returned number is
uncheckable, and a reversed conditional or wrong tail looks identical
to a correct answer.)

## Improved prompt (paste after the five-clause contract from Topic 1.4 (revisited in Topic 1.9))
I am a non-statistics major checking my own hand-worked answers after
the timer has stopped, using synthetic teaching inputs only. The file
`data/helpdesk_format_synthetic.csv` has 2 rows (one per format,
2000 messages in total); `format` is text (plain_text/html), `spam`,
`not_spam` and `total` are counts of messages, and there are no
missing-value codes. The remaining inputs are stated here and nowhere
else: prevalence 0.01, sensitivity 0.90, specificity 0.95;
Binomial(20, 0.3); Poisson rate 3 per hour; Normal(70, 10^2);
exponential mean 6 hours; Monte Carlo phat = 0.04 with B = 2500.
Please write R code (base R) and Python code (standard library only)
that first prints the row count, the message total and the missing
counts, then recomputes P(condition|positive), P(X=6), P(X>=6),
P(X>85) and the 90th percentile, P(T>10), the Monte Carlo standard
error, and P(spam|format) for each row, printing four decimals (five
for the standard error). There is no randomness in this recomputation,
so no seed is needed; do not rerun any simulation. State the model
assumptions behind each quantity, report computed results,
interpretation and assumptions in separate sections, use no causal
language, and do not change any input. I paste the five-clause prompt
contract from Topic 1.4 (revisited in Topic 1.9) with this prompt.

## Follow-up prompts
1. "Recompute Item 1 as natural frequencies per 10,000 people and show
   the counts." (Output change: 90/(90+495) = 0.1538 appears.)
2. "What changes if the event is P(X>6) instead of P(X>=6) for
   Poisson(3)? Show both lines of code." (Output change: 0.0335
   replaces 0.0839; the k=6 term is the difference.)
3. "Repeat Item 1 with prevalence 0.10, changing nothing else, and
   explain in one sentence why the answer moves." (Output change:
   0.6667; the base rate, not the test, moved.)

## Prompt card
After the timer only: I am checking hand-worked answers with synthetic
inputs in [file] ([rows] rows, [total] messages; [variables, types,
units]; missing codes [none/codes]) plus the printed inputs [list].
Paste the five-clause contract, then ask for R (base R) and Python
(standard library) code that prints n and missing counts first,
recomputes each stated quantity to four decimals, names every default
(cumulative vs point probability, tail direction), states assumptions
separately from results and interpretation, uses no causal language,
and reports no value it did not execute. No randomness, so no seed,
unless a simulation is rerun — then fix and report the seed and B.
Compare inputs, event, conditioning, then arithmetic; log each miss as
model, conditioning, arithmetic or scope.

## Method-transfer exercise prompt (new dataset)
Same prompt with the file replaced by the new synthetic counts
(plain text: 72 spam of 480; HTML: 88 spam of 1100), n and totals
updated, everything else unchanged; run in both languages and audit.
