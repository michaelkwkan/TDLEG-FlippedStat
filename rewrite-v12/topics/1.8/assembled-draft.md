<section class="lesson" data-topic="1.8">
  <h2>1.8 Capability Probe</h2>

  <div class="fs15-deck">Companion slides for Topic 1.8 (Capability Probe): <a href="slides/topics/W01/T1_8/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_8/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: No video for this topic by design.</p>

  <p>Week 1 began with the habits that make code trustworthy: rerun from the beginning, read errors carefully, set a seed when needed, and print <em>n</em> instead of assuming it. Topic 1.7 practised those habits on your own code. This topic turns the same habits on the AI tool itself. Before you let Copilot analyse anything that matters, you need to know what it can and cannot do — and the only honest way to find out is to test it on a file whose answers you already know.</p>

  <p><strong>Study time: about 140 minutes.</strong></p>

  <p>The topic moves in three steps. First, upload a small known-answer file and check that the tool counts it correctly (1.8.1). Then ask for the six basic outputs — <em>n</em>, missing count, mean, median, SD and a histogram — and verify every one of them against your own Excel reference values (1.8.2). Finally, repeat the probe in a fresh chat and with pasted data, to see whether the answers change when only the way the data are delivered changes (1.8.3). By the end you have a tested probe and a habit — upload the file, demand to see the code, recount <em>n</em> yourself — that Topic 1.9 turns into a written reproducibility log.</p>

<h3>1.8.1 Upload a 20-Row File</h3>

  <p>You practised those habits on your own code in Topic 1.7. We now use them on a different 20-row score file, built as a probe for this topic, to test the AI tool instead of your code.</p>

  <h4>A Capability Probe</h4>

  <p>A <strong>capability probe</strong> is a small file whose answers are already known before you ask the software anything. If the tool makes a mistake, you can spot it immediately because you already know what the correct result should be.</p>

  <p>The probe used in this topic is deliberately simple:</p>

  <p>This probe is a different file from the 20-row score file used in Topics 1.5–1.7. It has the same shape — 20 rows and one blank — but different values, and therefore its own known answers: mean 50.84, median 53 and sample SD 10.82.</p>

  <ul>
    <li>20 rows of data</li>
    <li>2 columns (an ID column and a numeric column called <code>score</code>)</li>
    <li>1 blank cell in the score column</li>
  </ul>

  <p>Because one score is missing, the true sample size is not 20. The correct value of <em>n</em> is 19.</p>

  <div class="callout note">
    <p><strong>Why start with a tiny file?</strong> Think of the probe as the known 1 kg weight used to calibrate a laboratory scale. If the scale cannot measure a known weight correctly, you would not trust it with an unknown sample. The comparison is useful, but it has limits: passing a small, clean test file does not guarantee that the same tool will handle a large, messy dataset correctly.</p>
  </div>

  <h4>Before You Upload Anything</h4>

  <p>Open the file yourself first. Do not let the AI be the first thing that reads the data.</p>

  <p>In Excel, verify the structure of the file before uploading it to Copilot Chat.</p>

  <ul>
    <li><code>=COUNTA(A2:A21)</code> counts the populated ID cells and confirms that there are 20 rows.</li>
    <li><code>=COUNT(B2:B21)</code> counts the numeric scores and confirms that there are 19 numbers.</li>
    <li><code>=COUNTBLANK(B2:B21)</code> confirms that there is 1 blank score.</li>
  </ul>

  <p>Only after you have checked those numbers yourself should you upload the file using your CUHK sign-in. Paste the supplied prompt contract before asking any questions. The details of that contract are studied later in Topic 1.9.1; for now, simply use the provided version.</p>

  <p>When the upload finishes, ask two questions in order:</p>

  <ol>
    <li>Did the upload succeed?</li>
    <li>Did the tool correctly identify 20 rows, 2 columns and 1 missing value?</li>
  </ol>

  <p>Record exactly what happened. Include the date and the tool version in your log. AI systems change over time, so an undated result cannot be interpreted properly months later.</p>

  <h4>Checking the Counts in R</h4>

  <p>The probe's reference answers are given in the table below (mean 50.84, median 53, sample SD 10.82). At this stage, the checks that matter are the structural ones: 20 rows, 19 observed scores and 1 blank value.</p>

  <pre class="r-code"># The values below stand in for the count checks only: this code checks
# the structure (20 rows, 19 numbers, 1 blank), not the actual scores.
# The probe's reference answers are given in the table below.
score &lt;- c(rep(1, 19), NA)

rows &lt;- length(score)
numbers &lt;- sum(!is.na(score))
blanks &lt;- sum(is.na(score))

cat("Rows:", rows, "\n")
cat("Numeric scores:", numbers, "\n")
cat("Blank cells:", blanks, "\n")</pre>

  <pre class="r-output">Rows: 20
Numeric scores: 19
Blank cells: 1</pre>

  <div class="workbench">
    <h5>WebR Workbench Task</h5>

    <p>Run the R code above in the WebR workbench.</p>

    <ol>
      <li>Confirm that the output reports 20 rows.</li>
      <li>Confirm that only 19 values are counted as scores.</li>
      <li>Confirm that exactly 1 value is missing.</li>
      <li>Explain, in one sentence, why the sample size is 19 rather than 20.</li>
    </ol>
  </div>

  <h4>Python and Excel Counterparts</h4>

  <pre><code># Python equivalent

import pandas as pd

score = [1] * 19 + [None]

rows = len(score)
numbers = pd.Series(score).count()
blanks = pd.Series(score).isna().sum()

print("Rows:", rows)
print("Numeric scores:", numbers)
print("Blank cells:", blanks)</code></pre>

  <p>The expected Python output is:</p>

  <pre class="r-output">Rows: 20
Numeric scores: 19
Blank cells: 1</pre>

  <p>Excel performs the same verification with:</p>

  <ul>
    <li><code>=COUNTA(A2:A21)</code> → 20</li>
    <li><code>=COUNT(B2:B21)</code> → 19</li>
    <li><code>=COUNTBLANK(B2:B21)</code> → 1</li>
  </ul>

  <h4>Reference Answers for the Probe</h4>

  <p>The Excel reference row in the table below gives the values that the AI must reproduce if it has interpreted the uploaded file correctly. Look at that row first — it is the standard every other run is judged against.</p>

  <table>
    <thead>
      <tr>
        <th>Run</th>
        <th>n</th>
        <th>Mean</th>
        <th>Median</th>
        <th>Sample SD</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Excel reference</td>
        <td>19</td>
        <td>50.84</td>
        <td>53.00</td>
        <td>10.82</td>
      </tr>
      <tr>
        <td>Uploaded file, code run</td>
        <td>19</td>
        <td>50.84</td>
        <td>53.00</td>
        <td>10.82</td>
      </tr>
      <tr>
        <td>Pasted text, blank treated as 0</td>
        <td>20</td>
        <td>48.30</td>
        <td>51.00</td>
        <td>15.50</td>
      </tr>
    </tbody>
  </table>

  <p><strong>Figure caption:</strong> Capability probe: three runs, one file. Pasting the data as text can cause the blank value to be interpreted as 0 (H1). When that happens, <em>n</em>, the mean, the median and the standard deviation all change.</p>

  <p>You will investigate that failure mode in detail later in Topic 1.8.3. For now, the important idea is simpler: write down the correct answers before you ask the AI. Otherwise, you have no way to tell whether the response is correct.</p>

  <h4>Audit Table</h4>

  <p>After each probe, compare the AI's answer with your own verification. If they disagree, classify the issue using the H1-H6 codes introduced in Topic 1.5.4.</p>

  <table>
    <thead>
      <tr>
        <th>What AI reported</th>
        <th>Your recomputation</th>
        <th>Match?</th>
        <th>H-code</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td></td>
        <td></td>
        <td>Yes / No</td>
        <td>H1–H6</td>
      </tr>
      <tr>
        <td></td>
        <td></td>
        <td>Yes / No</td>
        <td>H1–H6</td>
      </tr>
      <tr>
        <td></td>
        <td></td>
        <td>Yes / No</td>
        <td>H1–H6</td>
      </tr>
      <tr>
        <td></td>
        <td></td>
        <td>Yes / No</td>
        <td>H1–H6</td>
      </tr>
    </tbody>
  </table>

  <p>Attach a short transcript of the interaction to your log. The table is useful only if someone can later see exactly what the AI was asked and what it returned.</p>

  <div class="practice">
    <h4>Try 1</h4>

    <p>What should the tool report for rows and columns?</p>

    <div class="answers">
      <p><strong>Answer:</strong> The file contains 20 rows and 2 columns. It also contains 1 missing score, so the correct sample size is <em>n</em> = 19.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>Why do we use a file with known answers?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Because you can immediately tell whether the tool is producing correct results. Without known answers, an incorrect response may look convincing and pass unnoticed.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea.</strong> Test a new AI tool on a dataset whose answers are already known.</p>

    <ul>
      <li>The probe contains 20 rows and 2 columns.</li>
      <li>One score is blank.</li>
      <li>The true sample size is therefore <em>n</em> = 19.</li>
      <li>Check the file yourself before asking the AI.</li>
      <li>Record the date, tool version and transcript in your log.</li>
    </ul>
  </div>

  <p>In the next subtopic, you will move beyond counting rows and columns. The probe will be used to check whether Copilot can reproduce the correct numerical summaries and whether its calculations remain consistent when you ask for the code behind them.</p>
<h3>1.8.2 Request <em>n</em>, Missing Count, Mean, Median, SD and a Histogram</h3>

  <p>In the previous subtopic, you confirmed that the upload worked and that the file contained 20 rows, 2 columns and 1 missing score. That structural check comes first. Once the file has been counted correctly, you can move on to the six outputs that matter.</p>

  <p>Your goal is not merely to obtain answers from Copilot. Your goal is to verify every answer independently. A result that sounds reasonable is not automatically a correct result.</p>

  <h4>Ask for Six Outputs, Not One</h4>

  <p>Request the following from the uploaded file:</p>

  <ul>
    <li>Sample size (<em>n</em>)</li>
    <li>Number of missing values</li>
    <li>Mean</li>
    <li>Median</li>
    <li>Sample SD</li>
    <li>Histogram of <code>score</code></li>
  </ul>

  <p>Ask for the code used to generate each result. The code provides an audit trail. Without it, you can see the answer but not the method that produced it.</p>

  <div class="callout note">
    <p><strong>What should go into your log?</strong></p>
    <ul>
      <li>The value reported by the AI.</li>
      <li>Whether executable code was shown.</li>
      <li>Whether the code was actually run.</li>
      <li>Your own Excel value for comparison.</li>
    </ul>
  </div>

  <p>Several mistakes occur repeatedly in capability probes:</p>

  <ul>
    <li>The blank score is treated as a real value, causing <em>n</em> to become 20 instead of 19.</li>
    <li>The standard deviation is calculated using the population divisor <em>n</em> instead of the sample divisor <em>n − 1</em>.</li>
    <li>The histogram excludes the missing value but never tells you that a value was removed.</li>
  </ul>

  <h4>A Worked Audit</h4>

  <p>Imagine that Copilot returns all six outputs together with code. Before looking at the mean or the standard deviation, begin with the counts.</p>

  <ul>
    <li>Correct sample size: <em>n</em> = 19</li>
    <li>Correct missing count: 1</li>
  </ul>

  <p>If either count is wrong, every statistic that depends on those counts becomes suspicious.</p>

  <p>The reference values are in the table in 1.8.1: the Excel reference row is <em>n</em> = 19, mean 50.84, median 53 and sample SD 10.82, and the pasted-text run — blank treated as 0 — is <em>n</em> = 20, mean 48.30, median 51 and sample SD 15.50.</p>

  <div class="callout note">
    <p><strong>Dashboard analogy.</strong> Think of the six outputs as six instruments on a dashboard. You compare each dial against a known reading. The analogy is useful because it reminds you to inspect every output separately. Its limitation is that a dashboard can display five correct readings and one incorrect one. Agreement on some outputs does not guarantee agreement on all outputs.</p>
  </div>

  <h4>Checking the Sample SD Carefully</h4>

  <p>A particularly common error is the use of the population divisor rather than the sample divisor. Suppose the AI reports an SD of 10.53 while Excel's <code>STDEV.S</code> reports 10.82.</p>

  <p>One explanation is that the AI calculated a population SD. For a dataset with <em>n</em> = 19 observations, the relationship between the two standard deviations is:</p>

  <div class="fsaeq">
  \[
  s_{\text{population}}
  =
  s_{\text{sample}}
  \sqrt{\frac{n-1}{n}}
  =
  10.82\sqrt{\frac{18}{19}}
  \approx 10.53
  \]
  </div>

  <p>This calculation does not prove that the AI used the wrong divisor, but it is strong evidence that it may have used the population formula rather than the sample formula. The choice between the <em>n</em> and <em>n − 1</em> divisors returns in Topic 3.5.1, which treats range, IQR, variance and SD — including when each divisor belongs — together.</p>

  <h4>Recomputing the Divisor Check in R</h4>

  <p>The divisor check below works from the probe's stated reference values: <em>n</em> = 19 and sample SD 10.82.</p>

  <pre class="r-code">n <- 19
sample_sd <- 10.82

population_sd <- sample_sd * sqrt((n - 1) / n)

cat("n =", n, "\n")
cat("Sample SD =", sample_sd, "\n")
cat("Population-divisor SD =", round(population_sd, 2), "\n")</pre>

  <pre class="r-output">n = 19
Sample SD = 10.82
Population-divisor SD = 10.53</pre>

  <div class="workbench">
    <h4>WebR Workbench Task</h4>

    <ol>
      <li>Run the R code.</li>
      <li>Confirm that the population-divisor result rounds to 10.53.</li>
      <li>Explain why a value of 10.53 would not match Excel <code>STDEV.S</code>.</li>
      <li>State which divisor belongs to the sample SD calculation.</li>
    </ol>
  </div>

  <h4>Python and Excel Counterparts</h4>

  <pre><code># Python equivalent

import math

n = 19
sample_sd = 10.82

population_sd = sample_sd * math.sqrt((n - 1) / n)

print("n =", n)
print("Sample SD =", sample_sd)
print("Population-divisor SD =", round(population_sd, 2))</code></pre>

  <p>The expected Python output is:</p>

  <pre class="r-output">n = 19
Sample SD = 10.82
Population-divisor SD = 10.53</pre>

  <p>In Excel, compare:</p>

  <ul>
    <li><code>STDEV.S(...)</code> → sample SD</li>
    <li><code>STDEV.P(...)</code> → population SD</li>
  </ul>

  <p>If an AI claims to be reporting a sample SD, the value should agree with <code>STDEV.S</code>, not <code>STDEV.P</code>.</p>

  <h4>Checking the Histogram</h4>

  <p>A histogram deserves the same scrutiny as any numerical summary.</p>

  <p>When you inspect the chart:</p>

  <ul>
    <li>Check that both axes are labelled.</li>
    <li>Check how many observations were plotted.</li>
    <li>Verify that the bar counts add up to the reported <em>n</em>.</li>
    <li>Ask whether the chosen bin width makes sense for only 19 values.</li>
  </ul>

  <p>You will study histogram construction in detail in Topic 3.2.1, but even now you can perform these basic checks.</p>

  <h4>Ask-AI Prompt</h4>

  <div class="callout note">
    <p><strong>Goal:</strong> Request all six outputs together with the code used to generate them.</p>

    <p><em>[Paste prompt contract.] Using only the attached file, report n, number of missing values in score, mean, median, sample SD, and a histogram of score. Show the code you ran for each.</em></p>

    <p>Before running anything, inspect the draft code line by line. Check the variables being analysed, the rows included and any filtering steps. Then compare the results against your own calculations.</p>

    <p><strong>Verification questions:</strong></p>

    <ul>
      <li>Is the reported SD a sample SD using <em>n − 1</em>?</li>
      <li>Is the reported sample size 19 rather than 20?</li>
    </ul>
  </div>

  <h4>Audit Table</h4>

  <table>
    <thead>
      <tr>
        <th>Output</th>
        <th>Pasted-text chat</th>
        <th>Excel (truth)</th>
        <th>Your H-code</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>n</td>
        <td>20</td>
        <td>19</td>
        <td>OK / H1 / H2 / H3</td>
      </tr>
      <tr>
        <td>missing</td>
        <td>0</td>
        <td>1</td>
        <td>OK / H1 / H2 / H3</td>
      </tr>
      <tr>
        <td>mean</td>
        <td>48.30</td>
        <td>50.84</td>
        <td>OK / H1 / H2 / H3</td>
      </tr>
      <tr>
        <td>median</td>
        <td>51</td>
        <td>53</td>
        <td>OK / H1 / H2 / H3</td>
      </tr>
      <tr>
        <td>SD</td>
        <td>15.50</td>
        <td>10.82</td>
        <td>OK / H1 / H2 / H3</td>
      </tr>
    </tbody>
  </table>

  <div class="practice">
    <h4>Try 1</h4>

    <p>The AI reports an SD of 10.53, but Excel <code>STDEV.S</code> reports 10.82. What is one likely explanation?</p>

    <div class="answers">
      <p><strong>Answer:</strong> The AI may have used the population divisor <em>n</em>, equivalent to <code>STDEV.P</code>, instead of the sample divisor <em>n − 1</em> used by <code>STDEV.S</code>.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>Which Excel function should match an AI output labelled “sample SD”?</p>

    <div class="answers">
      <p><strong>Answer:</strong> <code>STDEV.S</code>.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea.</strong> Request all six outputs and verify every one.</p>

    <ul>
      <li>Ask for code as well as results.</li>
      <li>Compare each output with your own Excel reference.</li>
      <li>Check whether <em>n</em> excludes missing values.</li>
      <li>Check whether the SD uses the sample divisor.</li>
      <li>Confirm that histogram bar counts add up to the number of plotted observations.</li>
    </ul>
  </div>

  <p>Next, you will run the same probe under different conditions: once in a fresh chat and once with the data pasted directly into the conversation. That comparison will reveal how a seemingly small change in workflow can create a completely different result.</p>
<h3>1.8.3 Repeat in a Fresh Chat and with Pasted Data</h3>

  <p>In the previous subtopic, you checked the six outputs from the uploaded probe file and compared them with your Excel reference values. Now you keep the data and the question exactly the same, but change the way the information reaches Copilot.</p>

  <p>This is a useful statistical test of the tool itself. If only the delivery method changes, should the answer change as well?</p>

  <h4>Run the Probe a Second and Third Time</h4>

  <p>Repeat the capability probe in two new settings:</p>

  <ol>
    <li>A fresh chat with no previous conversation history.</li>
    <li>The same data pasted directly into the chat as plain text.</li>
  </ol>

  <p>The uploaded-file run preserves the structure of the dataset. Pasted text is more fragile. A blank cell can lose its identity during copying and pasting, and the missing value may be interpreted as something else. A common outcome is that the blank becomes a zero.</p>

  <div class="callout warning">
    <p><strong>A blank is not a zero.</strong> A missing value means “no value was recorded”. A score of 0 means a value was recorded and that value happened to be zero. Treating one as the other changes the dataset.</p>
  </div>

  <h4>What Typically Happens?</h4>

  <p>A common pattern is that the uploaded-file run reproduces the correct results and provides executable code, while the pasted-text run produces different answers and no execution evidence. See the reference table in 1.8.1 for the numbers: the uploaded-file run matches the Excel reference row (<em>n</em> = 19, mean 50.84, median 53, sample SD 10.82), while the pasted-text run gives <em>n</em> = 20, mean 48.30, median 51 and sample SD 15.50.</p>

  <p>The uploaded-file result matches the known answers. The pasted-text result does not. The difference is caused by one false observation that never existed in the original file.</p>

  <div class="callout note">
    <p><strong>MTR analogy.</strong> Pasting data is like reading a phone number aloud in a crowded MTR carriage. Uploading a file is like sending the number by text message. The comparison is helpful because it highlights how information can be distorted in transmission. The limitation is that even a text message can contain a mistake, so you still need to verify the result afterwards.</p>
  </div>

    <p>The mean falls from 50.84 to 48.30: the total score is unchanged, but it is now shared among 20 values instead of 19, so the blank-as-0 mean is 48.298. The standard deviation rises much more sharply, from 10.82 to 15.50: the false zero sits far below the centre of the data, so the new sum of squares — the total squared distance of the scores from their new mean — grows to about 4562.8, against 2107.3 before. The median also shifts, from 53 to 51, because inserting one extra value changes the ordering of the observations.</p>

  <div class="callout extension">
  <p><strong>Extension — Deriving the blank-as-zero effect.</strong> Prerequisite: the sample mean and sample SD from 1.8.1–1.8.2, including the n − 1 divisor checked in 1.8.2. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>Why does one false zero change the results so much?</strong></p>

  <p>The mean changes because an extra value has been added to the dataset.</p>

  <p>The original total score is:</p>

  <div class="fsaeq">
  \[
  \sum x
  =
  19 \times 50.84
  =
  965.96
  \]
  </div>

  <p>When a false zero is added, the total stays the same but the divisor increases from 19 to 20.</p>

  <div class="fsaeq">
  \[
  \bar{x}_{\text{new}}
  =
  \frac{19 \times 50.84}{20}
  =
  48.298
  \approx 48.30
  \]
  </div>

  <p>The standard deviation changes even more dramatically because the false zero sits far below the centre of the dataset.</p>

  <p>Using the reported sample SD of 10.82 and the original sample size of 19, the original sum of squares is:</p>

  <div class="fsaeq">
  \[
  SS_{\text{old}}
  =
  (19-1)(10.82)^2
  =
  2107.3032
  \]
  </div>

  <p>After adding the false zero and shifting the mean to 48.298, the sum of squares becomes:</p>

  <div class="fsaeq">
  \[
  SS_{\text{new}}
  =
  SS_{\text{old}}
  +
  19(50.84-48.298)^2
  +
  (0-48.298)^2
  \approx
  4562.7735
  \]
  </div>

  <p>Using the sample divisor for the new sample size of 20:</p>

  <div class="fsaeq">
  \[
  s_{\text{new}}
  =
  \sqrt{\frac{4562.7735}{20-1}}
  \approx
  15.50
  \]
  </div>

  <p>The median also shifts from 53 to 51 because inserting an additional value changes the ordering of the observations.</p>

  <p><strong>Recomputing the blank-as-zero effect in R.</strong></p>

  <pre class="r-code">n_old <- 19
mean_old <- 50.84
sd_old <- 10.82

mean_new <- (n_old * mean_old) / (n_old + 1)

ss_old <- (n_old - 1) * sd_old^2

ss_new <- ss_old +
  n_old * (mean_old - mean_new)^2 +
  (0 - mean_new)^2

sd_new <- sqrt(ss_new / ((n_old + 1) - 1))

cat("New mean =", sprintf("%.2f", mean_new), "\n")
cat("Old SS =", round(ss_old, 1), "\n")
cat("New SS =", round(ss_new, 1), "\n")
cat("New sample SD =", sprintf("%.2f", sd_new), "\n")</pre>

  <pre class="r-output">New mean = 48.30
Old SS = 2107.3
New SS = 4562.8
New sample SD = 15.50</pre>

  <div class="workbench">
    <p><strong>WebR workbench task.</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Verify that the recomputed mean is 48.30.</li>
      <li>Verify that the recomputed sum of squares is approximately 4562.8.</li>
      <li>Verify that the recomputed sample SD is approximately 15.50.</li>
      <li>Explain why the false zero affects the SD more strongly than the mean.</li>
    </ol>
  </div>

  <p><strong>Python and Excel counterparts.</strong></p>

  <pre><code># Python equivalent

import math

n_old = 19
mean_old = 50.84
sd_old = 10.82

mean_new = (n_old * mean_old) / (n_old + 1)

ss_old = (n_old - 1) * sd_old**2

ss_new = (
    ss_old
    + n_old * (mean_old - mean_new)**2
    + (0 - mean_new)**2
)

sd_new = math.sqrt(ss_new / ((n_old + 1) - 1))

print("New mean =", round(mean_new, 2))
print("Old SS =", round(ss_old, 1))
print("New SS =", round(ss_new, 1))
print("New sample SD =", round(sd_new, 2))</code></pre>

  <p>The expected Python output is:</p>

  <pre class="r-output">New mean = 48.3
Old SS = 2107.3
New SS = 4562.8
New sample SD = 15.5</pre>

  <p>In Excel, the same audit can be reproduced by calculating the revised mean first, then recomputing the sum of squares around the new centre before applying the sample divisor <em>n − 1</em>.</p>

  
  </div><h4>What Should Go into the Log?</h4>

  <p>A typical pasted-text response might contain the statement:</p>

  <p><em>n = 20, mean ≈ 48.30</em></p>

  <p>Your audit record should identify two separate problems:</p>

  <ul>
    <li><strong>H1</strong>: the blank value has been interpreted as a real score of 0.</li>
    <li><strong>No execution evidence</strong>: no code was shown or run to support the calculation.</li>
  </ul>

  <p>These are different issues. A numerical mistake and a missing audit trail should both be recorded.</p>

  <h4>Audit Table</h4>

  <p>Use the same audit table as in 1.8.2: one row for each of the five outputs (<em>n</em>, missing, mean, median, SD), with the pasted-text value, the Excel reference value and your H-code.</p>

  <div class="callout note">
    <p><strong>Optional go deeper:</strong> Reading mathematics aloud. Practise turning symbolic expressions into spoken explanations. Being able to read a formula aloud often reveals whether you genuinely understand what each symbol represents. This optional extension is not counted in the core study time.</p>
  </div>

  <div class="practice">
    <h4>Try 1</h4>

    <p>Write one sentence for your log summarising what you learned.</p>

    <div class="answers">
      <p><strong>Example answer:</strong> Repeating the probe showed that pasting data can convert a missing value into a false zero, so I should upload files, check the code and verify <em>n</em> independently.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>Which setting most often produced the H1 error?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Pasted text.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea.</strong> The same question can produce different answers when the data are delivered differently.</p>

    <ul>
      <li>Compare uploaded-file, fresh-chat and pasted-text runs.</li>
      <li>A missing value can become a false zero when pasted as text.</li>
      <li>The false zero changes <em>n</em>, the mean, the median and the SD.</li>
      <li>Upload files when possible.</li>
      <li>Ask for code and check that it was executed.</li>
      <li>Verify at least one result yourself before trusting the rest.</li>
    </ul>
  </div>

  <p>You now have a complete capability probe: a known-answer file, independent checks and H-code classifications for failures. Keep this idea in mind: the missing-value codes return in Topic 2.2.3 (blank, NA, −99), the same kind of error viewed through simulation returns in Topic 6.6.1, and the H-codes are systematised in Topic 1.5.4. In Topic 1.9, these results become part of a reproducibility log so that your future AI-assisted analyses can be checked, repeated and audited.</p>
</section>

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific examples appeared in the source.
   - CUHK context retained throughout; the MTR-carriage analogy (1.8.3) and the known-weight calibration analogy (1.8.1) are the Hong Kong anchors.

2. **Equation boxes fixed**
   - No prose, warnings or definitions were placed inside equation boxes.
   - 1.8.2: the divisor formula is real mathematics, introduced in words and interpreted after: s_population = s_sample√((n−1)/n) = 10.82√(18/19) ≈ 10.53.
   - 1.8.3: five equation boxes, all real mathematics: Σx = 19 × 50.84 = 965.96; x̄_new = 19 × 50.84/20 = 48.298 ≈ 48.30; SS_old = 18 × 10.82² = 2107.3032; SS_new = 4562.7735; s_new = √(4562.7735/19) ≈ 15.50.

3. **R code / workbench added**
   - Every subtopic now has runnable R code deriving its numbers from stated summaries (never assigning a printed result as a constant), exact matching output, a WebR workbench task, and a Python counterpart with Excel instructions.
   - 1.8.1: count checks only — the 1s in `c(rep(1, 19), NA)` are placeholders for the count checks, not the real probe scores (the raw scores are not in the source).
   - 1.8.2: R derives the population-divisor SD 10.53 from the stated summaries.
   - 1.8.3: R derives the blank-as-zero effect (mean 48.30, SS 4562.8, SD 15.50) from the stated summaries; the two `cat()` lines use `sprintf("%.2f", …)` so the printed 48.30 / 15.50 is what the code really prints.

4. **Readings dropped or left empty**
   - No readings from the DELETE list. MAT Ch. 2, MAT §1.6 and GRÄ Ch. 17 (all verified real) are kept as credits-section entries only (assembly); no author or source names appear in the lesson body, and no "Read:" or "Source:" lines exist anywhere in the body.

5. **Examples / figures / widgets kept**
   - 20-row score file (20 rows, 2 columns, 1 blank, n = 19) in all three subtopics, with the same values throughout: Excel reference 19/50.84/53.00/10.82; pasted-text run 20/48.30/51.00/15.50; divisor check 10.53.
   - The three-runs comparison is presented as a table in each subtopic (the chart form is an assembly decision; the data and caption are fully preserved).
   - Six outputs, log requirements, typical slips, histogram checks, dashboard analogy with its limitation, Ask-AI prompt verbatim with the two verification questions, 5-row audit tables, MTR analogy with its limitation, H1 + no-execution-evidence two-faults log entry, 'Reading mathematics aloud' go-deeper item, 3× Try 1 and 3× Quick Check Q1 with answers.
   - Cross-references restored as explicit forward pointers: 3.2.1 (histogram construction) and 3.5.1 (n vs n−1 divisor) in 1.8.2; 2.2.3 (missing-value codes), 6.6.1 (Monte Carlo) and 1.5.4 (H-codes) in 1.8.3.
   - Builds on 1.7 and 1.8.1/1.8.2 in turn; closes the topic and hands on to 1.9.

6. **Anything uncertain**
   - The source does not expose hidden widget logic, hints, auto-marking rules or interactive behaviour. Only visible table structure, labels and teaching purpose were preserved.
   - The raw probe scores are unavailable (they appear in neither the website source nor the T1_8 deck data), so all calculations were derived solely from the stated summary values.
   - **Flag for the W1 smoothing pass:** the W1 plan treats 1.8's probe as the 1.6/1.7 score file, but that file has sum 948 / mean 49.8947 while 1.8's probe has mean 50.84 (19 × 50.84 = 965.96). 1.8's own numbers are used consistently here and are internally consistent; the cross-topic file identity needs the smoothing pass.
   - The median shift 53 → 51 (1.8.3) is reported from the source, not recomputable from the summaries.

7. **Core + Extension restructuring (2026-12-15)**
   - No content deleted. In 1.8.3, the full step-by-step blank-as-zero algebra (Σx = 965.96; x̄_new = 19 × 50.84 / 20 = 48.298 ≈ 48.30; SS_old = 18 × 10.82² = 2107.3032; SS_new ≈ 4562.7735; s_new ≈ 15.50) with the R/Python recomputation, workbench task and Excel note moved in place into Extension "Deriving the blank-as-zero effect" (prerequisite: sample mean and sample SD from 1.8.1–1.8.2, including the n − 1 divisor). The core states the results and the intuition (total unchanged, divisor 19 → 20; false zero far below the centre, so the sum of squares grows from about 2107.3 to about 4562.8; median 53 → 51). All numbers re-verified in Python during restructuring; no number changed.
