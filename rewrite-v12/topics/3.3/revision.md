```html
<section class="lesson" data-topic="3.3">
  <h2>3.3 Measures of Centre</h2>

  <div class="fs15-deck">Companion slides for Topic 3.3 (Measures of Centre): <a href="slides/topics/W03/T3_3/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_3/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/OTZmOxxjOoc" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 3.2, you learned to look at a distribution before summarising it. You saw unimodal and bimodal shapes, long tails, skewness and outliers. The next question is unavoidable: where is the centre of that distribution?</p>

  <p><strong>Study time: about 52 minutes (3.3.1 31 · 3.3.2 21).</strong></p>

  <p>There is no single answer. Different measures of centre answer different questions. A good analyst chooses the centre that matches the purpose of the analysis and the shape of the data, then states that choice clearly.</p>

  <h3>3.3.1 Mean, Median, Mode, Trimmed and Weighted Means (31 min)</h3>

  <p>The word <strong>average</strong> is often used casually, but statistics provides several distinct measures of centre. They are not interchangeable.</p>

  <div class="callout definition">
    <p><strong>Mean:</strong> balance point of the data.</p>
    <p><strong>Median:</strong> middle value after sorting.</p>
    <p><strong>Mode:</strong> most common value or category.</p>
    <p><strong>Trimmed mean:</strong> mean after removing a proportion of observations from each tail.</p>
    <p><strong>Weighted mean:</strong> mean in which observations contribute according to specified weights.</p>
  </div>

  <p>Start with a small dataset:</p>

  <p>1, 2, 3, 3, 5, 6, 7, 9</p>

  <p>The mean is 4.5, the median is 4.0 and the mode is 3. Even in a dataset of only eight values, the three centres already disagree.</p>

  <div class="fsaeq">
  \[
  \bar{x}
  =
  \frac{1}{n}
  \sum_{i=1}^{n} x_i
  \]
  </div>

  <p>The sample mean uses every observation. Because every value contributes to the total, the mean is sensitive to unusually large or small observations.</p>

  <p>The Australian Football League textbook dataset provides a larger example. The first five winning margins were:</p>

  <p>56, 31, 56, 8, 32</p>

  <p>Their total is 183 points, giving a mean of 183/5 = 36.6 points.</p>

  <p>For the full 2010 season dataset (n = 176):</p>

  <ul>
    <li>Mean = 35.32 points</li>
    <li>Median = 30.50 points</li>
    <li>Mode = 3 points</li>
  </ul>

  <p>The mean exceeds the median, matching the right-skewed shape identified in Topic 3.2.</p>

  <p>A cited textbook summary of 50 loan interest rates reports a mean of 11.57% with a standard deviation of 5.05%. A mean on its own leaves the shape question open: without the median beside it, you cannot tell whether a few very high rates are pulling the mean upward.</p>

  <p>The mode becomes especially important when the variable is categorical rather than numerical. In the AFL finals dataset covering 1987–2010 — 400 teams — team names are nominal categories. A mean or median team name is meaningless. The only valid centre is the mode.</p>

  <p>The same principle applies to the CUHK survey transport variable. "MTR" is a meaningful mode. A mean transport mode does not exist.</p>

  <p>The median depends only on order. For the sorted values:</p>

  <p>8, 31, 32, 56, 56</p>

  <p>the middle value is 32. If an additional observation of 14 is added, the sorted list becomes:</p>

  <p>8, 14, 31, 32, 56, 56</p>

  <p>The median becomes (31 + 32)/2 = 31.5.</p>

  <p>The trimmed mean sits between the mean and the median. It keeps the arithmetic logic of the mean while reducing the influence of extremes.</p>

  <p>A synthetic set of 20 district figures (in thousands) shows trimming biting hardest: the largest value is 360, the next 130; the mean is 61.65, the median 39.0, and the 10% trimmed mean &mdash; two removed per end &mdash; is 44.0. Two extreme districts lift the ordinary mean more than 17 points above the trimmed mean, so reporting the mean alone would badly overstate the typical district.</p>

  <p>Consider the assay measurements:</p>

  <p>42, 45, 46, 47, 58 mg</p>

  <p>The mean is 47.6 mg. After removing the lowest and highest values, the 1-trimmed mean becomes 46.0 mg.</p>

  <p>The commute teaching dataset contains 13 rows, including one missing value coded as −99. After excluding the missing row:</p>

  <p>This is a small teaching file of its own, not the 58-valid survey commute variable from Topic 3.2 (mean 45.45 minutes) &mdash; the two files share a name and a theme, but their numbers must never be mixed.</p>

  <ul>
    <li>Valid n = 12</li>
    <li>Total commute time = 390 minutes</li>
    <li>Mean = 32.5 minutes</li>
    <li>Median = 27.5 minutes</li>
    <li>10% trimmed mean = 29.7 minutes</li>
    <li>Mode transport = MTR (7 of 13 rows)</li>
  </ul>

  <p>The disagreement between the mean and the trimmed mean suggests that longer commutes are pulling the ordinary mean upward.</p>

  <p>Weighted means answer a different question. Not every observation must contribute equally.</p>

  <div class="fsaeq">
  \[
  \bar{x}_w
  =
  \frac{\sum_i w_i x_i}
       {\sum_i w_i}
  \]
  </div>

  <p>Suppose each residence hall reports its own average sleep duration. Taking the simple mean of hall means gives every hall equal influence, regardless of size. Weighting by the number of students produces the student-level average.</p>

  <p>In the teaching example:</p>

  <ul>
    <li>Weighted mean sleep = 6.7 hours</li>
    <li>Unweighted mean of hall means = 7.0 hours</li>
  </ul>

  <p>Both calculations are correct. They answer different questions.</p>

  <p>The same warning applies to the Hong Kong district-income example. The mean of the 18 district median household incomes is HK$31,844 and the median of those district medians is HK$31,000. Neither quantity is the median income of Hong Kong households because districts are not weighted by the number of households they contain.</p>

  <p>The five centres side by side, for the commute teaching file, show why n belongs beside every centre:</p>

  <table>
    <tr><th>Centre</th><th>Value</th><th>n</th></tr>
    <tr><td>Mean</td><td>32.5 minutes</td><td>12</td></tr>
    <tr><td>Median</td><td>27.5 minutes</td><td>12</td></tr>
    <tr><td>Mode (transport)</td><td>MTR</td><td>12 valid of 13 rows</td></tr>
    <tr><td>10% trimmed mean</td><td>29.7 minutes</td><td>12</td></tr>
    <tr><td>Weighted mean</td><td colspan="2">Not defined here &mdash; it needs weights (see the halls example: 6.7 h weighted vs 7.0 h unweighted)</td></tr>
  </table>

  <pre class="r-code">x &lt;- c(1,2,3,3,5,6,7,9)

mean(x)
median(x)

mode_value &lt;- as.numeric(names(which.max(table(x))))
mode_value</pre>

  <pre class="r-output">[1] 4.5
[1] 4
[1] 3</pre>

  <pre class="r-code"># The 12 valid commute times total 390 minutes,
# so the mean is the total divided by n:
mean_commute &lt;- 390 / 12
mean_commute</pre>

  <pre class="r-output">[1] 32.5</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Compute the mean, median, mode, 10% trimmed mean and weighted mean for one variable. Display n beside every result. Then explain why the centres do or do not agree.</p>
    <p><strong>Python/Excel counterpart:</strong> Use <code>mean()</code>, <code>median()</code>, mode frequencies, trimmed calculations and weighted averages side by side in a single output table.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Find the median of 4, 8, 15, 16, 23, 42.</p>

    <div class="answers">
      <p>The two middle values are 15 and 16.</p>
      <p>Median = (15 + 16)/2 = 15.5.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> The assay values are 42, 45, 46, 47, 58 mg. What is the 1-trimmed mean, and why is it below the ordinary mean?</p>
    <div class="answers">
      <p>(45 + 46 + 47) / 3 = 46.0 mg. Removing the largest value (58) pulls the mean down; the ordinary mean is 47.6 mg.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to draft R code that reports all five centres together for one clearly named variable &mdash; mean, median, mode, trimmed mean and weighted mean &mdash; with n printed beside them. Check the code runs, that n is correct, and that the disagreements between the centres are described as information about shape, not as errors.</p>
  </div>

  <h3>3.3.2 When Each Centre Fails (21 min)</h3>

  <p>Learning how to calculate a centre is only the first step. The more important skill is recognising when a centre gives a misleading impression.</p>

  <div class="callout warning">
    <p>No measure of centre is universally best. The correct choice depends on the variable, the shape of the distribution and the decision being supported.</p>
  </div>

  <p>The mean performs poorly when a few observations are extremely large or small.</p>

  <p>Imagine monthly salaries:</p>

  <ul>
    <li>Eight staff members earn HK$18,000.</li>
    <li>One owner earns HK$270,000.</li>
  </ul>

  <p>The mean salary is HK$46,000, while the median salary is HK$18,000.</p>

  <p>A job applicant asking about a typical salary would probably prefer the median. An accountant estimating the total payroll must use the mean because:</p>

  <div class="fsaeq">
  \[
  \text{Total}
  =
  \bar{x}
  \times n
  \]
  </div>

  <p>This is the unique strength of the mean. Multiplying the median by n does not recover a meaningful total.</p>

  <p>The rent-drag example illustrates the same idea. As the highest rent increases from HK$13,000 to HK$80,000, the mean moves substantially while the median barely changes. The median depends on rank. The mean depends on magnitude.</p>

  <p>For skewed data, reporting both mean and median is often the most informative approach.</p>

  <p>The AFL margins dataset provides a textbook example:</p>

  <ul>
    <li>Mean = 35.32</li>
    <li>Median = 30.50</li>
    <li>n = 176</li>
  </ul>

  <p>The gap between the two centres is evidence of right skew. Reporting only one centre would hide that information. On the AFL histogram, the three centre lines tell the same story at a glance: the mode (3 points) sits far to the left, the median line (30.50) stands with the main body of the data, and the mean line (35.32) is pulled to the right by the long tail.</p>

  <p>The Hong Kong district-income example shows the same pattern:</p>

  <ul>
    <li>Mean district median income = HK$31,844</li>
    <li>Median district median income = HK$31,000</li>
  </ul>

  <p>The higher-income districts pull the mean upward.</p>

  <p>The median also has limitations. In a bimodal distribution, it may fall between two groups and describe nobody.</p>

  <p>Imagine two groups of footballers:</p>

  <ul>
    <li>Regular starters near 90 minutes per match.</li>
    <li>Substitutes near 10 minutes per match.</li>
  </ul>

  <p>A median around the middle of those two groups may represent neither type of player.</p>

  <p>The mode fails when there is no meaningful dominant value or when several modes occur simultaneously.</p>

  <p>The weighted mean fails when inappropriate weights are chosen or when the weights are not reported. A weighted result without stated weights cannot be reproduced.</p>

  <p>The housing-affordability lesson extends this idea to Hong Kong. A bank once divided median house prices by average incomes, mixing two different kinds of centre in a single ratio; because incomes are right-skewed, the average sits well above the median, which shrinks the ratio and flatters the result. The like-with-like rule is to set median against median (or mean against mean) and to say which centre was used. No Hong Kong price-to-income ratio is quoted here: the lesson is the matching rule, not a number.</p>

  <p>Consider another small dataset:</p>

  <p>2, 3, 3, 4, 8, 16</p>

  <ul>
    <li>Mean = 6</li>
    <li>Median = 3.5</li>
    <li>Mode = 3</li>
    <li>Trimmed mean = 4.5</li>
  </ul>

  <p>Each centre tells a different story. The disagreement itself is information about the shape.</p>

  <pre class="r-code">x &lt;- c(2,3,3,4,8,16)

mean(x)
median(x)

trimmed &lt;- mean(x, trim = 1/6)
trimmed</pre>

  <pre class="r-output">[1] 6
[1] 3.5
[1] 4.5</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Compare the mean and median before and after replacing the largest observation with a much larger value. Record which statistics change substantially and which remain stable.</p>
    <p><strong>Python/Excel counterpart:</strong> Recalculate the centres after modifying one extreme observation and compare the differences.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Daily customers over seven days are 120, 130, 125, 118, 122, 640, 127. Which centre would you report for a typical day? Which would you use for weekly stock planning?</p>

    <div class="answers">
      <p>Typical day: median, because the festival day is an extreme value.</p>
      <p>Weekly stock planning: mean, because total demand depends on the total number of customers.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> Eight staff earn HK$18,000 and one owner earns HK$270,000. What is the median salary, and why does it not change if the owner&rsquo;s salary doubles?</p>
    <div class="answers">
      <p>HK$18,000. The median depends on rank, and the owner is already the top-ranked salary; doubling it changes no rank.</p>
    </div>
  </div>

  <p>Topic 3.2 taught you to recognise shape. This topic showed how shape influences the choice of centre. The next topic moves from centre to position. Instead of asking where the middle lies, we will ask where any observation sits within the distribution through quartiles, percentiles and the boxplot.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Replaced generic salary and housing discussions with Hong Kong salary, rent and district-income contexts.
   - The Australian housing-affordability ratios (5.6 major cities / 4.3 national) are not carried as figures; the Hong Kong discussion states the like-with-like rule without inventing a Hong Kong ratio (packet §9).
   - Frozen-source discrepancy flagged, not silently fixed: the 3.3 frozen source prints the AFL mean as 35.30, but the computed value is 35.31818, i.e. 35.32 as in Topic 3.2. The revision uses 35.32 everywhere so the chapter's running dataset stays identical; the slide side should reconcile the two printed values.
   - Retained AFL examples only as explicitly labelled Australian textbook datasets.
   - Reframed the housing-affordability lesson as a general centre-mixing warning rather than reproducing Australian affordability ratios as if they were Hong Kong figures.
   - All currency references use HK$ unless tied to a textbook dataset.

2. **Equation boxes fixed**
   - Equation boxes contain mathematics only:
     - Sample mean formula.
     - Weighted mean formula.
     - Total = mean × n relationship.
   - Definitions and interpretation moved into prose and callouts.

3. **R code / workbench added**
   - Added R code and outputs for:
     - Mean, median and mode calculation.
     - Commute mean calculation.
     - Mean, median and trimmed mean comparison.
   - Added WebR workbench tasks for both subtopics.
   - Added Python/Excel counterpart guidance.

4. **Readings**
   - No DELETE-list readings existed.
   - Reading material omitted from lesson body and left for credits handling.

5. **Examples / figures / widgets kept**
   - AFL opening margins (56, 31, 56, 8, 32; mean 36.6).
   - AFL full dataset summaries (mean 35.32, median 30.50, mode 3).
   - Restored in the revision: loan interest rates (50 loans, mean 11.57%, SD 5.05%), the synthetic 20-district trimmed-mean example (mean 61.65, trimmed 44.0, median 39.0), the AFL finalists count (400 teams), the five-centres side-by-side table with n, and one Quick Check per subtopic plus the labelled Ask-AI task (the draft had Try 1 only).
   - AFL finalists categorical-mode example.
   - Hong Kong district median-income example (HK$31,844 mean, HK$31,000 median).
   - Rent-drag interpretation.
   - Job-applicant versus accountant centre-selection example.
   - Small dataset 1,2,3,3,5,6,7,9.
   - Commute dataset example (n = 12 valid, mean 32.5, median 27.5, trimmed mean 29.7).
   - Halls weighted-mean example (6.7 h versus 7.0 h).
   - Assay example (47.6 mg mean, 46.0 mg trimmed mean).
   - Exercise dataset 2,3,3,4,8,16 with required centre values.

6. **Uncertainties**
   - The packet references verified slide-deck code and datasets that were not directly available. R outputs were therefore limited to computations reproducible from packet-supplied values; the revision relabelled the commute R block honestly as total / n, since the 12 values are not in the packet. All R outputs were recomputed by the auditor in Python; R itself was not run on this VM.
   - Exact widget behaviour and visual layouts were preserved conceptually rather than implemented because no UI specification was supplied.
   - The deck exercise answer “combined mean 71” is not restored in the body: the packet gives the answer but no grouping from which to derive it, so inventing a grouping would violate the no-invention rule. The coordinator is asked to place it.