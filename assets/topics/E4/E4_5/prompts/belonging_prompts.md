# Topic E4.5 prompts (v1.4) — source only; students copy from the slides

Paste the five-clause contract (Topic 1.9, shown once in the deck) first,
in Copilot on a CUHK account, synthetic or approved open data only.

## Weak prompt (do not use)

```
Is my belonging scale reliable? Analyse belonging_synthetic.csv and tell me if alpha is good enough.
```

## Improved prompt (belonging scale)

```
I am a student analysing a synthetic teaching dataset about sense of belonging at CUHK. The file 'belonging_synthetic.csv' has 240 rows and 5 columns, item1 to item5, one row per student. The values are continuous synthetic scores constructed to reproduce stated item means and covariances; they are not literal questionnaire answers, but treat them as scores on a 1 to 5 scale where higher means stronger belonging. Item5 ('I often feel like an outsider') is reverse-worded and is stored as recorded, so it must be recoded as 6 minus item5 before any total is formed. There are no missing-value codes. My question is: how internally consistent is the five-item total score, and how does each item relate to the rest of the scale?

Please write R code (base R only) and Python code (pandas and numpy) that: (1) prints the number of rows and missing cells first; (2) prints alpha with item5 as recorded, then recodes item5 and shows the recoding in code; (3) prints item means and SDs after recoding; (4) reports raw Cronbach alpha, standardised alpha, k and mean inter-item correlation, naming which alpha is which; (5) reports corrected item-total correlations and alpha if item deleted. Do not delete any item and do not judge validity or dimensionality. State the assumptions (essentially tau-equivalent items, uncorrelated errors, equal gaps between response categories) and what alpha cannot prove. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

## Follow-up prompts

```
1. 'Also print the uncorrected item-total correlation for each item beside the corrected one, and explain why they differ.'
2. 'Explain each line of this code, and tell me what every default does, especially the SD divisor, the missing-value handling in correlations, and whether any step reverses an item automatically.'
3. 'Alpha assumes essentially tau-equivalent items and uncorrelated errors, and these responses are ordered categories. What can this output not establish, and what evidence would dimensionality and validity each require?'
4. 'Recompute alpha from the item variances and the total variance by hand in the reply, showing the arithmetic.'
5. 'Rewrite your interpretation in one sentence that a sceptical reader would accept, stating k, the mean inter-item correlation, which alpha you report, and that the data are synthetic.'
```

## Method-transfer prompt (study-space scale)

```
I am a student analysing a synthetic teaching dataset about study-space satisfaction. The file 'transfer_studyspace_synthetic.csv' has 180 rows and 6 columns, item1 to item6, one row per student. The values are continuous synthetic scores on a 1 to 5 scale where higher means greater satisfaction. Item6 ('I avoid studying here') is reverse-worded and is stored as recorded, so it must be recoded as 6 minus item6 before any total is formed. There are no missing-value codes. My question is: how internally consistent is the six-item total score, and how does each item relate to the rest of the scale?

Please write R code (base R only) and Python code (pandas and numpy) that: (1) prints the number of rows and missing cells first; (2) prints alpha with item6 as recorded, then recodes item6 and shows the recoding in code; (3) prints item means and SDs after recoding; (4) reports raw Cronbach alpha, standardised alpha, k and mean inter-item correlation, naming which alpha is which; (5) reports corrected item-total correlations and alpha if item deleted, and names one default that differs between R and Python. Do not delete any item and do not judge validity or dimensionality. State the assumptions and what alpha cannot prove. There is no randomness, so no seed is needed. Present computed results, interpretation and assumptions in separate sections, with no causal language, and finish with a one-sentence C.R.O.S.S. audit. Follow the five-clause prompt contract pasted above.
```

## Prompt card

```
I am a student analysing a synthetic teaching dataset about [construct]. The file '[file]' has [rows] rows and [k] columns, [item names], one row per respondent. The values are [continuous synthetic scores / responses] on a [low] to [high] scale where higher means more of [construct]. Item [j] ('[wording]') is reverse-worded and is stored as recorded, so it must be recoded as [low plus high] minus item [j] before any total is formed. Missing codes are [codes/none]. My question is: how internally consistent is the total score, and how does each item relate to the rest of the scale?

Please write R code (base R only) and Python code (pandas and numpy) that: (1) prints the number of rows and missing cells first; (2) prints alpha with the reverse-worded item as recorded, then recodes it and shows the recoding in code; (3) prints item means and SDs after recoding; (4) reports raw Cronbach alpha, standardised alpha, k and mean inter-item correlation, naming which alpha is which; (5) reports corrected item-total correlations and alpha if item deleted. Do not delete any item and do not judge validity or dimensionality. State the assumptions and what alpha cannot prove. State whether randomness is used, and set a seed if it is. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```
