# Topic 3.2 Distribution shapes — prompts and prompt card

Use in Copilot (CUHK account), after pasting the five-clause prompt contract
(Topic 1.9). Synthetic or approved open data only.

## Weak prompt (do not use)

> Plot my sleep data and describe the shape.

It names no file, no variable, no missing-value code, no bin width and no
edge rule, so the tool must guess every choice that determines the picture,
and its guess cannot be checked.

## Improved prompt (as shown on the slides)

> I am a non-statistics major analysing synthetic teaching data. The file
> `sleep_synthetic.csv (scoped: T3_2/sleep_synthetic.csv)` has 60 rows: `id` (integer) and `sleep_hours`
> (numeric, hours, recorded to 0.1 h; blank or `unknown` means missing). The
> file `quiz_synthetic.csv (scoped: T3_2/quiz_synthetic.csv)` has 20 rows: `id` and `quiz_score` (numeric,
> points; blank means missing). The file `counterexample_synthetic.csv` has
> 10 rows: `id` and `value` (numeric, unitless). My question is: what are the
> modality, skew and unusual values of sleep and quiz scores? Please write R
> code (base R) and Python code (pandas, matplotlib) that: (1) prints rows,
> missing counts and valid n first; (2) draws histograms of sleep at bin
> widths 1.0 h and 0.5 h on the density scale with the edge rule stated, and
> also reports the default histogram of each package; (3) reports the tallest
> dotplot stack for sleep and a stem-and-leaf plot of quiz scores with its
> key; (4) computes the mean, median and moment skewness. There is no
> randomness, so no seed is needed; say so. Check shape assumptions: rounding
> pile-ups, gaps, lone values, and whether features survive both bin widths.
> Present computed results, interpretation and assumptions in separate
> sections, with no causal language. Follow the five-clause prompt contract.

Code produced and checked by running: `code/distribution_shapes.R`,
`code/distribution_shapes.py`. Verbatim outputs:
`outputs/distribution_shapes_r.txt`, `outputs/distribution_shapes_python.txt`.

## Follow-up prompts

1. **Debugging:** "Here is the error message I got: [paste it]. Explain what
   it means and give me corrected code, showing what changed."
2. **Explain the defaults:** "Explain each line of this code, and tell me what
   every default argument does — especially `right` in R `hist()` and `bins`
   in `plt.hist()`."
3. **Check assumptions:** "Is one peak a fair description here? Redraw at two
   other bin widths and as a dotplot, and report which features survive."
4. **Cross-check:** "Produce the same histogram and dotplot in both R and
   Python with identical stated breaks, and print the bin counts from each so
   I can cross-check."

## Prompt card (final slide)

> I am a non-statistics major analysing [context]. The file [file] has [n]
> rows; [var] is [type, unit, missing codes]. My question is [modality / skew
> / unusual values]. Please write R (base R) and Python (pandas, matplotlib)
> code that prints rows, missing counts and valid n first, then draws
> histograms at bin widths [w1] and [w2] on the density scale with the edge
> rule stated, reports the default histogram of each package, the tallest dotplot
> stack and a stem-and-leaf plot with its key, and computes the mean, median
> and moment skewness. Check rounding pile-ups, gaps and lone values, and
> whether features survive both bin widths. Separate results, interpretation
> and assumptions; no causal language. Follow the five-clause prompt contract.
