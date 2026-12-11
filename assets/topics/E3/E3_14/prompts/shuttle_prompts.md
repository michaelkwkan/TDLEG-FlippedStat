# Topic E3.14 prompts (source only; copy-ready versions are on the slides)

## Weak prompt (do not use)
Analyse my shuttle data and tell me whether rain causes crowding. The file is too big to upload so here are the first 2000 rows.

## Improved prompt (paste after the five-clause contract, Topic 1.4; revisited in Topic 1.9)
I am a student analysing a synthetic campus-shuttle dataset locally. The full file 'shuttle_full_synthetic.csv' stays local and I will not upload it: it has 240000 rows and 12 columns, including 'hour' (7 to 20), 'rain' (0 or 1), 'teaching_week' (0 or 1), 'peak' (0 or 1) and 'crowded' (0 or 1, the outcome); there are no missing-value codes. I aggregated it locally by hour, rain and teaching_week into 'shuttle_agg56_synthetic.csv' (56 rows with n, crowded, rate), which is the only file attached. My question is: what is the overall crowded rate, and is a stratified sample of 2000 rows (1500 off-peak, 500 peak) consistent with the full data?

Please write R code (base R) and Python code (pandas) to run locally that: (1) prints the number of rows, columns and missing cells first; (2) rebuilds the 56-row aggregate and prints the sum of the n column, which must be 240000; (3) recomputes the overall crowded rate using count weights and also prints the unweighted mean of the 56 rates; (4) draws the stratified sample with seed 42 in each language and prints the sample crowded count, sample rate, standard error at the full-data rate, the z gap, and a Wald 95 percent confidence interval for the sample rate, naming the method; (5) prints the rate in the first 2000 rows for comparison. State assumptions separately from results and interpretation. Do not use causal language: these are observational records. Do not estimate anything about individual departures from the aggregate. Follow the five-clause prompt contract from Topic 1.4 (revisited in Topic 1.9) pasted above, and end with three checks for the full local file.

## Follow-up prompts
Follow-up 1: The sum of the n column came back as 238500, not 240000. What are the most likely causes, and what code checks each one?
Follow-up 2: My R sample has 623 crowded rows and my Python sample 638, both seed 42. Why, and what must I record to reproduce each?
Follow-up 3: Add code that prints the peak share and the rain share in the sample and in the full file, side by side.

## Method-transfer prompt (library aggregate)
I am a student with a synthetic library entry dataset that stays on my computer. I aggregated 121200 entries locally into 'transfer_library_agg_synthetic.csv' (24 rows: library A to D, term teaching or non-teaching, hour_band morning, afternoon or evening, n entries, long_wait count, rate), which is the only file attached; there are no missing-value codes. My question is: what is the overall long-wait rate?

Please write R code (base R) and Python code (pandas) that: (1) prints rows, columns, missing cells and the sum of n first, which must be 121200; (2) recomputes the overall rate using count weights and prints the unweighted mean of the 24 rates; (3) prints the rate by library using count weights. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions. Do not use causal language. Follow the five-clause prompt contract from Topic 1.4 (revisited in Topic 1.9) pasted above, and end with three checks for the full local file.

## Prompt card
Prompt card: working beyond chat limits. 1. Count locally first: rows, columns, missing cells, and the counts your reduction must reproduce. 2. Reduce locally: aggregate with a count in every row, or draw a stratified sample with the seed and strata recorded. 3. Send only the reduction, and state how it was made from the full file. 4. Ask for R and Python code to run locally, counts printed first, method named for every interval or test. 5. Check the tripwire sum, the subgroup shares and the sample against the full data with a standard-error yardstick. 6. Separate results, interpretation and assumptions; no causal language unless the design supports it; synthetic or approved open data only.
