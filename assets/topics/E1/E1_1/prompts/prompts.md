# Topic E1.1 prompts (source only; students copy from the slides)

## weak_prompt

Did the new method work? Analyse the class gains file and tell me if
the improvement is significant.

## improved_prompt

I am a student checking my submitted E1.1 pre-check in the debrief.
Use Copilot with my CUHK account and only the attached synthetic
teaching file. The file is class_gains_synthetic.csv with 200 rows,
one row per student. Columns: student_id (text ID), class_id (text,
C1 to C8), method (text: standard or new; the method was assigned to
whole classes, C1 to C4 standard and C5 to C8 new), and gain_marks
(numeric gain in marks). The value -999 in gain_marks means missing;
it is not a real gain. Question: how large is the difference in mean
gain between the new and standard methods, and how precise is it?
Please write R code (base R only) and Python code (pandas, numpy,
scipy) that first prints the number of rows, the number of classes
and the missing count, then computes the mean gain in each method
and the standard deviation of all analysed gains with its denominator
stated. Then compute the difference two ways and label them clearly:
(1) a Welch two-sample t test treating students as independent, and
(2) a Welch two-sample t test on the 8 class means, which respects
the class as the unit of assignment. State every default you rely
on, especially whether the t test pools the variances. There is no
randomness, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections. The
method was assigned to classes, so a scoped causal comparison for
classes like these is allowed, but do not generalise to all Hong
Kong classrooms: the classes were not randomly sampled.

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

1. Debugging: Here is the error message [paste it]. Explain the cause
and fix only that line, then rerun and show the row, class and
missing counts again before any test.
2. Explain each line of this code, naming every default argument,
especially the standard-deviation denominator and whether each
t test pools the variances or uses the Welch form.
3. Plot the 8 class means by method, one point per class, and mark
each method mean. Do not plot the 194 students as if they were
independent, and do not plot the -999 missing-value code as data.
Then rewrite your interpretation so it names the class as the unit,
states the missing count, and claims nothing about classrooms that
were not in the study.

## transfer_prompt

I am a student checking a new synthetic study in the debrief. Use
Copilot with my CUHK account and only the attached synthetic
teaching file. The file is ferry_delays_synthetic.csv with 240 rows,
one row per passenger. Columns: passenger_id (text ID), sailing_id
(text, F1 to F12), routine (text: current or new; the routine was
assigned to whole sailings, F1 to F6 current and F7 to F12 new), and
delay_min (numeric delay in minutes). The value -999 in delay_min
means missing; it is not a real delay. Question: how large is the
difference in mean delay between the new and current routines, and
how precise is it? Please write R code (base R only) and Python
code (pandas, numpy, scipy) that first prints the number of rows,
the number of sailings and the missing count, then computes the
mean delay under each routine and the standard deviation of all
analysed delays with its denominator stated. Then compute the
difference two ways and label them clearly: (1) a Welch two-sample
t test treating passengers as independent, and (2) a Welch
two-sample t test on the 12 sailing means, which respects the
sailing as the unit of assignment. State every default you rely on,
especially whether the t test pools the variances. There is no
randomness, so no seed is needed. Check the assumptions you can
check from the file and say which you cannot. Report computed
results, interpretation and assumptions in separate sections. The
routine was assigned to sailings, so a scoped causal comparison for
sailings like these is allowed, but do not generalise to all ferry
services: the sailings were not randomly sampled.

## prompt_card

PROMPT CARD: checking a cluster-assigned comparison (fill brackets)
Role and file: I am [role]. Use only [file], synthetic or approved
open data, in Copilot with my CUHK account.
Data dictionary: [n] rows, one row per [observation]; columns
[names, types, units]; missing-value code [code] means [meaning],
never data. The treatment was assigned to [unit], [k] units in all.
Question and method: [difference in means], computed at the level
of the assigned unit by [named method, e.g. Welch t test on unit
means]; also show the naive observation-level version, labelled as
using the wrong unit.
Code: R ([packages]) and Python ([packages]); print rows, units and
missing counts first; state every default (sd denominator, pooled
or Welch t test).
Seed: [seed value if random; otherwise: no randomness, no seed].
Assumptions: check [what the file allows]; state what cannot be
checked. Separate results, interpretation and assumptions.
Scope: causal language only as far as the assignment licences it;
no generalisation beyond the units studied without random sampling.
Then append the five-clause contract, word for word.
