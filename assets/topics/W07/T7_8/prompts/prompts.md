# Topic 7.8 prompts (source only; students copy from the slides)

## Wald prompt (7.8.1)
I am a non-statistics major using Copilot on my CUHK account.
The attached file survey_parttime_synthetic.csv is synthetic
teaching data only; do not claim anything about real students.
It has 120 rows, one per student. Variables: student_id
(integer ID, no unit) and part_time (integer 0 or 1, where 1
means the student reports a part-time job; no unit). There are
no missing-value codes; report any blank cells you find.
Question: estimate the proportion p with a part-time job.
Method: compute the sample proportion and a 95% Wald interval,
and also a 95% Wilson interval and a 95% Clopper-Pearson
interval for comparison. Name every interval method explicitly.
Write R code (base R only) and Python code (pandas and
statsmodels). In both languages, first print the number of
rows, the number of missing values, x and n, before any
interval. There is no randomness, so no seed is needed.
Check the success-failure condition (at least 10 successes and
at least 10 failures) and state the assumptions: independent
trials, a common p, and a representative sample.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## Wilson prompt (7.8.2)
I am a non-statistics major using Copilot on my CUHK account.
The attached file events_synthetic.csv is synthetic teaching
data only; do not claim anything about real patients.
It has 200 rows, one per patient. Variables: patient_id
(integer ID, no unit) and event (integer 0 or 1, where 1 means
an adverse event was recorded; no unit). There are no
missing-value codes; report any blank cells you find.
Question: estimate the adverse-event proportion p, and say
which interval we should report to a safety committee.
Method: compute the sample proportion, a 95% Wald interval, a
95% Wilson interval (with and without the Yates continuity
correction) and a 95% Clopper-Pearson interval. Name every
interval method and every software default explicitly; in
particular state what R prop.test and Python
proportion_confint do by default.
Write R code (base R only) and Python code (pandas and
statsmodels). In both languages, first print the number of
rows, the number of missing values, x and n, before any
interval. There is no randomness, so no seed is needed.
Check the success-failure condition and state the assumptions:
independent trials, a common p, and a representative sample.
Give results, interpretation and assumptions in separate
sections. Use no causal language. Introduce no numbers that
are not in the file or computed by the code you show.
Five-clause contract: (1) counts and missing values first;
(2) name the method and show code for every number;
(3) separate results, interpretation and assumptions;
(4) no claims beyond this synthetic file and no invented
figures; (5) end with three checks I can run myself.

## Prompt card
I am a non-statistics major using Copilot on my CUHK account.
The attached file [file name] is synthetic or approved open
data only; do not claim anything about real people.
It has [n] rows. Variables: [name] ([type], [unit], [coding])
and [name] ([type], [unit], [coding]). Missing values are
coded as [codes, or: there are no missing-value codes].
Question: estimate the proportion p for [event].
Method: compute the sample proportion and a 95% Wilson
interval; also give the Wald and Clopper-Pearson intervals
for comparison. Name every method and software default.
Write R code (base R) and Python code (pandas, statsmodels).
First print rows, missing values, x and n. There is no
randomness, so no seed is needed (state a seed only if you
simulate). Check success-failure counts and assumptions.
Separate results, interpretation and assumptions. No causal
language unless the design supports it. No invented numbers.
Five-clause contract: counts first; named method with code
for every number; separate interpretation; no claims beyond
the file; end with three checks I can run myself.
