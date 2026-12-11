# Topic 1.5 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the lab first, then the
improved prompt below it.

## Five-clause prompt contract (paste verbatim, Spec. v3.5 §3.3)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
   code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
   Do not introduce thresholds, sources or figures that are not in the
   file or this prompt.
5. End with three checks a human should perform before trusting this
   output.

## Weak prompt (do not use)

> What is the mean quiz score? Analyse my data and tell me if studying
> helps.

It names no file, no variable, no missing-value code and no method, and
"helps" invites a causal claim. The tool must guess — and its guess
cannot be checked. A fluent answer to this prompt is generated text,
not evidence that anything was calculated.

## Improved prompt (use this)

> I am a non-statistics major analysing synthetic teaching data. The
> file `data/quiz_synthetic.csv (scoped: T1_5/quiz_synthetic.csv)` has 20 rows and 3 columns: `id`
> (integer), `quiz_score` (numeric, marks out of 100, blank means
> missing) and `study_hours` (numeric, hours). My questions are: how
> many scores are missing, what are the mean, median and standard
> deviation of `quiz_score`, and is `quiz_score` associated with
> `study_hours` (association only, no causal claim)? I also want to see
> how a sample mean varies from run to run. Please write R code (base
> R) and Python code (pandas, numpy, scipy) that: (1) prints the number
> of rows and the missing count first; (2) computes the valid n, sum,
> mean, median, standard deviation (state the denominator), 10%
> trimmed mean, first and third quartiles (state the quantile method)
> and the correlation; (3) bootstrap-resamples the recorded scores
> with replacement, resample size equal to the valid n, 1000
> repetitions, with seed 2026 set in each language, and prints the
> mean and standard deviation of the resample means, their 2.5% and
> 97.5% percentiles, and the first 8 resample means; (4) checks and
> states its assumptions and defaults: how missing values are handled,
> which standard-deviation denominator is used, and which quantile
> definition is used. Present computed results, interpretation and
> assumptions in separate sections, with no causal language. Follow the
> five-clause prompt contract pasted above.

The deterministic summaries need no seed, because nothing in them is
random; the seed belongs only to the bootstrap resampling.

Shipped code checked by running: `code/quiz_recompute.R` and
`code/quiz_recompute.py`. Verbatim outputs:
`outputs/quiz_recompute_r.txt` and `outputs/quiz_recompute_python.txt`.
Run both from the topic folder so the relative `data/` path resolves.

## Follow-up prompts

- **Debug an error:** "Here is the error message I got: [paste it].
  Explain what it means and give me corrected code, showing exactly
  what changed." What changes: a guess becomes an explained fix that
  you can re-run and compare line by line.
- **Explain the code and its defaults:** "Explain each line of this
  code, and tell me what every default argument does — especially
  `na.rm` and `trim` in R, and `ddof` in numpy versus pandas." What
  changes: hidden defaults (for example `numpy.std` dividing by n
  unless `ddof=1`) become explicit choices you can defend.
- **Check assumptions / suggest an alternative:** "Is the mean a fair
  summary of these scores? What else should I report, and what would
  change if the two blanks were not missing at random?" What changes:
  the reply must discuss the median, the spread and the missing-data
  assumption instead of defending one number.
- **Publication-quality plot:** "Produce a dot plot of `quiz_score`
  with the mean and median marked, in both R and Python so I can
  cross-check, and save the plotting code." What changes: the figure
  becomes reproducible code, not a pasted image of unknown origin.
- **Cross-language check:** "Run the same calculation in the other
  language and list any numbers that differ, with the reason for each
  difference." What changes: deterministic summaries should agree
  exactly; bootstrap values will differ because the R and Python
  random streams differ even at the same seed value — that difference
  is expected, and agreement on the deterministic numbers is a check,
  not a proof.

## Prompt card (fill in the blanks and reuse)

> I am a non-statistics major analysing [context, synthetic or approved
> open data only]. The file [file] has [n] rows; [var1] is [type, unit,
> missing code] and [var2] is [type, unit]. My question is [summary /
> association / run-to-run variation]. Please write R (base R) and
> Python (pandas, numpy, scipy) code that prints the row count and
> missing counts first, then computes [statistics, stating
> denominators and quantile method], sets seed [seed] before any
> resampling with [repetitions] repetitions, and states its
> assumptions and defaults. Separate computed results, interpretation
> and assumptions; no causal language. Follow the five-clause prompt
> contract pasted above.

Ship the prompt, the code files, the verbatim outputs and the data
together: that bundle is what makes the analysis reproducible.
