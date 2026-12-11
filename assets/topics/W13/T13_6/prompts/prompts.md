# Topic 13.6 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Analyse the confidence file and tell me if the students are
overconfident and why.
```

## Improved prompt

```text
I am a student checking my submitted hallucination quiz in the
debrief. Use Copilot with my CUHK account and only the two
attached synthetic teaching files. File 1 is
cohort_bins_synthetic.csv with 5 rows, one row per confidence
bin. Columns: bin_centre (numeric stated confidence as a
proportion), n (integer responses in the bin) and correct
(integer correct verdicts in the bin). File 2 is
student_verdicts_synthetic.csv with 10 rows, one row per quiz
item. Columns: item (integer 1 to 10), confidence (numeric
proportion from 0.50 to 1.00) and correct (1 if the verdict was
correct, 0 if not). There are no missing values in either file;
please confirm that when you read them. Question: what are the
cohort accuracy, mean confidence, calibration gap and Brier
score, using each bin centre as the confidence of every
response in that bin, and what are the same summaries for the
one student? Also report the top-bin fraction correct with its
Wald binomial standard error, named as such. Please write R
code (base R only) and Python code (pandas and numpy) that
first prints the row counts, the total responses and the
missing values in each column, then computes the summaries
above. For the student confidences, also report the standard
deviation with its denominator stated and the median with its
quantile method stated, and name each tool default. There is
no randomness, so no seed is needed. Check the assumptions
you can check from the files, including that correct never
exceeds n, and state what you cannot check, including the
bin-centre approximation. Report computed results,
interpretation and assumptions in separate sections. Do not
claim why any student was confident or not: these files record
verdicts, not causes.
```

## Five-clause contract (verbatim, Topic 1.4; revisited in Topic 1.9)

```text
1. Use only the attached file. Before any analysis, report the rows and
columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute
code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment.
Do not introduce thresholds, sources or figures that are not in the file
or this prompt.
5. End with three checks a human should perform before trusting this
output.
```

## Follow-up prompts

```text
1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the row
counts, total responses and missing values again.
2. Explain each line of this code, naming every default
argument, especially the standard-deviation denominator and
the quantile method for the median.
3. Plot the calibration points, one point per bin with the bin
size labelled, against the perfect-calibration diagonal. State
the bin-centre convention on the plot itself.
4. Write the same analysis in the other language (R if you used
Python, Python if you used R) so I can cross-check every
number, and list any default that makes the two outputs differ.
5. Rewrite your interpretation so it reports the gap with the
bin sizes, names the Wald standard error for the top bin, and
makes no claim about why students were confident.
```

## Item-drafting prompt (post-submission only)

```text
Draft 10 claims for a hallucination quiz: exactly 3 sound and
7 flawed, one flawed item per target failure H1, H2, H4, H5
and H6, with repeats allowed. For each claim, give a proposed
verdict, the failure code if flawed, and a one-line
justification. Use synthetic data only, and use a deliberately
non-real venue for any fabricated citation. Do not cite real
sources, and do not reveal the mix to students.
```

## Transfer prompt

```text
I am a student checking a new synthetic cohort in the debrief.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is
transfer_bins_synthetic.csv with 5 rows, one row per
confidence bin. Columns: bin_centre (numeric stated
confidence as a proportion), n (integer responses in the bin)
and correct (integer correct verdicts in the bin). There are
no missing values; please confirm that when you read the file.
Question: what are the accuracy, mean confidence, calibration
gap and Brier score, using each bin centre as the confidence
of every response in that bin, and what is the top-bin
fraction correct with its Wald binomial standard error, named
as such? Please write R code (base R only) and Python code
(pandas and numpy) that first prints the row count, the total
responses and the missing values in each column, then computes
the summaries above. There is no randomness, so no seed is
needed. Check that correct never exceeds n, and state the
bin-centre approximation as an assumption. Report computed
results, interpretation and assumptions in separate sections.
Do not claim why any student was confident or not: this file
records verdicts, not causes.
```

## Prompt card

```text
PROMPT CARD: checking calibration after submission (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or
approved open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [unit]; columns
[names, types, units]; missing-value code [code] means
[meaning], never data; or state: no missing values.
Question and method: [accuracy, mean confidence, gap and
Brier score], with [bin-centre convention or row-level
confidences stated]; name every interval or standard-error
method, for example Wald binomial standard error.
Code: R ([packages]) and Python ([packages]); print row
counts, totals and missing counts first; state every default
(sd denominator, quantile method).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot
be checked, including any binning approximation. Separate
results, interpretation and assumptions.
Scope: no causal language about why people were confident;
report bin sizes beside every bin percentage.
Then append the five-clause contract, word for word.
```
