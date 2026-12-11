# Topic E1.6 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt, crossover (do not use)

Does AI feedback work? Analyse this data and tell me if it is significant.

## Improved prompt, crossover (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised crossover trial. The file 'crossover_synthetic.csv' has 16 rows and 4 columns: 'student_id' (1 to 16), 'sequence' (AB or BA, 8 students each), 'score_a' (marks under worked-example notes) and 'score_b' (marks under AI-feedback practice); there are no missing-value codes. Every student received both treatments in randomised order, so the design is paired within student. My question is: how much higher is the score under B than under A for the same student, on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, sequence sizes and missing cells first; (2) forms diff = score_b - score_a and prints its mean, SD and standard error, the correlation between score_a and score_b, and the mean diff by sequence; (3) estimates the mean difference with a paired t 95 percent confidence interval and test, naming the method, its degrees of freedom and its assumptions; (4) also prints the unpaired Welch version and a Welch comparison of the two-period totals by sequence, labelled as checks. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to treatment order among students like these, and only if differential carry-over is absent; do not generalise beyond the design. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, crossover

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my subtraction order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R paired and var.equal, scipy ttest_rel versus ttest_ind and equal_var, and the SD divisor ddof.'
3. 'Check the assumptions: there are only 16 differences and one is exactly zero. Is the paired t interval trustworthy, and what sensitivity check should I also report? Set and state a seed if the check uses randomness.'
4. 'Produce a paired-lines plot and a histogram of the differences, in both R and Python so I can cross-check, and mark the mean difference.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating who was studied, what was randomised, the interval, and the carry-over assumption.'

## Conceptual prompt, carry-over (copy-ready)

I am designing a two-period crossover study comparing [treatment A] with [treatment B] in [units], with the response measured in [units]. Before I collect any data, list the ways the first treatment could carry over into the second period, say for each one whether counterbalancing the order would remove it or not, and suggest a design defence such as a washout period, non-transferable tasks, or a parallel design instead. Do not invent any data or results; separate design assumptions from statistical tests, and tell me what a test on the two-period totals can and cannot prove.

## Weak prompt, A/B/k (do not use)

Which variant won? Analyse this data and tell me if it is significant.

## Improved prompt, A/B/k (copy both parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised online experiment. The file 'ab_test_synthetic.csv' has 3 rows and 3 columns: 'variant' (A, B or C), 'users' (4000 users randomised to each variant) and 'conversions' (480, 560 and 520 sign-ups); there are no missing-value codes. The pre-registered primary comparison is B against A, and the stopping rule was fixed before launch. My question is: how much higher is the conversion rate under B than under A?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the rows, users, conversions and missing cells first, then the conversion rate of each variant; (2) runs an omnibus chi-square test of equal rates, naming the method and degrees of freedom; (3) tests the planned pair B against A with a pooled two-proportion z test and reports the risk difference in percentage points with an unpooled Wald 95 percent confidence interval, naming both methods; (4) also prints the Yates continuity-corrected version so I can see the default difference. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, report both percentage points and relative lift, and allow causal language only for assignment to a variant among users like these. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, A/B/k

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my variant order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R correct in prop.test and correction in scipy chi2_contingency, and when the Yates correction applies.'
3. 'Suppose all three pairs form the family of comparisons. Recompute the three pairwise tests with Bonferroni-adjusted p-values and tell me which claims survive.'
4. 'How many users per arm would I need to detect a rise from 12 percent to 14 percent with a two-sided 5 percent test and 80 percent power, first for one pre-specified primary comparison and then for the all-pairs family? Show the formula and state the assumptions.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating the rates, the difference in percentage points with its interval, and the stopping rule.'

## Method-transfer prompt (shoe trial; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised crossover shoe trial. The file 'transfer_shoe_trial_synthetic.csv' has 14 rows and 4 columns: 'runner_id' (1 to 14), 'sequence' (AB or BA, 7 runners each), 'time_a_min' (5 km time in minutes in shoe A) and 'time_b_min' (5 km time in minutes in shoe B, so a negative difference means shoe B was faster); there are no missing-value codes. Every runner wore both shoes in randomised order, so the design is paired within runner. My question is: how much faster or slower is shoe B than shoe A for the same runner, on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, sequence sizes and missing cells first; (2) forms diff = time_b_min - time_a_min and prints its mean, SD and standard error, the correlation between the two times, and the mean diff by sequence; (3) estimates the mean difference with a paired t 95 percent confidence interval and test, naming the method, its degrees of freedom and one default that differs between R and Python; (4) also prints the unpaired Welch version, labelled as a check. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment to shoe order among runners like these. Follow the five-clause prompt contract pasted above.

## Prompt card, paired/crossover (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised crossover study on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[sequence]' ([AB] or [BA], [n] units each), '[response_a]' ([definition and units] under [treatment A]) and '[response_b]' ([definition and units] under [treatment B]); missing codes are [codes/none]. Every unit received both treatments in randomised order, so the design is paired within unit. My question is: how much higher is the response under [treatment B] than under [treatment A] for the same unit, on average?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, sequence sizes and missing cells first; (2) forms diff = [response_b] - [response_a] and prints its mean, SD and standard error, the correlation between the two responses, and the mean diff by sequence; (3) estimates the mean difference with a paired t 95 percent confidence interval and test, naming the method, its degrees of freedom and its assumptions; (4) also prints the unpaired Welch version and a Welch comparison of the two-period totals by sequence, labelled as checks. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to treatment order among units like these, and only if differential carry-over is absent. Follow the five-clause prompt contract pasted above.

## Prompt card, A/B/k (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised online experiment on [context]. The file '[file]' has [rows] rows and [columns] columns: '[variant]' ([A], [B] or [C]), '[users]' ([n] users randomised to each variant) and '[conversions]' (conversions in each variant); missing codes are [codes/none]. The pre-registered primary comparison is [B] against [A], and the stopping rule was fixed before launch. My question is: how much higher is the conversion rate under [B] than under [A]?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the rows, users, conversions and missing cells first, then the conversion rate of each variant; (2) runs an omnibus chi-square test of equal rates, naming the method and degrees of freedom; (3) tests the planned pair [B] against [A] with a pooled two-proportion z test and reports the risk difference in percentage points with an unpooled Wald 95 percent confidence interval, naming both methods; (4) also prints the Yates continuity-corrected version so I can see the default difference. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, report both percentage points and relative lift, and allow causal language only for assignment to a variant among users like these. Follow the five-clause prompt contract pasted above.
