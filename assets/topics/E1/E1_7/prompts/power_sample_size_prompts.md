# Topic E1.7 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

How many students do I need for my study? Give me the sample size.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a non-statistics major planning a synthetic teaching example of a two-arm study-skills trial at CUHK. The file 'planning_inputs_synthetic.csv' (scoped: E1_7/planning_inputs_synthetic.csv) has 3 rows and 6 columns: 'scenario' (base_two_sample, paired_prepost or mtr_signage), 'delta' (smallest mean difference worth detecting, in marks for the first two rows and seconds for the third), 'sd' (within-group standard deviation, or standard deviation of the differences for the paired row), 'alpha' (0.05), 'power' (target power, 0.80) and 'design' (two.sample or paired); there are no missing-value codes. For the base row, delta is 4 marks and sd is 12 marks. My question is: how many students per group do I need for a two-sided two-sample t test at alpha 0.05 with 80 percent power?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows and missing cells first, then the whole table; (2) computes the normal-approximation sample size per group from the formula, showing the unrounded value and the rounded-up value; (3) computes the exact two-sample t sample size per group (R power.t.test with delta and sd entered separately; Python statsmodels TTestIndPower with effect_size equal to delta divided by sd), and the exact power at 142 and at 143 per group.

The code must also: (4) repeat the exact calculation for the paired row (delta 3, sd of differences 9) and report pairs, not students; (5) print the one-sided version, labelled as a trap, so I can see what a silent one-sided switch would do; (6) simulate the planned pooled two-sample t test at 142 per group with 10000 replicates and seed 20261210 in both languages, and print the simulated power with its Monte Carlo standard error. Name every default you rely on, state the assumptions, and keep computed results, interpretation and assumptions in separate sections. Do not use post-hoc power, and do not report a total sample size where a per-group size is meant. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my R code and output: [paste]. It says I need only a handful of students per group. Explain which default caused this, give corrected code, and show what changed.'
2. 'Repeat the exact calculation with target power 0.90, keeping everything else fixed, and state the extra students per group.'
3. 'Now allow for 15 percent attrition on the exact answer, and separately show delta equal to 3 marks. Report recruited per group and analysed per group separately.'
4. 'Repeat the simulation with 100000 replicates, same seed, and report the Monte Carlo standard error. Explain why the R and Python values at 10000 replicates need not match digit for digit.'
5. 'Rewrite the conclusion as a protocol paragraph: primary outcome, delta and its justification, alpha and sidedness, target power, sd and its source, planned test, attrition allowance, and what will be reported if recruitment falls short. No post-hoc power.'

## Method-transfer prompt (peer-tutoring video; copy both parts, in order)

I am a non-statistics major planning a synthetic teaching example of a randomised peer-tutoring video trial at CUHK. The file 'transfer_tutoring_planning_synthetic.csv' has 1 row and 7 columns: 'scenario' (peer_tutoring_video), 'delta' (smallest mean gain worth detecting, 6 marks), 'sd' (within-group standard deviation, 15 marks), 'alpha' (0.05), 'power' (target power, 0.80), 'design' (two.sample) and 'attrition' (expected attrition, 0.10); there are no missing-value codes. My question is: how many students per group do I need for a two-sided two-sample t test at alpha 0.05 with 80 percent power, and how many should I recruit allowing for attrition?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows and missing cells first, then the whole table; (2) computes the normal-approximation sample size per group, showing the unrounded and rounded-up values; (3) computes the exact two-sample t sample size per group (R power.t.test with delta and sd entered separately; Python statsmodels TTestIndPower with effect_size equal to delta divided by sd), the exact power at both rounded answers, and the recruited number per group after the attrition allowance; (4) names one default that differs between R and Python. There is no simulation in this exercise, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not use post-hoc power. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major planning a synthetic teaching example of a two-arm trial of [intervention] at [setting]. The file '[file]' has [rows] rows and [columns] columns: '[scenario]', 'delta' (smallest mean difference worth detecting, in [units]), 'sd' (within-group standard deviation, or standard deviation of the differences for a paired row), 'alpha' ([alpha]), 'power' (target power, [power]) and 'design' (two.sample or paired); missing codes are [codes/none]. For the base row, delta is [delta] [units] and sd is [sd] [units]. My question is: how many units per group do I need for a [one-sided/two-sided] [two-sample/paired] t test at alpha [alpha] with [power] percent power?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows and missing cells first, then the whole table; (2) computes the normal-approximation sample size per group from the formula, showing the unrounded and rounded-up values; (3) computes the exact t sample size per group (R power.t.test with delta and sd entered separately; Python statsmodels with effect_size equal to delta divided by sd) and the exact power at the rounded answers; (4) prints the one-sided version, labelled as a trap; (5) simulates the planned test at the chosen n with [replicates] replicates and seed [seed] in both languages, printing the simulated power with its Monte Carlo standard error. Name every default, state the assumptions, and keep results, interpretation and assumptions separate. No post-hoc power, and no total where a per-group size is meant. Follow the five-clause prompt contract pasted above.
