# E2.5 copy-ready prompts (source file; students copy from the slides)

Paste the five-clause prompt contract (Topic 1.4) first, then the improved
prompt. Copilot (CUHK account); synthetic or approved open data only.

## Weak prompt, independent tables (do not use)
Did the review session work? Analyse these tables and tell me if it is significant.

## Improved prompt, independent tables (E2.5.1)
I am a non-statistics major analysing synthetic teaching data about a review session and a canteen tasting. The file 'review_session_synthetic.csv' has 200 rows and 3 columns: 'student_id' (1 to 200), 'attended' (yes for 120 students, no for 80) and 'passed' (1 or 0); attendance was self-selected, not assigned. The file 'tasting_synthetic.csv' has 16 rows and 3 columns: 'student_id' (1 to 16), 'group' (sample or control, 8 students each) and 'prefer_new' (1 or 0). There are no missing-value codes in either file. My questions are: is passing associated with attendance, and is preferring the new recipe associated with receiving a sample?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells, both 2 by 2 tables and the expected counts first; (2) for the review table runs Pearson's chi-square test with no Yates continuity correction and also with the Yates correction, labelling which is each program's default; (3) runs Fisher's exact test, two-sided, on both tables; (4) reports the sample odds ratio with a Wald log-scale 95 percent interval and the conditional odds ratio with its exact 95 percent interval, naming each method; (5) reports the risk difference with an unpooled Wald 95 percent interval and Cramer's V from the uncorrected Pearson statistic. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not use causal language, because attendance was self-selected. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, independent tables
1. Debugging: 'My R and Python p-values for the review table differ: 0.003441 against 0.002028. Explain which default caused this and show me the code that makes both programs compute the same named test.'
2. 'Explain every default in this code, especially correct in R chisq.test, correction in scipy chi2_contingency, and why R fisher.test and scipy fisher_exact report different odds ratios for the tasting table.'
3. 'Check the assumptions: the tasting table has expected counts of 4.5 and 3.5. Which test should be primary there, and what changes if I ask for a one-sided Fisher test instead of two-sided?'

## Weak prompt, matched pairs (do not use)
Did the pass rate improve significantly after the workshop? Compare the before and after percentages.

## Improved prompt, matched pairs (E2.5.2)
I am a non-statistics major analysing synthetic teaching data from a workshop study. The file 'workshop_synthetic.csv' (scoped: E2_5/workshop_synthetic.csv) has 100 rows and 3 columns: 'student_id' (1 to 100), 'before_pass' (1 or 0) and 'after_pass' (1 or 0); each student was measured twice, so the data are paired, and there was no control group. There are no missing-value codes. My question is: did the pass rate change from before the workshop to after it?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows, missing cells, the paired 2 by 2 table and the discordant counts first; (2) runs McNemar's test in its exact binomial form, two-sided, as the primary analysis; (3) also prints the asymptotic McNemar statistic with no Yates correction and with the Yates correction, labelling each program's default; (4) reports the matched odds ratio with an exact 95 percent interval and a Wald log-scale interval, naming each method; (5) does not pool before and after as independent samples. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not claim the workshop caused any change, because there was no control group. Follow the five-clause prompt contract pasted above.

## Follow-up prompts, matched pairs
1. Debugging: 'My matched odds ratio came out as 0.3333 instead of 3. Explain how the table orientation or the order of the discordant counts could flip it, and show me the check that catches this.'
2. 'Explain every default in this code, especially correct in R mcnemar.test and exact and correction in statsmodels mcnemar, and why the exact and asymptotic p-values differ here.'
3. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating that the same 100 students were measured twice, giving the discordant counts, and not claiming the workshop caused the change.'

## Method-transfer prompt (campaign exercise)
I am a non-statistics major analysing synthetic teaching data from a residents' campaign survey. The file 'transfer_campaign_synthetic.csv' has 90 rows and 3 columns: 'resident_id' (1 to 90), 'before_support' (1 or 0) and 'after_support' (1 or 0); each resident was surveyed twice, so the data are paired, and there was no control group. There are no missing-value codes. My question is: did support change from before the campaign to after it?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints the number of rows, missing cells, the paired 2 by 2 table and the discordant counts first; (2) runs McNemar's test in its exact binomial form, two-sided, as the primary analysis, and also prints the asymptotic version with no Yates correction and with the Yates correction, labelling each default; (3) reports the matched odds ratio with an exact 95 percent interval, naming the method, and names one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not claim the campaign caused any change. Follow the five-clause prompt contract pasted above.

## Prompt card: independent 2 by 2 table
I am a non-statistics major analysing [synthetic or approved open] data on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[group]' ([group A] or [group B], [n] each) and '[outcome]' (1 or 0); missing codes are [codes/none]. The groups are independent and [assigned or self-selected]. My question is: is [outcome] associated with [group]?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints rows, missing cells, the 2 by 2 table and expected counts first; (2) runs Pearson's chi-square test stating whether the Yates correction is applied, and Fisher's exact test, two-sided, if any expected count is small; (3) reports the sample odds ratio with a Wald log-scale 95 percent interval, the conditional odds ratio with its exact interval, the risk difference with an unpooled Wald interval, and Cramer's V, naming every method. State whether randomness is used, and set a seed if it is. Present results, interpretation and assumptions separately, and use causal language only if the design assigned the groups. Follow the five-clause prompt contract pasted above.

## Prompt card: matched pairs
I am a non-statistics major analysing [synthetic or approved open] paired data on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[before]' (1 or 0) and '[after]' (1 or 0); each unit was measured twice and there was [a control group or no control group]. Missing codes are [codes/none]. My question is: did [outcome] change from before to after?

Please write R code (base R) and Python code (pandas, scipy, statsmodels) that: (1) prints rows, missing cells, the paired 2 by 2 table and the discordant counts first; (2) runs McNemar's test in its exact binomial form, two-sided, and also the asymptotic version with and without the Yates correction, labelling each default; (3) reports the matched odds ratio with an exact 95 percent interval and a Wald log-scale interval, naming every method, and never pools before and after as independent samples. State whether randomness is used, and set a seed if it is. Present results, interpretation and assumptions separately, and claim causation only if the design supports it. Follow the five-clause prompt contract pasted above.
