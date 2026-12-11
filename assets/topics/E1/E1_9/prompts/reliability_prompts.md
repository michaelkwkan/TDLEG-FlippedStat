# Topic E1.9 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account) after the five-clause contract
(Topic 1.9); synthetic or approved open data only.

## Weak prompts (do not use)

Is this confidence scale reliable? Analyse the two scores and tell me yes or no.

Is alpha good for this scale? Tell me if the questionnaire is valid.

## Improved test-retest prompt (copy both parts, in order, as one prompt)

I am a non-statistics major checking the test-retest reliability of a synthetic teaching dataset. The file 'confidence_test_retest_synthetic.csv' has 60 rows and 3 columns: 'student_id' (1 to 60), 'first_score' and 'retest_score' (total confidence score in points, measured two weeks apart with no intervention in between); there are no missing-value codes. My question is: do students keep their relative order, and does each student get nearly the same score again?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows and missing cells first; (2) prints the mean and SD of each score; (3) computes the Pearson correlation with a Fisher z 95 percent confidence interval, naming the method; (4) computes the mean and SD of retest minus first and the 95 percent Bland-Altman limits of agreement; (5) repeats the correlation and mean difference after adding 5 points to every retest score, as a shift check. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections. Do not declare the scale reliable from the correlation alone, and make no causal claim. Follow the five-clause prompt contract pasted above.

## Improved alpha prompt (copy both parts, in order, as one prompt)

I am a non-statistics major checking the internal consistency of a synthetic teaching dataset. The file 'confidence_items_synthetic.csv' has 60 rows and 7 columns: 'student_id' (1 to 60), 'item1' to 'item5' (Likert items scored 1 to 5, higher means more confident) and 'item6_reverse_raw' (a reverse-worded item scored 1 to 5 as answered, so it must be recoded as 6 minus the raw value before analysis); there are no missing-value codes. My question is: do the six items hang together, and which alpha am I being quoted?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows and missing cells first; (2) recodes the reverse item explicitly and prints each item mean and SD; (3) prints k, the mean inter-item correlation, the raw Cronbach alpha and the standardised Cronbach alpha, naming which is which; (4) repeats the calculation without recoding, so I can see the damage; (5) prints the odd-even split-half correlation and its Spearman-Brown correction. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, state the tau-equivalence and one-dimension assumptions, and do not claim validity from alpha. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Test-retest debugging: 'Here is the error message I got: [paste it]. Explain what it means, give corrected code showing what changed, and check whether I subtracted in the order retest minus first.'
2. Test-retest assumptions: 'Plot retest against first and the Bland-Altman plot from the same file, and tell me whether the spread of differences changes with the mean score.'
3. Test-retest scope: 'Rewrite your interpretation in two sentences, one about relative order and one about agreement against a stated tolerance, without the word reliable standing alone.'
4. Alpha debugging: 'My alpha came out near 0.51 instead of 0.83. List the coding checks you would run before blaming the construct, starting with the reverse item.'
5. Alpha defaults: 'Explain each line of this code and every default, especially the covariance divisor, pairwise versus complete-case correlations, and raw versus standardised alpha.'
6. Alpha sensitivity: 'Print the corrected item-total correlations and alpha if each item is deleted, and explain why deleting an item only to raise alpha can harm content coverage.'

## Validity prompt (copy both parts, in order, as one prompt)

I am a non-statistics major drafting a validity argument for a synthetic six-item confidence scale for CUHK students, to be used only to compare groups in a teaching study. The items ask about speaking in tutorials, asking questions, presenting, group work, office hours and one reverse-worded item about avoiding discussion. Reliability evidence already computed: test-retest r = 0.82 over two weeks and standardised alpha = 0.83 for six items.

Please help me structure the argument, not replace it: (1) map each item to the part of the construct it is meant to cover and name any uncovered part; (2) list what convergent, discriminant and predictive evidence would support or undermine the intended interpretation; (3) name threats from translation, response labels and differential item functioning if an English and a Traditional Chinese version are compared; (4) draft one scoped claim sentence and one sentence refusing an unsupported claim. Do not treat alpha or the test-retest correlation as evidence of validity, do not invent data or citations, and keep evidence, interpretation and assumptions in separate sections. Follow the five-clause prompt contract pasted above.

## Method-transfer prompt (belonging scale; copy both parts, in order)

I am a non-statistics major checking the internal consistency of a synthetic teaching dataset. The file 'transfer_belonging_items_synthetic.csv' has 48 rows and 6 columns: 'student_id' (1 to 48), 'item1' to 'item4' (belonging items scored 1 to 5, higher means stronger belonging) and 'item5_reverse_raw' (a reverse-worded item scored 1 to 5 as answered, to be recoded as 6 minus the raw value); there are no missing-value codes. My question is: do the five items hang together, and which alpha am I being quoted?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows and missing cells first; (2) recodes the reverse item explicitly; (3) prints k, the mean inter-item correlation, the raw Cronbach alpha and the standardised Cronbach alpha, naming which is which and naming one default that differs between the two languages; (4) repeats the calculation without recoding. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and do not claim validity from alpha. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a non-statistics major checking the reliability of a synthetic teaching dataset about [construct] in [population]. The file '[file]' has [rows] rows and [columns] columns: '[id]' ([range]), [score or item columns with units and direction], and [reverse-worded columns and their recoding rule]; missing codes are [codes/none]. The design is [retest gap / single administration], with [intervention or none] in between. My question is: [relative order and agreement / do the items hang together]?

Please write R code (base R) and Python code (pandas, numpy) that: (1) prints rows and missing cells first; (2) recodes reverse items explicitly; (3) prints n, k where relevant, means and SDs; (4) computes [Pearson r with Fisher interval and Bland-Altman limits / mean inter-item correlation, raw alpha and standardised alpha, named separately]; (5) runs one damage check, such as a constant shift or a forgotten recoding. State whether randomness is used, and set a seed if it is. Present results, interpretation and assumptions separately, name every default, and do not claim validity or causation beyond the design. Follow the five-clause prompt contract pasted above.
