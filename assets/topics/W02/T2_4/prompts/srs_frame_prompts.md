# Topic 2.4 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first. The
prompt text below is identical to the copy-ready prompt text on the slides.

## Weak prompt (do not use)

Sample 36 people from my data and tell me if they support the park.

It names no file, no variables, no eligibility or duplicate rules, no seed
and no method, so the tool must guess — and its guess cannot be checked.

## Improved prompt (use this)

I am a non-statistics major analysing synthetic teaching data about a proposed Hong Kong district park. The file park_frame_synthetic.csv has 248 rows and 6 columns: resident_id (integer), district (categorical: Sha Tin, Kwun Tong, Yuen Long, Wan Chai), age_group (categorical), eligible (yes/no), supports_park (1 = supports, 0 = does not) and exercise_min (numeric, minutes per week, with -99 meaning missing). My question is: if I draw a simple random sample of 36 eligible residents from this frame, what proportion supports the park, and how does the sample composition compare with the frame? Please write R code (base R) and Python code (pandas, numpy) that: (1) prints the number of rows, the missing count, the duplicate-resident_id count and the ineligible count first; (2) cleans the frame by dropping ineligible rows and keeping the first copy of each resident_id, and prints the clean frame size N; (3) sets seed 2026 and draws a simple random sample of 36 without replacement; (4) prints the inclusion probability 36/N, the frame and sample support proportions, the district counts in frame and sample, and the sample mean of exercise_min after removing the -99 code. Check the design assumptions (duplicates, ineligible entries, missing codes) before sampling. Present computed results, interpretation and assumptions in separate sections, with no causal language: this sample estimates support among eligible residents in the frame, nothing more. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

### Explain the defaults

Explain each line of this code, and tell me what every default argument does, especially "replace" in R's sample() and in numpy's Generator.choice, and why the same seed number gives different samples in R and Python.

The output changes from code you must trust to code whose defaults you can defend.

### Check the design

Before sampling, check my frame for duplicates, ineligible entries and missing codes, and tell me what each defect would do to the inclusion probabilities if I ignored it.

A good answer names the roughly doubled chance for a duplicated resident and probability 0 for anyone missing from the frame.

### Cross-check

Draw the sample a second way, for example with dplyr::slice_sample in R or pandas.DataFrame.sample in Python, and compare the support proportions. Should they match exactly?

They should not: different draws vary around the frame proportion, and that spread is sampling variability rather than an error.

## Prompt card (fill in the blanks and reuse)

I am a non-statistics major analysing [context]. The file [file] has [n] rows; [id] is the unit identifier, [group] is categorical, [eligible] marks who belongs to the target population, [outcome] is [type, unit, missing code]. My question is: draw a simple random sample of [n_sample] from this frame and estimate [quantity], comparing sample and frame composition. Please write R (base R) and Python (pandas, numpy) code that prints rows, missing, duplicate and ineligible counts first, cleans the frame by [rules], sets seed [seed], samples without replacement, and prints the inclusion probability, frame and sample summaries and group counts. Check design assumptions before sampling. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.

Ship this card with your work: the prompt, the code files, the verbatim
outputs and the data together make the sampling reproducible.
