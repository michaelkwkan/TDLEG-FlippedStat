# Topic 2.7 — Prompts (Prompt → Code → Result)

Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.
Do not ask the tool to state what the Personal Data (Privacy)
Ordinance requires; check Cap. 486 Schedule 1 and official PCPD guidance
yourself. This topic summarises the six principles at awareness level
only, is not legal advice, and the Ordinance prevails.

Every prompt below is plain text in a fenced block, identical to the
copy-ready listings in the slides (including the appendix). The improved
prompt is split into three parts in the slides; copy parts 1-3 in
order — together they form the single prompt below.

## Weak prompt (do not use)

```text
Is this table safe to publish? Check my data.
```

It names no file, no quasi-identifiers, no threshold and no method, so
the tool must guess — and it may even invent a legal rule to fill the gap.

## Improved prompt (use this)

```text
I am a non-statistics major checking disclosure risk in synthetic teaching data before sharing a table. The file survey_synthetic.csv (scoped: T2_7/survey_synthetic.csv) has 60 rows and 6 columns: id (integer row number), faculty (categorical, 6 levels), year (integer 1-4), sleep_hours (numeric, hours; blank or "unknown" means missing), commute_min (numeric, minutes; -99 means missing) and satisfaction_1to5 (ordinal 1-5). My question is: which faculty x year cells are too small to publish, using a threshold of 5 as a policy choice, not a legal rule? Please write R code (base R) and Python code (pandas) that: (1) prints the number of rows and the missing counts for faculty and year first; (2) cross-tabulates faculty x year, keeping empty cells; (3) counts occupied, empty, below-5 and singleton cells; (4) prints the suppressed table (occupied cells below 5 shown as <5) and the counts after merging Years 3 and 4; (5) checks the assumptions: an empty cell is not a small cell, the threshold is a policy choice, and faculty and year are quasi-identifiers. There is no randomness, so no seed is needed; say so. Also draft data-dictionary entries for faculty and year, and critique this synthetic consent sentence for purpose limitation: "Your answers will be used to improve teaching." Do not give legal advice and do not state what the Personal Data (Privacy) Ordinance requires. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.
```

Code shipped: `code/small_cells.R`, `code/small_cells.py`.
Verbatim outputs: `outputs/small_cells_r.txt` (R 4.3.3),
`outputs/small_cells_python.txt` (Python 3.12.3, pandas 2.1.4).
Result: 24 cells, 21 occupied, 3 empty, 16 occupied below 5,
7 singletons; after merging Years 3–4, 12 of 17 occupied cells below 5.

## Follow-up prompts

1. Change the threshold:

```text
Repeat the count with a threshold of 3 instead of 5, and show what changes.
```

   (Output changes: 12 occupied cells below 3; the 7 singletons remain
   singletons.)

2. Explain the defaults:

```text
Explain what levels= does in the R code and what reindex and dropna do in the Python code, and what would go wrong without them.
```

3. Critique the consent wording:

```text
Rewrite the synthetic consent sentence so that purpose, audience, storage and sharing are explicit, and list what you changed and why; do not state what the law requires.
```

## Prompt card (fill in the blanks)

```text
I am a non-statistics major checking disclosure risk in [context]. The file [file] has [n] rows; [quasi-identifier 1] is [type, levels] and [quasi-identifier 2] is [type, levels]; [other variables, types, units, missing codes]. My question is: which [variable 1] x [variable 2] cells are too small to publish, using a threshold of [k] as a policy choice, not a legal rule? Please write R (base R) and Python (pandas) code that prints n and missing counts first, cross-tabulates keeping empty cells, counts occupied, empty, below-[k] and singleton cells, and prints the suppressed table and a merged-category check. Also draft data-dictionary entries and critique my consent wording for purpose limitation; do not give legal advice. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.
```
