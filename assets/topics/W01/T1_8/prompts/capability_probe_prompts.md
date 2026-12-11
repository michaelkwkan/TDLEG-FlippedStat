# Topic 1.8 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Ground truth (Excel, known in advance): 20 rows, 2 missing, 18 used,
sum 1083, mean 60.17, median 61.0, sample SD 10.46, histogram counts
1, 1, 6, 7, 2, 1. The blanks-as-zero fingerprints are mean 54.15, median 59.0 and sample
SD 21.0 (denominator n-1; population SD would be 20.47). The five-clause
contract is copy-ready in the deck appendix; no separate handout is needed.

## Weak prompt (do not use)

> Analyse the quiz scores and tell me the average.

It names no file structure, no missing-value rule and no method, so the
tool must guess — and its guess cannot be checked. An illustrative reply
of that kind reports "mean 54.15", counting the two blanks as zeros.

## Improved prompt (use this)

> I am a non-statistics major running a capability probe on synthetic
> teaching data. The file `w01_quiz_synthetic.csv` has 20 rows and
> 3 columns: `id` (integer), `quiz_score` (numeric, marks, blank meaning
> not recorded — a blank is not zero) and `study_hours` (numeric, hours,
> no blanks). My question is: what are the rows read, missing scores,
> scores used, mean, median and sample SD of `quiz_score`, and its
> histogram with left-closed bins [30,40), [40,50), [50,60), [60,70),
> [70,80), [80,90)? Please write R code (base R) and Python code
> (pandas, numpy) that: (1) prints rows, columns and the missing count
> first; (2) computes those summaries, excluding blanks; (3) checks that
> the histogram total equals the scores used and compares mean with
> median. There is no randomness, so no seed is needed; say so. Present
> results, interpretation and assumptions in separate sections, make no
> causal claim about `study_hours`, state whether you executed the code,
> and follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed." (An R mean
   of `NA` usually means `na.rm = TRUE` was forgotten.)
2. "Explain each line of this code, and tell me what every default does —
   especially `na.rm` in R, `ddof` in Python, and which side of each
   histogram bin is closed."
3. "The two blanks mean 'not recorded'. Confirm your code excludes them
   rather than counting them as zero, and tell me what would change if
   it did not."
4. "Now produce the same summaries in the other language, printing rows
   and missing counts first, so I can compare."

## Prompt card (fill in the blanks)

> I am a non-statistics major running a capability probe on synthetic
> teaching data. The file [file] has [n] rows and [k] columns: [var1] is
> [type, unit, blank/missing rule] and [var2] is [type, unit]. My question
> is: what are the rows read, missing values, values used, mean, median
> and sample SD of [var1], and its histogram with left-closed bins
> [bins]? Please write R code (base R) and Python code (pandas, numpy)
> that prints rows, columns and the missing count first, excludes blanks
> (never as zero), checks that the histogram total equals the values
> used, and compares mean with median. State the seed if anything is
> random. Separate results, interpretation and assumptions; no causal
> language; state whether you executed the code. Follow the five-clause
> prompt contract.
