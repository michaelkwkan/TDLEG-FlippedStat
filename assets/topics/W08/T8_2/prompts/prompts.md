# Topic 8.2 prompts (source only; students copy from slides)

## Effect versus sample size (8.2.1)
```text
I am a non-statistics major using Copilot on my CUHK account.
The attached files effect_vs_n_synthetic.csv and
prior_posterior_synthetic.csv are synthetic teaching data only;
do not claim anything about real students or real studies.
File 1 has 3 rows, one per hypothetical sample size. Variables:
n (integer sample size, unit: students), effect_points (number,
observed gain in points) and sigma_points (number, population
standard deviation in points). File 2 has 3 rows. Variables:
prior_ha (number between 0 and 1, prior probability that a real
effect exists), power (number) and alpha (number). There are
no missing-value codes; report any blank cells you find.
Question: how does the p-value change when only n changes, and
what posterior probability follows from each stated prior?
Method: for each row of file 1 compute SE = sigma / sqrt(n),
z = effect / SE, the two-sided normal p-value, the two-sided
t p-value with n - 1 degrees of freedom, and a 95% normal
confidence interval. For file 2 use Bayes' theorem for a
significant result. Name every method explicitly.
Write R code (base R only) and Python code (pandas and scipy).
In both languages, first print rows and missing values for
both files, before any p-value. There is no randomness, so
no seed is needed. State the assumptions: independent
observations, sigma known for the z calculation, and the
prior and power in file 2 are stated assumptions, not data.
Give results, interpretation and assumptions in separate
sections. Do not write that 1 minus p is the probability the
effect is real, and use no causal language. Introduce no
numbers that are not in the files or computed by your code.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond these synthetic files and no invented
figures; (5) end with three checks I can run myself.
```

## Practical significance (8.2.2)
```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file practical_significance_synthetic.csv is
synthetic teaching data only; do not claim anything about
real platforms, real pilots or real customers.
It has 3 rows, one per study. Variables: study (text label),
n (integer sample size), effect (number, estimated gain),
se (number, standard error of the estimate, same unit as
effect), worthwhile (number, smallest worthwhile effect,
same unit, stated before seeing results) and unit (text:
points or percentage_points). There are no missing-value
codes; report any blank cells you find.
Question: for each study, is the effect distinguishable
from zero, and is it large enough to be worthwhile?
Method: compute z = effect / se, the two-sided normal
p-value, the two-sided t p-value with n - 1 degrees of
freedom, and a 95% normal confidence interval. Compare the
whole interval with zero and with the worthwhile value.
Name every method explicitly; do not just say significant.
Write R code (base R only) and Python code (pandas and
scipy). In both languages, first print the number of rows
and the number of missing values, before any p-value.
There is no randomness, so no seed is needed. State the
assumptions: independent observations, a valid standard
error, a pre-specified analysis, and a worthwhile value
chosen by stakeholders, not by the data.
Give results, interpretation and assumptions in separate
sections. Never write that 1 minus p is the probability
the effect is real. Use no causal language unless the
design supports it; this file alone does not. Introduce
no numbers that are not in the file or computed by code.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.
```

## Prompt card
```text
I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows. Variables: [name] ([type], [unit]) and
[name] ([type], [unit]). Missing values are coded as
[codes, or: there are no missing-value codes].
Question: [effect question], judged against a smallest
worthwhile effect of [value and unit], stated in advance.
Method: report the effect, its standard error, z, the
two-sided p-value with its method named (normal or t with
degrees of freedom), and a 95% confidence interval.
Compare the whole interval with zero and with worthwhile.
Write R code (base R) and Python code (pandas, scipy).
First print rows and missing values. There is no
randomness, so no seed is needed (state a seed only if
you simulate). State assumptions and check them.
Separate results, interpretation and assumptions. Never
call 1 minus p the probability the effect is real. No
causal language unless the design supports it.
Five-clause contract: counts first; named method with
code for every number; separate interpretation; no
claims beyond the file; end with three checks for me.
```
