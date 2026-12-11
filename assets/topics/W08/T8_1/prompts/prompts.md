# Topic 8.1 prompts (source only; students copy from the slides)

## 8.1.1 Stating hypotheses

Weak prompt: "Does the app work? The mean went up from 65 to 68.2, so test it."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
This is a conceptual question about a synthetic teaching
example; do not claim anything about real students or a real
app.
Context: a class using a new study app has 36 students with
mean quiz score 68.2 points and standard deviation 9 points.
The historical mean is 65 points. There was no random
assignment and no concurrent control group.
Question: help me state the null and alternative hypotheses
for testing whether the population mean differs from 65, and
separately for testing whether it exceeds 65. Explain in plain
words what each hypothesis claims, why hypotheses are about
the population mean and not the sample mean, and why the
direction must be chosen before seeing the data.
Do not compute a p-value yet, and do not use causal language:
explain what this design can and cannot show. There is no
randomness in your answer, so no seed is needed. Give the
hypotheses, the explanation, and the design limits in separate
sections. Introduce no numbers that are not in this prompt.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.2 Test statistic

Weak prompt: "Compute the test statistic for the app data."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached file app_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 36 rows, one per student. Variables: student_id
(integer ID, no unit) and score_points (number, quiz score in
points). There are no missing-value codes; report any blank
cells you find.
Question: how many standard errors is the sample mean from the
historical mean of 65 points? Method: compute the sample mean,
the sample standard deviation with denominator n minus 1, the
standard error, the gap from 65, and the test statistic z
equals gap divided by standard error. Name every quantity
explicitly.
Write R code (base R only) and Python code (pandas and numpy).
In both languages, first print the number of rows and the
number of missing values, before any statistic. There is no
randomness, so no seed is needed. State the assumptions:
independent students and a representative sample. Warn me
about the Python standard deviation default.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.3 Null simulation

Weak prompt: "Simulate the null distribution and give me the p-value."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached file app_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 36 rows, one per student. Variables: student_id
(integer ID, no unit) and score_points (number, quiz score in
points). There are no missing-value codes; report any blank
cells you find.
Question: if the app did nothing and scores had population
mean 65 points and population standard deviation 9 points, how
often would a sample of 36 students give a test statistic at
least as far from zero as 2.1333 in either direction? Method:
simulate 20000 sample means from the normal null distribution,
convert each to a z statistic, and report the tail proportion
and its Monte Carlo standard error.
Write R code (base R only) and Python code (pandas and numpy).
In both languages, first print the number of rows and missing
values in the attached file. This task uses randomness, so set
the seed to 20261210 in both languages and tell me why the two
languages may still give slightly different simulated values.
State the assumptions: independent students, normal scores or
a large enough sample, and the stated population standard
deviation.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file, in this prompt, or computed by the code
you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.4 p-value

Weak prompt: "Is the app significant? Give me the p-value."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached file app_scores_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 36 rows, one per student. Variables: student_id
(integer ID, no unit) and score_points (number, quiz score in
points). There are no missing-value codes; report any blank
cells you find.
Question: test the null hypothesis that the population mean is
65 points against the two-sided alternative that it differs
from 65, at the pre-specified significance level 0.05. Method:
compute the test statistic, the two-sided p-value from the
normal approximation, and the two-sided one-sample t test
p-value with 35 degrees of freedom. Name both methods
explicitly and explain why they differ. Also give the 95
percent t confidence interval.
Write R code (base R only) and Python code (pandas, numpy and
scipy). In both languages, first print the number of rows and
the number of missing values. There is no randomness, so no
seed is needed. State the assumptions and name the software
defaults for the alternative hypothesis. Do not describe the
p-value as the probability that the null hypothesis is true.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## 8.1.5 Sidedness and defect ceiling

Weak prompt: "The mean went up, so run a one-sided test and check the defect rate too."

Improved prompt:

I am a non-statistics major using Copilot on my CUHK account.
The attached files app_scores_synthetic.csv (36 rows;
student_id integer ID, score_points quiz score in points) and
defect_items_synthetic.csv (400 rows; item_id integer ID,
defect coded 0 or 1 with no unit) are synthetic teaching data
only; do not claim anything about real students or real
products. There are no missing-value codes; report any blank
cells you find.
Question 1: for the app statistic z equals 2.1333, compute the
two-sided, upper one-sided and lower one-sided normal
p-values, and explain which alternative hypothesis each one
belongs to and why the side must be pre-specified.
Question 2: a contract requires the defect proportion to be at
most 0.02, and only exceeding it triggers action, so the pre-
specified alternative is that the proportion exceeds 0.02.
Method: use the exact binomial test as the main method, and
also show the normal approximation shortcut for comparison.
Name both methods and the software defaults for the
alternative.
Write R code (base R only) and Python code (pandas, numpy and
scipy). In both languages, first print rows, missing values
and counts for both files. There is no randomness, so no seed
is needed. State the assumptions for each test.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the files, in this prompt, or computed by the code
you show.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.

## Prompt card


I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people. It has [n]
rows. Variables: [name] ([type], [unit], [coding]) and [name]
([type], [unit], [coding]). Missing values are coded as
[codes, or: there are no missing-value codes].
Question: test the null hypothesis that [parameter] equals
[null value] against the [two-sided or one-sided, pre-
specified] alternative, at significance level [alpha]. Method:
[named test and reference distribution]; also show [comparison
method] and explain any difference.
Write R code (base R) and Python code (pandas, numpy, scipy).
First print rows, missing values and counts. There is no
randomness, so no seed is needed (state a seed only if you
simulate). Check the assumptions and name every software
default, especially the alternative hypothesis.
Separate results, interpretation and assumptions. No causal
language unless the design supports it. Never call the p-value
the probability that the null hypothesis is true. No invented
numbers.
Five-clause contract: (1) counts and missing values first; (2)
name the method and show code for every number; (3) separate
results, interpretation and assumptions; (4) no claims beyond
this synthetic file and no invented figures; (5) end with
three checks I can run myself.
