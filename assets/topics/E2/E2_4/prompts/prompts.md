# Topic E2.4 prompts (Copilot, CUHK account; synthetic data only)

Source copy of the copy-ready plain-text prompts shown on the slides
(including the "Copy-ready prompts" appendix). Keep in sync with
content.tex; students copy from the slides.

## Contract
Five-clause prompt contract (Topic 1.4), paste verbatim before the task prompt:
1. Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.
2. Show the code or formula for every number. If you did not execute code, say so.
3. Separate computed results, interpretation and assumptions.
4. Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.
5. End with three checks a human should perform before trusting this output.

## 1. Cohort and case-control estimands (E2.4.1)
I am a non-statistics major analysing synthetic data with Copilot (CUHK account). File drinks_cohort_synthetic.csv: 2000 rows, cohort design, 5-year follow-up; daily_sugary_drinks (binary 0/1, 1 = daily) and new_diabetes (binary 0/1, 1 = new diagnosis); no missing-value codes. File drinks_casecontrol_synthetic.csv: 584 rows sampled on outcome from the same cohort (all cases, one quarter of non-cases); daily_sugary_drinks (0/1) and case (0/1); no missing codes. Question: which effect measures does each design estimate? Please write R code (base R) and Python code (pandas, scipy) that first print rows and missing cells for each file, then for the cohort give risks, risk difference with unpooled Wald 95 percent CI, risk ratio and odds ratio with log-scale Wald 95 percent CIs, number needed to harm from the risk difference, Pearson chi-square with Yates correction off and on, and Fisher exact test; for the case-control file give only the odds ratio and show the naive risks labelled as sampling artefacts. Name every method and default. Give results, interpretation and assumptions separately, with no causal language, because exposure was not assigned. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.

Weak version: "Analyse drinks_casecontrol_synthetic.csv and tell me
the risk in each group."
Follow-ups: (a) "Which margin did each design fix, and which measures
does that licence?" (b) "Rewrite in the other language with Yates off
in both." (c) "Explain why the odds ratio is identical in the two
files."

## 2. Prevalence, incidence and person-time (E2.4.2)
I am a non-statistics major analysing synthetic data with Copilot (CUHK account). File person_time_synthetic.csv: 2 rows (daily, not_daily); group (category), new_cases (count) and person_years (person-years at risk); no missing-value codes. File prevalence_survey_synthetic.csv: 1 row; existing_cases (count, 46) and population (count, 1000); no missing codes. File prevalence_scenarios_synthetic.csv: 3 rows; scenario (category), incidence_per_1000_year (rate per 1000 person-years) and mean_duration_years (years); no missing codes. Question: how do incidence rates, prevalence and duration relate? Please write R code (base R) and Python code (pandas, scipy) that first print rows and missing cells, then give incidence rates per 1000 person-years, the rate ratio with log-scale Wald 95 percent CI based on the case counts, prevalence with Wilson score 95 percent CI, and for each scenario the exact prevalence from prevalence odds equals incidence times duration, beside the rare-disease approximation. Name every method and default, and keep prevalence (a proportion) separate from incidence (new cases per person-time). Give results, interpretation and assumptions separately, with no causal language. There is no randomness, so no seed is needed. The five-clause prompt contract (Topic 1.4) applies.

Weak version: "Diabetes is up to 4.76%; how many new cases is that?"
Follow-ups: (a) "What steady-state assumption does prevalence odds =
ID need?" (b) "Plot the three scenario prevalences." (c) "Rewrite in
the other language."

## Prompt card
I am a non-statistics major analysing [synthetic/open] data in [file], with [n] rows; [exposure] is [type/unit], [outcome] is [type/unit], missing codes are [codes/none], and my design is [cohort sampled on exposure / case-control sampled on outcome / cross-sectional snapshot], with follow-up [period/person-time/none]. My question is [question]. Please write R code (base R) and Python code (pandas, scipy) that first print rows and missing cells, then report only the measures my design estimates: [risks, risk difference, risk ratio, odds ratio, number needed to harm / odds ratio only / prevalence contrasts / incidence rates], each with a named 95 percent CI method, and any test with Yates correction and exact-test definition stated. Give results, interpretation and assumptions separately, with no causal language unless exposure was assigned. Name every default. There is no randomness, so no seed is needed [or: set seed ...]. The five-clause prompt contract (Topic 1.4) applies.
