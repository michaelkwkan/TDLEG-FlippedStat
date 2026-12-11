# Topic E1.8 prompts (source only; students copy from the PDF appendix)

Paste after the five-clause prompt contract (Topic 1.4); synthetic or approved open data only.

## Weak Prompts (Do Not Use)

Write me a questionnaire about student satisfaction.

Analyse this survey and tell me how satisfied students are.

## Critique-and-Rewrite Prompt (Copy-Ready, Part 1 of 2)

I am drafting a short student survey and I want you to critique and rewrite questionnaire items, not to invent results. The respondents are undergraduate students in Hong Kong, the survey is in English and Traditional Chinese, and each item uses a 5-point scale from 1 = strongly disagree to 5 = strongly agree, plus a separate 'not applicable' option. Here are my draft items: (1) 'Don't you agree the canteen queues are unbearable?' (2) 'The lectures are clear and the tutorials are useful.' (3) 'Do you often use the excellent new library hours?'

## Critique-and-Rewrite Prompt (Copy-Ready, Part 2 of 2)

For each item, please: (a) name every fault you find, using these checks - one idea only, neutral framing with no loaded words, no presumed answer, concrete recall period, balanced labelled options; (b) rewrite the item so it passes every check, splitting double-barrelled items into two; (c) give the Traditional Chinese version and flag any label whose strength does not match the English; (d) end with three pilot questions I can ask five students thinking aloud. Do not claim any university policy, approval or official wording, and do not invent response data. Separate your critique, your rewrites and your assumptions. Follow the five-clause prompt contract pasted above.

## Improved Prompt (Copy-Ready, Part 1 of 2)

I am a non-statistics major analysing a synthetic teaching dataset from a student survey. The file 'library_survey_synthetic.csv' has 252 rows and 2 columns: 'respondent_id' (1 to 252) and 'library_hours' (the answer to 'The library hours suit my schedule', coded 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree). A blank cell means the student did not answer, and the code 99 means 'not applicable'; neither is a score. My question is: how are the answers distributed, and what share of students agree?

## Improved Prompt (Copy-Ready, Part 2 of 2)

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the blank count, the 99 count and the valid n first; (2) prints the count and percentage at each point 1 to 5, in scale order, plus the agree, neutral and disagree shares with their denominator stated; (3) prints the median and quartiles; (4) only then prints the coded mean and SD, labelled as assuming equal spacing, and never as a percentage of 5. Treat 99 and blanks as missing, never as the midpoint. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, and make no causal claim from this survey. Follow the five-clause prompt contract pasted above.

## Follow-Up Prompts (Copy-Ready)

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether the 99 codes or the blanks leaked into the mean or the denominator.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the ordering and missing-value defaults of table and value_counts, and the SD divisor ddof.'
3. 'Check the assumptions: the scale is ordinal and 12 of 252 students did not give a score. What does the coded mean assume, and how should the missing and not-applicable answers change my headline?'
4. 'Produce a bar chart of the counts at points 1 to 5, in both R and Python so I can cross-check, with the valid n in the title.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating the exact item wording, who was asked, the valid n, and the agree share with its denominator.'

## Method-Transfer Prompt (Copy-Ready, Part 1 of 2)

I am a non-statistics major analysing a synthetic teaching dataset from a student survey. The file 'transfer_canteen_synthetic.csv' (scoped: E1_8/transfer_canteen_synthetic.csv) has 190 rows and 2 columns: 'respondent_id' (1 to 190) and 'canteen_queues' (the answer to 'The canteen queues are acceptable at lunch', coded 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree). A blank cell means the student did not answer, and the code 99 means 'not applicable'; neither is a score. My question is: how are the answers distributed, and what share of students agree?

## Method-Transfer Prompt (Copy-Ready, Part 2 of 2)

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the blank count, the 99 count and the valid n first; (2) prints the count and percentage at each point 1 to 5, in scale order, plus the agree, neutral and disagree shares with their denominator stated, and names one default that differs between R and Python; (3) prints the median and quartiles, naming the quantile method; (4) only then prints the coded mean and SD, labelled as assuming equal spacing, and never as a percentage of 5. Treat 99 and blanks as missing, never as the midpoint. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and make no causal claim from this survey. Follow the five-clause prompt contract pasted above.

## Prompt Card, Likert Distribution (Copy-Ready, Part 1 of 2)

I am a non-statistics major analysing a synthetic teaching dataset from a survey on [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]) and '[item]' (the answer to '[exact item wording]', coded 1 = strongly disagree, 2 = disagree, 3 = neutral, 4 = agree, 5 = strongly agree). A blank cell means the respondent did not answer, and the code 99 means 'not applicable'; neither is a score. My question is: how are the answers distributed, and what share of respondents agree?

## Prompt Card, Likert Distribution (Copy-Ready, Part 2 of 2)

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the blank count, the 99 count and the valid n first; (2) prints the count and percentage at each point 1 to 5, in scale order, plus the agree, neutral and disagree shares with their denominator stated; (3) prints the median and quartiles, naming the quantile method; (4) only then prints the coded mean and SD, labelled as assuming equal spacing, and never as a percentage of 5. Treat 99 and blanks as missing, never as the midpoint, and recode any reverse-worded items in the script. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, and make no causal claim the design does not support. Follow the five-clause prompt contract pasted above.

## Prompt Card, Item Critique (Copy-Ready, Part 1 of 2)

I am drafting a short survey and I want you to critique and rewrite questionnaire items, not to invent results. The respondents are [respondents], the survey is in [languages], and each item uses a 5-point scale from 1 = strongly disagree to 5 = strongly agree, plus a separate 'not applicable' option. Here are my draft items: [paste numbered draft items]

## Prompt Card, Item Critique (Copy-Ready, Part 2 of 2)

For each item, please: (a) name every fault you find, using these checks - one idea only, neutral framing with no loaded words, no presumed answer, concrete recall period, balanced labelled options; (b) rewrite the item so it passes every check, splitting double-barrelled items into two; (c) give the [second language] version and flag any label whose strength does not match; (d) end with three pilot questions I can ask five respondents thinking aloud. Do not claim any university policy, approval or official wording, and do not invent response data. Separate your critique, your rewrites and your assumptions. Follow the five-clause prompt contract pasted above.
