# E1.16 prompts (source only; students copy from the slides)

## weak_prompt

```text
Here are some classroom scores. Write my memo and
tell me if the programme works.
```

## improved_prompt

```text
You are my statistics checking assistant in Copilot
(CUHK account). Use only the two attached synthetic
files; do not add any other data or sources.
File 1: classrooms_synthetic.csv, 4 rows, one row
per classroom. Columns: classroom (text label),
arm (programme or control), class_mean (marks),
n_students (count). No missing-value codes.
File 2: gain_summary_synthetic.csv (scoped: E1_16/gain_summary_synthetic.csv), 1 row. Columns:
starters, completers, mean_gain and sd_gain in
marks out of 10, and max_marks. No missing codes.
Question: audit the claim "the programme clearly
works, roll it out" and check the post-check gain.
Method: analyse class means, because classrooms
were assigned. Report a pooled two-sample t test
and a Welch two-sample t test on the 2 versus 2
class means, an exact randomisation test over all
assignments, and a one-sample t interval for the
mean gain from the summary row. Also recompute
the five item checks I list after this prompt.
Write runnable code in R (base R only) and in
Python (pandas, numpy, scipy), naming every
package. Print row counts and missing counts
first. There is no randomness, so no seed is
needed; say so. State each default you rely on,
including the t test variance option and the
standard deviation denominator. Check the unit
of assignment before interpreting anything.
Report computed results, interpretation and
assumptions in separate sections. Use no causal
verb beyond what classroom assignment supports,
and make no rollout recommendation. Draft the
five memo lines (Measured, Missing, Comparison,
Supported, Not supported) from the file only.
Then append and follow the five-clause contract
from Topic 1.9, pasted after this prompt.
```

## five_clause_contract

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

## followup_prompts

```text
Follow-up 1 (debug the unit): Your output used 40
pupils as independent. Redo every test using the
4 class means only, and show what changed and why.
Follow-up 2 (explain a default): State whether
your t test pooled the variances or used Welch,
what your software does by default, and rerun it
the other way so I can compare the two answers.
Follow-up 3 (assumptions and scope): List what
the pooled t test assumes with only 2 class means
per arm, what the exact randomisation test does
not assume, and rewrite the Supported line so it
stays inside these synthetic classrooms.
```

## transfer_prompt

```text
You are my statistics checking assistant in Copilot
(CUHK account). Use only the attached synthetic
file transfer_classrooms_synthetic.csv; do not add
any other data or sources. The file has 6 rows,
one row per classroom. Columns: classroom (text
label), arm (programme or control), class_mean
(marks), n_students (count). No missing codes.
Question: audit a claim that this programme works.
Method: analyse class means, because classrooms
were assigned. Report a pooled two-sample t test
and a Welch two-sample t test on the 3 versus 3
class means, and an exact randomisation test over
all assignments of 3 classrooms to programme.
Write runnable code in R (base R only) and in
Python (pandas, numpy, scipy), naming every
package. Print row counts and missing counts
first. There is no randomness, so no seed is
needed; say so. State each default you rely on,
including the t test variance option and the
standard deviation denominator, and explain any
place where the R and Python defaults differ.
Report computed results, interpretation and
assumptions in separate sections. Use no causal
verb beyond what classroom assignment supports,
and make no rollout recommendation.
Then append and follow the five-clause contract
from Topic 1.9, pasted after this prompt.
```

## prompt_card

```text
Prompt card: audit a clustered claim, check a gain
1. Name the file, rows, columns, units and any
missing-value codes; synthetic or approved data
only, in Copilot with your CUHK account.
2. State the assignment unit and analyse at that
unit; ask for pooled and Welch t tests plus an
exact randomisation test when assignments are few.
3. Ask for runnable R and Python code with named
packages, counts and missing values printed
first, and every default declared.
4. No randomness means no seed is needed; if
anything is simulated, demand a stated seed.
5. Separate results, interpretation, assumptions.
No causal verb beyond the design; no rollout.
6. Append the five-clause contract from Topic 1.4
and finish with a one-sentence C.R.O.S.S. audit.
```
