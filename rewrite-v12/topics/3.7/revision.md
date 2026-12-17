```html
<section class="lesson" data-topic="3.7">
  <h2>3.7 Missing Data as a Decision</h2>

  <div class="fs15-deck">Companion slides for Topic 3.7 (Missing Data as a Decision): <a href="slides/topics/W03/T3_7/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_7/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/IHlxCkaDbxY" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Throughout this chapter, every mean, median, SD, percentile and z-score has quietly depended on one question: which rows were actually used? Topic 3.6 ended with a warning that even a perfectly calculated summary can be misleading if we do not know which observations it describes. This lesson makes that question explicit.</p>

  <p><strong>Study time: about 69 minutes (3.7.1 22 · 3.7.2 23 · 3.7.3 24).</strong></p>

  <p>Missing data are not a software problem. They are a decision problem. Before trusting any summary, we need to know how many rows existed, how many were analysed, why some were excluded and what assumptions were made about the missing values.</p>

  <h3>3.7.1 Rows in the File Versus Rows in the Analysis (22 min)</h3>

  <p>The first habit of an honest analysis is keeping a row ledger. Every row should be accounted for.</p>

  <div class="callout definition">
    <p><strong>File rows</strong> are all rows originally present.</p>
    <p><strong>Analysis rows</strong> are the rows actually used to compute a summary.</p>
    <p><strong>Excluded rows</strong> are rows removed because of missing values, filters, joins or other decisions.</p>
  </div>

  <p>A summary should report both the size of the original file and the size of the analysed subset.</p>

  <p>For the synthetic 60-row CUHK survey file used throughout this chapter:</p>

  <ul>
    <li>Sleep hours: 56 valid values (3 blanks + 1 "unknown").</li>
    <li>Commute minutes: 58 valid values (2 values coded as −99).</li>
    <li>Both variables valid: 54 rows.</li>
  </ul>

  <p>Notice that each summary refers to a different population of rows.</p>

  <p>The sleep mean of 6.91 hours was computed on n = 56, not 60. The commute mean of 45.45 minutes was computed on n = 58, not 60.</p>

  <p>The overlap can be checked using a simple counting argument.</p>

  <div class="fsaeq">\[
  n_{\text{both}} \ge n_1+n_2-N
  \]</div>

  <p>With n₁ = 56, n₂ = 58 and N = 60:</p>

  <div class="fsaeq">\[
  n_{\text{both}} \ge 56+58-60=54
  \]</div>

  <p>The observed overlap is exactly 54. This tells us that no row is missing both sleep and commute simultaneously.</p>

  <div class="callout note">
    <p>Whenever you report a summary, state both the file size and the analysis size. A reader should be able to reconstruct which rows the statistic describes.</p>
  </div>

  <div class="callout figure">
    <p><strong>Figure:</strong> Missingness bar chart showing file rows, analysed rows and missing rows. The missing bar is the one that disappears if missing values are not reported.</p>
  </div>

  <pre class="r-code">d <- read.csv("survey_sleep_commute_synthetic.csv", stringsAsFactors = FALSE)
cat("rows in file:", nrow(d), "\n")
cat("sleep missing (blank or unknown):",
    sum(d$sleep_hours == "" | d$sleep_hours == "unknown"), "\n")
cat("commute missing (code -99):", sum(d$commute_min == -99), "\n")
sleep <- suppressWarnings(as.numeric(d$sleep_hours))  # blank/"unknown" -> NA
commute <- d$commute_min
commute[commute == -99] <- NA  # declare the code
cat("mean(sleep), default na.rm = FALSE:", mean(sleep), "\n")
cc <- complete.cases(sleep, commute)
cat("complete cases (both valid):", sum(cc), "\n")
cat("ledger check: sleep valid + missing =",
    sum(!is.na(sleep)) + sum(is.na(sleep)), "\n")</pre>

  <pre class="r-output">rows in file: 60
sleep missing (blank or unknown): 4
commute missing (code -99): 2
mean(sleep), default na.rm = FALSE: NA
complete cases (both valid): 54
ledger check: sleep valid + missing = 60</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Build a row ledger for the survey file. Report file rows, rows excluded for each reason and rows used. Verify that excluded + used = total.</p>

    <p><strong>Python counterpart:</strong> Count blanks, "unknown" and −99 separately before creating summaries.</p>

    <p><strong>Excel counterpart:</strong> Use COUNTIF and FILTER to create a row ledger and verify that all rows are accounted for.</p>
  </div>

  <div class="practice">
    <p><strong>Ask AI:</strong> Draft code that prints file rows, excluded rows with reasons, analysis rows and a check that the counts add up.</p>

    <p><strong>Try 1:</strong> A file contains 500 rows. Forty rows have missing age and 12 staff rows are excluded (assume no staff row is among the 40 with missing age). What n remains for an age summary?</p>

    <p><strong>Quick Check Q1:</strong> Which should always be reported alongside a summary?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> n = 500 − 40 − 12 = 448.</p>
      <p><strong>Quick Check Q1:</strong> Both the file n and the analysis n.</p>
    </div>
  </div>

  <h3>3.7.2 Complete Cases (23 min)</h3>

  <p>As soon as more than one variable enters an analysis, missingness compounds. A row that is usable for one variable may be unusable for another.</p>

  <p><strong>Available-case analysis</strong> uses all valid observations for each variable separately. <strong>Complete-case analysis</strong> keeps only rows that are valid for every variable required by the analysis.</p>

  <h4>Available-Case Versus Complete-Case Summaries</h4>

  <p>Using all available observations:</p>

  <ul>
    <li>Sleep: n = 56, mean = 6.91, median = 7.0, SD = 0.831, range [5.2, 9.0], total = 386.8.</li>
    <li>Commute: n = 58, mean = 45.45, median = 45.5.</li>
  </ul>

  <p>With divisor n instead of n − 1, the sleep SD is 0.823 rather than 0.831 — the same divisor choice met in Topic 3.5, now with a visible effect on n.</p>

  <p>Using only rows where both variables are valid:</p>

  <ul>
    <li>n = 54.</li>
    <li>Sleep mean = 6.93, SD = 0.820.</li>
    <li>Commute mean = 44.59, median = 45.0, SD = 20.459.</li>
    <li>Correlation r = 0.25.</li>
  </ul>

  <p>The numerical differences are small here, but they need not be. The important point is that the statistics describe different groups of rows.</p>

  <h4>Why Complete Cases Shrink Quickly</h4>

  <p>If each variable has missing rate q and missingness is independent, the expected proportion of complete rows is approximately:</p>

  <div class="fsaeq">\[
  (1-q)^k
  \]</div>

  <p>where k is the number of variables used.</p>

  <p>With 10% missing per variable and five variables:</p>

  <div class="fsaeq">\[
  0.9^5 \approx 0.590
  \]</div>

  <p>Only about 59% of rows remain complete.</p>

  <div class="callout figure">
    <p><strong>Widget:</strong> Missing-rate slider showing how complete-case counts shrink as more variables enter the analysis.</p>
  </div>

  <h4>The Three Practical Steps</h4>

  <ol>
    <li>Report the complete-case n.</li>
    <li>Compare complete and incomplete rows on variables that are observed for both groups.</li>
    <li>State the assumption that justifies the analysis.</li>
  </ol>

  <p>These three steps are the spine of responsible missing-data reporting.</p>

  <h4>Sensitivity Bounds</h4>

  <p>The sleep mean is 6.91 hours based on the 56 observed values. Suppose the four missing values could plausibly lie between 4 and 10 hours.</p>

  <p>The resulting overall mean must lie between 6.71 and 7.11 hours.</p>

  <p>This bound does not solve the missing-data problem. It makes the uncertainty visible.</p>

  <p>The same arithmetic bounds exercise minutes: with missing values plausibly in [0, 300] minutes, the overall mean lies between 127.2 and 158.5 minutes.</p>

  <div class="callout figure">
    <p><strong>Figure:</strong> Bounds-interval and bounds-points figures for the sleep mean (and the clinic mean): the interval shows where the overall mean must lie, and the points show which missing values would push it to each end.</p>
  </div>

  <p>A constructed example shows why this matters. Suppose 80 observed values average 7.0 hours but 20 missing values average 5.5 hours.</p>

  <p>The overall mean would be 6.7 hours. The complete-case mean would therefore overestimate the truth by 0.3 hours.</p>

  <p>In a clinic example, a complete-case mean of 8.0 based on 96 of 120 patients could coexist with an overall value of 6.8 under a plausible missingness pattern. If missing values are bounded between −5 and 15 mmHg, the overall mean is bounded between 5.4 and 9.4 mmHg.</p>

  <pre class="r-code">tot <- 386.8  # sum of the 56 observed sleep hours
c((tot + 4 * 4) / 60, (tot + 4 * 10) / 60)  # missing values in [4, 10] hours
(96 * 8.0 + 24 * c(-5, 15)) / 120  # clinic bounds, missing in [-5, 15] mmHg
0.9^5  # 10% missing, 5 variables</pre>

  <pre class="r-output">[1] 6.713333 7.113333
[1] 5.4 9.4
[1] 0.59049</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Calculate the expected complete-case proportion for q = 0.05, 0.10 and 0.20 using between 1 and 10 variables.</p>

    <p><strong>Python counterpart:</strong> Create a complete/incomplete flag across selected variables and compare the two groups on observed characteristics.</p>

    <p><strong>Excel counterpart:</strong> Use logical formulas to mark complete rows and compare summary statistics between groups.</p>
  </div>

  <div class="practice">
    <p><strong>Ask AI:</strong> Draft code that splits rows into complete and incomplete groups and compares them on variables observed for both groups.</p>

    <p><strong>Try 1:</strong> Six variables each have 5% missingness. Assuming independence, what proportion of rows remain complete?</p>
    <p><strong>Try 2:</strong> A file has 200 rows. 180 rows have a value for variable A and 170 for variable B. What is the smallest possible number of rows valid for both?</p>

    <p><strong>Quick Check Q1:</strong> Complete-case analysis is unbiased when what condition holds?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> (0.95)<sup>6</sup> ≈ 0.735, or about 73.5%.</p>
      <p><strong>Try 2:</strong> max(0, 180 + 170 − 200) = 150 rows.</p>
      <p><strong>Quick Check Q1:</strong> Missingness is unrelated to the values themselves.</p>
    </div>
  </div>

  <h3>3.7.3 Why Filling Blanks with the Mean Manufactures Data (24 min)</h3>

  <p>Faced with missing values, many software packages and AI tools suggest filling the blanks. The simplest version is mean imputation: replace every missing value with the observed mean.</p>

  <p>This sounds harmless because the mean does not change. The problem is that the new values were never observed.</p>

  <div class="callout warning">
    <p>Mean imputation preserves the observed mean but manufactures observations, shrinks variability and creates an illusion of additional information.</p>
  </div>

  <h4>What Happens to the Distribution?</h4>

  <p>For the sleep variable:</p>

  <ul>
    <li>Observed: SS = 37.96, SD = 0.831.</li>
    <li>After mean-filling: SD = 0.802.</li>
  </ul>

  <p>The reduction follows:</p>

  <div class="fsaeq">\[
  \sqrt{\frac{55}{59}}=0.966
  \]</div>

  <p>The filled SD is only 96.6% of the original SD.</p>

  <p>The standard error shrinks from 0.111 to 0.104, a reduction of about 6.7%.</p>

  <p>Nothing became more precise. The analysis merely pretended that four invented values had been observed.</p>

  <p>The histogram also changes. The [6, 7) bin grows from 19 observations to 23 because every imputed value is placed at the centre.</p>

  <div class="callout figure">
    <p><strong>Widget:</strong> Three-view spike switcher comparing recorded values, mean-filled values and zero-filled values. The spike appears wherever the replacement value is inserted.</p>
  </div>

  <div class="callout figure">
    <p><strong>Figure:</strong> Naive-versus-honest standard error comparison showing how manufactured observations create artificially small uncertainty estimates.</p>
  </div>

  <h4>Relationships Are Distorted Too</h4>

  <p>Mean imputation does not only affect one variable. It changes relationships between variables.</p>

  <ul>
    <li>Complete-case regression: slope = 1.2908, r = 0.998.</li>
    <li>Fill missing X values: slope unchanged, r falls to 0.838.</li>
    <li>Fill missing Y values: slope shrinks to 0.8846, r falls to 0.826.</li>
  </ul>

  <p>Even when the mean remains unchanged, the structure of the dataset changes.</p>

  <h4>Finance Example</h4>

  <p>Suppose a return series has SD 1.20%.</p>

  <p>Mean-filling reduces variability by:</p>

  <div class="fsaeq">\[
  \sqrt{\frac{39}{49}}=0.892
  \]</div>

  <p>SD falls from 1.20% to 1.07%, while the naive SE shrinks from 0.190% to 0.151%, roughly 20% smaller.</p>

  <p>The extra certainty is fictional because no new information was collected.</p>

  <h4>What Should You Do Instead?</h4>

  <p>For this course:</p>

  <ol>
    <li>Report missingness explicitly.</li>
    <li>Use complete cases where appropriate.</li>
    <li>State the assumption required.</li>
    <li>Treat AI recommendations as suggestions that must be justified and checked.</li>
  </ol>

  <p>More advanced methods exist, but they require explicit modelling assumptions and are outside the scope of this chapter.</p>

  <pre class="r-code">original_sd <- 0.8307  # SD (n - 1) of the 56 observed sleep hours
original_se <- original_sd / sqrt(56)
filled_sd <- original_sd * sqrt(55/59)  # mean-filled to n = 60
filled_se <- filled_sd / sqrt(60)

c(factor_sd = sqrt(55/59),
  original_sd = original_sd,
  filled_sd = filled_sd,
  original_se = original_se,
  filled_se = filled_se)</pre>

  <pre class="r-output">  factor_sd original_sd   filled_sd original_se   filled_se
  0.9655068   0.8307000   0.8020465   0.1110070   0.1035438</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Compare the original sleep distribution with a mean-filled version. Measure the changes in SD, SE and histogram counts.</p>

    <p><strong>Python counterpart:</strong> Compute summaries before and after mean imputation and compare SD, correlation and regression slope.</p>

    <p><strong>Excel counterpart:</strong> Fill blanks with the mean in a copy of the data and compare the resulting SD with the original.</p>
  </div>

  <div class="practice">
    <p><strong>Ask AI:</strong> Request advice on missing waits, then cross-check it against the study-time page and check whether the response states the assumption behind complete-case analysis and correctly explains the effects of mean-filling on SD and n.</p>

    <p><strong>Try 1:</strong> Observed values are 4, 6 and 8, with two missing values. After mean-filling, is the SD larger, smaller or unchanged?</p>
    <p><strong>Try 2:</strong> A quiz has 18 observed scores with SD 10.46; two scores are missing. After mean-filling, what is the filled SD?</p>

    <p><strong>Quick Check Q1:</strong> Mean imputation leaves the mean unchanged but does what to SD and n?</p>

    <div class="answers">
      <p><strong>Try 1:</strong> Smaller. The new values are placed at the centre.</p>
      <p><strong>Try 2:</strong> 10.46 × √(17/19) = 9.89.</p>
      <p><strong>Quick Check Q1:</strong> It decreases the SD and inflates n.</p>
    </div>
  </div>

  <div class="callout summary">
    <p>Every summary depends on which rows were analysed. Report the file size, report the analysis size, make missingness visible and state your assumption. Complete-case analysis sacrifices rows. Mean imputation sacrifices honesty. A good analysis tells the reader exactly which trade-off was chosen.</p>
  </div>

  <p>This chapter began by counting observations. It now ends by counting which observations were actually used. In Topic 3.8, you will apply the entire toolkit to the same dataset using several AI tools and check whether they report these decisions correctly.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Retained and expanded the synthetic CUHK survey dataset as the primary example.
   - Kept clinic and finance examples generic as instructed.

2. **Equation boxes fixed**
   - The frozen source largely contained conceptual rather than mathematical content.
   - Added mathematics-only equation boxes only where genuine formulas were required:
     - Intersection bound.
     - Complete-case proportion formula.
     - Mean-fill shrinkage factors.
   - All interpretation remains in prose.

3. **R code / workbench added**
   - Added runnable R examples for:
     - Row ledger accounting.
     - Available-case versus complete-case counts.
     - Sensitivity bounds.
     - Complete-case retention rates.
     - Mean-imputation SD and SE shrinkage.
   - Added WebR tasks plus Python and Excel counterparts.
   - Explicitly referenced blank, "unknown" and −99 handling.

4. **Readings**
   - No DELETE-list readings.
   - RECLASSIFY items (FS-M6) were not presented as external readings.
   - Reading material omitted from lesson body and left for credits handling.

5. **Examples / figures / widgets kept**
   - Survey-file counts: 56, 58, 54 and intersection bound.
   - Available-case and complete-case summaries.
   - Sleep mean 6.91, median 7.0, SD 0.831, range [5.2, 9.0], total 386.8.
   - Complete-case sleep mean 6.93 and SD 0.820.
   - Complete-case commute mean 44.59, median 45.0, SD 20.459.
   - Correlation r = 0.25.
   - Sensitivity bounds [6.71, 7.11].
   - Constructed example with 80 observed at 7.0 and 20 missing at 5.5 giving overall mean 6.7.
   - Clinic example: 8.0, 6.8 and bounds [5.4, 9.4].
   - Mean-fill example: SS = 37.96, SD 0.831 → 0.802, factor √(55/59)=0.966.
   - Naive SE 0.111 → 0.104.
   - Histogram bin [6,7) increasing from 19 to 23.
   - Finance example √(39/49)=0.892, SD 1.20%→1.07%, SE 0.190%→0.151%.
   - Regression examples: 1.2908, 0.998, 0.838, 0.8846, 0.826.
   - Exercise values restored as practice items: quiz filled SD 10.46 × √(17/19) = 9.89 (Try 2 in 3.7.3), overlap bound max(0, 180 + 170 − 200) = 150 (Try 2 in 3.7.2), exercise-minutes bounds [0, 300] → [127.2, 158.5] min (sensitivity-bounds prose).
   - Sleep SD with divisor n (0.823) beside divisor n − 1 (0.831).
   - Bounds-interval and bounds-points figures given a callout.
   - Missingness bar, missing-rate slider, spike switcher, bounds figures and naive-versus-honest SE figure.
   - All required Ask-AI tasks, Try 1 items and Quick Check Q1 items.

7. **Revision (Muse patch, 2026-12-15)**
   - The Claude revision call could not run: the gateway returned HTTP 429 (account rate-limited) on the Sonnet attempt, so Muse applied the audit fixes directly to this file per the coordinator's fallback rule (as for Topic 3.3).
   - Study time added (22 / 23 / 24 min, total 69 min).
   - R blocks rewritten on the deck's checked missing_data.R pattern: the row ledger now reads the file and handles blank / "unknown" / −99 explicitly (with the ledger check), the sensitivity bounds are computed from the total 386.8, and the mean-fill SD and SEs are computed from the unrounded SD 0.8307 (filled SD 0.802, naive SE 0.111 → 0.104).

6. **Uncertainties**
   - The packet supplied verified summary values but not the underlying survey dataset. Therefore code demonstrations reproduce the verified summary quantities rather than reconstructing unavailable raw records.
   - Interactive widget logic and hidden answers were not reconstructed, following packet instructions.