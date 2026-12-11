# Topic 1.9 prompts — Prompt contract, C.R.O.S.S. and the log

Use in Copilot Chat with your CUHK account. Synthetic or approved open
data only; never upload personal or confidential data.

## Weak prompt (do not use)

> What is the average score? Analyse my data and tell me if the class is
> doing well.

It names no file, no variable, no missing-value rule and no method, and
"doing well" invites an invented threshold and a causal story.

## Improved prompt, in full

Paste the five-clause contract first, word for word:

> 1. Use only the attached file. Before any analysis, report the rows and
>    columns you read and the missing values in each column.
> 2. Show the code or formula for every number. If you did not execute
>    code, say so.
> 3. Separate computed results, interpretation and assumptions.
> 4. Do not use causal language unless the design assigned the treatment.
>    Do not introduce thresholds, sources or figures that are not in the
>    file or this prompt.
> 5. End with three checks a human should perform before trusting this
>    output.

Then the specific request:

> I am a first-year student learning to audit AI output. The attached file
> `w01_quiz_synthetic.csv` is synthetic teaching data with 20 rows and
> 3 columns: `id` (integer), `quiz_score` (numeric, marks, blank means
> missing) and `study_hours` (numeric, hours, no missing values expected).
> My question is: what is a typical recorded score, how spread out are the
> recorded scores, and how many recorded scores are below 60 (a threshold
> I am supplying)? Please write R code (base R) and Python code (pandas
> and numpy) that: (1) prints the number of rows, columns and missing
> values in each column first; (2) computes the valid n, sum, mean, median
> and standard deviation of the recorded scores, stating the standard
> deviation denominator; (3) counts recorded scores below 60; (4) also
> shows, clearly labelled as wrong, the mean obtained by treating blanks
> as zero; and (5) checks skewness by comparing mean and median and states
> how missing values were handled. There is no randomness, so no seed is
> needed; say so. Present computed results, interpretation and assumptions
> in separate sections, with no causal language.

## Follow-up prompts

1. Debugging: "Here is the error / unexpected `NA` (or `nan`) I got:
   [paste it]. Explain which default caused it, and give corrected code
   showing exactly what changed."
2. Explain the code: "Explain each line, and tell me what every default
   argument does — especially `na.rm` in R and `skipna` / `ddof` in
   Python. Which numbers would change if I changed each default?"
3. Check assumptions and cross-check: "What are you assuming about the
   two blank scores? Suggest a dot plot of the recorded scores with mean
   and median marked, in both R and Python, so I can cross-check, and say
   what the plot would show if blanks had been treated as zero."

## Prompt card (final slide)

> [Five-clause contract, pasted word for word.] I am [role/context]. The
> attached file [file] is synthetic / approved open data with [n] rows and
> [k] columns: [variable] ([type, unit, missing code]), …. My question is
> [question]; the threshold [value, if any] is supplied by me. Please write
> R code ([packages]) and Python code ([packages]) that prints rows,
> columns and missing counts first, then computes [statistics, method],
> states every denominator and default, sets seed [value] if anything is
> random (or says no seed is needed), and checks [assumptions]. Separate
> computed results, interpretation and assumptions; no causal language
> unless the design assigned the treatment.

Ship the prompt, the code files, the verbatim outputs and the data
together: that bundle, with the log entry, is what makes the number
quotable.

## Consolidation note (v1.4.1)

The contract above is quoted exactly and is unchanged. In Topic 1.9 the
contract and C.R.O.S.S. are consolidated from Topic 1.4, "AI tools at CUHK",
and the H1-H6 codes are consolidated from Topic 1.5, "How a language model
produces a number". Code an output by the six-question decision rule in the
deck, allowing multiple codes only for distinct errors: blanks as zeros is
H1, an invented threshold, benchmark or reference is H5, and a claim larger
than its evidence is H4.
