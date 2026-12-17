```html
<section class="lesson" data-topic="3.1">
  <h2>3.1 Tables, Rates and Percentages</h2>

  <div class="fs15-deck">Companion slides for Topic 3.1 (Tables, Rates and Percentages): <a href="slides/topics/W03/T3_1/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_1/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/9C-rVb25ZDI" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 2.8, you checked how the Week 1 survey was collected and where bias might enter. We now begin describing one variable honestly. Before we draw a histogram, calculate a mean or discuss spread, we must answer a simpler question: what values occurred, and how often?</p>

  <p><strong>Study time: about 135 minutes (3.1.1 29 · 3.1.2 27 · 3.1.3 28 · 3.1.4 25 · 3.1.5 26).</strong></p>

  <p>This topic introduces the counting tools that support the rest of W3. Every percentage in this chapter depends on a denominator. Every denominator must answer the question: <strong>among whom?</strong></p>

  <h3>3.1.1 Frequency and Relative Frequency (29 min)</h3>

  <p>The first description of a categorical variable is a count. A <strong>frequency</strong> is the number of rows in a category. A <strong>relative frequency</strong> expresses that count as a share of the total.</p>

  <div class="callout definition">
    <p>Always report the total number of rows (<strong>n</strong>). If missing values exist, show them explicitly. A percentage without a visible denominator cannot be checked.</p>
  </div>

  <p>In the synthetic 60-row CUHK survey dataset, transport mode was recorded for every student. The frequencies are:</p>

  <ul>
    <li>MTR: 28</li>
    <li>Bus: 19</li>
    <li>Minibus: 7</li>
    <li>Walk: 6</li>
  </ul>

  <p>MTR is the most common category, accounting for 28 of 60 students. Converting counts to percentages changes the scale but not the ordering.</p>

  <div class="fsaeq">
  \[
  \text{Relative frequency}
  =
  \frac{\text{Count}}{n}
  \]
  </div>

  <p>The same idea appears in the faculty variable:</p>

  <ul>
    <li>Arts: 13 (21.7%)</li>
    <li>Business: 13 (21.7%)</li>
    <li>Social Science: 11 (18.3%)</li>
    <li>Engineering: 10 (16.7%)</li>
    <li>Medicine: 7 (11.7%)</li>
    <li>Science: 6 (10.0%)</li>
  </ul>

  <p>Notice that these percentages describe the composition of the 60 survey rows, not the composition of CUHK as a whole.</p>

  <p>The same warning matters when using Hong Kong district data. A table showing 4 districts on Hong Kong Island, 5 in Kowloon and 9 in the New Territories counts <strong>districts</strong>, not people. A share of districts is not a share of population.</p>

  <p>A second warning comes from small totals. Ten utterances from the UK children's programme <em>In the Night Garden</em> break down as Upsy-Daisy 4, Makka-Pakka 4 and the Tombliboos 2 &mdash; and Makka-Pakka says &ldquo;onk&rdquo; twice. With a total of only 10, one extra utterance would move a share by 10 percentage points, so percentages from tiny totals deserve a warning, not a headline.</p>

  <pre class="r-code">transport &lt;- c(MTR = 28, Bus = 19, Minibus = 7, Walk = 6)
freq_table &lt;- data.frame(
  Count = transport,
  Relative = round(transport / sum(transport), 3)
)
freq_table</pre>

  <pre class="r-output">        Count Relative
MTR        28    0.467
Bus        19    0.317
Minibus     7    0.117
Walk        6    0.100</pre>

  <p>Excel counterpart: <code>COUNTIF</code> for the counts, then divide each count by the total for the relative frequencies.</p>

  <div class="workbench">
    <p><strong>WebR task:</strong> Add a missing-value category with count = 3. Recalculate the relative frequencies using n = 63. Compare the results with the original table and identify which denominator changed.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Satisfaction counts are 4, 9, 14, 10 and 3 for ratings 1–5. What share rated 3 or below?</p>
    <div class="answers">
      <p>(4 + 9 + 14) / 40 = 27 / 40 = 0.675 = 67.5%</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> Arts and Business together account for how many of the 60 survey students, and what share is that?</p>
    <div class="answers">
      <p>13 + 13 = 26 students; 26 / 60 = 0.433 = 43.3%.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to build a frequency table for the transport variable that keeps missing values visible as their own category, then check its table against the counts in this subtopic (MTR 28, Bus 19, Minibus 7, Walk 6) and its denominator (n = 60). Correct any count or denominator it gets wrong before using the table.</p>
  </div>

  <h3>3.1.2 Cross-Tabulation (27 min)</h3>

  <p>A one-variable table describes one characteristic at a time. To study two categorical variables together, we build a <strong>cross-tabulation</strong>.</p>

  <div class="callout note">
    <p>Throughout FlippedStat, place the explanatory variable in the rows and the response variable in the columns whenever a natural explanatory direction exists.</p>
  </div>

  <p>A cross-tabulation counts every combination of categories. The row totals and column totals are called the <strong>margins</strong>. The bottom-right corner is the overall sample size.</p>

  <p>The homeownership textbook dataset contains 10,000 loans.</p>

  <ul>
    <li>Row totals: Individual 8,505; Joint 1,495</li>
    <li>Column totals: Rent 3,858; Mortgage 4,789; Own 1,353</li>
  </ul>

  <p>One cell contains 3,496 individual applicants who rent. Reading a cell aloud forces you to state exactly what is being counted.</p>

  <p>Two joint proportions are worth stating plainly: rent-and-individual applicants are 3,496 of all 10,000 loans (0.3496), and mortgage-and-joint applicants are 950 of 10,000 (0.0950). A joint proportion always divides by the grand total, never by a row or column total.</p>

  <p>A second cross-tabulation comes from the OpenIntro textbook dataset of 3,921 emails, classified by format (plain text or HTML) and spam status. In one format group 209 of 1,195 messages (17.5%) were spam; in the other, 158 of 2,726 (5.8%). Conditioning on format &mdash; the explanatory variable, placed in the rows &mdash; is what makes the comparison honest: the spam rate in the first group is about three times the rate in the second.</p>

  <p>Before calculating percentages, verify that the four interior counts rebuild all margins correctly. If the margins do not agree, every percentage derived from the table is suspect.</p>

  <pre class="r-code">loan &lt;- matrix(
  c(3496,3839,1170,
    362,950,183),
  nrow = 2,
  byrow = TRUE
)

addmargins(loan)</pre>

  <pre class="r-output">                     Sum
    3496 3839 1170  8505
     362  950  183  1495
Sum 3858 4789 1353 10000</pre>

  <p>Excel counterpart: a pivot table with row and column totals switched on rebuilds the same margins; check that the grand total agrees with n before reading any percentage.</p>

  <div class="workbench">
    <p><strong>WebR task:</strong> Construct a two-way table from faculty and transport mode. Confirm that row totals, column totals and grand total all agree with n.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Hall students: 45 sleep &lt; 6 h and 155 sleep ≥ 6 h. Non-hall students: 60 and 340. What is n?</p>
    <div class="answers">
      <p>45 + 155 + 60 + 340 = 600.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> How many joint applicants own their home outright?</p>
    <div class="answers">
      <p>183 &mdash; the joint row, own column.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to build the loan cross-tabulation with margins, stating what the rows mean, then verify every margin against the row totals (8,505 / 1,495) and column totals (3,858 / 4,789 / 1,353) before accepting the table.</p>
  </div>

  <h3>3.1.3 Row and Column Percentages (28 min)</h3>

  <p>The same cross-tabulation contains several different percentages. The correct denominator depends entirely on the question being asked.</p>

  <div class="callout definition">
    <p>Finish the sentence “among ...”. The group named after “among” supplies the denominator.</p>
  </div>

  <div class="fsaeq">
  \[
  \text{Row \%}
  =
  \frac{\text{Cell count}}{\text{Row total}}
  \times 100
  \]
  </div>

  <div class="fsaeq">
  \[
  \text{Column \%}
  =
  \frac{\text{Cell count}}{\text{Column total}}
  \times 100
  \]
  </div>

  <p>In the loan dataset:</p>

  <ul>
    <li>41.1%, 45.1% and 13.8% are row percentages for individual applicants.</li>
    <li>24.2%, 63.5% and 12.2% are row percentages for joint applicants.</li>
    <li>90.6%, 80.2% and 86.5% are column percentages for individual applicants.</li>
    <li>9.4%, 19.8% and 13.5% are column percentages for joint applicants.</li>
  </ul>

  <p>A health headline such as “Does vaping increase asthma risk?” requires row percentages because the question is “among people who vape, what share have asthma?” In the textbook table, 60 of 200 vapers (30.0%) have asthma, against 50 of 800 non-vapers (6.25%). Those row percentages answer the headline; the column percentages would answer a different question — among people with asthma, what share vape?</p>

  <p>Do not confuse:</p>

  <ul>
    <li>P(asthma | vape)</li>
    <li>P(vape | asthma)</li>
  </ul>

  <p>They use different denominators and answer different questions.</p>

  <p>An on-campus exercise makes the same point with two denominators side by side. Among the 240 on-campus students, 96 travel by MTR (96/240 = 0.400) and 60 walk (60/240 = 0.250). Among the 312 MTR users, 96 are on campus (96/312 = 0.308); among the 96 walkers, 60 are on campus (60/96 = 0.625). The same count, 96, answers two different “among whom?” questions.</p>

  <p>The same discipline appears in a synthetic screening example:</p>

  <ul>
    <li>P(positive | condition) = 90 / 100 = 90%</li>
    <li>P(condition | positive) = 90 / 180 = 50%</li>
    <li>Prevalence = 100 / 1000 = 10%</li>
  </ul>

  <p>All three percentages are correct. None answers the same question.</p>

  <p>A synthetic bank-loan example shows the same discipline catching a reversal. Among small-and-medium-enterprise loans, 32 of 400 defaulted (8.0%); among retail loans, 32 of 1,600 (2.0%). Yet among the 64 loans that defaulted, 32 &mdash; exactly half &mdash; were SME loans. The overall default rate is 64 of 2,000 (3.2%). “Among defaulters” and “among SME loans” are different questions with different denominators, and the 50% answers only the first.</p>

  <pre class="r-code">loan_row_pct &lt;- round(prop.table(loan, 1), 3)
loan_col_pct &lt;- round(prop.table(loan, 2), 3)

loan_row_pct
loan_col_pct</pre>

  <pre class="r-output">      [,1]  [,2]  [,3]
[1,] 0.411 0.451 0.138
[2,] 0.242 0.635 0.122
      [,1]  [,2]  [,3]
[1,] 0.906 0.802 0.865
[2,] 0.094 0.198 0.135</pre>

  <p>Excel counterpart: divide each cell by its row total (or column total) and format as a percentage; the row percentages in each row must sum to 100%.</p>

  <div class="workbench">
    <p><strong>WebR task:</strong> For each percentage you calculate, write a complete sentence beginning with “Among ...”. If the sentence sounds wrong, the denominator is probably wrong.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Compare the share sleeping less than 6 hours in the hall and non-hall groups.</p>
    <div class="answers">
      <p>Hall: 45/200 = 22.5%. Non-hall: 60/400 = 15.0%.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> Among renters, what share are individual applicants?</p>
    <div class="answers">
      <p>3,496 / 3,858 = 0.906 = 90.6%.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot for the row percentages of the loan table, then check each one against the “among …” question &mdash; confirm the denominator is the row total before accepting any figure, and correct any percentage that used the wrong denominator.</p>
  </div>

  <h3>3.1.4 Rates per 1,000 (25 min)</h3>

  <p>Percentages help when comparing groups within a table. Rates help when comparing populations of different sizes.</p>

  <div class="fsaeq">
  \[
  \text{Rate per 1,000}
  =
  \frac{\text{Count}}{\text{Population at risk}}
  \times 1000
  \]
  </div>

  <p>The key phrase is <strong>population at risk</strong>. The denominator should contain only units that could have generated the event.</p>

  <p>Consider the synthetic example:</p>

  <ul>
    <li>Area A: rate = 2.43 per 1,000</li>
    <li>Area B: rate = 3.75 per 1,000</li>
    <li>Pooled rate = 2.83 per 1,000</li>
    <li>Incorrect simple mean = 3.09 per 1,000</li>
    <li>Rate ratio B/A = 1.54</li>
  </ul>

  <p>The pooled rate uses the combined counts and combined populations. Averaging the two rates directly ignores the population sizes behind them.</p>

  <p>Rates also need an exposure, not just a population. Striker A scored 12 goals in 1,440 minutes &mdash; 0.75 goals per 90 minutes &mdash; while striker B scored 10 in 720 minutes, or 1.25 per 90. The raw counts (12 vs 10) rank the strikers the wrong way round; only the rate per 90 minutes compares them fairly, because their playing time differs.</p>

  <p>Exercise values:</p>

  <ul>
    <li>Town C: 3.00 per 1,000</li>
    <li>Town D: 2.00 per 1,000</li>
    <li>Pooled: 2.23 per 1,000</li>
  </ul>

  <p>Always display the underlying counts. A rate based on three cases is less stable than a rate based on three hundred.</p>

  <pre class="r-code">cases &lt;- c(45, 30)
population &lt;- c(18500, 8000)

rates &lt;- round(cases / population * 1000, 2)
pooled &lt;- round(sum(cases) / sum(population) * 1000, 2)
simple_mean &lt;- round(mean(rates), 2)
ratio &lt;- round(rates[2] / rates[1], 2)

rates
pooled
simple_mean
ratio</pre>

  <pre class="r-output">[1] 2.43 3.75
[1] 2.83
[1] 3.09
[1] 1.54</pre>

  <p>Excel counterpart: <code>=cases/population*1000</code> in each row, then <code>=SUM(cases)/SUM(population)*1000</code> for the pooled rate &mdash; never the average of the two rates.</p>

  <div class="workbench">
    <p><strong>WebR task:</strong> Create a table with counts, population and rate per 1,000. Rank the districts by count and then by rate. Identify any ranking changes.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Squad X records 9 injuries in 3,000 training hours. Squad Y records 6 injuries in 1,500 hours.</p>
    <div class="answers">
      <p>X: 3.0 per 1,000 hours. Y: 4.0 per 1,000 hours.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> Area B’s rate (3.75 per 1,000) is higher than Area A’s (2.43), yet B recorded fewer cases (30 vs 45). Explain in one sentence.</p>
    <div class="answers">
      <p>Rates divide by the population at risk, and B’s population (8,000) is much smaller than A’s (18,500), so fewer cases still give a higher rate.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to compute the rates per 1,000 for Areas A and B with the denominator and source stated for each, then verify the pooled rate (2.83) against the combined counts (75) and combined population (26,500) before accepting it.</p>
  </div>

  <h3>3.1.5 Percentage Versus Percentage-Point Change (26 min)</h3>

  <p>Once percentages appear in a report, changes in percentages soon follow. Two descriptions are common, and they are not interchangeable.</p>

  <div class="fsaeq">
  \[
  \text{Percentage-point change}
  =
  \text{New \%} - \text{Old \%}
  \]
  </div>

  <div class="fsaeq">
  \[
  \text{Relative change}
  =
  \frac{\text{New \%} - \text{Old \%}}
       {\text{Old \%}}
  \times 100
  \]
  </div>

  <p>If a rate rises from 12% to 15%:</p>

  <ul>
    <li>Change = +3 percentage points</li>
    <li>Relative increase = +25%</li>
  </ul>

  <p>If it falls from 15% back to 12%:</p>

  <ul>
    <li>Change = −3 percentage points</li>
    <li>Relative decrease = −20%</li>
  </ul>

  <p>Other examples:</p>

  <ul>
    <li>Estate: 18% → 24% = +6 pp, +33% relative</li>
    <li>District: 2% → 3% = +1 pp, +50% relative</li>
    <li>Satisfaction: 57.4% vs 46.2% = 11.3 pp difference, about +24% relative</li>
  </ul>

  <p>Neither description is wrong. Good reporting states the baseline and makes clear which measure is being used.</p>

  <p>Try the slider in the workbench: slide the new rate first to 4.04 and then to 8, and watch how the percentage-point change and the relative change respond differently. The same slide moves the two measures at different speeds, which is exactly why a report should state both.</p>

  <pre class="r-code">old &lt;- 12
new &lt;- 15

pp_change &lt;- new - old
relative_change &lt;- (new - old) / old * 100

pp_change
relative_change</pre>

  <pre class="r-output">[1] 3
[1] 25</pre>

  <p>Excel counterpart: <code>=new-old</code> for the percentage-point change and <code>=(new-old)/old</code> formatted as a percentage for the relative change.</p>

  <div class="workbench">
    <p><strong>WebR task:</strong> Rewrite every percentage change in a news article using both percentage points and relative change. Check whether the interpretation changes.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Smoking prevalence falls from 12.5% to 10.0%.</p>
    <div class="answers">
      <p>Percentage-point change = −2.5 pp. Relative change = −20%.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check.</strong> A rate rises from 20% to 26%. State the change in percentage points and in relative terms.</p>
    <div class="answers">
      <p>+6 percentage points; +30% relative (6 / 20).</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI.</strong> Ask Copilot to restate the 12% → 15% change in both percentage points (+3 pp) and relative terms (+25%), with the 12% baseline stated, and check that it reports both measures rather than only one.</p>
  </div>

  <p>We now have the raw material for the rest of the chapter: counts, percentages, rates and denominators. In the next topic, we stop counting categories and start looking at the shape of an entire distribution. The frequency table you built here becomes the histogram in Topic 3.2.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Hong Kong district examples made the primary local application.
   - CUHK survey dataset used as the main running example.
   - Textbook loan and email datasets retained only as explicitly labelled textbook datasets because their published numbers must be preserved.
   - The UK children's-programme example (<em>In the Night Garden</em>, ten utterances) is kept, explicitly labelled as a UK programme example with the small-total warning; no clean Hong Kong replacement existed, so the labelled original stands per packet §9.

2. **Equation boxes fixed**
   - Rebuilt all equation sections so they contain mathematics only:
     - Relative frequency = count / n
     - Row percentage formula
     - Column percentage formula
     - Rate per 1,000 formula
     - Percentage-point change formula
     - Relative change formula
   - Definitions and interpretation moved into prose and callouts.

3. **R code / workbench added**
   - Added runnable R examples for:
     - Frequency tables
     - Cross-tabulation with margins
     - Row/column percentages
     - Rates per 1,000
     - Percentage-point and relative change calculations
   - Added one WebR workbench activity per subtopic.
   - Excel counterparts added: COUNTIF and division for frequencies, pivot-table margins, row/column division, rate formulas, and percentage-point / relative-change formulas.

4. **Readings**
   - No DELETE-list readings existed.
   - Reading sections omitted from the lesson body as instructed.
   - Internal FS-M2 material not presented as an external reading.

5. **Examples / figures / widgets kept**
   - 60-row survey transport example (MTR 28 etc.).
   - Faculty counts and percentages.
   - Hong Kong district warning: districts ≠ population.
   - 10,000-loan contingency table margins and percentages.
   - Screening example (90%, 50%, 10%).
   - Rates-per-1,000 examples (2.43, 3.75, pooled 2.83, incorrect 3.09).
   - Percentage-point versus relative-change examples.
   - Required Try 1 style practice retained for all five subtopics, plus one Quick Check and one Ask-AI task per subtopic (restored in the revision — the draft had Try 1 only).
   - Restored in the revision: bank-loan default example (3.1.3), strikers per-90-minutes example (3.1.4), on-campus MTR/walk exercise (3.1.3), 3,921-email table (3.1.2), speakers small-count example (3.1.1), joint proportions 0.3496 / 0.0950 (3.1.2), and the percentage-point slider values 4.04 and 8 (3.1.5).

6. **Uncertainties**
   - The packet references verified slide-deck code outputs and files that were not directly available in the conversation. R outputs were therefore limited to computations derivable from the packet's supplied numbers; the revision corrected the 3.1.4 R code to the deck-verified counts (45/18,500 and 30/8,000) and the 3.1.3 R output to the actual <code>prop.table</code> values. All R outputs were recomputed by the auditor in Python; R itself was not run on this VM.
   - Full production-version widget specifications (toggle states, animations, and exact UI text) were not reproduced because only behavioural requirements, not implementation details, were provided.
   - The email illustration does not state which format group (plain text or HTML) holds the 1,195 messages, so the rewrite reports the two spam rates without assigning formats.