# Topic E1.2 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Does the drink work? Analyse this data and tell me if it is significant.

## Improved prompt (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised drink trial. The file 'drink_trial_synthetic.csv' has 40 rows and 3 columns: 'runner_id' (1 to 40), 'group' (drink or placebo, 20 runners each) and 'improvement' (baseline time minus retest time, in seconds, so positive means faster); there are no missing-value codes. Runners were randomly assigned, training was identical, and the retest was double-blind. My question is: how much more did the drink group improve than the placebo group on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, group sizes and missing cells first; (2) prints n, mean, SD and median of improvement by group; (3) estimates the difference in means (drink minus placebo) with a Welch two-sample t 95 percent confidence interval and test, naming the method and stating its assumptions; (4) also prints the pooled-variance version so I can see the default difference. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to the drink among volunteers like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my group labels or the subtraction order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R var.equal, scipy equal_var, and the SD divisor ddof.'
3. 'Check the assumptions: the group sizes are only 20 and there are extreme values such as 105 and 95 seconds. Is the Welch interval trustworthy, and what sensitivity check should I also report? Set and state a seed if the check uses randomness.'
4. 'Produce a strip plot and histograms of improvement by group, in both R and Python so I can cross-check, and mark the group means.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating who was studied, what was randomised, and the interval rather than only the point estimate.'

## Method-transfer prompt (nap trial; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised nap trial. The file 'transfer_nap_trial_synthetic.csv' has 36 rows and 3 columns: 'student_id' (1 to 36), 'group' (nap or control, 18 students each) and 'improvement_ms' (reaction-time improvement in milliseconds, so positive means faster); there are no missing-value codes. Students were randomly assigned to a 20-minute nap or to quiet rest before the test. My question is: how much more did the nap group improve than the control group on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, group sizes and missing cells first; (2) prints n, mean, SD and median of improvement_ms by group; (3) estimates the difference in means (nap minus control) with a Welch two-sample t 95 percent confidence interval and test, naming the method and stating its assumptions, and names one default that differs between R and Python; (4) also prints the pooled-variance version. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment to the nap among students like these. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised experiment on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([treatment] or [control], [n] units each) and '[response]' ([definition and units], so positive means [direction]); missing codes are [codes/none]. Units were randomly assigned, [controlling steps], and [blinding steps]. My question is: how much more did the [treatment] group change than the [control] group on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, group sizes and missing cells first; (2) prints n, mean, SD and median of the response by group; (3) estimates the difference in means ([treatment] minus [control]) with a Welch two-sample t 95 percent confidence interval and test, naming the method and stating its assumptions; (4) also prints the pooled-variance version so I can see the default difference. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to the treatment among units like these; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.
