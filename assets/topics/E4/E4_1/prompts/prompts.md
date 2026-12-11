# Topic E4.1 prompts (source only; students copy from the slides)

## weak_prompt

Do PCA on the neighbourhood file and tell me what PC1 means.
Does rent cause neighbourhood quality?

## improved_prompt

I am a student checking my submitted E4.1 pre-check in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is neighbourhoods_synthetic.csv with 60
rows, one row per neighbourhood. Columns, all numeric: rent (HKD
thousand per month), commute (minutes), density (thousand people
per square kilometre), and green (percent green space). There is
no missing-value code; report any empty or non-numeric cells as
missing and print the missing count before analysing. Question:
reproduce Items 1, 3, 7 and 8 from the file. Print the means and
standard deviations, the covariance and correlation of rent with
density with their units, and the z-score of a rent of 20 HKD
thousand. Then run principal component analysis on the
correlation matrix, that is, on the standardised variables, not
on the raw covariance matrix. Print all four eigenvalues, the
share of total variance for each component, and the PC1 loadings
with the sign chosen so the rent loading is positive. Please
write R code (base R only) and Python code (pandas and numpy).
State every default you rely on, especially the standard
deviation denominator, whether your PCA function standardises by
default, and how the sign of a component is chosen. There is no
randomness in this analysis, so no seed is needed. Check the
assumptions you can check from the file and say which you cannot.
Report computed results, interpretation and assumptions in
separate sections. Nothing was assigned in these data, so do not
use causal language, do not rename PC1 as neighbourhood quality,
and do not claim the result holds beyond rows like these.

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

1. Debugging: Here is the error message [paste it]. Explain the
cause and fix only that line, then rerun and show the row and
missing counts again before any correlation or component.
2. Explain each line of this code, naming every default argument,
especially the standard deviation denominator and whether PCA
standardises by default. Then rerun a clearly labelled
covariance-matrix PCA with no standardisation, and report the
PC1 share and loadings; explain which variable dominates and why
that is a units artefact, not importance.
3. Flip the sign of every PC1 loading and rewrite your
interpretation. Confirm that the eigenvalues and variance shares
do not change, state your sign convention in one sentence, and
rewrite any sentence that says rent or density causes quality
so that it describes association in this file only.

## transfer_prompt

I am a student checking my new synthetic study in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is course_profiles_synthetic.csv with 48
rows, one row per course. Columns, all numeric: contact_hours
(hours per term), class_size (students), assessments (count),
and mean_grade (grade points). The value -999 in mean_grade
means missing; it is not a real grade, so exclude those rows and
print the row, missing and analysed counts before analysing.
Question: how are class size and mean grade associated, and what
does the first principal component of the four standardised
variables describe? Print the means and standard deviations of
the analysed rows and the correlation of class_size with
mean_grade. Then run principal component analysis on the
correlation matrix, not on the raw covariance matrix. Print all
four eigenvalues, the share of total variance for each
component, and the PC1 loadings with the sign chosen so the
class_size loading is positive. Please write R code (base R
only) and Python code (pandas and numpy). State every default
you rely on, especially the standard deviation denominator,
whether your PCA function standardises by default, and how the
sign of a component is chosen. There is no randomness in this
analysis, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections.
Nothing was assigned in these data, so do not use causal
language and do not claim the result holds beyond rows like
these.

## prompt_card

PROMPT CARD: correlation, scaling and PCA (fill in every bracket)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means [meaning],
never data; print rows and missing counts before analysing.
Question and method: [association or dimension question], answered
by [correlation / distance / PCA on the correlation matrix, with
standardisation stated, never left to a default].
Report: means and standard deviations with units, covariance and
correlation together, eigenvalues with the total variance as the
denominator, loadings with a stated sign convention.
Code: R ([packages]) and Python ([packages]); state every default
(standard deviation denominator, PCA scaling default, sign rule).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: no causal language unless the design assigned the
treatment; a component name is interpretation, not output.
Then append the five-clause contract, word for word.
