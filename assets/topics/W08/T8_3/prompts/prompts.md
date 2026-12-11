# Topic 8.3 prompts (source only; students copy from the slides)

## errors_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
This is a conceptual question about a synthetic teaching
example only; do not claim anything about a real programme.
Setting: a two-sided z test of a mean, null value 65 marks,
sample size 36, known standard deviation 9 marks, level
alpha = 0.05, and a specific alternative mean of 68 marks.
Question: explain Type I error, Type II error and power as
conditional probabilities, and compute power at 68 marks.
Method: state what each probability conditions on, show the
cut-offs and the normal calculation, and name the method.
Also explain why alpha is not the probability that the null
hypothesis is true after a rejection, using two stated prior
probabilities for the alternative: 0.5 and then 0.1.
Write R code (base R only) and Python code (scipy) that
reproduce every number. First print the inputs you are using
and check them against this prompt before any calculation.
There is no randomness, so no seed is needed.
State the assumptions: known standard deviation, normal
sampling distribution, and the named alternative value.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in this prompt or computed by the code you show.
Five-clause contract: (1) inputs and counts first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic example and no invented
figures; (5) end with three checks I can run myself.
```

## power_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file design_power_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 6 rows, one per design scenario. Variables: scenario
(text label), delta_marks (number, marks, smallest effect
worth detecting), sigma_marks (number, marks), alpha (number,
test level), target_power (number) and design (text:
one_sample or two_sample_per_group). Missing values are coded
as -999; report any you find.
Question: for the main_one_sample scenario, find the sample
size for 80 percent power, and the power if n is only 36.
Method: use the normal-approximation formula, then check with
a t-based power calculation. Name every method explicitly
and state whether each n is a total or per group.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print the number of rows
and the number of missing values before any calculation.
There is no randomness, so no seed is needed.
Check the assumptions: two-sided test, the stated delta and
sigma, and independent observations. Say how the answer
changes if delta or sigma was guessed too optimistically.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## cohen_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file cohen_d_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 82 rows, one per student. Variables: student_id
(integer ID, no unit), group (text: A or B) and score_marks
(number, marks). Missing scores are coded as -999; count and
exclude them, and report how many you excluded per group.
Question: how large is the difference between groups A and B,
in marks and in standard-deviation units?
Method: report the raw mean difference first, then Cohen d
with the pooled standard deviation as standardiser, Hedges g,
and an approximate 95 percent confidence interval for d using
the normal approximation. Name every method explicitly.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print rows, missing values
and the analysed n per group before any effect size.
There is no randomness, so no seed is needed.
Check the assumptions: independent observations, roughly
similar within-group standard deviations, and state which
standardiser you used and why.
Give results, interpretation and assumptions in separate
sections. Use no causal language unless the design supports
it, and do not judge importance from a label such as medium.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## risk_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file risk_trial_synthetic.csv is synthetic
teaching data only; do not claim anything about real patients.
It has 800 rows, one per participant. Variables:
participant_id (integer ID, no unit), group (text: treatment
or control) and event (integer 0 or 1, where 1 means the
event occurred; no unit). There are no missing-value codes;
report any blank cells you find.
Question: how much does the event risk differ between the
treatment and control groups, in absolute terms?
Method: report both risks, the risk difference with a 95
percent Wald interval using the unpooled standard error, a
Newcombe-Wilson interval for comparison, the pooled z test,
the chi-square test with and without the Yates correction,
Fisher exact test, the risk ratio and the number needed to
treat. Name every interval and test method explicitly.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print rows, missing values
and the event counts per group before any test.
There is no randomness, so no seed is needed.
Check the assumptions: independent participants and enough
events for the normal approximation; state the baseline risk.
Give results, interpretation and assumptions in separate
sections. Use no causal language unless the design supports
it. Introduce no numbers not computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## eta_prompt

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file eta_groups_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 62 rows, one per student. Variables: student_id
(integer ID, no unit), group (text: A, B or C) and
score_marks (number, marks). Missing scores are coded as
-999; count and exclude them, and report how many per group.
Question: how much of the variation in scores is associated
with group membership in this sample?
Method: report each group mean and standard deviation, the
one-way ANOVA sums of squares, eta-squared, omega-squared
and the F test. Name every method explicitly, and state
whether eta-squared is ordinary or partial.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print rows, missing values
and the analysed n per group before any ANOVA.
There is no randomness, so no seed is needed.
Check the assumptions: independent observations, roughly
equal within-group variances, and no claim that a variance
share is a share of students or a causal share.
Give results, interpretation and assumptions in separate
sections. Use no causal language unless the design supports
it. Introduce no numbers not computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## prompt_card

```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows. Variables: [name] ([type], [unit], [coding])
and [name] ([type], [unit], [coding]). Missing values are
coded as [codes, or: there are no missing-value codes].
Question: [power and sample size / Cohen d / risk difference
/ eta-squared] for [groups or design], stated with the
alternative, baseline or standardiser it depends on.
Method: [name every interval, test and standardiser, and say
which software defaults to switch on or off, for example
Yates correction, pooled or unpooled, total or per group].
Write R code (base R) and Python code (pandas, scipy).
First print rows, missing values and group counts. There is
no randomness, so no seed is needed (state a seed only if
you simulate). Check the assumptions for this design.
Separate results, interpretation and assumptions. No causal
language unless the design supports it. No invented numbers,
and no importance verdict from a label alone.
Five-clause contract: counts first; named method with code
for every number; separate interpretation; no claims beyond
the file; end with three checks I can run myself.
```
