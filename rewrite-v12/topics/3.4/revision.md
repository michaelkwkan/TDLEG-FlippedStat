```html
<section class="lesson" data-topic="3.4">
  <h2>3.4 Position and the Boxplot</h2>

  <div class="fs15-deck">Companion slides for Topic 3.4 (Position and the Boxplot): <a href="slides/topics/W03/T3_4/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_4/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/l7GRzV5oRMU" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 3.3 we focused on the centre of a distribution. A median tells us where the middle sits, but it does not tell us where other values sit. This topic extends the idea of centre into the wider idea of <strong>position</strong>. We will locate observations using percentiles, examine why software can disagree about quartiles, build a five-number summary, turn it into a boxplot, and finally learn how the familiar outlier dots are generated.</p>

  <p><strong>Study time: about 139 minutes (3.4.1 28 · 3.4.2 27 · 3.4.3 27 · 3.4.4 29 · 3.4.5 28).</strong></p>

  <h3>3.4.1 Percentiles (28 min)</h3>

  <p>The median is already a percentile. It is the 50th percentile, or P50. Once that idea is clear, every other percentile is simply another position in the same ordered dataset.</p>

  <div class="callout definition">
    <p><strong>Percentile:</strong> the p-th percentile is a value with about p% of observations at or below it.</p>
    <p><strong>Percentile rank:</strong> given a value, the percentile rank tells us what percentage of observations are at or below that value.</p>
  </div>

  <p>These are different questions. A percentile returns a value in the units of the variable. A percentile rank returns a percentage.</p>

  <p>In the clinic waits example, P50 is the median wait. P95 is a much longer wait experienced by only a small proportion of patients. Move between P50 and P95 in the percentile slider and compare the two waiting times. The question is not whether a percentile is "good" or "bad". The interpretation depends entirely on the variable being measured.</p>

  <p>Consider the small dataset 1, 2, 3, 3, 5, 6, 7, 9. The percentile rank of the value 3 is 37.5%: two values lie below 3 and two are equal to 3, so (2 + ½ × 2) / 8 = 37.5%.</p>

  <div class="fsaeq">
    \[
    \text{Percentile position (inclusive)} = 1 + (n-1)p
    \]
  </div>

  <p>The exact interpolation rule depends on the convention used. That issue becomes the focus of the next subtopic.</p>

  <p><strong>Worked example:</strong> In the Australian Football League textbook dataset (n = 176), the quartiles are Q1 = 13, median = 30.50 and Q3 = 50.25. These are simply the 25th, 50th and 75th percentiles.</p>

  <p><strong>Hong Kong application:</strong> Using the median-of-each-half rule on the 18 district median household incomes, Q1 = HK$26,200, median = HK$31,000 and Q3 = HK$34,200.</p>

  <pre class="r-code">x <- c(1,2,3,3,5,6,7,9)
quantile(x, c(.25,.50,.75), type = 7)</pre>

  <pre class="r-output"> 25%  50%  75%
2.75 4.00 6.25</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Change the dataset and compute P10, P25, P50, P75 and P90. Record the percentile method used and report n beside every percentile.</p>
    <p><strong>Python:</strong> pandas.Series.quantile()</p>
    <p><strong>Excel:</strong> PERCENTILE.INC() and QUARTILE.INC()</p>
  </div>

  <div class="practice">
    <p><strong>Try 1:</strong> The 90th percentile of clinic waits is 20.4 minutes. Write an interpretation.</p>
    <p><strong>Quick Check Q1:</strong> The 50th percentile is the ______.</p>
    <p><strong>Ask AI:</strong> Ask for R code that reports P10, P25, P50, P75 and P90 for a named variable, with the percentile method stated in a comment and printed beside the output.</p>
    <div class="answers">
      <p>Try 1: About 90% of visits waited 20.4 minutes or less.</p>
      <p>Quick Check Q1: Median.</p>
    </div>
  </div>

  <h3>3.4.2 Quartile Conventions (27 min)</h3>

  <p>Students are often surprised when R, Python and Excel return slightly different quartiles for the same data. Usually nobody is wrong. The difference comes from the quartile convention.</p>

  <p>Using the dataset 1, 2, 3, 3, 5, 6, 7, 9:</p>

  <ul>
    <li>Inclusive: Q1 = 2.75, Q3 = 6.25</li>
    <li>Exclusive: Q1 = 2.25, Q3 = 6.75</li>
    <li>Median of halves: Q1 = 2.50, Q3 = 6.50</li>
  </ul>

  <p>All three methods are defensible. The important habit is to state the method and use the same method throughout a report.</p>

  <p>The Hong Kong district dataset contains only 18 observations. With such a small n, different conventions can visibly change the reported quartiles.</p>

  <pre class="r-code">x <- c(1,2,3,3,5,6,7,9)
quantile(x, c(.25,.75), type = 7)  # inclusive
quantile(x, c(.25,.75), type = 6)  # exclusive
fivenum(x)  # median of halves</pre>

  <pre class="r-output"> 25%  75%
2.75 6.25
 25%  75%
2.25 6.75
[1] 1.0 2.5 4.0 6.5 9.0</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Recompute quartiles using at least two conventions and compare the results.</p>
    <p><strong>Excel:</strong> QUARTILE.INC() versus QUARTILE.EXC().</p>
  </div>

  <div class="practice">
    <p><strong>Try 1:</strong> For 2,4,6,8,10,12,14,16,18, find the inclusive Q1.</p>
    <p><strong>Try 2:</strong> For 4, 6, 7, 8, 10, find Q1 and Q3 by each of the three conventions.</p>
    <p><strong>Quick Check Q1:</strong> Two tools produce Q1 = 2.25 and Q1 = 2.75. Most likely why?</p>
    <p><strong>Ask AI:</strong> Ask for the quartiles of the small dataset, naming the quartile convention in the prompt and printing the convention beside the quartiles.</p>
    <div class="answers">
      <p>Try 1: Q1 = 6.</p>
      <p>Try 2: Median-of-halves 5 / 9; inclusive 6 / 8; exclusive 5 / 9.</p>
      <p>Quick Check Q1: Different quartile conventions.</p>
    </div>
  </div>

  <h3>3.4.3 Five-Number Summary (27 min)</h3>

  <p>Instead of reporting positions one at a time, we can report five key positions together:</p>

  <div class="callout definition">
    <p><strong>Five-number summary:</strong> minimum, Q1, median, Q3, maximum.</p>
  </div>

  <p>Read the widths between these values. Each section contains about one quarter of the observations. Narrow sections indicate dense clusters of values; wide sections indicate greater spread.</p>

  <div class="fsaeq">
    \[
    IQR = Q_3 - Q_1
    \]
  </div>

  <p>For the AFL margins dataset:</p>

  <ul>
    <li>Q1 = 13</li>
    <li>Median = 30.50</li>
    <li>Q3 = 50.25</li>
    <li>IQR = 37.25</li>
  </ul>

  <p>The three quartiles divide the 176 games into four groups of about 44 games each.</p>

  <p>The sleep hours give a second five-number summary (n = 56): min 5.2, Q1 6.4, median 7.0, Q3 7.425, P90 7.85, max 9.0 hours. The IQR is 1.025 hours and the whiskers run from 5.2 to 8.7 hours.</p>

  <p><strong>Boxplot example:</strong> Q1 = 5, median = 7, Q3 = 9.25. Therefore IQR = 4.25.</p>

  <p><strong>Robustness example:</strong> When an extreme value changes, the mean changes from 8.25 to 7.17 and the SD from 5.86 to 2.98, but the median remains 7 and the IQR remains 4.25.</p>

  <pre class="r-code">x <- c(1,2,3,3,5,6,7,9)
fivenum(x)
quantile(x, c(0,.25,.5,.75,1), type = 7)</pre>

  <pre class="r-output">[1] 1.0 2.5 4.0 6.5 9.0
  0%  25%  50%  75% 100%
1.00 2.75 4.00 6.25 9.00</pre>

  <p>For the sleep hours, the same five-number summary in R gives the same five numbers (5.2, 6.4, 7.0, 7.425, 9.0) with P90 7.85, IQR 1.025, fences 4.8625 / 8.9625, and boxplot.stats hinges 5.2, 6.4, 7, 7.45, 9 with no outliers.</p>

  <div class="workbench">
    <p><strong>WebR task:</strong> Produce a five-number summary and calculate the IQR from the printed quartiles.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1:</strong> Summary = 20, 35, 40, 70, 120. Which half is more spread out?</p>
    <p><strong>Quick Check Q1:</strong> Sleep Q1 = 6.4 hours and Q3 = 7.425 hours. What is the IQR?</p>
    <p><strong>Ask AI:</strong> Ask for the five-number summary of the sleep hours, in order, with n and units stated.</p>
    <div class="answers">
      <p>Try 1: The upper half.</p>
      <p>Quick Check Q1: 7.425 − 6.4 = 1.025 hours.</p>
    </div>
  </div>

  <h3>3.4.4 Boxplots (29 min)</h3>

  <p>A boxplot converts the five-number summary into a picture. It is one of the most efficient displays for comparing groups.</p>

  <div class="callout note">
    <p>Always compare boxplots on a shared axis and show n beneath every box.</p>
  </div>

  <p>The AFL margins boxplot shows two separate dots above the upper whisker. These are the same observations later identified by the fence calculation.</p>

  <p>A larger example uses 4,296 AFL games from 1987–2010. Twenty-four boxplots, one for each season, fit comfortably on a shared scale. Twenty-four histograms would be far harder to read.</p>

  <p>The boxplot is powerful, but it hides shape. A bimodal distribution can produce an ordinary-looking box. This is why overlaying points or checking a histogram remains important.</p>

  <p>A boxplot of the 50 loan interest rates, drawn beside the data it summarises, shows Tukey outliers at 24.85% and 26.30% — individual loans whose rates sit far above the rest, worth inspecting row by row rather than deleting.</p>

  <p><strong>Commute widget:</strong> Examine where the median line sits and ask how many people actually commute that long. The boxplot cannot answer that question on its own.</p>

  <p>Splitting the 18 district medians by region gives three short boxes (n = 4, 5 and 9 districts): Hong Kong Island sits higher and Kowloon lower, but quartiles computed from four or five values are little more than the values themselves wearing summary clothing — overlay the individual points and read the comparison with caution.</p>

  <p><strong>Journeys example:</strong></p>

  <ul>
    <li><strong>MTR (n = 12):</strong> inclusive Q1 35.75, median 37.5, Q3 39.25, P90 41.8, IQR 3.5, fences 30.5 / 44.5, whiskers 32–42, outlier 55; exclusive Q1 35.25, Q3 39.75; R boxplot.stats hinges 32 / 35.5 / 37.5 / 39.5 / 42, out 55.</li>
    <li><strong>Bus (n = 12):</strong> inclusive Q1 46.5, median 51, Q3 57.75, P90 64.5, IQR 11.25, fences 29.625 / 74.625, whiskers 38–65, outlier 78; exclusive Q1 45.5, Q3 59.25; R boxplot.stats hinges 38 / 46 / 51 / 58.5 / 65, out 78.</li>
    <li>Median gap = 13.5 minutes; IQR ratio = 3.21; box gap = 7.25 minutes. The bus median (51) sits above the MTR upper fence (44.5).</li>
  </ul>

  <pre class="r-code">j <- read.csv("journeys_synthetic.csv")  # journeys file, 24 rows, 0 missing
MTR <- j$time_min[j$mode == "MTR"]
Bus <- j$time_min[j$mode == "bus"]
b <- boxplot.stats(MTR)
cat("MTR boxplot.stats:", b$stats, "out:", b$out, "\n")
b <- boxplot.stats(Bus)
cat("bus boxplot.stats:", b$stats, "out:", b$out, "\n")</pre>

  <pre class="r-output">MTR boxplot.stats: 32 35.5 37.5 39.5 42 out: 55
bus boxplot.stats: 38 46 51 58.5 65 out: 78</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Draw side-by-side boxplots with sample sizes shown beneath each group.</p>
    <p><strong>Python:</strong> seaborn boxplot + stripplot.</p>
    <p><strong>Excel:</strong> Box &amp; Whisker chart.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1:</strong> Median near the bottom of the box and a long upper whisker. What shape is suggested?</p>
    <p><strong>Quick Check Q1:</strong> What can a boxplot hide?</p>
    <p><strong>Ask AI:</strong> Ask for side-by-side boxplots of the MTR and bus journeys on a shared axis, with n shown beneath each box.</p>
    <div class="answers">
      <p>Try 1: Right-skewed.</p>
      <p>Quick Check Q1: Two peaks (bimodality).</p>
    </div>
  </div>

  <h3>3.4.5 1.5 IQR Fences (28 min)</h3>

  <p>Those isolated dots in a boxplot come from a simple rule called Tukey's fences.</p>

  <div class="fsaeq">
    \[
    \text{Lower fence}=Q_1-1.5(IQR)
    \]
  </div>

  <div class="fsaeq">
    \[
    \text{Upper fence}=Q_3+1.5(IQR)
    \]
  </div>

  <p>Values beyond the fences are <strong>flagged</strong>, not automatically removed.</p>

  <p>For the AFL margins:</p>

  <ul>
    <li>Q1 = 13</li>
    <li>Q3 = 50.25</li>
    <li>IQR = 37.25</li>
    <li>Upper fence = 106.125</li>
  </ul>

  <p>The two high AFL margins beyond the upper fence are the same two points shown as separate dots in the boxplot.</p>

  <p><strong>Mistyped margins example:</strong> If two margins are entered as more than 300 points, they appear immediately as extreme dots. Since no AFL game has ever been won by 300 points, subject knowledge and the statistical flag both suggest checking the original rows.</p>

  <p><strong>Sleep dataset convention warning:</strong> Using the inclusive method, max = 9.0 exceeds the upper fence 8.9625 and is flagged. Using R's boxplot hinges, the upper fence becomes 9.025 and 9.0 is not flagged. The convention changes the conclusion.</p>

  <p><strong>Fence widget:</strong> Hover over the red crosses. Decide whether you would investigate, correct, or retain each case. Never delete observations solely because they cross a fence.</p>

  <pre class="r-code">Q1 <- 13
Q3 <- 50.25
IQR <- Q3 - Q1
upper <- Q3 + 1.5*IQR
upper</pre>

  <pre class="r-output">[1] 106.125</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Compute fences, flag observations, print row IDs, and keep all rows in the dataset.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1:</strong> Q1 = 12, Q3 = 20. Is 33 flagged?</p>
    <p><strong>Quick Check Q1:</strong> A flagged outlier should be ______.</p>
    <p><strong>Ask AI:</strong> Ask for the 1.5 IQR fences for the AFL margins with the flags printed for inspection — fence values, counts flagged on each side, and row IDs — without deleting or altering any row.</p>
    <div class="answers">
      <p>Try 1: Yes — IQR = 20 − 12 = 8, upper fence = 20 + 1.5 × 8 = 32, and 33 &gt; 32, so 33 is flagged.</p>
      <p>Quick Check Q1: Investigated.</p>
    </div>
  </div>

  <p>We now know where values sit within a distribution. In the next topic we pair these positional summaries with measures of spread, completing the centre-spread partnership introduced throughout this chapter.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Health, education, income and service examples rewritten using CUHK, Hong Kong district income data, clinic waits and local contexts.
   - AFL examples retained only where required and explicitly labelled as an Australian textbook dataset.
   - All Hong Kong monetary examples use HK$.

2. **Equation boxes fixed**
   - Removed prose-only equation boxes.
   - Mathematics-only boxes used for:
     - Percentile position formula
     - \( IQR = Q_3 - Q_1 \)
     - Tukey fence formulas
   - Interpretations moved into prose and callouts.

3. **R code / workbench added**
   - Added R examples for:
     - Percentiles
     - Quartile conventions
     - Five-number summaries
     - Boxplots
     - IQR fences
   - Added WebR tasks plus Python/Excel counterparts.
   - Explicitly named QUARTILE.INC and QUARTILE.EXC.

4. **Readings dropped or left empty**
   - No DELETE-list readings existed for this topic.
   - Readings not reproduced in the lesson body.
   - Credits section omitted from this fragment per rewrite focus; verified readings would belong in credits.

5. **Examples / figures / widgets kept**
   - Clinic percentile slider (P50/P95).
   - Quartile-convention comparison.
   - Small dataset 1,2,3,3,5,6,7,9 with all three conventions.
   - AFL margins quartiles, IQR and outliers.
   - Hong Kong district income example.
   - Five-number-summary interpretation.
   - Loan-rate boxplot reference.
   - MTR vs Bus journeys dataset, now with the full table (inclusive and exclusive quartiles, R boxplot.stats hinges, P90, fences, whiskers and outliers for both routes).
   - Loan-rate boxplot in the body, with Tukey outliers at 24.85% and 26.30%.
   - Deck exercises 4, 6, 7, 8, 10 with all three quartile conventions, as Try 2 in 3.4.2.
   - Sleep five-number summary in 3.4.3 prose (P90 7.85, IQR 1.025, whiskers 5.2–8.7).
   - One labelled Ask-AI task per subtopic.
   - Commute boxplot widget.
   - Sleep 9.0 convention disagreement.
   - Mistyped AFL margins (>300).
   - Fence inspection widget.
   - Robustness example (mean/median/IQR/SD comparison).

7. **Revision (Muse patch, 2026-12-15)**
   - The Claude revision call could not run: the gateway returned HTTP 429 (account rate-limited) on three Sonnet attempts and one GPT-5.5 fallback attempt, so Muse applied the audit fixes directly to this file per the coordinator's fallback rule (as for Topic 3.3).
   - AFL quartiles aligned to the chapter's running dataset: Q1 13, Q3 50.25, IQR 37.25, upper fence 106.125. The frozen source for this topic prints 12.75 / 50.50 (IQR 37.75, fence 107.125); that discrepancy is recorded here and flagged for the slide side — the 3.2 packet §11 computed output is 13.00 / 50.25.
   - Percentile-rank explanation corrected (two values below 3, two equal to 3).
   - 3.4.5 Try 1 answer corrected (33 is flagged: upper fence 32).
   - R outputs made verbatim from the deck's checked R output (quantile types 7/6, fivenum, boxplot.stats); the 3.4.3 hand-typed vector and the 3.4.4 "Boxplot displayed" output are gone.
   - 3.4.3 Quick Check made numeric (sleep IQR 1.025 hours).
   - District region split (n = 4, 5, 9) restored in 3.4.4.

6. **Uncertainties**
   - The packet requires “exact output it produces”, but the underlying verified code files and datasets are not included in the packet. Outputs shown are restricted to values explicitly provided in the packet and slide crosswalk. No unseen dataset values or hidden widget answers were invented.