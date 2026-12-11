# Topic E3.12 Multiple testing and FDR — prompts (source only)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) first, word for word:

1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## Weak prompt (do not use)

Correct my p-values for multiple testing and tell me which features are real.

## Improved prompt (copy all three parts, in order, as one prompt)

I am a non-statistics major studying a synthetic feature-screening example at CUHK. The file 'screen_synthetic.csv' has 20 rows and 2 columns: 'feature' (the feature name, feature1 to feature20) and 'p_value' (a two-sided p-value between 0 and 1 from a test declared before screening); there are no missing-value codes, but report any blanks you find. These 20 rows are the full family of tests, with nothing selected out. My question is: which features survive family-wise error control, and which survive false discovery rate control?

Please write R code (base R, p.adjust) and Python code (pandas and statsmodels.stats.multitest.multipletests) that: (1) prints the number of rows, the missing-cell count and the number of p-values below 0.05 first; (2) applies the Bonferroni and Holm procedures at alpha 0.05 and the Benjamini-Hochberg procedure at q 0.10 to all 20 p-values, printing every adjusted value and the rejection count for each named method; (3) prints what each language does by default when no method is named, and the Benjamini-Yekutieli count at q 0.10 as a dependence sensitivity check.

The code must also: (4) show, as a warning only, what Benjamini-Hochberg at q 0.10 returns if it is wrongly applied to only the 7 p-values below 0.05, and label that result invalid because the family was selected after looking. Name every method and default you rely on. State the dependence assumption the Benjamini-Hochberg guarantee needs, and state that its guarantee is an unconditional expectation over repetitions of the procedure, not a statement about the realised list. There is no randomness in these corrections, so no seed is needed. Separate results, interpretation and assumptions. Do not drop non-significant rows, do not call any feature confirmed real, and do not use causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is my output: [paste]. In R I called p.adjust(p) with no method and got 2 rejections, but I wanted Benjamini-Hochberg at q 0.10. Explain which default method ran, give corrected code, and show what changed.'
2. 'Repeat the Benjamini-Hochberg analysis with the Benjamini-Yekutieli procedure at q 0.10, and explain in one sentence what dependence worry that change answers and what it costs.'
3. 'My colleague kept only the 7 p-values below 0.05 and then applied Benjamini-Hochberg, which rejected all 7. Explain why that guarantee is void, and rerun the correction on the full family of 20.'

## Method-transfer prompt (air-quality sensors; copy both parts, in order)

I am a non-statistics major studying a synthetic Hong Kong air-quality sensor example. The file 'transfer_sensors_synthetic.csv' has 30 rows and 2 columns: 'sensor' (the sensor location name, sensor1 to sensor30) and 'p_value' (a two-sided p-value between 0 and 1 for unusual readings on one declared night); there are no missing-value codes, but report any blanks you find. These 30 rows are the full family for that night, with nothing selected out. My question is: which sensors survive family-wise error control, and which survive false discovery rate control?

Please write R code (base R, p.adjust) and Python code (pandas and statsmodels.stats.multitest.multipletests) that: (1) prints the number of rows, the missing-cell count and the number of p-values below 0.05 first; (2) applies the Bonferroni and Holm procedures at alpha 0.05 and the Benjamini-Hochberg procedure at q 0.10 to all 30 p-values, printing the rejection count for each named method and the first eight adjusted Benjamini-Hochberg values; (3) prints what each language does by default when no method is named. Name every method and default. State the dependence assumption and that the Benjamini-Hochberg guarantee is an unconditional expectation over repetitions, not a statement about this realised list. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions, use no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major studying a synthetic [setting] example. The file '[file]' has [rows] rows and 2 columns: '[test name]' (the name of each test in the family) and 'p_value' (a two-sided p-value between 0 and 1 from tests declared before looking); missing codes are [codes or none], but report any blanks. These rows are the full family of tests, with nothing selected out. My question is: which tests survive family-wise error control, and which survive false discovery rate control?

Please write R code (base R, p.adjust) and Python code (pandas and statsmodels multipletests) that: (1) prints rows, missing cells and the number of p-values below 0.05 first; (2) applies Bonferroni and Holm at alpha [0.05] and Benjamini-Hochberg at q [0.10] to the whole family, printing every adjusted value and rejection count for each named method; (3) prints each language default when no method is named, plus a Benjamini-Yekutieli sensitivity count. Name every method and default. State the dependence assumption and that the Benjamini-Hochberg guarantee is an unconditional expectation over repetitions, not a statement about the realised list. No randomness, so no seed is needed. Separate results, interpretation and assumptions. Never correct within a selected subset, never call a rejection confirmed real, and use no causal language unless the design assigned the treatment. Follow the five-clause prompt contract pasted above.
