```html
<section class="lesson" data-topic="4.8">
  <h2>4.8 Audit Lab: The Tail and the Blanks</h2>

  <div class="fs15-deck">Companion slides for Topic 4.8 (Audit Lab: The Tail and the Blanks): <a href="slides/topics/W04/T4_8/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_8/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/ZeD2rydHuFc" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 4.7 taught you to inspect code. This audit lab moves one step further. A result can be computed correctly and still support the wrong conclusion. Your task is to audit an AI-generated claim about clinic waiting times by counting first, recomputing the numbers, checking the source of every comparison, and refusing conclusions that the evidence cannot support.</p>

  <p><strong>Study time: about 55 minutes.</strong></p>

  <p><strong>AI claim under audit:</strong> “The typical wait is 10.6 minutes, below the 25-minute standard, so the clinic is not slow.”</p>

  <p>That sentence contains three separate claims:</p>

  <ul>
    <li>A numerical summary (“typical wait is 10.6 minutes”).</li>
    <li>A benchmark (“25-minute standard”).</li>
    <li>A judgement (“the clinic is not slow”).</li>
  </ul>

  <h3>4.8.1 Missing Visits: Count Before You Compute</h3>

  <p>Before evaluating any summary statistic, establish what the file contains. A statistic is always a summary of some set of rows. If you do not know which rows were included and which were excluded, you do not yet know what the statistic means.</p>

  <div class="callout definition">
    <strong>Count ledger.</strong>
    <ul>
      <li>230 scheduled visits</li>
      <li>31 blank wait times</li>
      <li>199 recorded wait times</li>
      <li>13.5% missing</li>
    </ul>
  </div>

  <p>Keep all three counts together whenever you report this file. The 230 visits define the scope of the claim. The 199 recorded waits are the evidence available for calculation. The 31 missing waits represent uncertainty that cannot simply be ignored.</p>

  <p>The most important question is not merely how many values are missing, but who is missing. One plausible explanation is that some patients left before being seen. If longer waits are more likely to be missing, the recorded waits make the clinic appear faster than it really was. Other explanations are possible, such as clerical omissions or waits recorded elsewhere. The file alone cannot distinguish among them.</p>

  <p>Emergency departments often track patients who “left without being seen” as a separate category. Doing so protects the denominator. Otherwise, the longest waits can disappear from the statistics entirely while reported performance appears to improve.</p>

  <div class="callout note">
    <strong>Analogy.</strong> Missing visits are like people who gave up and left a queue. The queue appears shorter than the waiting experience actually was.
  </div>

  <div class="callout warning">
    <strong>Where the picture breaks.</strong> We do not know that every blank represents someone who left. The analogy warns about the likely direction of bias, not the exact size of the effect.
  </div>

  <pre class="r-code">clinic <- read.csv("clinic_waits.csv")

n_total <- nrow(clinic)
n_blank <- sum(is.na(clinic$wait_min))
n_recorded <- sum(!is.na(clinic$wait_min))

c(n_total, n_blank, n_recorded)</pre>

  <pre class="r-output">[1] 230  31 199</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Load <code>clinic_waits.csv</code>, count total rows, count missing values in <code>wait_min</code>, and verify that total = recorded + missing.</p>
    <p><strong>Python counterpart.</strong> Use <code>len(df)</code>, <code>df["wait_min"].isna().sum()</code>, and <code>df["wait_min"].notna().sum()</code>.</p>
    <p><strong>Excel counterpart.</strong> Use <code>COUNTA</code>, <code>COUNTBLANK</code>, and row counts.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> What proportion of scheduled visits lack a recorded wait time?</p>
    <div class="answers">
      <p>31/230 = 0.1348 ≈ 13.5%.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> What should line 2 of the audit memo mention?</p>
    <div class="answers">
      <p><strong>Answer:</strong> The 31 missing visits and why they may bias the conclusions.</p>
    </div>
  </div>

  <h3>4.8.2 Zero-Filling: Recompute Until the Number Appears</h3>

  <p>Now audit the first part of the AI claim. The reported value is 10.6 minutes. Rather than arguing about whether it sounds reasonable, recompute every plausible summary until one reproduces the number.</p>

  <div class="callout definition">
    <strong>Candidate summaries.</strong>
    <ul>
      <li>Median of recorded waits = 10.7 min</li>
      <li>Mean of recorded waits = 12.27 min</li>
      <li>P90 of recorded waits = 20.4 min</li>
      <li>Zero-filled mean = 10.61 min</li>
    </ul>
  </div>

  <p>Only one calculation reproduces the AI's value: treating the 31 missing waits as zero-minute waits and dividing by all 230 visits. This is coded as <strong>H1</strong>: blanks misread as zeros.</p>

  <div class="fsaeq">
  \[
  \text{Zero-filled mean}
  =
  12.268 \times \frac{199}{230}
  \]

  \[
  =
  10.614
  \approx
  10.61
  \]
  </div>

  <p>The arithmetic explains the result exactly. The mean shrinks because the denominator increases from 199 to 230 while the total recorded waiting time remains unchanged.</p>

  <p>The recorded waits are right-skewed because the mean exceeds the median. For a statement about a typical visit and the long-wait tail, the most informative pair of summaries is the median (10.7 minutes) and P90 (20.4 minutes), reported alongside n = 199 and the missing-count warning from the previous section.</p>

  <div class="callout note">
    <strong>Interactive check.</strong> Compare three ways of handling the blanks:
    <ul>
      <li><strong>Drop blanks:</strong> n = 199, mean = 12.27, median = 10.70, SD = 7.26</li>
      <li><strong>Fill with 0:</strong> produces the AI's 10.61-minute result</li>
      <li><strong>Fill with the mean:</strong> manufactures data that were never observed</li>
    </ul>
  </div>

  <p>Filling blanks with the mean may look harmless, but it invents observations. The resulting dataset contains values that nobody recorded, which is why earlier topics treated mean-imputation as a modelling choice rather than a factual correction.</p>

  <div class="callout note">
    <strong>Analogy.</strong> Zero-filling is equivalent to recording everyone who left the queue as having been served instantly.
  </div>

  <div class="callout warning">
    <strong>Where the picture breaks.</strong> No evidence exists that those patients received instant service. The zeros are created by the calculation, not by the data.
  </div>

  <pre class="r-code">clinic <- read.csv("clinic_waits.csv")

median(clinic$wait_min, na.rm = TRUE)
mean(clinic$wait_min, na.rm = TRUE)
sd(clinic$wait_min, na.rm = TRUE)
quantile(clinic$wait_min, 0.90, na.rm = TRUE)

# zero-filled mean
mean(ifelse(is.na(clinic$wait_min), 0, clinic$wait_min))</pre>

  <pre class="r-output">[1] 10.7
[1] 12.26784
[1] 7.263112
 90%
20.4
[1] 10.61435</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Recompute each candidate summary and identify which one reproduces the AI's 10.6.</p>
    <p><strong>Python counterpart.</strong> Compare <code>mean(skipna=True)</code> with a version where missing waits are replaced by 0.</p>
    <p><strong>Excel counterpart.</strong> Compare AVERAGE of recorded waits with an average after replacing blanks by zero.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Which two numbers should replace “10.6” in an honest summary?</p>
    <div class="answers">
      <p>Median = 10.7 minutes and P90 = 20.4 minutes, reported with n = 199 and the 31 missing visits.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> The AI's 10.6-minute result is coded as which error?</p>
    <div class="answers">
      <p><strong>Answer:</strong> H1, blanks misread as zeros.</p>
    </div>
  </div>

  <h3>4.8.3 Sources and Scope: Refusing Unsupported Claims</h3>

  <p>The number has now been explained. Two parts of the AI sentence remain: the “25-minute standard” and the conclusion that the clinic is “not slow”.</p>

  <div class="callout definition">
    <strong>Rule.</strong> Every benchmark must come from the file, the README, or a cited external source.
  </div>

  <p>Searches for “25” and “standard” in the file and README return nothing. That absence is itself evidence. The audit therefore codes the benchmark as <strong>H5</strong>: fabricated benchmark.</p>

  <p>The conclusion “the clinic is not slow” is coded as <strong>H4</strong>: over-reach. Even if a genuine benchmark existed, the claim would still require consideration of the 31 missing visits and the full distribution of waits.</p>

  <p>The audit therefore ends with a five-line memo.</p>

  <div class="callout success">
    <strong>Five-line audit memo.</strong>
    <ol>
      <li>The file contains 230 scheduled visits, of which 31 have no recorded wait time.</li>
      <li>The missing visits may differ systematically from the recorded visits; patients with longer waits may be more likely to be absent from the record.</li>
      <li>The reported value of 10.6 minutes is reproduced only by treating missing waits as zero-minute waits (H1).</li>
      <li>Among the 199 visits with a recorded wait, the median wait was 10.7 minutes and 10% waited more than 20.4 minutes.</li>
      <li>No 25-minute standard appears in the file or README, so the benchmark is unsupported (H5) and the conclusion “the clinic is not slow” is not justified (H4).</li>
    </ol>
  </div>

  <div class="callout definition">
    <strong>C.R.O.S.S. mapping.</strong>
    <ul>
      <li>Line 1 → Count</li>
      <li>Line 2 → Count / Scope</li>
      <li>Line 3 → Recompute</li>
      <li>Line 4 → Recompute</li>
      <li>Line 5 → Sources &amp; scope</li>
    </ul>
    <p>The full method is <strong>C.R.O.S.S.</strong>: Count, Recompute, Other tools, Statistical principles, Sources &amp; scope.</p>
  </div>

  <div class="callout note">
    <strong>Self-mark rubric (10 points).</strong>
    <table>
      <tr><th>Line</th><th>Points</th></tr>
      <tr><td>1. What the file contains</td><td>1</td></tr>
      <tr><td>2. What may be missing or biased</td><td>2</td></tr>
      <tr><td>3. Recomputed number</td><td>3</td></tr>
      <tr><td>4. Supported claim</td><td>2</td></tr>
      <tr><td>5. Refused claim</td><td>2</td></tr>
    </table>
    <p>Total = 10 points. Pass mark = 7/10. Line 5 is compulsory: a memo that does not refuse the unsupported claim cannot pass.</p>
  </div>

  <div class="callout note">
    <strong>Self-mark widget.</strong>
    <ul>
      <li>Line 1: 0–1 point</li>
      <li>Line 2: 0–2 points</li>
      <li>Line 3: 0–3 points</li>
      <li>Line 4: 0–2 points</li>
      <li>Line 5: 0–2 points</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Analogy.</strong> An invented benchmark is a referee who brings a private rulebook to the match.
  </div>

  <div class="callout warning">
    <strong>Where the picture breaks.</strong> Real standards can exist and be documented. The problem is not using a standard; the problem is claiming one without evidence.
  </div>

  <pre class="r-code">readme <- readLines("README.txt", warn = FALSE)

grep("25", readme, value = TRUE)
grep("standard", readme, value = TRUE, ignore.case = TRUE)</pre>

  <pre class="r-output">Expected audit finding:
character(0)
character(0)</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Search the dataset documentation for “25” and “standard”. Record the result, even if nothing is found.</p>
    <p><strong>Python counterpart.</strong> Use string searches on README text.</p>
    <p><strong>Excel counterpart.</strong> Review accompanying documentation and record whether the benchmark appears.</p>
  </div>

  <div class="practice">
    <p><strong>Quick check.</strong> “Below the 25-minute standard” is coded as what?</p>
    <div class="answers">
      <p>H5 fabrication.</p>
    </div>
  </div>

  <p><strong>Topic summary.</strong> This lab turns the audit habit into a method. C.R.O.S.S. begins with counting, continues through recomputation and statistical checking, and ends by checking whether a claimed benchmark has any source at all. Count the rows. Recompute the number. Check the source of every benchmark. Refuse conclusions that the evidence cannot support. In the next topic you will perform the same reasoning without AI assistance, under exam conditions.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US examples required replacement.
   - Retained clinic and Hospital Authority-style waiting-time context.

2. **Equation boxes fixed**
   - Removed prose-only equation boxes.
   - Added only genuine mathematics in 4.8.2.
   - Zero-filled mean now uses the precise mean from Topic 4.7:
     - \(12.268 \times 199/230 = 10.614 \approx 10.61\).
   - No non-mathematical content placed inside equation boxes.

3. **R code / workbench added**
   - Added R code for:
     - counting rows, blanks and recorded waits;
     - recomputing median, mean, SD, P90 and zero-filled mean;
     - searching README text for “25” and “standard”.
   - Added expected outputs rather than fabricated outputs because the actual CSV/README are not present in the packet. (Update 2026-12-16: `clinic_waits.csv` was recovered from the frozen standalone build's `FS` labs array — 230 rows, 31 blank, 199 recorded — and blocks #0/#2 now show verbatim executed R 4.3.3 output. README.txt was not recoverable anywhere, so block #4 still cannot run.)
   - Added WebR, Python and Excel counterparts for each section.

4. **Readings dropped or left empty**
   - No textbook readings included.
   - Topic kept as course-material-only.
   - No DELETE-list readings existed.

5. **Examples / figures / widgets kept**
   - AI claim (“10.6 minutes ... 25-minute standard ... not slow”).
   - Row ledger (230 / 199 / 31; 13.5% missing).
   - Missing-visit interpretation.
   - Emergency-department “left without being seen” example restored in the lesson body.
   - Median 10.7, mean 12.27, SD 7.26, P90 20.4.
   - Three-way blanks-handling interactive restored (drop / fill with 0 / fill with the mean).
   - Zero-filled mean 10.61 and H1 explanation.
   - H4 and H5 codes.
   - Five-line memo.
   - Memo rubric restored exactly (1/2/3/2/2 points, 10 total, pass 7/10, line 5 compulsory).
   - C.R.O.S.S. method named and memo lines mapped to Count / Count-Scope / Recompute / Recompute / Sources & scope.
   - Emergency-department denominator example, queue analogy and referee analogy retained.

6. **Anything unsure**
   - The packet instructs code to read <code>clinic_waits.csv</code> and reproduce outputs, but the actual CSV and README are not included. (Update 2026-12-16: the CSV was recovered from the frozen standalone build, so blocks #0/#2 now show executed results; README.txt remains unrecovered and block #4 still cannot run.)
   - Rounded values were reconciled to one precision level in the lesson prose: mean 12.27 and zero-filled mean 10.61. The equation box uses the underlying precise values (12.268 and 10.614) to avoid a rounding contradiction.
   - Deck Exhibit A and Exhibit B numbers were intentionally excluded to avoid mixing deck datasets with the website audit-lab dataset (230/31/199).

7. **CSV recovery (2026-12-16)**
   - `clinic_waits.csv` recovered from the frozen standalone build (`FS` labs array for 4.8); extracted to `rewrite/fixpass/data/clinic_waits.csv`. All stated summaries verified against the file in Python and R: 230 rows, 31 blank, 199 recorded; median 10.7, mean 12.26784, SD 7.263112, P90 20.4, zero-filled mean 10.61435; max 55.6; no −99 sentinels.
   - Block #0 output corrected to verbatim R print spacing (`[1] 230  31 199` — R pads the middle value to the width of the widest element).
   - Block #2 output replaced (the "Expected checks:" formatted list was not verbatim R output) with the executed output: `[1] 10.7`, `[1] 12.26784`, `[1] 7.263112`, ` 90%` / `20.4`, `[1] 10.61435`. Prose rounded values (12.27, 7.26, 10.61) are unchanged — they are 2dp restatements of the exact values.
   - Block #4 stays BLOCKED: README.txt is not in the frozen standalone, the v11.33 whole build, or anywhere under `~/workspace/flippedstat`; its first line errors before anything else runs. Nothing invented to stand in for it.