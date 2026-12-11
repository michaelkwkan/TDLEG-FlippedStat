# Topic 9.4 prompts — Capstone: question and source scan

Use in Copilot Chat with your CUHK account. Synthetic or approved open
data only; never upload personal or confidential data. AI-suggested
sources are unverified candidates until you retrieve and open them
yourself and log a pinpoint.

## Weak prompt (do not use)

> Give me a capstone topic and references.

It names no population, variable, comparison or estimand, and it invites
invented references that look real.

## Improved prompt, in full

Paste the five-clause contract first, word for word:

> 1. Use only the attached file. Before any analysis, report the rows and
>    columns you read and the missing values in each column.
> 2. Show the code or formula for every number. If you did not execute
>    code, say so.
> 3. Separate computed results, interpretation and assumptions.
> 4. Do not use causal language unless the design assigned the treatment.
>    Do not introduce thresholds, sources or figures that are not in the
>    file or this prompt.
> 5. End with three checks a human should perform before trusting this
>    output.

Then the specific request:

> I am a student drafting a capstone proposal. My broad topic is shuttle
> waiting time. First, help me refine it into one statistical question
> naming the population, variable, comparison and estimand, and list what
> is still missing. Second, design a source scan: give search terms,
> inclusion criteria fixed before screening, and the background, method
> and data/context roles I must cover. Do not invent references, authors,
> titles or findings. Any candidate you suggest is unverified until I
> retrieve and open it myself and log a pinpoint; label it UNVERIFIED
> CANDIDATE and tell me how to verify it.
>
> Analyse two synthetic teaching files only.
> pilot_waits_synthetic.csv has 36 rows: wait_id (integer), period (peak
> or off_peak), wait_min (numeric minutes, blank means missing).
> source_scan_synthetic.csv has 18 rows: candidate_id (text), role
> (background, method or data_context), verdict (kept or rejected),
> pinpoint_found (yes, no or blank), minutes_to_check (numeric minutes,
> blank means missing). Write R code (base R) and Python code
> (pandas, scipy) that prints rows and missing counts first, summarises
> wait_min and minutes_to_check, compares peak with off_peak using a
> Welch two-sample t interval (unpooled), and gives a Wilson score
> interval for the kept proportion. Name every default, including NA
> handling, the standard deviation denominator and the quantile type.
> There is no randomness, so no seed is needed. Check missingness and
> whether the period comparison is descriptive only. Separate computed
> results, interpretation and assumptions, with no causal language.

## Follow-up prompts

1. "Repeat the period comparison with a pooled two-sample t interval and
   show both intervals side by side. Which assumption changed, and does
   the conclusion change?" (Pooled 95% CI 2.42 to 5.58 minutes versus
   Welch 2.41 to 5.59: the conclusion does not change here.)
2. "Show, clearly labelled as wrong, the mean wait if blank wait_min
   values are treated as zero, and explain which clause that breaks."
   (6.33 minutes instead of 6.71; clause 1.)
3. "Turn my source log into a table with role, verdict, pinpoint and
   reason for rejection. Do not add any new source; flag every row I
   have not opened as UNVERIFIED."

## Prompt card

> [Five-clause contract, pasted word for word.] I am drafting a capstone
> proposal on [topic]. Help me refine it into one statistical question
> naming the population, variable, comparison and estimand. Design a
> source scan with search terms, inclusion criteria fixed before
> screening, and background, method and data/context roles. Do not invent
> references; label every suggestion UNVERIFIED CANDIDATE until I retrieve
> and open it and log a pinpoint. The attached file [file] is synthetic /
> approved open data with [n] rows: [variable] ([type, unit, missing
> code]), .... Please write R code ([packages]) and Python code
> ([packages]) that prints rows and missing counts first, then computes
> [statistics, named method], naming every default. State whether a seed
> is needed (only if randomness is used). Separate computed results,
> interpretation and assumptions; no causal language unless the design
> assigned the treatment.
