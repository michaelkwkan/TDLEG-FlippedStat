# Topic E1.11 prompts (source only; students copy from slides)

## copy_contract

```text
1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.
```

## copy_weak

```text
What percentage of students support the policy? Weight the survey and tell me if a majority support it.
```

## copy_improved

```text
I am a non-statistics major analysing a synthetic teaching dataset
from a campus survey about a study-space policy. The file
'survey_by_year_synthetic.csv' has 4 rows (one per year of study)
and 5 columns: 'year' (1 to 4), 'pop_share' (known population
share, proportions summing to 1), 'invited' (students invited),
'respondents' (students who replied) and 'support_respondents'
(proportion of respondents who support the policy); there are no
missing-value codes. Nobody was assigned anything: students chose
whether to reply. My question is: what percentage of all students
support the policy, after correcting for non-response by year?
Please write R code (base R) and Python code (standard library)
that: (1) prints the number of rows, total invited, total
respondents and missing cells first; (2) prints the response rate
and post-stratification weight for each year; (3) prints the
unweighted and post-stratified support; (4) prints the Kish design
effect, effective sample size and a Wald normal-approximation 95
percent margin in percentage points, naming the method; (5) prints
a sensitivity analysis in which non-respondents within each year
support the policy 5, 10 and 15 percentage points less than
respondents in that year. Do not invent invited counts or response
rates. There is no randomness, so no seed is needed. Present
computed results, interpretation and assumptions in separate
sections, use no causal language, and state the within-year
representativeness assumption explicitly. Follow the five-clause
prompt contract pasted above.
```

## copy_followups

```text
1. 'Trim the weights at 1.20 and recompute the weighted support,
   stating how you renormalise. How much does the answer move, and
   what bias-variance trade does the cap make?'
2. 'Explain each line of this code, and tell me what every default
   does - especially R weighted.mean, which renormalises the
   weights for me, versus a hand-written weighted sum in Python,
   which does not.'
3. 'Rewrite your interpretation in one sentence that a sceptical
   reader would accept, keeping the response rates, the effective
   sample size and the sensitivity range, and refusing any claim
   that a majority is established.'
```

## copy_transfer

```text
I am a non-statistics major analysing a synthetic teaching dataset
from a library-opening-hours survey. The file
'transfer_library_survey_synthetic.csv' has 3 rows (one per
faculty) and 5 columns: 'faculty' (Arts, Science, Business),
'pop_share' (known population share), 'invited', 'respondents'
and 'support_respondents' (proportion of respondents in favour);
there are no missing-value codes. Nobody was assigned anything.
My question is: what percentage of all students are in favour,
after correcting for non-response by faculty?
Please write R code (base R) and Python code (standard library)
that: (1) prints rows, total invited, total respondents and
missing cells first; (2) prints each faculty response rate and
post-stratification weight; (3) prints unweighted and
post-stratified support, the Kish design effect, effective sample
size and a Wald normal-approximation 95 percent margin, naming
the method; (4) prints the sensitivity value if non-respondents
within each faculty are 10 percentage points less supportive.
Name one default or assumption difference between R and Python.
There is no randomness, so no seed is needed. Keep results,
interpretation and assumptions separate, use no causal language,
and finish with a one-sentence C.R.O.S.S. audit. Follow the
five-clause prompt contract pasted above.
```

## copy_card

```text
I am a non-statistics major analysing a synthetic teaching dataset
from a survey on [context]. The file '[file]' has [rows] rows (one
per [grouping variable]) and columns '[group]', 'pop_share' (known
population share), 'invited', 'respondents' and
'support_respondents' (proportion of respondents in favour);
missing codes are [codes/none]. Nobody was assigned anything:
people chose whether to reply. My question is: what percentage
of the whole population is in favour, after correcting for
non-response by [grouping variable]?
Please write R code (base R) and Python code (standard library)
that: (1) prints rows, total invited, total respondents and
missing cells first; (2) prints each group response rate and
post-stratification weight; (3) prints unweighted and
post-stratified support, the Kish design effect, effective sample
size and a Wald normal-approximation 95 percent margin, naming
the method; (4) prints a sensitivity analysis for stated gaps
between respondents and non-respondents within each group. Do not
invent invited counts or response rates. State whether randomness
is used, and set a seed if it is; otherwise say none is needed.
Keep results, interpretation and assumptions separate, use no
causal language, and state the within-group representativeness
assumption. Follow the five-clause prompt contract pasted above.
```
