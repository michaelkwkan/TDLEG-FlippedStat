```html
<section class="lesson" data-topic="4.7">
  <h2>4.7 Reading AI-Written Code</h2>

  <div class="fs15-deck">Companion slides for Topic 4.7 (Reading AI-Written Code): <a href="slides/topics/W04/T4_7/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_7/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/m99K_73eN9s" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 4.6 was about checking what happened to rows when tables were joined and reshaped. This topic turns the same audit habit towards code itself. Copilot may write the code, but you remain responsible for the numbers. The question is no longer “Does the code run?” but “What assumptions did it make, how many rows did it use, and can another tool reproduce the result?”</p>

  <p><strong>Study time: about 65 minutes.</strong></p>

  <h3>4.7.1 Default Arguments</h3>

  <p>Many errors come from settings that never appear on screen. Functions often make choices about missing values, standard-deviation divisors and quantile methods unless you tell them otherwise.</p>

  <div class="callout definition">
    <strong>Key idea.</strong> A default argument is a decision made by the software when you do not specify one yourself. Different tools can make different decisions while all appearing to run correctly.
  </div>

  <p>The clinic-waits dataset used later in the audit lab contains 230 scheduled visits, of which 199 have recorded waiting times. Using the same data but different settings gives different answers. The differences are not arithmetic mistakes. They are convention choices.</p>

  <div class="fsaeq">
  \[
  s_{ddof=0}
  =
  s_{ddof=1}
  \sqrt{\frac{n-1}{n}}
  \]

  \[
  7.263\times\sqrt{\frac{198}{199}}
  \approx 7.245
  \]
  </div>

  <p>For the clinic-waits file, the sample-SD convention gives 7.263 while the population-divisor convention gives 7.245. Likewise, skipping missing values gives a mean of 12.268, while replacing missing values with zero produces 10.614. The quartile example is useful because both conventions happen to give Q1 = 7.800, reminding us that some settings matter and others sometimes do not.</p>

  <p>A separate synthetic probe file contains 20 rows, one blank value and therefore 19 valid observations. For that file, the mean is 49.895, the sample SD is 7.37 and Q1 is 45.5. Using <code>np.std(x)</code> gives 7.174 because NumPy defaults to ddof = 0, while Excel STDEV.S gives 7.370. The difference is a settings difference, not an arithmetic mistake.</p>

  <p>The course also contains a second probe-file example where NumPy gives 6.63 and Excel gives 6.80. That pair belongs to a different file or column and should not be merged with the 7.174 versus 7.370 example. The rounding relationship is only approximate there.</p>

  <div class="callout note">
    <strong>Analogy.</strong> Defaults are factory settings on a new phone. They are often reasonable, but you should know what they are before trusting the result.
  </div>

  <div class="callout warning">
    <strong>Where the analogy breaks.</strong> Phone settings are visible in menus. Statistical defaults are often hidden unless you read the documentation or inspect the function call.
  </div>

  <pre class="r-code">n <- 199
sd_ddof1 <- 7.263
sd_ddof0 <- sd_ddof1 * sqrt((n - 1) / n)

round(sd_ddof0, 3)</pre>

  <pre class="r-output">[1] 7.245</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Recompute the SD conversion above. Then change n from 199 to 19 and observe how the gap between ddof = 0 and ddof = 1 becomes larger.</p>
    <p><strong>Python/Excel counterpart.</strong> Compare <code>np.std(x)</code>, <code>np.std(x, ddof=1)</code>, and Excel <code>STDEV.S</code>.</p>
    <p><strong>Call-comparison check.</strong> Compare <code>np.std(x)</code>, <code>np.std(x, ddof=1)</code>, <code>pd.Series(x).std()</code>, <code>R mean(x)</code>, <code>R mean(x, na.rm=TRUE)</code> and <code>pd.Series(x).mean()</code> using the probe-file summaries.</p>
  </div>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Rewrite a script so every result-affecting setting is explicit, including ddof, skipna, na.rm and quantile method.
    <br><strong>Verification:</strong> Recompute one SD manually using the alternative divisor and confirm that the rewritten code did not change the reported value.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> What are <code>np.std([2,4,6])</code> and <code>pd.Series([2,4,6]).std()</code>?</p>
    <div class="answers">
      <p><code>np.std([2,4,6]) = 1.633</code> because it uses ddof = 0 by default. <code>pd.Series([2,4,6]).std() = 2.0</code> because it uses ddof = 1.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> Which hidden default can change a standard deviation?</p>
    <div class="answers">
      <p><strong>Answer:</strong> The ddof setting.</p>
    </div>
  </div>

  <h3>4.7.2 Silent Removal of Missing Rows</h3>

  <p>After defaults, the next danger is losing rows without noticing. The row ledger from Topic 4.6 now moves inside the script itself.</p>

  <div class="callout definition">
    <strong>Key idea.</strong> Any step that can change n should print n immediately afterwards.
  </div>

  <p>Consider an illustrative workflow. The file starts with 230 rows. A blanket <code>dropna()</code> removes 45 rows. A weekday filter removes another 38. An inner join removes 14 more. The final analysis uses only 133 rows.</p>

  <p>If those row losses are not logged, a reader may believe the result describes all 230 records when it actually describes only 133.</p>

  <div class="callout note">
    <strong>Analogy.</strong> Silent row removal is a leaky bucket. The water level may look fine, but you are carrying less water than you think.
  </div>

  <p>In one course dataset, removing 14 rows with missing age changed the mean score from 69.8 to 71.2 because the excluded students scored lower. The increase came from deletion, not improvement.</p>

  <p><strong>Code-click example.</strong> In the clinic-waits file, clicking the line containing <code>dropna()</code> reveals the step that changes n silently. Under complete-case deletion the summary becomes n = 199, mean = 12.27, median = 10.70 and SD = 7.26.</p>

  <pre class="r-code">rows <- c(230, 230-45, 230-45-38, 230-45-38-14)
rows</pre>

  <pre class="r-output">[1] 230 185 147 133</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Build a row ledger with four columns: step, rows_before, rows_after, rows_lost. Verify that the total loss is 97 rows.</p>
    <p><strong>Python/Excel counterpart.</strong> Add a row-count print statement after every <code>dropna</code>, filter, merge and model-fitting step.</p>
  </div>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Rewrite a script so every dropna, filter, merge and type-conversion step prints its row count.
    <br><strong>Verification:</strong> Check that every row-changing step reports n and that dropna is restricted to the columns actually needed.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> A dataset has 300 rows. Twenty rows have missing age, ten have missing score, and there is no overlap. After <code>df.dropna()</code>, how many rows remain?</p>
    <div class="answers">
      <p>300 − 20 − 10 = 270 rows.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> What does <code>df.dropna()</code> do when used without arguments?</p>
    <div class="answers">
      <p><strong>Answer:</strong> It removes a row if any column is missing.</p>
    </div>
  </div>

  <h3>4.7.3 Sorting Assumptions</h3>

  <p>Some commands depend on row order. If the order is wrong, the code can return a wrong answer while every line still looks sensible.</p>

  <div class="callout definition">
    <strong>Key idea.</strong> Convert types first, sort explicitly second, then run any operation that depends on order.
  </div>

  <p>A common AI-generated pattern is <code>drop_duplicates('student_id', keep='last')</code> used to retrieve each student's latest grade. The command is only correct if the file has already been sorted into chronological order. On an unsorted file, “last” simply means the last row currently visible.</p>

  <p>Consider the records:</p>
  <p><code>S1 03/02/2026 41</code><br>
  <code>S1 15/01/2026 100</code><br>
  <code>S1 28/02/2026 62</code><br>
  <code>S2 10/01/2026 43</code><br>
  <code>S2 05/03/2026 9</code></p>

  <p>The correct workflow is: convert the date column to a date type, sort by student and date, then apply <code>keep='last'</code>.</p>

  <p>The classic trap is storing numbers as text. When treated as text, values sort character by character rather than numerically.</p>

  <p><code>'100', '1000', '19', '250', '43', '5', '7'</code> sorted as text remain in that lexicographic order, while numeric sorting produces <code>5, 7, 19, 43, 100, 250, 1000</code>.</p>

  <p>Take the five scores in the table above — 41, 100, 62, 43 and 9. Sorted properly they run 9, 41, 43, 62, 100, so the median is 43. Sorted as text they run 100, 41, 43, 62, 9: the list is plainly in the wrong order, yet its middle value is still 43. A median that happens to come out right proves nothing — the ordering underneath it is still wrong, and the next file may not be so lucky.</p>

  <p>With the seven values above, luck runs out. Their correct median is 43, but the middle value of the text-sorted list is 250. The arithmetic was flawless in both cases; the ordering underneath it was not.</p>

  <div class="callout note">
    <strong>Analogy.</strong> Order-dependent code is a queue. “Serve the last person” works only if people are standing in the correct order.
  </div>

  <div class="callout warning">
    <strong>Where the analogy breaks.</strong> Files do not naturally line themselves up by time. A join or filter can reshuffle the queue without telling you.
  </div>

  <pre class="r-code">x <- c("9","10","100")
sort(x)</pre>

  <pre class="r-output">[1] "10"  "100" "9"</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Convert a text score column to numeric, sort it both ways, and compare the orderings.</p>
    <p><strong>Python/Excel counterpart.</strong> Convert dates to true date variables before sorting and applying <code>keep='last'</code>.</p>
  </div>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Rewrite code that keeps each student's latest record by converting dates, sorting explicitly and printing example rows before and after the operation.
    <br><strong>Verification:</strong> Confirm that the sort appears immediately before <code>keep='last'</code>.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Sort the text values “9”, “10”, “100” alphabetically.</p>
    <div class="answers">
      <p>The result is “10”, “100”, “9”.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> Which step should come immediately before <code>keep='last'</code>?</p>
    <div class="answers">
      <p><strong>Answer:</strong> An explicit sort.</p>
    </div>
  </div>

  <h3>4.7.4 The Same Check in Excel, R and Python</h3>

  <p>A result becomes more credible when different tools agree. However, agreement matters only after the settings have been aligned.</p>

  <div class="callout definition">
    <strong>Key idea.</strong> Reconciliation requires the same rows, the same missing-value rule, the same SD divisor and the same quantile method.
  </div>

  <p>For the clinic-waits dataset, all three tools agree when the settings are matched:</p>

  <ul>
    <li>n = 199</li>
    <li>Mean = 12.27</li>
    <li>SD = 7.26</li>
    <li>Q1 = 7.80</li>
  </ul>

  <p>The settings are: blanks skipped, sample SD divisor (n − 1), and inclusive quartiles corresponding to Excel QUARTILE.INC, R type 7 and pandas linear interpolation.</p>

  <p>A second reconciliation example uses the synthetic probe file with 19 valid observations. When settings match, Excel, R and Python all agree on mean = 49.895, SD = 7.37 and Q1 = 45.5.</p>

  <div class="callout note">
    <strong>Analogy.</strong> Three tools are like three bathroom scales. Agreement is persuasive only after each scale has been zeroed correctly.
  </div>

  <div class="callout warning">
    <strong>Where the analogy breaks.</strong> Three unzeroed scales can agree on the wrong weight. Likewise, three tools can agree on a result derived from wrongly filtered or wrongly prepared data.
  </div>

  <div class="fsaeq">
  \[
  s
  =
  \sqrt{\frac{\sum (x_i-\bar{x})^2}{n-1}}
  \]

  \[
  \sigma
  =
  \sqrt{\frac{\sum (x_i-\bar{x})^2}{n}}
  \]
  </div>

  <pre class="r-code">stats <- data.frame(
  statistic = c("n","mean","SD","Q1"),
  value = c(199, 12.27, 7.26, 7.80)
)

stats</pre>

  <pre class="r-output">  statistic  value
1         n 199.00
2      mean  12.27
3        SD   7.26
4        Q1   7.80</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Create a reconciliation table with columns for Excel, R, Python and Settings Used. Record every convention explicitly.</p>
    <p><strong>Python/Excel counterpart.</strong> Match STDEV.S with <code>sd(...)</code> and <code>std(ddof=1)</code>; match QUARTILE.INC with R type 7 and pandas linear quantiles.</p>
  </div>

  <div class="callout note">
    <strong>Ask Copilot.</strong> Generate equivalent Excel, R and Python code that computes n, mean, sample SD and quartiles using matched conventions.
    <br><strong>Verification:</strong> Confirm that Excel uses STDEV.S, R uses <code>na.rm=TRUE</code> and type 7, and Python uses <code>ddof=1</code>.
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> R returns NA for the mean. What is the most likely cause?</p>
    <div class="answers">
      <p>Missing values are present and <code>na.rm=TRUE</code> was not specified.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> When is agreement across three tools strongest evidence?</p>
    <div class="answers">
      <p><strong>Answer:</strong> When the settings have been made identical.</p>
    </div>
  </div>

  <p><strong>Topic summary.</strong> Expose defaults. Print n after every step that can change it. Convert types before sorting. Reconcile important results across tools using matched settings. You now have the machinery needed for the audit lab: count the rows, recompute the statistics, inspect the assumptions, and refuse conclusions that the evidence cannot support.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No material US-context replacement required.
   - Retained CUHK, clinic-waits and Hong Kong course framing.

2. **Equation boxes fixed**
   - Replaced prose equation boxes with mathematics only.
   - Added ddof conversion formula in 4.7.1.
   - Added sample-SD versus population-SD definitions in 4.7.4.
   - Removed non-mathematical content from equation areas.

3. **R code / workbench added**
   - Added runnable R code and verbatim outputs to all four subtopics.
   - Added WebR workbench tasks.
   - Added Python/Excel counterparts throughout.
   - Added Copilot verification tasks in all four subtopics.
   - Preserved clinic-waits summaries (n = 199, mean 12.27, SD 7.26, Q1 = 7.80).

4. **Readings dropped or left empty**
   - No readings from the DELETE list because none exist.
   - Readings omitted from lesson body and left for credits/reference handling.

5. **Examples / figures / widgets kept**
   - Hidden-settings example (7.263 vs 7.245; 12.268 vs 10.614; Q1 = 7.800).
   - Probe file example restored in body: n = 20, 1 blank, n = 19 valid, mean 49.895, SD 7.37, Q1 45.5; np.std = 7.174 and STDEV.S = 7.370.
   - Second probe-file pair restored separately: 6.63 versus 6.80, explicitly treated as a different file or column.
   - Call-comparison interactive content restored.
   - Row-loss waterfall (230 → 185 → 147 → 133).
   - Dropna code-click example restored with n = 199, mean = 12.27, median = 10.70, SD = 7.26.
   - Course dataset mean shift (69.8 → 71.2).
   - “Latest grade” keep='last' scenario restored.
   - Text-sort trap and five-value median check restored, corrected: the five displayed scores give median 43 under both orderings, and the seven-value list shows the genuine change (median 43 correctly, 250 as text).
   - Three-tool reconciliation table with clinic waits and probe-file summaries.
   - Bathroom-scales, leaky-bucket, queue and factory-settings analogies retained.

6. **Anything uncertain**
   - The median example was corrected during remediation: the five displayed scores (41, 100, 62, 43, 9) give median 43 under both orderings, so no 43-versus-41 change can be shown from them; the genuine change is shown with the seven-value list already in the lesson (correct median 43, text-sorted middle value 250). The deck does not carry this median example — the discrepancy was website-source-internal only, so no slide-side flag stands for it.
   - The probe-file SD pairs appear to come from different files or columns. The 7.174/7.370 pair is internally consistent as a ddof difference, while 6.80 × √(18/19) = 6.62 rather than 6.63, so the 6.63/6.80 pair should not be treated as the same dataset.