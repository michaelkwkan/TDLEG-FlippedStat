# Topic E1.5 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompt (do not use)

Which revision format is better? Analyse this data and tell me if it is significant.

## Improved prompt (copy all parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised factorial study. The file 'factorial_revision_synthetic.csv' has 40 rows and 4 columns: 'student_id' (1 to 40), 'format' (worked or practice), 'feedback' (delayed or immediate) and 'score' (test score in marks out of 100); there are 10 students in each of the four cells and no missing-value codes. Students were randomly assigned to one cell. My question is: does the effect of feedback timing depend on the revision format, and which combination should we recommend?

Please write R code (base R only) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, the four cell sizes and missing cells first; (2) prints the cell means and cell SDs as a fingerprint; (3) fits score ~ format * feedback with worked and delayed as the reference levels, keeping the interaction term, and reports the ANOVA table naming the sums-of-squares type, plus F tests on 1 and 36 degrees of freedom; (4) reports the marginal means, the simple effects of feedback within each format and the interaction contrast, each with a pooled-MSE t 95 percent confidence interval; (5) also prints the coefficients under the default alphabetical reference levels so I can see the coding difference, and checks whether reversing the term order changes the Type I sums of squares. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to a format-feedback combination among students like these; do not recommend one format for all students if the interaction is present. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my reference levels or factor order changed the coefficients or the sums of squares.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the reference levels, the treatment coding, and the sums-of-squares type in anova and anova_lm.'
3. 'Check the assumptions: there are only 10 students per cell. Are independence, near-normal residuals and equal cell variances plausible, what plots or checks should I report, and would dropping the interaction term ever be justified here?'
4. 'Produce an interaction plot of the cell means and a plot of the simple effects with their intervals, in both R and Python so I can cross-check, and label every cell mean.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating who was studied, what was randomised, and the simple effects rather than only a main effect.'

## Method-transfer prompt (tutorial study; copy all parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised factorial study. The file 'transfer_tutorial_synthetic.csv' has 32 rows and 4 columns: 'student_id' (1 to 32), 'mode' (inperson or online), 'reminder' (none or sms) and 'quiz' (quiz score in marks out of 100); there are 8 students in each of the four cells and no missing-value codes. Students were randomly assigned to one cell. My question is: does the effect of an SMS reminder depend on the tutorial mode, and which combination should we recommend?

Please write R code (base R only) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, the four cell sizes and missing cells first; (2) prints the cell means and cell SDs; (3) fits quiz ~ mode * reminder with inperson and none as the reference levels, keeping the interaction term, and reports the ANOVA table naming the sums-of-squares type, plus F tests on 1 and 28 degrees of freedom; (4) reports the marginal means, the simple effects of the reminder within each mode and the interaction contrast, each with a pooled-MSE t 95 percent confidence interval, and names one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for assignment to a mode-reminder combination among students like these; do not recommend one mode for all students if the interaction is present. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy all parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised factorial study on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[factor A]' ([level] or [level]), '[factor B]' ([level] or [level]) and '[response]' ([definition and units]); there are [n] units in each cell and missing codes are [codes/none]. Units were randomly assigned to one cell. My question is: does the effect of [factor B] depend on [factor A], and which combination should we recommend?

Please write R code (base R only) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, the cell sizes and missing cells first; (2) prints the cell means and cell SDs as a fingerprint; (3) fits [response] ~ [factor A] * [factor B] with [reference A] and [reference B] as the reference levels, keeping the interaction term, and reports the ANOVA table naming the sums-of-squares type, plus the F tests with their degrees of freedom; (4) reports the marginal means, the simple effects of [factor B] within each level of [factor A] and the interaction contrast, each with a pooled-MSE t 95 percent confidence interval; (5) also prints the coefficients under the default alphabetical reference levels. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for assignment to a combination of levels among units like these; do not recommend one level for all units if the interaction is present. Follow the five-clause prompt contract pasted above.
