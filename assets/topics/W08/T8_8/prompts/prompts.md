# Topic 8.8 prompts (source only; students copy from the slides)

## prompts/fwer_prompt.txt

I am a non-statistics major using Copilot on my CUHK account.
The attached file fwer_scenarios_synthetic.csv is synthetic
teaching data only; do not claim anything about a real study.
It has 4 rows, one per scenario. Variables: scenario_id
(text ID, no unit), n_tests (integer count of tests, no unit)
and alpha (number between 0 and 1, per-test level, no unit).
There are no missing-value codes; report any blank cells.
Question: if every null hypothesis is true and the tests are
independent, how likely is at least one false positive?
Method: compute the exact family-wise error rate
1 - (1 - alpha)^n_tests, the expected number of false
positives n_tests * alpha, and for n_tests = 20 also the
median of the smallest p-value. Then simulate 20000 families
of 20 independent uniform p-values and report the proportion
whose smallest p-value is at most 0.05, with its Monte Carlo
standard error. Name every method explicitly.
Write R code (base R only) and Python code (pandas and
numpy). In both languages, first print the number of rows
and the number of missing values before any calculation.
Use seed 20261210 in both languages and state the seed.
Check the assumptions: independence, exact per-test level,
and all null hypotheses true; say what dependence changes.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers
that are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## prompts/hk_outcomes_prompt.txt

I am a non-statistics major using Copilot on my CUHK account.
The attached file hk_tutorial_outcomes_synthetic.csv is
synthetic teaching data only; do not claim anything about
real Hong Kong students. It has 6 rows, one per outcome.
Variables: outcome_id (text ID, no unit), outcome (text
label, no unit), p_value (number between 0 and 1, no unit)
and prespecified (integer 0 or 1, where 1 means the outcome
was in the locked family; no unit). There are no
missing-value codes; report any blank cells you find.
Question: which of the 6 pre-specified outcomes may we
reject at family-wise level 0.05?
Method: apply the Bonferroni procedure and the Holm
procedure, both named explicitly. Report the sorted
p-values, both sets of adjusted p-values capped at 1, the
Holm thresholds in order, and the reject or do-not-reject
decision for every outcome, not only the rejections.
Write R code (base R only, using p.adjust with the method
named in every call) and Python code (pandas and numpy,
with the Bonferroni and Holm formulas written out).
In both languages, first print the number of rows, the
number of missing values and the family size m. There is
no randomness, so no seed is needed.
Check that every p-value lies between 0 and 1 and that all
6 outcomes were pre-specified; state that neither procedure
needs independence, but both cover only this locked family.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers
that are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## prompts/prespec_prompt.txt

I am a non-statistics major using Copilot on my CUHK account.
Help me draft a pre-specification plan before I see any
outcome data. The study is synthetic teaching material
only; do not invent results, sample sizes or p-values.
Context to use: a tutorial-support app pilot with 6
candidate outcomes (quiz score, assignment completion,
tutorial attendance, sleep quality, stress score and
library visits). Ask me for anything you still need
instead of assuming it.
Draft a one-page plan with these locked items: the primary
outcome and estimand; the full family of confirmatory
claims; the test and its exact variant for each outcome;
exclusion rules; covariates; subgroups; the family-wise
level and the named adjustment method (Holm at 0.05);
and how deviations from the plan will be reported.
Add a short section that labels everything outside the
locked family as exploratory, with honest wording I can
use for an exploratory finding.
Flag every place where a choice made after seeing data
would open a forking path, and say what I must write down
now to close it. Use no causal language unless the design
I describe supports it.
Five-clause contract: (1) list what is missing first;
(2) name every method you propose; (3) separate the plan,
the reasons and the assumptions; (4) no invented numbers
or results; (5) end with three checks I can run myself
before locking the plan.

## prompts/prompt_card.txt

I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows, one per [test or outcome]. Variables:
[name] ([type], [unit], [coding]) and p_value (number
between 0 and 1, no unit). Missing values are coded as
[codes, or: there are no missing-value codes].
Question: which of the [m] pre-specified tests may we
reject at family-wise level [alpha]?
Method: apply the Bonferroni procedure and the Holm
procedure, both named explicitly; report sorted p-values,
adjusted p-values capped at 1, Holm thresholds in order,
and every decision. If I ask about false-positive risk,
also give the exact family-wise error rate under
independence and the expected number of false positives.
Write R code (base R, p.adjust with method named in every
call; never rely on its default) and Python code (pandas,
numpy, formulas written out). First print rows, missing
values and m. State a seed only if you simulate.
Check p-values lie in [0, 1] and the family was locked
before data; neither procedure needs independence, but
both cover only the locked family.
Separate results, interpretation and assumptions. No
causal language unless the design supports it.
Five-clause contract: counts first; named method with code
for every number; separate interpretation; no claims beyond
the file; end with three checks I can run myself.

