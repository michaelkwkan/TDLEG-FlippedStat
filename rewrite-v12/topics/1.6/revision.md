```html
<section class="lesson" data-topic="1.6">
  <h2>1.6 Excel Verification Workbench</h2>

  <div class="fs15-deck">Companion slides for Topic 1.6 (Excel Verification Workbench): <a href="slides/topics/W01/T1_6/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_6/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/yrnpK-lii1c" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 1.5 you learned why a fluent answer is not evidence. This topic gives you a referee. When Copilot reports a number, Excel provides an independent calculation that you can inspect cell by cell. The aim is not to replace AI. The aim is to give you a method for catching mistakes before they become conclusions.</p>

  <p><strong>Study time: about 65 minutes.</strong></p>

  <h3>1.6.1 Core Functions</h3>

  <p>The fastest way to check an AI summary is to compute a small set of reference values yourself. In this course those reference values come from a handful of Excel functions.</p>

  <div class="callout definition">
    <p><strong>=COUNT(range)</strong>: counts numeric cells only.</p>
    <p><strong>=COUNTA(range)</strong>: counts non-empty cells.</p>
    <p><strong>=COUNTBLANK(range)</strong>: counts blank cells.</p>
    <p><strong>=AVERAGE(range)</strong>: arithmetic mean.</p>
    <p><strong>=MEDIAN(range)</strong>: median.</p>
    <p><strong>=STDEV.S(range)</strong>: sample SD (divides by n − 1).</p>
    <p><strong>=STDEV.P(range)</strong>: population SD (divides by n). Picking the wrong one of the pair is an H3 calculation error — AI tools often do exactly that, so check which one was used whenever an SD is reported.</p>
    <p><strong>=MIN(range)</strong> and <strong>=MAX(range)</strong>: extremes.</p>
  </div>

  <p>Your first check should always be the count. A surprising number of disagreements come from missing values rather than arithmetic.</p>

<div class="callout note">
    <p><strong>Picture it.</strong> The core functions are like a pocket torch: they show what is in the data. The picture breaks down because a torch shows what is there, not why it is there — the functions report values, they do not explain them.</p>
  </div>

  <p>For the commute dataset used throughout this chapter, the Excel reference values are reported as:</p>

<figure>
    <figcaption><strong>Figure: Excel reference-values chart for the 60 commute times</strong></figcaption>
    <p>AVERAGE 43.92, MEDIAN 47.00, STDEV.S 18.32, MIN 3.00, MAX 72.00 minutes, with COUNT 60.</p>
  </figure>

  <ul>
    <li>=COUNT(B2:B61) = 60</li>
    <li>=AVERAGE(B2:B61) = 43.92</li>
    <li>=MEDIAN(B2:B61) = 47.00</li>
    <li>=STDEV.S(B2:B61) = 18.32</li>
    <li>=MIN(B2:B61) = 3</li>
    <li>=MAX(B2:B61) = 72</li>
  </ul>

  <p>The mean lies below the median. That does not prove anything by itself, but it hints that a few very short commutes may be pulling the mean downward.</p>

  <p>The district file provides another useful check. The district-name column contains text. Therefore:</p>

  <ul>
    <li>=COUNTA(district column) = 18</li>
    <li>=COUNT(district column) = 0</li>
  </ul>

  <p>The function is working correctly in both cases. The question being asked is different.</p>

<p>Remember the rule behind this: a blank means "not recorded", not zero.</p>

  <h4>Worked Example: The Score File</h4>

  <p>The score file contains twenty rows, one of which is blank.</p>

  <pre class="r-code">score <- c(52,47,61,NA,44,39,58,50,47,53,
           41,66,49,45,38,57,52,48,46,55)

sum(score, na.rm = TRUE)
sum(!is.na(score))
mean(score, na.rm = TRUE)
sum(is.na(score))
sum(score, na.rm = TRUE)/20</pre>

  <pre class="r-output">[1] 948
[1] 19
[1] 49.89474
[1] 1
[1] 47.4</pre>

  <p>The sum is 948 either way. The disagreement comes entirely from the divisor. Dividing by 19 recorded values gives 49.8947. Dividing by 20 after treating the blank as zero gives 47.40 — the blank-as-zero error, H1. This is the same disagreement introduced in Topic 1.5.</p>

  <div class="fsaeq">
\[
\frac{948}{19}=49.8947
\]

\[
\frac{948}{20}=47.40
\]
  </div>

  <figure>
    <figcaption><strong>Figure: Formula-evaluation interactive for the score file</strong></figcaption>
    <p>Type =COUNT(A2:A21), =AVERAGE(A2:A21), =COUNTBLANK(A2:A21), =MEDIAN(A2:A21) and =STDEV.S(A2:A21) and watch each result appear: AVERAGE gives 49.8947, against the AI's 47.40.</p>
  </figure>

  <div class="workbench">
    <p><strong>WebR task.</strong> Re-run the code above. Then replace the blank with 0 and observe which values change and which do not.</p>
    <p><strong>Excel counterpart.</strong> Compute =COUNT, =COUNTBLANK and =AVERAGE on the same range and compare the results.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> COUNTA = 20 but COUNT = 18. What does that tell you?</p>
    <p><strong>Quick Check.</strong> If =COUNTBLANK(A2:A21) returns 3, what is the non-blank count?</p>
  </div>

  <div class="answers">
    <p>There are 20 non-empty cells but only 18 numeric values. Two entries are either text or otherwise non-numeric.</p>
    <p>17.</p>
  </div>

  <h3>1.6.2 Analysis ToolPak</h3>

  <p>Once you can compute reference values yourself, Excel can automate the process. The Analysis ToolPak produces a descriptive-statistics table and histograms in a few clicks. Convenience helps, but it does not replace checking.</p>

  <div class="callout note">
    <p>Enable the ToolPak through File → Options → Add-ins → Excel Add-ins → Analysis ToolPak.</p>
    <p>After activation, use Data → Data Analysis.</p>
  </div>

  <p>When you run Descriptive Statistics, read the Count row first. If Count does not match your expected n, stop and investigate before reading anything else.</p>

<div class="callout note">
    <p><strong>Picture it.</strong> The ToolPak is like a vending machine: it gives whatever is in the tray. The picture breaks down because the machine gives no assurance that you chose the right column, the right rows, or the right tool.</p>
  </div>

  <p>The ToolPak also reports Standard Error. This is not another name for the SD.</p>

  <div class="fsaeq">
\[
SE=\frac{s}{\sqrt{n}}
\]

\[
SE=\frac{18.32}{\sqrt{60}}\approx 2.37
\]
  </div>

  <p>For the commute dataset, the reported SD is 18.32 and n = 60, so the standard error is approximately 2.37.</p>

  <p>Remember that ToolPak output is static. If the data change, the table does not update automatically. Re-run the tool after every edit.</p>

<p>The Histogram tool needs the same suspicion. Slide the bin width from 2 to 20 minutes and watch the picture change: at which width do the short walking commutes disappear? Always report the bin width you used, because the same data tell a different story at different widths.</p>

  <figure>
    <figcaption><strong>Figure: Histogram bin-width slider</strong></figcaption>
    <p>Same commute data, bin width from 2 to 20 minutes; the story changes with the width.</p>
  </figure>

  <div class="workbench">
    <p><strong>Ask-AI task.</strong> Paste a ToolPak table into Copilot and ask for a plain-language explanation of each row. Do not ask Copilot to recompute the numbers.</p>
    <p>Check that it explains Standard Error as SD/√n and does not invent an interpretation of kurtosis beyond the plain description that it measures how heavy the tails are.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> The ToolPak reports Count = 19 although your worksheet contains 20 rows. Why might that happen?</p>
    <p><strong>Quick Check.</strong> Standard Error equals what?</p>
  </div>

  <div class="answers">
    <p>One row may be blank or non-numeric, so it was excluded from the calculation.</p>
    <p>SD divided by √n.</p>
  </div>

  <h3>1.6.3 Pivot Tables</h3>

  <p>Reference values describe one variable at a time. Pivot tables help you examine relationships between variables.</p>

  <div class="callout definition">
    <p>Rows contain categories of one variable.</p>
    <p>Columns contain categories of another variable.</p>
    <p>Values usually contain counts or averages.</p>
  </div>

  <p>Suppose you cross-tabulate transport mode (MTR, Bus, Minibus, Walk) against residence (Hall, Home). Before interpreting any pattern, check that the grand total equals n = 60.</p>

<div class="callout note">
    <p><strong>Picture it.</strong> A PivotTable is a sorting tray for coins: pour in the jar, coins drop into labelled slots, and you count each slot. The picture breaks down because the tray sorts purely by labels — if the labels are inconsistent, "Sci" in some rows and "Science" in others, the same kind of coin lands in different slots.</p>
  </div>

  <figure>
    <figcaption><strong>Figure: Pivot chart, mode × residence (total 60)</strong></figcaption>
    <p>Home and Hall bars for each mode — MTR, Bus, Minibus, Walk — with the grand total equal to 60.</p>
  </figure>

  <p>If the total is wrong, look for missing values or inconsistent labels. A category labelled "MTR " with a trailing space is different from "MTR".</p>

  <p>A "(blank)" row is often useful. It warns you that some records are incomplete.</p>

<p>Now read the table by rows. Which transport mode has no hall residents at all, and which mode has no home-dwellers? What do those two empty cells suggest about how residence and mode go together in this group?</p>

  <p>Pivot tables are also a reminder that averages should travel with counts. A faculty satisfaction mean of 3.9 may sound impressive. If it comes from only six students, it deserves much more caution than a similar mean based on sixty students.</p>

  <div class="workbench">
    <p><strong>Excel task.</strong> Build a PivotTable with Mode in Rows, Residence in Columns and ID counted in Values. Confirm that the grand total equals 60.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Your PivotTable shows both "Science" and "science ". What happened?</p>
    <p><strong>Quick Check.</strong> Which setting produces row percentages?</p>
  </div>

  <div class="answers">
    <p>The labels are inconsistent. Clean the text, refresh the PivotTable and confirm that the categories merge correctly.</p>
    <p>Show Values As → % of Row Total.</p>
  </div>

  <h3>1.6.4 Checking on a Hand-Calculable Subset</h3>

  <p>Excel checks the full dataset. A hand-calculable subset checks the method itself. Choose a small group of rows that you can verify personally.</p>

<div class="callout note">
    <p><strong>Picture it.</strong> Checking a subset is like tasting one dumpling from the steamer. The picture breaks down in both directions: one good dumpling does not guarantee the batch, but one bad dumpling tells you the recipe is wrong.</p>
  </div>

  <p>The subset should include awkward cases: ties, extreme values and missing values. Those are exactly the situations where errors appear.</p>

  <h4>Worked Example: Eight-Row Subset</h4>

  <p>Values: 52, 72, 48, 35, 35, 27, 3, 36.</p>

  <pre class="r-code">subset8 <- c(52,72,48,35,35,27,3,36)

sum(subset8)
mean(subset8)
median(subset8)</pre>

  <pre class="r-output">[1] 308
[1] 38.5
[1] 35.5</pre>

  <div class="fsaeq">
\[
52+72+48+35+35+27+3+36=308
\]

\[
\bar{x}=\frac{308}{8}=38.5
\]
  </div>

  <p>The 3-minute commute sits far below the rest of the values. The mean moves towards that extreme value more than the median does.</p>

<figure>
    <figcaption><strong>Figure: 8-row subset chart</strong></figcaption>
    <p>Values 52, 72, 48, 35, 35, 27, 3, 36, with the mean 38.50 in green and the median 35.5 in magenta.</p>
  </figure>

  <h4>Five-Row Missing-Value Check</h4>

  <pre class="r-code">mini <- c(52,47,61,NA,44)

sum(mini, na.rm = TRUE)
mean(mini, na.rm = TRUE)
sum(mini, na.rm = TRUE)/5</pre>

  <pre class="r-output">[1] 204
[1] 51
[1] 40.8</pre>

  <p>The correct mean is 51.0 because only four values were recorded. The value 40.8 appears only when the blank is incorrectly treated as zero — the same H1 error as in the full score file.</p>

  <p>A smaller practice example makes the same point.</p>

  <pre class="r-code">x <- c(10,0,NA,20,30)

mean(x, na.rm = TRUE)
sum(x, na.rm = TRUE)/5</pre>

  <pre class="r-output">[1] 15
[1] 12</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Modify one value in the subset and verify the new mean by hand before trusting the software output.</p>
    <p><strong>Ask-AI task.</strong> Request Python code that prints the first five rows, reports missing values and computes the mean ignoring missing values. Check that the code prints the rows, the count used and the missing-value rule.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> For the values 10, 0, blank, 20, 30, compute the mean ignoring the blank and the mean treating the blank as zero.</p>
    <p><strong>Quick Check.</strong> Why include a blank in a test subset?</p>
  </div>

  <div class="answers">
    <p>Ignoring the blank: 15. Treating the blank as zero: 12.</p>
    <p>To test how the software handles missing values.</p>
  </div>

  <p>By the end of this topic you have a referee: Excel formulas, ToolPak summaries, PivotTables and hand-calculable subsets. In the next topic you will carry the same verification habits into R and Python, where every calculation becomes visible as code.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-default examples were retained.
   - Kept Hong Kong district file, CUHK commute survey, MTR/Bus/Minibus examples and HK-focused contexts.

2. **Equation boxes fixed**
   - Replaced prose equation boxes with mathematics only:
     - \(948/19=49.8947\)
     - \(948/20=47.40\)
     - \(SE=s/\sqrt{n}\)
     - \(18.32/\sqrt{60}\approx2.37\)
     - \(308/8=38.5\)
   - Function explanations, menu paths and warnings moved to prose.

3. **R code / workbench added**
   - Added runnable R code and outputs for:
     - Score-file checks (sum, count, mean, blank count).
     - 8-row subset (sum, mean, median).
     - Rows 2–6 subset (51.0 versus 40.8).
     - Try-1 values (15 versus 12).
   - Added WebR tasks and Excel-focused verification activities.

4. **Readings dropped or left empty**
   - No readings included in lesson body.
   - No DELETE-list readings existed.
   - FS-M4, FS-M5 and FS-M6 treated as internal FlippedStat material and not presented as readings.

5. **Examples / figures / widgets kept**
   - Commute reference values (43.92, 47.00, 18.32, 3, 72).
   - District file COUNT versus COUNTA example.
   - Score-file referee example (948, 49.8947, 47.40, COUNT 19, COUNTBLANK 1).
   - ToolPak and histogram/bin-width discussion.
   - PivotTable mode × residence example and total n = 60 check.

   - All four analogies restored with their limitations: core functions as a pocket torch, ToolPak as a vending machine, PivotTable as a sorting tray for coins, subset check as tasting one dumpling.
   - STDEV.S vs STDEV.P contrast restored, with the wrong-choice error named H3; the blank-as-zero error named H1 in 1.6.1 and 1.6.4.
   - Histogram bin-width exercise restored (slide 2 to 20 minutes; always report the bin width used).
   - Pivot task restored: which mode has no hall residents, and which has no home-dwellers.
   - Kurtosis check restored by name in the 1.6.2 Ask-AI task.
   - All five figures/widgets named in place: reference-values chart, formula-evaluation interactive, histogram bin-width slider, pivot chart mode × residence, 8-row subset chart.
   - Science mean satisfaction 3.9 with n = 6 caution.
   - Hand-calculable subset (52, 72, 48, 35, 35, 27, 3, 36).
   - Rows 2–6 missing-value example.
   - Five-value practice example (10, 0, blank, 20, 30).

6. **Uncertainties**
   - The frozen source references interactive widgets and hidden hint/answer panels whose exact UI behaviour is not fully specified in the packet. Their instructional substance was preserved, but not the original interactive implementation.
   - The 60-commute reference values were presented exactly as reported and were not recomputed because no raw data were supplied.