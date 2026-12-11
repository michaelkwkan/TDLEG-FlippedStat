# Topic 9.1 prompts (source only; students copy from the slides)

## Five-clause contract

```text
1. Use only the attached file. Before any analysis, report the rows
   and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not
   execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the
   treatment. Do not introduce thresholds, sources or figures
   that are not in the file or this prompt.
5. End with three checks a human should perform before trusting
   this output.
```

## Task prompt

```text
The attached file trial_synthetic.csv has one row per participant:
participant_id, arm (A/B/C, 40 per arm, independent groups),
improvement (numerical score) and responder (0/1); no missing-value
codes. Recommend a test for (i) mean improvement across the three
arms and (ii) responder proportion across the three arms. Justify
each choice from the design and outcome type, state assumptions,
handle the three pairwise comparisons, report effect sizes with
confidence intervals, and show runnable code. State whether you
executed it. Paste the five-clause contract before this prompt.
```

## Improved prompt: recommend and run (9.1.1)

```text
I am a non-statistics major analysing a synthetic three-arm trial. The
file trial_synthetic.csv has 120 rows, one per participant, and
variables participant_id, arm (A/B/C, 40 each, independent groups),
improvement (numerical score) and responder (0/1); no missing codes.
Questions: do mean improvement and responder proportion differ by arm?
Write R code (base R) and Python code (pandas, scipy) that print rows,
missing cells and n per arm first, run one-way ANOVA and a Welch ANOVA
sensitivity check, Welch pairwise t-tests with Holm adjustment, Pearson
chi-square on the 3x2 responder table and unpooled Wald risk differences
with 95% intervals, and check shape and variance assumptions. Name every
method and default. Separate results, interpretation and assumptions; no
causal claim beyond this synthetic randomised design. No randomness, so
no seed is needed. The five-clause prompt contract applies; paste it
first.
```

## Improved prompt: validate (9.1.2)

```text
I am validating an AI analysis of a synthetic three-arm trial. The
file trial_synthetic.csv has 120 rows: participant_id, arm (A/B/C,
40 each, independent groups), improvement (score), responder (0/1);
no missing codes. The AI claimed paired t-tests show B and C both
beat control. Write R code (base R) and Python code (pandas, scipy)
that independently check rows, unique ids, missing cells and n per
arm, recompute the ANOVA F and chi-square statistic from the group
summaries and counts, apply Holm adjustment within each family of
three pairwise tests and within one family of six, and state why a
paired test does or does not fit this design. Name every method
and default. Separate results, interpretation and assumptions; no
real-world efficacy claim. No randomness, so no seed is needed.
The five-clause prompt contract applies; paste it first.
```

## Weak prompt (do not use)

```text
Analyse my trial data and tell me which treatment works best.
Give me the p-values.
```

## Follow-up prompts

```text
Debugging: Here is the error message I got: [paste it]. Explain
what it means, give corrected code showing what changed, rerun
it, and show rows and missing counts again.

Defaults: Which defaults did your code use for the t-tests, the
chi-square test and the standard deviations in R and in Python?
Rerun with the other choice and show how each p-value changes.

Assumptions: Check independence, shape, variances, expected
counts and missing data. Which checks can the summaries alone
not perform, and what would you need to perform them?

Cross-check: Write the same analysis in the other language,
with Welch tests and Holm adjustment in both, and compare every
number line by line.
```

## Prompt card

```text
I am a non-statistics major analysing [synthetic/approved open]
data in [file] with [n] rows; [group] has [k] independent groups
of [sizes], [outcome 1] is [type/unit], [outcome 2] is [type],
and missing codes are [codes/none]. My question is [question].
Write R code (base R) and Python code (pandas, scipy) that print
rows, missing cells and group sizes first, choose tests from the
design and outcome types, state assumptions and check them,
adjust for [family] comparisons with [Holm], report effect sizes
with named interval methods, and name every default. Separate
results, interpretation and assumptions; no causal language
unless the design supports it. Set a seed only if randomness is
used. Paste the five-clause contract first.
```

