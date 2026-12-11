# Topic 4.5 - Misleading and accessible charts - Prompts (Prompt to Code to Result)

SOURCE ONLY: students copy every prompt directly from the slides (main flow
and the Copy-ready prompts appendix at the end of the deck); do not refer
students to this file. Keep this file in sync with the slide listing blocks.
Synthetic teaching data only. Use your CUHK Copilot account. Paste the
five-clause prompt contract (Topic 1.4; revisited in Topic 1.9) at the start of the lab first.

## Weak prompt (do not use)

> Are these charts misleading? Tell me which group is best and whether the two series move together.

It names no file, no axis origin, no n and no method, so the tool must guess, and its verdict cannot be checked.

## Improved prompt (use this; Parts 1, 2 and 3 on the slides, pasted together)

> I am a non-statistics major auditing charts drawn from synthetic teaching data. Files: pass_rates_synthetic.csv (2 rows; section, pass_rate_pct in %, no missing values; the bar chart's axis starts at 81); group_scores_synthetic.csv (45 rows; group A/B/C, student, score in marks, plot_x); dual_series_synthetic.csv (5 rows; period, series_a, series_b); palette_synthetic.csv (2 rows; series, hex, marker, linestyle); missed_tutorial_synthetic.csv (5 rows; reason, count); faculty_failures_synthetic.csv (3 rows; faculty, failed, n). My questions: how distorted is the truncated bar ratio, what do the group spreads say, can the dual axis be manufactured, do the two colours differ in lightness, what shares must the alt text quote, and which faculty rate is too small to publish? Please write R code (base R) and Python code (pandas, NumPy) that: (1) prints rows and missing counts first; (2) computes the true and visible ratios, group n/mean/SD (state the denominator)/median/range, growth rates, the rescaling alpha,beta and index series, relative luminance, shares with total n, and rates with 100/n and the Wald plug-in SE named as such; (3) flags groups with n<5 as an illustrative course rule, not a standard. There is no randomness, so no seed is needed; say so. Present computed results, interpretation and assumptions in separate sections, with no causal language. Follow the five-clause prompt contract pasted above.

## Follow-up prompts

1. Debugging: "Here is the error message I got: [paste it]. Explain what it means and give me corrected code, showing what changed."
2. Explain the defaults: "Explain each line, and tell me what every default does - especially the SD denominator in sd(), .std() and np.std, and missing-value handling in sums."
3. Check assumptions: "Which of these charts could still mislead even if every number you computed is correct, and what would you redraw first?"
4. Cross-check the redesign: "Redraw the pass-rate bars from zero, the groups as points with mean lines, and the two series indexed on one axis, in both R and Python, with direct labels, so I can cross-check."
5. Draft the alt text: "Using only the shares and n you computed, draft alt text with chart type, quantity and units, takeaway, and key values - and flag anything you had to assume."

## Prompt card (fill in the blanks; Parts 1 and 2 on the slides, pasted together)

> I am a non-statistics major auditing a chart drawn from [context; synthetic or approved open data only]. The file [file] has [n] rows; [var1] is [type, unit, missing code], [var2] is [type, unit], and the chart's axis starts at [origin] with group sizes [n per group]. My questions are [visible vs true ratio / spread behind the means / dual-axis rescaling / colour lightness / shares for alt text / small-group rates]. Please write R (base R) and Python (pandas, NumPy) code that prints rows, missing counts and every n first, then computes [quantities, with SD denominator and any standard-error method named], flags [small groups under a stated rule], and states each encoding and its reference points. There is no randomness, so no seed is needed. Separate results, interpretation and assumptions; no causal language. Follow the five-clause prompt contract.
