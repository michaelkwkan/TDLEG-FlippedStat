# Topic 14.6 prompts (source only; students copy from the slides)

## Weak prompt (do not use)

```text
Summarise the exit survey and tell me if students
liked the programme.
```

## Improved prompt

```text
I am a student reporting a programme exit survey. Use Copilot
with my CUHK account and only the attached synthetic teaching
file. The file is exit_survey_synthetic.csv with 45 rows, one
row per invited student. Columns: student_id (text ID) and
item_check_ai (integer 1 to 5 for the item "Improved how I
check AI-assisted analysis", where 1 is strongly disagree and
5 is strongly agree). The value -9 means the student did not
respond; it is not a real answer. Denominator: 38 of the 45
invited students responded. Question: report the response
rate, the full count distribution for categories 1 to 5, the
number who agree or strongly agree, the median category, the
quartiles and the mean as a summary index only. Please write
R code (base R only) and Python code (pandas and numpy) that
first prints the invited, respondent and missing counts, then
computes those summaries. Keep the categories in the order
1 to 5, never in alphabetical or frequency order. State the
standard-deviation denominator and the quantile method each
tool uses. There is no randomness, so no seed is needed.
Check the assumptions you can check from the file and say
which you cannot, including the ordinal scale and the seven
nonrespondents. Report computed results, interpretation and
assumptions in separate sections. Describe respondents as
respondents, never as all students, and make no causal claim
about the programme: there is no comparison group.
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
cause and fix only that line, then rerun and show the invited,
respondent and missing counts again.
2. Explain each line of this code, naming every default: the
category ordering, the standard-deviation denominator and the
quantile method in each language.
3. Plot the count distribution as bars in category order 1 to 5,
with the denominator "38 of 45 invited" in the title. Do not
plot the -9 missing-value code as a category.
4. Rewrite your summary so it reports respondents only, prices
the seven nonrespondents under a stated assumption, and makes
no claim that the programme caused anything.
```

## Transfer prompt

```text
I am a student reporting a library workshop feedback survey.
Use Copilot with my CUHK account and only the attached
synthetic teaching file. The file is
transfer_library_synthetic.csv (scoped: T14_6/transfer_library_synthetic.csv) with 60 rows, one row per
invited attendee. Columns: attendee_id (text ID) and
item_workshop (integer 1 to 5, where 1 is strongly disagree
and 5 is strongly agree). The value -9 means the attendee did
not respond; it is not a real answer. Question: report the
response rate, the full count distribution for categories 1
to 5, the number who agree or strongly agree, the median
category, the quartiles and the mean as a summary index only.
Please write R code (base R only) and Python code (pandas and
numpy) that first prints the invited, respondent and missing
counts, then computes those summaries. Keep the categories in
the order 1 to 5, never in alphabetical or frequency order.
State the standard-deviation denominator and the quantile
method each tool uses. There is no randomness, so no seed is
needed. Report computed results, interpretation and
assumptions in separate sections. Describe respondents as
respondents, never as all attendees, and make no causal
claim: there is no comparison group.
```

## Prompt card

```text
PROMPT CARD: summarising a Likert exit-survey item (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [invited person]; columns
[names, types]; item wording "[exact wording]", scale 1 to 5 with
labels [labels]; missing-value code [code] means [meaning].
Denominator: [respondents] of [invited] responded; say so first.
Question and method: response rate, full distribution in category
order, agree count, median category, quartiles, mean as an index.
Code: R ([packages]) and Python ([packages]); print invited,
respondent and missing counts first; state every default (category
ordering, sd denominator, quantile method).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: ordinal scale; price nonrespondents under a stated
assumption. Separate results, interpretation and assumptions.
Scope: respondents are respondents, not everyone invited; no
causal language unless the design assigned treatment.
Then append the five-clause contract, word for word.
```
