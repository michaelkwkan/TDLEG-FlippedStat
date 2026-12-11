# Topic 7.1 prompts (Copilot, CUHK account; synthetic data only)

**Assessment integrity:** use these prompts only in the post-submission
debrief, never while attempting the ten pre-check items.

## Weak prompt (do not use)

"Summarise this file and tell me the standard error."

This does not say what one row represents, so the tool may treat 1,000
sample means as 1,000 students; it names no variables, units, missing-value
rule, packages or output checks, and it invites a causal or real-population
claim the synthetic file cannot support.

## Improved prompt (used in the debrief)

I am a non-statistics major checking a simulation after submitting a
pre-check. Use Copilot on my CUHK account and only the attached synthetic
file `T7_1_synthetic_sample_means.csv`. It has 1,000 rows and variables
`sample_id` (identifier), `n_per_sample` (students per sample, always 25)
and `sample_mean_min` (mean commute time in minutes); there are no
missing-value codes. Each row is the mean of 25 synthetic commute times,
not one student. Question: do the centre and spread of these 1,000 sample
means match the theoretical centre 45 minutes and standard error
4 minutes? Please write R code (base R only) and Python code (pandas and
numpy) that first print the number of rows, the missing count and the
unique values of `n_per_sample`, then print the mean, standard deviation
(stating the denominator / ddof), median and quartiles (stating the
quantile definition), and the differences from 45 and 4. State the
assumptions (rows are independent sample means from the stated synthetic
population) and check the row count and `n_per_sample` before interpreting.
There is no randomness in summarising this fixed file, so no seed is
needed. Give computed results, interpretation and assumptions in separate
sections, with no causal language and no claim about real CUHK students.
The five-clause prompt contract below applies.

## Five-clause prompt contract (Topic 1.4; revisited in Topic 1.9, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.

## Follow-up prompts

- Debug: "Here is the exact error message: [paste]. Explain what caused it,
  fix the code, and show what changed in the output."
- Explain a default: "Why do pandas `std()` and numpy `std()` differ on
  this file? Recompute both with the denominator stated explicitly."
- Assumptions / plot: "Plot a histogram of `sample_mean_min` with the
  theoretical centre 45 and standard error 4 marked, and say what shape
  would make you doubt that each row is a mean of 25."
- Cross-check: "Write the same summary in the other language so I can
  cross-check every number, and list any default that differs."

## Method-transfer prompt (exercise)

Adapt the improved prompt to `transfer_sample_means_synthetic.csv`
(800 rows; each row is the mean of 36 synthetic library-visit durations in
minutes; theoretical centre 30 minutes, standard error 2 minutes), run the
R and Python code, explain any default or assumption difference, and end
with a one-sentence C.R.O.S.S. audit.

## Prompt card

I am a non-statistics major checking [synthetic/open] data in [file], with
[rows] rows; [variable] is [type/unit], and one row represents [unit of
observation]; missing codes are [codes/none]. My question is [question,
with theoretical comparison values]. Please write R code ([packages]) and
Python code ([packages]) that first print rows, missing counts and group
sizes, then compute [summaries] stating every default (sd denominator /
ddof, quantile definition), check [assumptions], and set a seed only if
simulation is used (otherwise state that no seed is needed). Give computed
results, interpretation and assumptions separately, with no causal language
unless the design supports it and no claim beyond the rows. The five-clause
prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
