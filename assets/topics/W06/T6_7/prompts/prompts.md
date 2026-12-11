# Topic 6.7 prompts (Copilot, CUHK account; synthetic parameters only)

Five-clause prompt contract (Topic 1.4; revisited in Topic 1.9): include it, or point to Topic 1.9,
in every prompt below. Data files: `data/lab_parameters_synthetic.csv`
(1 row: scenario, n_items=1000, p_event=0.001, threshold=4,
replications_B=100000, seed=6707; no missing codes) and
`data/simulated_summary_synthetic.csv` (1 row: seed, replications_B,
hits=1851, phat, mc_se, mean_events; no missing codes).

## 1. Writing the seeded simulation (6.7.1)
I am a non-statistics major running a simulation lab on synthetic
parameters. The file `lab_parameters_synthetic.csv` has 1 row and
variables `scenario` (label), `n_items` (=1000 items per batch),
`p_event` (=0.001 per item), `threshold` (=4 events),
`replications_B` (=100000 batches) and `seed` (=6707); there are no
missing-value codes. Question: estimate P(X>=4) for
X ~ Binomial(1000, 0.001) by simulation. Please write R code (base R) and
Python code (numpy, pandas) that first print the rows, missing cells and
parameters, set the seed before simulating, draw one replication per
batch, and print the hits, phat, the Monte Carlo standard error
sqrt(phat(1-phat)/B), the mean events per batch and an approximate 95%
interval. Check and state the assumptions (independence, constant p).
Give results, interpretation and assumptions separately, with no causal
language and no invented threshold. State whether you executed the code.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Simulate the rare-event risk and tell me if it is safe."
Improved: the prompt above (files, variables, units, seed, B, checks,
separate interpretation, no invented threshold).

Follow-ups: (a) paste the exact error message and ask for a fix with an
explanation; (b) "What changes if items within a batch are positively
dependent? Which line encodes independence?"; (c) "Write the same
simulation in the other language with the same seed and B, and explain
why the hits differ."

## 2. Comparing with the exact answer (6.7.2)
I am a non-statistics major checking a synthetic simulation. The file
`lab_parameters_synthetic.csv` has 1 row (n=1000 items, p=0.001 per item,
threshold 4, B=100000, seed 6707, no missing codes) and
`simulated_summary_synthetic.csv` has 1 row (seed, replications_B,
hits=1851, phat, mc_se, mean_events; no missing codes). Question: how
well does phat agree with the exact P(X>=4)? Please write R code (base R)
and Python code (pandas, scipy) that first print rows and missing cells
for both files, then compute the exact binomial tail, the
Poisson(lambda=np) approximation and its error, the discrepancy in Monte
Carlo standard error units, and the B needed for 5% and 2% relative
standard error. There is no randomness in this comparison, so no seed is
needed. Give results, interpretation and assumptions separately, keep
approximation error and Monte Carlo error distinct, and use no causal
language. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.

Weak version: "Is my simulation close enough to theory?"
Follow-ups: (a) "Explain why sf(k-1) / pbinom(k-1, lower.tail=FALSE)
encodes >=k"; (b) "How large must B be for 1% relative SE?"; (c) "Repeat
the comparison for the R run's 1906 hits and judge it in SE units."

## Prompt card (Topic 6.7)
I am a non-statistics major analysing [synthetic/open] parameters in
[file], with [1] row; [n_items] is [items per batch], [p_event] is
[probability per item], [threshold] is [event count], missing codes are
[codes/none]. My question is [estimate P(X>=k) by simulation / compare
with the exact value]. Please write R code (base R) and Python code
(numpy, pandas[, scipy]) that first prints rows, missing cells and
parameters, sets seed [seed] and B [replications] before simulating (or,
for an exact comparison with no randomness, states that no seed is
needed), prints hits, phat, Monte Carlo SE and the exact tail, and
states the tail convention (>=k through k-1). Give results,
interpretation and assumptions separately, keep approximation and Monte
Carlo error distinct, with no causal language and no invented threshold
unless the design supports it. The five-clause prompt contract (Topic
1.9) applies.
