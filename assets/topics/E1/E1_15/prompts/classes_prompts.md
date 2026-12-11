# Topic E1.15 prompts (source only; students copy from the PDF)

Paste into Copilot (CUHK account); synthetic or approved open data only.
Paste the five-clause contract first, then the improved prompt.

## Weak prompt (do not use)

Analyse this data and tell me if the new teaching method works. Give me the p-value and say whether schools should adopt it.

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

## Improved prompt (copy all three parts, in order, as one prompt)

I am a student auditing an AI claim about a synthetic teaching dataset. The file 'students_synthetic.csv' (scoped: E1_15/students_synthetic.csv) has 40 rows and 4 columns: 'student_id' (1 to 40), 'class_id' (T1, T2, C1 or C2), 'arm' (new or control) and 'score' (test score in marks, no missing-value codes). Whole classes were randomly assigned: 2 classes to the new method and 2 classes to control, with 10 students tested in each class. My question is: how large is the difference in mean score (new minus control), analysed at the level of the randomised unit?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells and number of classes first; (2) aggregates to the 4 class means and prints them; (3) compares the 2 treated class means with the 2 control class means using a pooled-variance two-sample t test and 95 percent confidence interval, and also prints the Welch version, naming which one each language uses by default; (4) enumerates all 6 assignments of 2 of the 4 classes and prints the two-sided randomisation p-value; (5) prints the design effect and effective sample size for hypothesised intraclass correlations 0, 0.10, 0.25 and 0.50 with class size 10. Also show, clearly labelled as the wrong unit, the pooled t test on the 40 student rows. There is no randomness, so no seed is needed; say so. State the assumptions of each method and check what can be checked. Present computed results, interpretation and assumptions in separate sections. The data are synthetic and only 4 classes were randomised, so make no adoption recommendation and no claim about real schools. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: 'Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed - and check whether my arm labels or the subtraction order flipped the sign of the difference.'
2. 'Explain each line of this code, and tell me what every default argument does - especially R var.equal, scipy equal_var, and the standard deviation divisor ddof.'
3. 'Check the assumptions: there are only 2 class means in each arm. What must be true for the pooled t test on class means to be trustworthy, and what does the randomisation test assume instead?'
4. 'Produce a bar chart of the 4 class means with the arm means marked, and a plot of effective sample size against hypothesised intraclass correlation, in both R and Python so I can cross-check.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating how many classes were randomised, the difference in marks, and the uncertainty rather than only the point estimate.'

## Method-transfer prompt (reading centres; copy both parts, in order)

I am a student auditing a synthetic teaching dataset from a randomised trial of a reading programme. The file 'transfer_centres_synthetic.csv' has 6 rows and 4 columns: 'centre_id' (R1 to R6), 'arm' (new or control), 'n_students' (12 in every centre) and 'mean_gain' (mean reading gain in points). Whole centres were randomly assigned: 3 centres to the new programme and 3 centres to control. My question is: how large is the difference in mean gain (new minus control), analysed at the level of the randomised unit?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells and centres per arm first; (2) prints the centre means by arm; (3) compares the 3 treated centre means with the 3 control centre means using a pooled-variance two-sample t test and 95 percent confidence interval, and also prints the Welch version, naming one default that differs between the two languages; (4) enumerates all 20 assignments of 3 of the 6 centres and prints the two-sided randomisation p-value and the smallest p-value this design could produce. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, finish with a one-sentence C.R.O.S.S. audit, and make no claim about real centres because the data are synthetic. Follow the five-clause prompt contract pasted above.

## Prompt card (fill in the blanks; copy both parts, in order)

I am a student auditing a synthetic teaching dataset from a cluster-randomised study of [context]. The file '[file]' has [rows] rows and [columns] columns: '[id]', '[cluster_id]' ([cluster labels]), '[arm]' ([treatment] or [control]) and '[response]' ([definition and units]); missing codes are [codes/none]. Whole clusters were randomly assigned: [k] clusters to [treatment] and [k] clusters to [control], with [m] individuals measured in each cluster. My question is: how large is the difference in mean [response] ([treatment] minus [control]), analysed at the level of the randomised unit?

Please write R code (base R) and Python code (pandas, scipy) that: (1) prints the number of rows, missing cells and number of clusters first; (2) aggregates to the cluster means and prints them; (3) compares the cluster means with a pooled-variance two-sample t test and 95 percent confidence interval, and also prints the Welch version, naming which one each language uses by default; (4) enumerates all assignments of clusters to arms and prints the two-sided randomisation p-value and the smallest p-value this design could produce. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, and do not generalise beyond the clusters randomised. Follow the five-clause prompt contract pasted above.
