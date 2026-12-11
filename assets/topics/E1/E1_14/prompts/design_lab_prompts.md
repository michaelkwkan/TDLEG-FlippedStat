# Topic E1.14 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract (Topic 1.4); synthetic or approved open data only.

## Weak prompt (do not use)

Design a survey about study habits and well-being for CUHK students. Make a questionnaire, tell me who to ask, and split them into two groups for a reminder message. Make it representative and reliable.

## Improved prompt part 1

I am a student designing a synthetic teaching study of CUHK students' study habits and well-being; no real students will be surveyed. The file 'strata_frame_synthetic.csv' has 4 rows and 4 columns: 'faculty' (Arts, Business, Engineering or Science), 'population_Nh' (300, 360, 240, 300; total 1200), 'sampled_nh' (the sample I will draw from each faculty) and 'respondents' (how many later reply); there are no missing-value codes. The file 'pilot_items_synthetic.csv' has 40 rows and 6 columns: 'respondent_id' (1 to 40) and 'q1' to 'q5', five questionnaire items each scored 1 to 5, where 5 means strongly agree; there are no missing-value codes.

## Improved prompt part 2

Please draft three components and show your working for each. (1) Questionnaire: propose 5 neutral items, one idea per item, no leading words, and state what construct each item measures and one validity threat. (2) Sampling plan: use stratified random sampling with proportional allocation for a total sample of 240, show the formula and the allocation for each faculty, and state the population the sample can speak for. (3) Randomisation: assign sampled students to arm A (reminder message) or arm B (no reminder) in blocks of 4 within each faculty, with 2 of each arm per block in random order, and explain allocation concealment.

## Improved prompt part 3

Then write R code (base R) and Python code (numpy, pandas) that: (1) prints row counts and missing cells for both files first; (2) recomputes the allocation, response rates and non-response weights by faculty; (3) computes Cronbach's alpha for q1 to q5, both raw and standardised, naming the formula and its assumptions; (4) generates the block randomisation with seed 20261210 and prints balance checks (assignments per arm, every block 2 and 2) plus the first 12 assignments. Present computed results, interpretation and assumptions in separate sections. Do not use causal language for survey associations, and do not generalise beyond this synthetic frame. Follow the five-clause prompt contract pasted above.

## Audit prompt

Here is a draft study design: [paste the draft]. Audit it against this brief: population 1200 students in faculties of 300, 360, 240 and 300; stratified sample of 240; 5 neutral questionnaire items; block randomisation in blocks of 4 within faculty. For each of the questionnaire, the sampling plan and the randomisation, name any fault, quote the exact words that cause it, and give a corrected version. Recompute every number with code or a formula, and say if you did not execute code. Separate faults, corrections and assumptions, and end with three checks I should run myself. Follow the five-clause prompt contract pasted above.

## Prompt card part 1

I am designing a synthetic teaching study of [population and topic]; no real people will be surveyed. The file '[frame file]' has [rows] rows and [columns] columns: '[stratum]' ([strata]), '[population column]' ([stratum sizes; total]) and '[respondents column]' (how many later reply); missing codes are [codes/none]. The file '[pilot file]' has [rows] rows: '[id]' ([range]) and '[items]', [k] questionnaire items each scored [scale]; missing codes are [codes/none].

## Prompt card part 2

Please draft three components, showing your working. (1) Questionnaire: [k] neutral items, one idea each, no leading words, with the construct and one validity threat per item. (2) Sampling plan: stratified random sampling, proportional allocation, total sample [n], with formula, allocation per stratum, and the population it can speak for. (3) Randomisation: blocks of [block size] within each stratum, half to each arm in random order, allocation concealment explained. Then write R code (base R) and Python code (numpy, pandas) that prints row counts and missing cells first, recomputes allocation, response rates and weights, computes Cronbach's alpha raw and standardised with formulas and assumptions named, and generates the randomisation with seed [seed] plus balance checks. Separate results, interpretation and assumptions. No causal language for survey associations; do not generalise beyond the frame. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. 'Recompute alpha with each item deleted in turn, and tell me which item the scale can least afford to lose.'
2. 'Explain each line of this code, and tell me what every default argument does - especially the variance divisor ddof and how the seed is set in each language.'
3. 'Regenerate the randomisation with seed 714 instead, and print the same balance checks.'
4. 'What if Science had responded at only 40 percent? Recompute its weight and say what happens to the precision of weighted estimates.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating the frame, the response rate and what the weights can and cannot correct.'

## Method-transfer prompt part 1

I am designing a synthetic teaching survey of hostel residents' sleep; no real residents will be surveyed. The population is 800 residents in three blocks of 200, 300 and 300. The file 'transfer_hostel_pilot_synthetic.csv' has 30 rows and 5 columns: 'respondent_id' (1 to 30) and 's1' to 's4', four questionnaire items each scored 1 to 5, where 5 means strongly agree; there are no missing-value codes. My question is: what proportional allocation, reliability and randomisation should this design use?

## Method-transfer prompt part 2

Please write R code (base R) and Python code (numpy, pandas) that: (1) prints row counts and missing cells first; (2) computes the proportional allocation for a total sample of 160 across blocks of 200, 300 and 300, showing the formula; (3) computes Cronbach's alpha for s1 to s4, raw and standardised, with the mean inter-item correlation; (4) generates block randomisation in blocks of 4 within each block of residents, half to each arm, with a seed you state, and prints balance checks. Name one default that differs between R and Python. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not generalise beyond this synthetic frame. Follow the five-clause prompt contract pasted above.
