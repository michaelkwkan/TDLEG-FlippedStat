# Topic 13.5 prompts (source only; students copy from the slides)

## Weak prompt

```text
Clean my capstone data and tell me how many students I have and
whether the missing values matter. Delete anything that looks
wrong and give me the final sample size for my model.
```

## Improved prompt

```text
You are helping a non-statistics major audit a synthetic teaching
dataset in Copilot (CUHK account). Use only the attached synthetic
file capstone_audit_raw_synthetic.csv (252 rows) and the attached
synthetic file attendance_synthetic.csv (238 rows). Never ask for
real student identifiers: the id values here are synthetic labels,
and for real capstone data I would attach only a de-identified
extract with linking identifiers kept apart.
One row should represent one student. Variables: id (synthetic
label), group (A or B), faculty_code (numeric code 1 to 4; the
text value "SCI" is a coding fault to flag, not to recode silently),
age (years), sleep_hours (hours per night; -99 is a suspected
sentinel code for missing), prior_score (points, no missing
values), outcome (points, blank means missing) and hours (study
hours per week, blank means missing). The attendance file has id
and sessions_attended (count).
Question: audit the files before any modelling. Do not model the
outcome and do not use causal language.
Write R code (base R only) and Python code (pandas) that I can run
locally. First print the rows read and the missing values in each
column. Then count duplicate id values, keep the first copy of
each id in a copy of the data, and print the row count before and
after. Count missing outcome, missing hours, missing both and
complete cases, and check the complete-case count against the
identity students minus missing outcome minus missing hours plus
missing both. Report outcome missingness separately for groups A
and B. Flag, but do not overwrite, the "SCI" codes, sleep_hours
equal to -99, and ages below 10 or above 100; report each fault
count and also the number of distinct affected rows. Compare the
mean prior_score between students with observed and missing
outcome. Left-join the attendance file onto the deduplicated
students, print the rows kept, matched, capstone-only and
second-file-only, and state why an inner join would be wrong here.
State every default you rely on, including how each language
treats missing values in a mean and which denominator each
standard deviation uses. There is no randomness in this audit, so
no seed is needed; say so explicitly.
Give computed results, interpretation and assumptions separately.
Do not claim the missingness mechanism is proved, do not delete
anything silently, and do not introduce figures that are not in
the files or this prompt. The five-clause prompt contract
(Topic 1.9) applies: I append it word for word after this prompt.
```

## Five-clause contract (Topic 1.4; revisited in Topic 1.9, verbatim)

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

## Follow-up prompts

```text
Follow-up 1 (debug the count): "Your fault counts add to 18. Show
code that counts distinct affected rows instead, and explain why
the two numbers can differ when one row carries two faults."
Follow-up 2 (explain a default): "R printed NA for the outcome
mean while pandas printed a number. Show both settings side by
side, state how many observed values each mean used, and tell me
which sentence I may write in my report."
Follow-up 3 (cross-check the join): "Show the row count after a
left join and after an inner join on the same two files, and list
what the inner join silently dropped. Do not change my files."
```

## Method-transfer prompt

```text
You are helping a non-statistics major audit a synthetic teaching
dataset in Copilot (CUHK account). Use only the attached synthetic
file workshop_transfer_synthetic.csv (scoped: T13_5/workshop_transfer_synthetic.csv) (96 rows). Never ask for real
identifiers: the id values here are synthetic labels, and for real
data I would attach only a de-identified extract.
One row should represent one workshop participant. Variables: id
(synthetic label), mode ("online" or "in_person"), rating
(satisfaction score, blank means missing) and minutes (minutes
attended, blank means missing).
Question: audit the file before any summary. Do not compare modes
causally and do not model anything.
Write R code (base R only) and Python code (pandas) that I can run
locally. First print the rows read and the missing values in each
column. Then count duplicate id values, keep the first copy of
each id in a copy of the data, and print the row count before and
after. Count missing rating, missing minutes, missing both and
complete cases, and check the complete-case count against the
identity participants minus missing rating minus missing minutes
plus missing both. Print the mean rating in both languages and
state every missing-value default, including how many observed
values each mean used. There is no randomness in this audit, so
no seed is needed; say so explicitly.
Give computed results, interpretation and assumptions separately.
Do not claim the missingness mechanism is proved, do not delete
anything silently, and do not introduce figures that are not in
the file or this prompt. The five-clause prompt contract
(Topic 1.9) applies: I append it word for word after this prompt.
```

## Prompt card

```text
You are helping a non-statistics major audit [synthetic or
approved open / de-identified] data in Copilot (CUHK account).
Use only the attached file [file name, rows]. Never ask for real
identifiers; linking identifiers stay apart from analysis columns.
One row should represent [unit of observation]. Variables:
[name (type, unit, valid range, missing or sentinel codes), ...].
Question: audit before any modelling; no causal language.
Write R code ([packages]) and Python code ([packages]) that I can
run locally. First print rows read and missing values per column.
Count duplicates on [key], keep the first copy in a copy of the
data, and print counts before and after every removal. Count
missing [variable 1], missing [variable 2], missing both and
complete cases, checked against the inclusion-exclusion identity.
Flag coding faults and implausible values without overwriting
them; report fault counts and distinct affected rows separately.
For any join, use a left join from [main file], print rows kept,
matched and unmatched on both sides, and verify the row count.
State every default (missing values in means, standard-deviation
denominator). Set a seed only if randomness is used; otherwise
state that no seed is needed. Give computed results,
interpretation and assumptions separately, never claim the
missingness mechanism is proved, and delete nothing silently.
The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) applies.
```
