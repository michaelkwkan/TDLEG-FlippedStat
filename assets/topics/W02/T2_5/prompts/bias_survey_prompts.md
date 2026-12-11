# Topic 2.5 Bias - prompts (v1.4)

Paste into Copilot (CUHK account) after the five-clause prompt contract
(Topic 1.9); synthetic or approved open data only. Prompt texts below are
identical to the copy-ready listings on the slides and in the slide appendix.

## Weak prompt (do not use)

```text
Analyse my survey and tell me the support level.
```

## Improved prompt (use this; slides split it into parts 1 and 2)

```text
I am a non-statistics major analysing synthetic teaching data about bias in a student survey. The file "survey_frame_synthetic.csv" has 1,000 rows (one per invited student) and 5 columns: "student_id" (integer), "residence" (categorical: hall, commuter), "wording" (categorical: A = no cost named, B = HK$200 fee named, randomly assigned at invitation), "responded" (0/1) and "support" (0/1 for respondents, -99 = missing for non-respondents). My questions are: (1) do respondents differ from the frame, and how large is the resulting non-response bias in the support estimate? (2) how large is the wording effect among respondents? Please write R code (base R) and Python code (pandas, numpy) that: prints the row count and missing count first; computes response rates by residence and by wording, the hall share of the frame and of respondents, respondent-only support overall and by residence, the frame-weighted (post-stratified by residence) support computed separately for each wording arm (support is wording-specific, so do not pool the arms into one weighted figure), and support by wording with the difference, its unpooled Wald standard error and 95% unpooled Wald interval; and checks assumptions (cell counts for the normal approximation, response by wording). There is no randomness in the analysis, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections. Do not use causal language except for the wording comparison, and even there state that it is among respondents. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts (paste one at a time after the first answer)

1. Critique the sampling plan:

```text
Here is my plan: email all hall residents and post the link in a commuter chat group. Name every bias in this plan, say which stage of the pipeline each enters at, and suggest a repair for each.
```

2. Rewrite the leading question:

```text
Rewrite "Don't you agree the library is underfunded and should stay open longer?" as two neutral questions with balanced options and a "don't know" option, and explain what you changed.
```

3. Check assumptions:

```text
What must be true for the frame-weighted estimates (68.0% under wording A and 48.0% under wording B) to be unbiased for all 1,000 invited students under each wording? What could still be wrong even after weighting?
```

4. Cross-check:

```text
Recompute the wording difference and its unpooled Wald interval in the other language, printing every count you use.
```

## Prompt card (fill in the blanks and reuse)

```text
I am a non-statistics major analysing [context]. The file [file] has [n] rows (one per invited unit); [group] is [categorical levels], [wording/arm] is [levels, how assigned], [responded] is 0/1 and [outcome] is [type, unit, missing code]. My questions are: do respondents differ from the frame, and how large is the wording/arm effect? Please write R (base R) and Python (pandas, numpy) code that prints n and missing counts first, then response rates by group and arm, frame versus respondent composition, respondent-only estimates and frame-weighted estimates computed separately for each arm (never pooled across arms when the outcome depends on the arm), and the arm difference with its [named method] standard error and interval, and checks assumptions (cell counts, response by arm). State whether a seed is needed. Separate results, interpretation and assumptions; no causal language unless the design supports it, and say among whom. Follow the five-clause prompt contract.
```

Generated code (AI-generated, checked by running): `code/bias_survey.R`
(R 4.3.3), `code/bias_survey.py` (Python 3.12.3).
Verbatim outputs: `outputs/bias_survey_r.txt`, `outputs/bias_survey_python.txt`.
Data: `data/survey_frame_synthetic.csv` (synthetic; expected values in
`data/T2_5_v14_expected_values.txt`, asserted by `data/verify_T2_5_v14.py`).
