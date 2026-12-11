# Topic 8.7 prompts (source only; students copy from slides)

## Choosing a test: paired commute

I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/commute_paired_synthetic.csv has 26 rows,
one per Sha Tin commuter measured on two matched weekdays.
Variables: commuter_id (ID), usual_minutes and
new_route_minutes (journey times in minutes, numeric). There
are no missing-value codes. Design: the same 26 commuters used
their usual route once and a new route once, so rows are
paired by commuter; route order was not randomised. Question:
is the new route faster on average, and by how much? Before
coding, propose a test and justify it from the design, the
outcome type and the number of conditions, and say what
assumption checks you will run. Then write R code (base R)
and Python code (pandas, scipy) that first print the number
of rows, missing cells and complete pairs, then run your
chosen test two-sided, print the mean difference (new minus
usual), its standard error, test statistic, degrees of
freedom, p-value and 95 percent confidence interval, and
check the analysed quantity for outliers and rough normality.
Also run the unpaired two-sample test on the same columns,
clearly labelled as a deliberately wrong comparison, stating
Welch or pooled in each language. Name every method and
default you use. Give computed results, interpretation and
assumptions in separate sections, with no causal language,
because route order was not randomised. There is no
randomness, so no seed is needed. Use only this synthetic
file or approved open data. The five-clause prompt contract
(Topic 1.9) applies.

## Follow-ups

Follow-up 1 (wrong-design check): Rerun the commute analysis
treating usual_minutes and new_route_minutes as two
independent samples, Welch in R and pooled in Python, and
explain in one sentence why the standard error grew.
Follow-up 2 (assumptions): Plot and summarise the 26 paired
differences (new minus usual), flag outliers, and say whether
the paired t-test conclusion survives without the single most
extreme difference; do not delete it from the main analysis.
Follow-up 3 (dichotomising): Recode each commuter as faster or
slower on the new route. Explain why a chi-square test on the
resulting counts would be wrong for paired binary data, name
the paired method that would apply, and say what information
the recoding threw away.

## Method transfer: independent binary completion

I am a non-statistics major using Copilot on my CUHK account.
The synthetic file data/tutorial_completion_synthetic.csv has
120 rows, one per student in two independent tutorial groups.
Variables: format (Online or In-person, category) and
completed (1 = completed, 0 = not completed, binary). There
are no missing-value codes. Design: different students are in
the two formats and students chose their format, so the groups
are independent and not randomised. Question: does completion
differ between formats, and by how much? Before coding,
propose a test and justify it from the design, the outcome
type and the number of groups, and say what assumption checks
you will run. Then write R code (base R) and Python code
(pandas, scipy) that first print the number of rows, missing
cells and group sizes, then run your chosen test two-sided,
print the two completion proportions, the difference of
proportions (In-person minus Online) with a named 95 percent
confidence interval method, the test statistic, degrees of
freedom, p-value and expected counts, stating whether Yates
correction is on or off in each language and showing both.
Name every method and default you use. Give computed results,
interpretation and assumptions in separate sections, with no
causal language, because students chose their format. There
is no randomness, so no seed is needed. Use only this
synthetic file or approved open data. The five-clause prompt
contract (Topic 1.4; revisited in Topic 1.9) applies.

## Prompt card

I am a non-statistics major using Copilot on my CUHK account.
The [synthetic/approved open] file [file] has [n] rows, one
per [unit]. Variables: [name] ([type, unit]), [name] ([type,
unit]); missing-value codes are [codes/none]. Design: [paired
by ... / independent groups / ...; randomised or not].
Question: [question]. Before coding, propose a test and
justify it from the design, the outcome type and the number
of groups or conditions, and say what assumption checks you
will run. Then write R code (base R) and Python code (pandas,
scipy) that first print rows, missing cells and group or pair
counts, then run the chosen test two-sided, print the effect
estimate with a named 95 percent confidence interval method,
the test statistic, degrees of freedom and p-value, and run
the assumption checks. Name every method and default (Welch
or pooled, Yates on or off, exact or asymptotic). Give
computed results, interpretation and assumptions in separate
sections, with no causal language unless the design supports
it. There is no randomness, so no seed is needed (set a seed
only if simulation is used). Use only synthetic or approved
open data. The five-clause prompt contract (Topic 1.4; revisited in Topic 1.9)
applies.
