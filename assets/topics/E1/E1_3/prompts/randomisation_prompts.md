# Topic E1.3 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Randomly assign my 40 runners to drink or placebo, and tell me if the new teaching method works significantly with 200 students.

## Improved prompt A: allocation (copy both parts, in order, as one prompt)

I am a non-statistics major planning a synthetic teaching trial. The file 'runners_baseline_synthetic.csv' has 40 rows and 2 columns: 'runner_id' (1 to 40) and 'baseline_s' (baseline time-trial time in seconds, so lower means faster); there are no missing-value codes. My question is: how do I allocate exactly 20 runners to the drink and 20 to the placebo, first by complete randomisation and then blocked on baseline speed?

Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows and missing cells first, then the baseline mean and SD; (2) sets and states the seed 2026, because allocation uses randomness, and assigns exactly 20 runners to the drink by complete randomisation, printing the sorted drink IDs, the count, and the baseline mean difference (drink minus placebo, in seconds); (3) repeats the allocation blocked on baseline speed, with the fastest 20 and slowest 20 runners as blocks and exactly 10 drink assignments in each block, printing the sorted IDs and the counts per block. Present computed results, interpretation and assumptions in separate sections. Make no causal claim from the allocation alone. Follow the five-clause prompt contract pasted above.

## Improved prompt B: clustered analysis (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a classroom trial. The file 'classroom_gain_synthetic.csv' has 200 rows and 4 columns: 'class_id' (C1 to C8), 'method' (new_method or usual, assigned by class, 4 classes and 100 students each), 'student_id' (1 to 25 within each class) and 'gain_points' (score gain in points, so higher means more improvement); there are no missing-value codes. My question is: how much more did the new-method classes gain than the usual classes, respecting the class as the unit of assignment?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, students and classes per method first; (2) prints the naive student-level Welch two-sample t 95 percent confidence interval and test, labelled as naive because it treats 200 students as independent; (3) prints the 8 class means and the class-level Welch two-sample t 95 percent confidence interval and test on the 4 versus 4 class means (new_method minus usual), naming the method and stating its assumptions; (4) in R also fits lm on the class means and states which method level is the reference. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment of classes like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'The R and Python drink lists differ even though both use seed 2026. Explain why, and show me the checks that prove both allocations are still valid complete randomisations of exactly 20 runners.'
2. 'Explain each line of this code, and tell me what every default does - especially R sample and t.test var.equal, Python random shuffle and scipy equal_var, the lm reference level, and the SD divisor ddof.'
3. 'Estimate the intraclass correlation and design effect from the classroom data, state the formula and its assumptions, and compare the effective sample size with 200. There is no randomness, so state that no seed is needed.'
4. 'Produce a plot of every student gain by class with the class means marked, in both R and Python so I can cross-check, and keep the classes in assignment order.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating how many classes were assigned, what was randomised, and the class-level interval rather than the naive p-value.'

## Method-transfer prompt (wetland plots; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a wetland trial. The file 'transfer_wetland_synthetic.csv' has 240 rows and 4 columns: 'plot_id' (P1 to P12), 'treatment' (treated or control, assigned by plot, 6 plots and 120 plants each), 'plant_id' (1 to 20 within each plot) and 'growth_mm' (plant growth in millimetres, so higher means more growth); there are no missing-value codes. My question is: how much more did the treated plots grow than the control plots, respecting the plot as the unit of assignment?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, plants and plots per treatment first; (2) prints the naive plant-level Welch two-sample t 95 percent confidence interval and test, labelled as naive; (3) prints the 12 plot means and the plot-level Welch two-sample t 95 percent confidence interval and test on the 6 versus 6 plot means (treated minus control), naming the method, stating its assumptions, and naming one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment of plots like these. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major working with a synthetic teaching dataset on [context]. The file '[file]' has [rows] rows and [columns] columns: '[unit id]' ([range]), '[group]' ([treatment] or [control], assigned by [unit], [units] units and [measurements] measurements each) and '[response]' ([definition and units], so higher means [direction]); missing codes are [codes/none]. My question is: [allocation question, or effect question respecting the unit of assignment]?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, units and measurements per group first; (2) for an allocation, sets and states a seed because randomness is used, assigns exactly [n] units to each arm (within each block, if blocked), and prints the sorted IDs and counts; (3) for an analysis, prints any naive measurement-level Welch interval labelled as naive, then the unit means and the unit-level Welch two-sample t 95 percent confidence interval and test ([treatment] minus [control]), naming the method and stating its assumptions, and states that no seed is needed if there is no randomness. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment of units like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.
