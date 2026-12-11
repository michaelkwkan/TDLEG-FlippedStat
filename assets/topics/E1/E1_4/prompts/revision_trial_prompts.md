# Topic E1.4 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Five-clause contract (Topic 1.4, verbatim)

1. Use only the attached file. Before any analysis, report the rows and
   columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code,
   say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do
   not introduce thresholds, sources or figures that are not in the file or
   this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Does revision format matter? Analyse this data and tell me which format is best.

## Improved prompt 1: block ANOVA (copy all three parts, in order, as one prompt)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised block revision trial. The file 'revision_trial_synthetic.csv' has 24 rows and 4 columns: 'student_id' (1 to 24), 'block' (baseline band 1 to 4, weakest to strongest pre-test), 'format' (worked, peer or ai_prompt) and 'score' (final score in marks out of 100); there are no missing-value codes. Two students in each block were randomised to each format, so the design is a randomised block design with 4 blocks, 3 formats and 2 students per cell. My question is: does revision format matter once the baseline bands are accounted for?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and the block-by-format cell counts first; (2) prints n, mean and SD of score by format, stating the SD divisor; (3) fits the additive model score explained by block plus format and prints the ANOVA table with df, sums of squares, mean squares, F statistics and p-values, naming the sums-of-squares type and term order, plus the MSE and the error df and how that df is computed; (4) refits with the term order swapped and with blocks dropped, labelling the dropped-block fit as the wrong analysis for this design, so I can see the fingerprint; (5) checks residuals with a Shapiro-Wilk test and reports the cell SDs. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Causal language is allowed only for the randomised format comparison within baseline bands; do not generalise beyond students like these. Follow the five-clause prompt contract pasted above.

## Improved prompt 2: planned contrasts (copy all three parts, in order, as one prompt)

I am continuing the same synthetic randomised block revision trial (24 students, 4 baseline blocks, formats worked, peer and ai_prompt, score in marks out of 100, no missing values, file 'revision_trial_synthetic.csv'). Before seeing the data we planned two contrasts, with coefficients matched to formats by name, never by position: contrast 1 is ai_prompt minus the average of worked and peer, and contrast 2 is peer minus worked. My question is: what are these two planned comparisons, and how precise is each one?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and cell counts first; (2) refits the additive block plus format model and prints the MSE and error df; (3) estimates both planned contrasts with standard errors from the pooled MSE, t statistics on the error df, two-sided p-values and 95 percent confidence intervals, naming that method; (4) checks that the contrast coefficients sum to zero and that the two contrasts are orthogonal at equal group sizes; (5) also prints the model coefficients under treatment coding and under sum coding, naming the reference level each time, so I can see the coding default. There is no randomness, so no seed is needed. State the per-comparison error rate, and also give the Bonferroni-adjusted interval if I claim both effects jointly; do not claim planning removes multiplicity. Present computed results, interpretation and assumptions in separate sections, with causal language only for the randomised format comparison within baseline bands. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my format labels are matched to the contrast coefficients by name rather than by alphabetical position.'
2. 'Explain each line of this code, and tell me what every default does: R aov term order and treatment contrasts, statsmodels anova_lm typ, patsy reference level, and the SD divisor ddof.'
3. 'Check the assumptions: each cell has only 2 students. What can residual checks and cell SDs actually tell us here, and what would an interaction between block and format do to the additive model? Set and state a seed if any check uses randomness.'
4. 'My output shows error df 21, not 18. Explain exactly which model was fitted, what happened to the block variation, and why the format conclusion changed.'
5. 'Rewrite your interpretation in two sentences a sceptical reader would accept, one per planned contrast, stating the error-rate choice and the interval rather than only the p-value.'

## Method-transfer prompt (field trial; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised block field trial. The file 'transfer_field_trial_synthetic.csv' has 30 rows and 4 columns: 'plot_id' (1 to 30), 'block' (soil-moisture band 1 to 5), 'regime' (control, standard or enhanced fertiliser) and 'yield_kg' (yield in kilograms); there are no missing-value codes. Two plots in each block were randomised to each regime. My planned contrasts, matched by name, are enhanced minus the average of control and standard, and standard minus control. My question is: does fertiliser regime matter once soil-moisture bands are accounted for, and what are the two planned comparisons?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and block-by-regime cell counts first; (2) fits the additive block plus regime model and prints the ANOVA table with df, sums of squares, mean squares, F statistics and p-values, naming the sums-of-squares type, plus the MSE and error df; (3) estimates both planned contrasts with pooled-MSE standard errors, t statistics, p-values and 95 percent confidence intervals, naming that method and one default that differs between R and Python. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and allow causal language only for the randomised regime comparison within moisture bands. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major analysing a synthetic teaching dataset from a randomised block experiment on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), '[block]' ([block definition and levels]), '[treatment]' ([levels]) and '[response]' ([units]); missing codes are [codes/none]. Units were randomised to treatments within each block, with [replicates] units per cell. My planned contrasts, matched to treatments by name, are [contrast 1] and [contrast 2]. My question is: does [treatment] matter once [block] is accounted for, and what are the planned comparisons?

Please write R code (base R) and Python code (pandas, statsmodels, scipy) that: (1) prints the number of rows, missing cells and cell counts first; (2) fits the additive block plus treatment model and prints the ANOVA table with df, sums of squares, mean squares, F statistics and p-values, naming the sums-of-squares type and term order, plus the MSE and error df and how that df is computed; (3) estimates my planned contrasts with pooled-MSE standard errors, t statistics, p-values and 95 percent confidence intervals, naming that method; (4) checks residuals and states the assumptions. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, state the error-rate choice that matches my claim, and allow causal language only for the randomised treatment comparison within blocks. Follow the five-clause prompt contract pasted above.
