# Topic 1.6 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract at the start of the session first, then the
improved prompt below. Never paste real student records into the prompt.

## Weak prompt (do not use)

> Analyse my quiz data and tell me the average and standard deviation.

It names no file, no variables, no missing-value rule, no divisor for the
standard deviation and no checks, so the tool must guess — and its guess
cannot be checked. It may silently treat blanks as zeros or report a
population standard deviation when you wanted a sample one.

## Improved prompt (use this)

> I am a non-statistics major learning to verify spreadsheet summaries, and
> I am analysing synthetic teaching data only. The file
> `data/w01_quiz_synthetic.csv` has 20 rows and 3 columns: `id` (integer,
> 1–20), `quiz_score` (numeric, marks, with a blank cell meaning missing —
> there are exactly 2 blanks, there is no −99 or other missing-value code,
> and a blank must never be turned into 0) and `study_hours` (numeric,
> hours, complete for all 20 rows). My question is: do the Excel checks
> COUNT, COUNTA, COUNTBLANK, AVERAGE, MEDIAN, MIN, MAX, STDEV.S, STDEV.P
> and the pivot-table band means reproduce when the same file is analysed
> in R and Python? Please write runnable base R code and Python code
> (pandas and numpy) using the relative path above that: (1) prints the
> number of rows and the COUNT / COUNTA / COUNTBLANK equivalents first,
> distinguishing blank cells from text and from numbers; (2) computes SUM,
> AVERAGE, MEDIAN, MIN and MAX; (3) computes STDEV.S (divisor n−1) and
> STDEV.P (divisor n), stating the divisor and every default you rely on;
> (4) forms 10-mark bands [30,40), …, [80,90), prints the count and mean
> in each band as a pivot table would, and compares the count-weighted
> grand mean with the unweighted average of the band means; and (5)
> repeats the mean, median and STDEV.S for the first five rows as a
> hand-check. Check the assumptions explicitly: how blanks and text are
> handled, the even-n median, sample versus population standard deviation,
> and the quantile convention if you report quartiles. There is
> no randomness, so no seed is needed; say so. Present computed
> results, interpretation and assumptions in separate sections, with no
> causal language. Follow the five-clause prompt contract pasted above.

Shipped code and verbatim outputs: `code/excel_checks.R`,
`code/excel_checks.py`, `outputs/excel_checks_r.txt`,
`outputs/excel_checks_python.txt`. Excel cross-check formulas (scores in
`B2:B21`): `=COUNT(B2:B21)`, `=COUNTA(B2:B21)`, `=COUNTBLANK(B2:B21)`,
`=SUM(B2:B21)`, `=AVERAGE(B2:B21)`, `=MEDIAN(B2:B21)`, `=MIN(B2:B21)`,
`=MAX(B2:B21)`, `=STDEV.S(B2:B21)`, `=STDEV.P(B2:B21)`, and the helper
`=IF(B2="","",FLOOR(B2,10))` for pivot bands.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it
   means and give me corrected code, showing exactly what changed." The
   output changes from a guess to an explained fix that you can re-run.
2. Explain the defaults: "Explain each line of this code and every default
   argument — especially `sd()` in R, `std()` in pandas and `ddof` in
   numpy — and say which Excel function each one matches." This is how the
   STDEV.S versus STDEV.P difference surfaces before it bites.
3. Check assumptions: "What could make these summaries misleading — blanks,
   text in numeric cells, the low score of 33, or the choice of divisor?
   What else should I report?" A good answer names the two blanks and the
   divisor rather than defending a single number.
4. Publication plot, cross-language: "Produce a publication-quality dot
   plot of `quiz_score` with the mean and median marked, in both R and
   Python, so I can cross-check the two figures." The dot plot in this
   topic is that figure, redrawn in TikZ from the same numbers.
5. Cross-check in Excel: "Give me the Excel formulas that reproduce each
   number in your output, cell range by cell range, so I can verify them
   in my workbook." Agreement across Excel, R and Python is the check.

## Prompt card (fill in the blanks and reuse)

> I am a [role] analysing [synthetic / approved open] data. The file
> [path] has [n] rows and [k] columns: [var1] is [type, unit, missing
> rule — blank or code, stated exactly] and [var2] is [type, unit]. My
> question is [question], and the method is [method]. Please write base R
> and Python (pandas, numpy) code that prints the row count and the
> missing count first, distinguishes blank from text from numbers, states
> every divisor and default (especially for standard deviations), and
> repeats one small hand-checkable subset. Check the assumptions
> explicitly. [There is no randomness, so no seed is needed / set seed
> …]. Separate results, interpretation and assumptions; no causal
> language. Follow the five-clause prompt contract.
