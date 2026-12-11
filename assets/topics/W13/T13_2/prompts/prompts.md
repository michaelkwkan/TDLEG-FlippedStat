# Topic 13.2 prompts (source only; students copy from the slides)

## weak_prompt

Does the app boost scores? Analyse the attached file and tell me
whether we should require the app.

## improved_prompt

I am a non-statistics major auditing a claim with Copilot on my
CUHK account. Use only the attached synthetic file
app_lab_synthetic.csv. It has 80 rows; one row is one synthetic
student. Variables: student_id (identifier), app_use (yes or no,
self-selected, not assigned), prior_score (numeric, marks) and
outcome_score (numeric, marks). In outcome_score, the value -99
means "not recorded"; it is not a score and must be treated as
missing before any calculation.
Claim to audit: "Based on n = 80 students, app users scored 10
percentage points higher (p = 0.01). The app clearly boosts
scores, so requiring it would raise the class average."
Please write R code (base R only) and Python code (pandas, numpy
and scipy) that first print the rows read, the missing outcome
count in each group and the analysed n in each group, then print
each group mean and standard deviation in marks stating the
denominator or ddof, run a two-sided Welch two-sample t test
(state that Welch is used and why), print the difference in
marks and as a relative percent of the non-user mean, print the
prior-score means by group, and fit an ANCOVA of outcome_score
on app_use plus prior_score for the analysed rows. Also print
what the group means would be if -99 were wrongly treated as a
score, so I can see the size of that error.
There is no randomness in summarising this fixed file, so no
seed is needed. Give computed results, interpretation and
assumptions in separate sections. Use association verbs only,
because app use was self-selected; do not claim the app boosts
scores or that requiring it would raise the average, and make
no claim about real students. The five-clause prompt contract
below applies.

## five_clause_contract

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

## followup_prompts

Debug: "Here is the exact error message: [paste]. Explain what
caused it, fix the code, and show what changed in the output."
Explain a default: "Why do R t.test and scipy ttest_ind give
slightly different p-values on these rows? State which test each
one runs by default, then recompute both as Welch tests."
Missing code: "Show the group means with -99 treated as missing
and with -99 treated as a score, and explain which rows move
each mean and by how much."
Assumptions: "List every assumption behind the Welch test and
the ANCOVA here, say which ones the file lets us check, and say
what unmeasured difference between choosers and non-choosers
could still explain the adjusted difference."
Cross-check: "Write the same audit in the other language so I
can cross-check every number, and list any default that differs
between the two versions."

## transfer_prompt

I am a non-statistics major auditing a claim with Copilot on my
CUHK account. Use only the attached synthetic file
transfer_workshop_synthetic.csv (scoped: T13_2/transfer_workshop_synthetic.csv). It has 60 rows; one row is one
synthetic student. Variables: student_id (identifier), workshop
(yes or no, self-selected, not assigned), prior_score (numeric,
marks) and outcome_score (numeric, marks). In outcome_score,
the value -9 means "not recorded"; it is not a score and must
be treated as missing before any calculation.
Claim to audit: "Based on n = 60 students, workshop students
scored 8 percentage points higher, so the workshop clearly
raises scores and should be required."
Please write R code (base R only) and Python code (pandas, numpy
and scipy) that first print the rows read, the missing outcome
count in each group and the analysed n in each group, then print
each group mean and standard deviation in marks stating the
denominator or ddof, run a two-sided Welch two-sample t test,
print the difference in marks and as a relative percent of the
non-workshop mean, print the prior-score means by group, and
fit an ANCOVA of outcome_score on workshop plus prior_score for
the analysed rows.
There is no randomness in summarising this fixed file, so no
seed is needed. Give computed results, interpretation and
assumptions in separate sections, with association verbs only
and no claim about real students. The five-clause prompt
contract applies. End with a one-sentence C.R.O.S.S. audit of
your own output.

## prompt_card

I am a non-statistics major auditing [claim] with Copilot on my
CUHK account. Use only the attached [synthetic/open] file
[file]. It has [rows] rows; one row is one [unit]. Variables:
[group variable] ([levels]; state whether it was assigned or
self-selected), [prior/baseline variable] ([type, unit]) and
[outcome variable] ([type, unit]). Missing-value codes are
[codes and meaning, or "none"]; treat them as missing before
any calculation and never as scores.
Please write R code ([packages]) and Python code ([packages])
that first print rows read, missing counts by group and analysed
n by group, then group means and standard deviations with units
and the denominator or ddof stated, the named test I ask for
(for two means: two-sided Welch t test, not a silent default),
the difference in original units and as a relative percent, the
baseline means by group, and any adjusted model I name. Also
print what changes if the missing code is wrongly kept.
Set a seed only if simulation is used; otherwise state that no
seed is needed. Give computed results, interpretation and
assumptions separately. Use causal verbs only if the design
assigned the treatment, and make no claim beyond these rows.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
