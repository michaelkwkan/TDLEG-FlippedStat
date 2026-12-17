```html
<section class="lesson" data-topic="3.8">
  <h2>3.8 Copilot Lab: Summaries from Three Tools</h2>

  <div class="fs15-deck">Companion slides for Topic 3.8 (Copilot Lab: Summaries from Three Tools): <a href="slides/topics/W03/T3_8/main.pdf">slides (PDF)</a> · <a href="slides/topics/W03/T3_8/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/drurxgL7p84" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>This chapter began with a simple question: what does one variable look like? By now you can describe a distribution, choose a centre–spread pair, explain shape, calculate z-scores and account for missing rows. The final step is to check whether an AI tool does the same.</p>

  <p><strong>Study time: about 29 minutes (3.8.1 17 · 3.8.2 12).</strong></p>

  <p>This is not a prompt-writing exercise. It is an audit exercise. The goal is to give several AI tools exactly the same task, compare their outputs and identify whether differences arise from legitimate conventions or genuine errors.</p>

  <p>The discipline is simple: same file, same prompt, fresh chats, independent verification.</p>

  <h3>3.8.1 Summaries and Code-Generated Charts Compared Across Tools (17 min)</h3>

  <p>The most common mistake in AI-assisted analysis is changing several things at once. If one tool receives a different prompt, a different file or additional instructions, any comparison becomes meaningless.</p>

  <div class="callout definition">
    <p><strong>Lab rule:</strong> Use the same file, the same prompt and fresh chats for every tool.</p>
  </div>

  <p>For this lab, every tool receives the identical request:</p>

  <div class="callout note">
    <p><strong>Lab prompt:</strong> “Using only clinic_waits.csv, report n (non-missing), the number of blank cells and of −99 cells, the mean, median and SD of wait_min. Show the code and the printed output.”</p>
  </div>

  <p>The purpose of the identical prompt is to ensure that any differences arise from the tools' decisions rather than differences in what was asked.</p>

  <h4>The Referee Principle</h4>

  <p>The most important column in the comparison table is not an AI tool. It is your independently verified result.</p>

  <p>Agreement between two tools is not evidence of correctness. Two tools can make the same mistake.</p>

  <p>For the clinic file example:</p>

  <ul>
    <li>n = 199</li>
    <li>Blank cells = 31</li>
    <li>−99 cells = 0</li>
    <li>Mean = 12.27</li>
    <li>Median = 10.7</li>
    <li>Sample SD = 7.26</li>
  </ul>

  <p>These independently verified values become the referee column against which all tool outputs are checked.</p>

  <div class="callout figure">
    <p><strong>Figure:</strong> Per-tool comparison chart. Ask first: which single number immediately signals that something is wrong?</p>
  </div>

  <h4>The Survey-File Benchmark</h4>

  <p>The synthetic CUHK survey file used throughout Topics 3.1–3.7 is reused here — an exact copy of the W02 synthetic file (md5 1e39150210b4db5e08811177f7c91d94; check the hash before you start). In R, <code>tools::md5sum("w02_survey_synthetic.csv")</code> prints the hash of your copy — it should match the one above exactly.</p>

  <h5>Sleep Hours</h5>

  <ul>
    <li>Missing values: 4 (3 blank + 1 unknown)</li>
    <li>n = 56</li>
    <li>Mean = 6.9071</li>
    <li>Median = 7.00</li>
    <li>SD (n − 1) = 0.8307</li>
    <li>SD (n) = 0.8233</li>
    <li>Min = 5.2</li>
    <li>Max = 9.0</li>
    <li>Range = 3.8</li>
    <li>Q1/Q3 type 7 = [6.400, 7.425]</li>
    <li>Q1/Q3 type 6 = [6.400, 7.475]</li>
    <li>Q1/Q3 median-of-halves = [6.400, 7.450]</li>
    <li>IQR type 7 = 1.025</li>
    <li>IQR type 6 = 1.075</li>
   </ul>

  <h5>Commute Minutes</h5>

  <ul>
    <li>Missing values: 2 (both coded −99)</li>
    <li>n = 58</li>
    <li>Mean = 45.4483</li>
    <li>Median = 45.50</li>
    <li>SD (n − 1) = 20.1783</li>
    <li>SD (n) = 20.0036</li>
    <li>Min = 5</li>
    <li>Max = 91</li>
    <li>Range = 86</li>
    <li>Q1/Q3 type 7 = [32.500, 59.750]</li>
    <li>Q1/Q3 type 6 = [31.750, 60.250]</li>
    <li>Q1/Q3 median-of-halves = [32.000, 60.000]</li>
    <li>IQR type 7 = 27.25</li>
    <li>IQR type 6 = 28.50</li>
  </ul>

  <div class="callout note">
    <p>When a tool reports 6.91 instead of 6.9071, the difference is only 0.0029 and is due to rounding. Not every difference is an error.</p>
  </div>

  <h4>Conventions Versus Mistakes</h4>

  <p>Some differences are expected. Quartile conventions differ. SD divisors differ. Rounding differs.</p>

  <p>Other differences indicate a problem.</p>

  <p>Two examples from the survey file:</p>

  <ul>
    <li><strong>Mean-filled sleep values:</strong> n = 60, mean = 6.9071, SD = 0.8021.</li>
    <li><strong>Commute with −99 retained:</strong> n = 60, mean = 40.6333, median = 45.00, SD = 32.8190, min = −99.0.</li>
  </ul>

  <p>The commute mean falls by 4.8149 minutes simply because the invalid codes were treated as genuine observations.</p>

  <h4>Histograms Must Be Checked Too</h4>

  <p>A correct table can still accompany a misleading chart.</p>

  <p>For sleep hours, the benchmark histogram counts are:</p>

  <ul>
    <li>[5, 6): 7</li>
    <li>[6, 7): 19</li>
    <li>[7, 8): 25</li>
    <li>[8, 9): 4</li>
    <li>[9, 10): 1</li>
  </ul>

  <p>Total = 56.</p>

  <p>For commute minutes:</p>

  <ul>
    <li>[0, 20): 6</li>
    <li>[20, 40): 16</li>
    <li>[40, 60): 21</li>
    <li>[60, 80): 13</li>
    <li>[80, 100): 2</li>
  </ul>

  <p>Total = 58.</p>

  <p>Whenever comparing charts, verify the bin width, units, axis labels and sample size.</p>

  <h4>Transfer Exercises: The Same Checks on New Small Files</h4>

  <p>Apply the same referee checks to these small files. Each one isolates one decision from the lab:</p>

  <ul>
    <li><strong>Clinic transfer:</strong> n = 10, mean 32.0, median 31.0. Keeping two −1 codes as values gives n = 12, mean 26.5 — a shift of −5.5. Which n and mean would you trust?</li>
    <li><strong>Bus transfer:</strong> n = 12, mean 6.8333, median 6.0, Q inclusive [4.75, 8.25], exclusive [4.25, 8.75], IQR 3.50 / 4.50. Which quartile convention is the tool using?</li>
    <li><strong>Exercise I (library):</strong> n = 12, mean 7.0833, median 6.5, Q inclusive [4.0, 9.25], exclusive [4.0, 9.75], IQR 5.25 / 5.75.</li>
    <li><strong>Exercise II (steps):</strong> n = 8, mean 6.7375, median 6.7, SD (n − 1) 1.7320; mean-filled to n = 10, SD 1.5275. How much did filling shrink the SD, and why?</li>
    <li><strong>Exercise III (waiting):</strong> n = 10, mean 7.30, median 7.00, SD 2.4967, Q inclusive [5.25, 8.75], exclusive [5.0, 9.25].</li>
  </ul>

  <h4>The Type Trap</h4>

  <p>One of the most common AI failures is treating numbers as text.</p>

  <pre class="r-code">x <- c("38", "41", "43", "100", "120")

class(x)
sort(x)
median(as.numeric(x))</pre>

  <pre class="r-output">[1] "character"
[1] "100" "120" "38"  "41"  "43"
[1] 43</pre>

  <p>The text ordering places "100" before "38". A tool that sorts text values before calculating a median can report the wrong answer.</p>

  <p>The repair is not to change the median. The repair is to convert the variable to numeric form first.</p>

  <pre class="r-code">d <- read.csv("w02_survey_synthetic.csv", stringsAsFactors = FALSE)
cat("rows read:", nrow(d), "\n")
# sleep_hours is text because of the "unknown" code; blanks read as ""
cat("sleep missing: blank", sum(d$sleep_hours == ""),
    " unknown", sum(d$sleep_hours == "unknown"), "\n")
sleep <- suppressWarnings(as.numeric(d$sleep_hours))  # ""/"unknown" -> NA
sleep <- sleep[!is.na(sleep)]
cat("commute missing: -99 code", sum(d$commute_min == -99), "\n")
commute <- d$commute_min[d$commute_min != -99]  # drop the -99 code
summ <- function(x) {
  n <- length(x); xs <- sort(x)
  q7 <- quantile(x, c(0.25, 0.75), type = 7, names = FALSE)  # inclusive; R default
  q6 <- quantile(x, c(0.25, 0.75), type = 6, names = FALSE)  # exclusive
  halves <- c(median(xs[1:(n/2)]), median(xs[(n/2 + 1):n]))  # median of halves
  cat(sprintf("n=%d mean=%.4f median=%.2f sd(n-1)=%.4f sd(n)=%.4f\n",
              n, mean(x), median(x), sd(x), sd(x) * sqrt((n - 1) / n)))
  cat(sprintf("Q1=%.3f Q3=%.3f (type 7, inclusive) | Q1=%.3f Q3=%.3f (type 6, exclusive)\n",
              q7[1], q7[2], q6[1], q6[2]))
  cat(sprintf("Q1=%.3f Q3=%.3f (median of halves) | min=%.1f max=%.1f range=%.1f\n",
              halves[1], halves[2], min(x), max(x), max(x) - min(x)))
}
cat("sleep_hours (hours):\n");   summ(sleep)
cat("commute_min (minutes):\n"); summ(commute)
# right = FALSE gives bins [a, b); a value on the last edge falls outside
cat("sleep hist counts [5,6) [6,7) [7,8) [8,9) [9,10):",
    hist(sleep, breaks = 5:10, right = FALSE, plot = FALSE)$counts, "\n")
cat("commute hist counts [0,20) [20,40) [40,60) [60,80) [80,100):",
    hist(commute, breaks = seq(0, 100, 20), right = FALSE, plot = FALSE)$counts, "\n")
# illustrative errors, computed from the benchmark values
0.8307 * sqrt(55/59)  # mean-filled sleep SD
(58 * 45.4483 + 2 * (-99)) / 60  # commute mean with -99 kept</pre>

  <pre class="r-output">rows read: 60
sleep missing: blank 3  unknown 1
commute missing: -99 code 2
sleep_hours (hours):
n=56 mean=6.9071 median=7.00 sd(n-1)=0.8307 sd(n)=0.8233
Q1=6.400 Q3=7.425 (type 7, inclusive) | Q1=6.400 Q3=7.475 (type 6, exclusive)
Q1=6.400 Q3=7.450 (median of halves) | min=5.2 max=9.0 range=3.8
commute_min (minutes):
n=58 mean=45.4483 median=45.50 sd(n-1)=20.1783 sd(n)=20.0036
Q1=32.500 Q3=59.750 (type 7, inclusive) | Q1=31.750 Q3=60.250 (type 6, exclusive)
Q1=32.000 Q3=60.000 (median of halves) | min=5.0 max=91.0 range=86.0
sleep hist counts [5,6) [6,7) [7,8) [8,9) [9,10): 7 19 25 4 1
commute hist counts [0,20) [20,40) [40,60) [60,80) [80,100): 6 16 21 13 2
[1] 0.8020465
[1] 40.63336</pre>

  <div class="workbench">
    <p><strong>WebR task:</strong> Run the benchmark summaries and verify every sleep and commute statistic under multiple quartile conventions and both SD divisors.</p>

    <p><strong>Python counterpart:</strong> Produce summaries using pandas and explicitly report quartile method and ddof value.</p>

    <p><strong>Excel counterpart:</strong> Verify means, medians, quartiles and SDs independently before comparing them with AI output.</p>

    <p><strong>AI task:</strong> Use the identical clinic_waits.csv prompt in three fresh chats and compare every reported statistic with your referee column.</p>
  </div>

  <h3>3.8.2 Discrepancy Log Classified with H1 to H6 (12 min)</h3>

  <p>A comparison table shows differences. A discrepancy log explains them.</p>

  <p>For every disagreement, write one sentence answering three questions:</p>

  <ol>
    <li>What differed?</li>
    <li>Which value is correct?</li>
    <li>Why?</li>
  </ol>

  <p>The key distinction is whether the discrepancy comes from a stated convention or from an error.</p>

  <div class="callout definition">
    <p><strong>Convention:</strong> a legitimate choice that changes the result and is clearly stated.</p>
    <p><strong>Error:</strong> a mistake requiring correction and classification using the H1–H6 codes from Topic 1.5.</p>
  </div>

  <div class="callout figure">
    <p><strong>Figure:</strong> Discrepancy-bar comparison. Which differences come from quartile methods or SD divisors, and which come from incorrect handling of the data?</p>
  </div>

  <h4>Worked Discrepancy Examples</h4>

  <table>
    <tr>
      <th>Difference</th>
      <th>Classification</th>
    </tr>
    <tr>
      <td>Q1 = 2.25 versus 2.75, method stated</td>
      <td>Convention difference</td>
    </tr>
    <tr>
      <td>SD = 10.53 (population) versus 10.82 (sample); the tool states it used the population SD</td>
      <td>Convention difference</td>
    </tr>
    <tr>
      <td>Mean = 47.40 because one blank was counted in the divisor</td>
      <td>H1 (misread data)</td>
    </tr>
    <tr>
      <td>Median 38 instead of 43 because text values were sorted alphabetically</td>
      <td>H2, the wrong type, leading to H3, the wrong number</td>
    </tr>
  </table>

  <h4>Illustrative Classifications</h4>

  <ul>
    <li>n = 250 when blanks were counted as observations → H1.</li>
    <li>Mean of category labels such as 1 = Arts and 2 = Science → H2.</li>
    <li>Reported SD differs from a correct recomputation → H3.</li>
    <li>Causal claim from a survey dataset → H4.</li>
    <li>Invented source or unsupported citation → H5.</li>
    <li>Unsupported stereotype or inappropriate interpretation → H6.</li>
  </ul>

  <p>The purpose of the log is not to collect mistakes. It is to develop habits that prevent them.</p>

  <p>In practice, the fastest check is often n. Many serious errors reveal themselves immediately when the row count is wrong.</p>

  <p>Finish with a two-sentence lesson: which of your checks caught the most errors, and which check will you therefore run first next time? The log is meant to change your future habits, not merely to archive this file's mishaps.</p>

  <div class="practice">
    <p><strong>Worked discrepancy-log task</strong></p>

    <p>Tool B reports n = 230 and mean = 10.61, while the referee values are n = 199 and mean = 12.27.</p>

    <div class="answers">
      <p><strong>Suggested log entry:</strong> Tool B zero-filled the 31 blanks, producing n = 230 instead of 199 and lowering the mean from 12.27 to 10.61. This is an H1 missing-data handling error and should be corrected by analysing recorded waits only.</p>
    </div>

    <p><strong>Quick Check Q1:</strong> Different quartile values produced by two stated quartile methods are what kind of discrepancy?</p>

    <div class="answers">
      <p><strong>Quick Check Q1:</strong> A convention difference, not an error.</p>
    </div>
  </div>

  <div class="callout summary">
    <p>Use the same prompt, the same file and fresh chats. Verify every result independently. Treat conventions differently from errors. Record discrepancies explicitly and classify genuine mistakes using the H1–H6 framework. The goal is not agreement between tools. The goal is evidence-supported analysis.</p>
  </div>

  <p>This lab closes Week 3. You can now describe a single variable, check its shape, account for missing rows and audit AI-generated summaries. Topic 4.1 begins the next step: comparing groups rather than describing one variable at a time.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Retained the synthetic CUHK survey file and clinic_waits.csv exactly as specified.
   - No file names were changed.

2. **Equation boxes fixed**
   - No equation blackboards were introduced because the topic focuses on auditing decisions rather than mathematical derivations.
   - Mathematical content was presented in prose and tables where appropriate, following packet instructions.

3. **R code / workbench added**
   - Added runnable R examples for:
     - Survey-file benchmark summaries.
     - SD-divisor comparison.
     - Quartile-convention comparison.
     - The required type-trap example.
   - Added WebR, Python and Excel verification tasks.
   - Preserved the identical-prompt-across-tools workflow.

4. **Readings**
   - No DELETE-list readings.
   - Reading material not reproduced in the lesson body.
   - Reading references left for credits-section handling.

5. **Examples / figures / widgets kept**
   - Identical clinic_waits.csv lab prompt.
   - Clinic referee values: n = 199, blanks = 31, mean = 12.27, median = 10.7, SD = 7.26.
   - Full sleep summary including quartile conventions, SD divisors and IQR values.
   - Full commute summary including quartile conventions, SD divisors and IQR values.
   - Rounding note 6.91 − 6.9071 = 0.0029.
   - Mean-filled sleep example (n = 60, SD = 0.8021).
   - −99-kept commute example (mean = 40.6333, SD = 32.8190, shift = −4.8149).
   - Sleep histogram counts 7, 19, 25, 4, 1.
   - Commute histogram counts 6, 16, 21, 13, 2.
   - Transfer exercises, restored in the body in the revision (they were listed here in the draft but absent from the body): clinic transfer (n = 10, mean 32.0, median 31.0; two −1 codes kept give n = 12, mean 26.5, shift −5.5); bus transfer (n = 12, mean 6.8333, median 6.0); library exercise I (n = 12, mean 7.0833, median 6.5); steps exercise II (n = 8, mean 6.7375, median 6.7, SD 1.7320; mean-filled to n = 10, SD 1.5275); waiting exercise III (n = 10, mean 7.30, median 7.00, SD 2.4967).
   - Toy type-trap code and text-sort ordering.
   - Per-tool comparison figure.
   - Discrepancy-bar comparison figure.
   - Worked discrepancy-log task.
   - H1–H6 classification framework.
   - Convention-versus-error distinction.

7. **Revision (Muse patch, 2026-12-15)**
   - The Claude revision call could not run: the gateway returned HTTP 429 (account rate-limited) on the Sonnet attempt, so Muse applied the audit fixes directly to this file per the coordinator's fallback rule (as for Topic 3.3).
   - Study time added (17 / 12 min, total 29 min).
   - Type-trap classification corrected to H2 leading to H3 (the frozen source's wording); the 47.40 mean classified H1; the SD pair labelled (10.53 population vs 10.82 sample); Tool B's error described precisely as zero-filling the 31 blanks.
   - Summary R block rewritten on the deck's checked lab_summaries.R pattern with verbatim output, including the two illustrative errors as computed quantities (mean-filled sleep SD 0.8020465; −99-kept commute mean 40.63336).
   - Survey-file md5 anchor and the two-sentence lesson ending added.

6. **Uncertainties**
   - The packet supplied verified benchmark values but not the underlying survey-file records or clinic_waits.csv contents. Therefore the R examples reproduce the verified outputs rather than reconstructing unavailable raw datasets.
   - Widget internals and hidden interaction logic were not reconstructed, in accordance with packet instructions.