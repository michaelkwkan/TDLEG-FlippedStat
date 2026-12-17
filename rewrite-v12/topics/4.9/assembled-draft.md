<section class="lesson" data-topic="4.9">
  <h2>4.9 Block A Exam Practice and Post-Check</h2>

  <div class="fs15-deck">Companion slides for Topic 4.9 (Block A Exam Practice and Post-Check): <a href="slides/topics/W04/T4_9/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_9/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: No video for this topic by design.</p>

  <p>Four weeks of Block A end here, and the last topic changes the rules: no notes, no AI, a calculator, and a clock. The exam-format items in 4.9.1 ask you to recognise each question's tool before you use it, show your method, and refuse the claims the evidence cannot carry — the same audit habit, now without a safety net. The post-check in 4.9.2 then measures that unaided performance against where you started in Week 1, showing which item types have genuinely shifted and which still need work before Block B.</p>

  <p><strong>Study time: about 95 minutes.</strong></p>

  <p>The topic works in two steps. First the practice set: hand-worked items in exam format, the flawed standard deviation audited in C.R.O.S.S. order, the five waits as a model answer, and the orientation quiz as a mirror for your own gaps (4.9.1). Then the post-check: the same skills on different numbers, the gain chart read by slope rather than endpoints, the ten-item quiz, and two concrete revision targets to carry into Week 5 (4.9.2). By the end you know what Block A taught you that you can do alone — and what to repair before probability asks the same habits of you. That closes Block A; Week 5 opens Block B.</p>

<h3>4.9.1 Hand-Worked Items in the Style of an Exam (Formative Practice) Without AI</h3>

  <p>In 4.8, you used the full audit toolkit to evaluate an AI-generated claim. This subtopic asks a different question: can you apply the same skills yourself, under exam conditions, with a calculator but without AI assistance?</p>

  <p>This is formative practice. The purpose is not to rank students. The purpose is to reveal which ideas from Weeks 1–4 have become your own and which still depend on prompts, notes or software support.</p>

  <div class="callout definition">
    <p><strong>What is being tested?</strong></p>

    <p>These items draw from questions and variables, sampling and bias, margins of error, tables and rates, distributions, centre, spread, boxplots, z-scores, missing data, scatterplots, correlation and chart choice.</p>

    <p>The challenge is not only the arithmetic. First you must recognise which statistical idea the question is testing. Identifying the correct tool is part of the skill.</p>
  </div>

  <div class="callout note">
    <p><strong>Exam method</strong></p>

    <ol>
      <li>Write the formula.</li>
      <li>Substitute the values.</li>
      <li>Give the numerical answer with units where appropriate.</li>
      <li>Finish with a one-line interpretation.</li>
    </ol>

    <p>A number by itself is rarely a complete answer. The interpretation is where the statistical conclusion is stated.</p>

    <p>Some items require you to reject a claim. In those cases, <em>“cannot be concluded because...”</em> may be the full-mark answer. The marks come from the explanation that follows the word “because”.</p>
  </div>

  <p>Allow roughly six minutes per item. Treat the timing as information. If you are slow, identify whether the difficulty lies in choosing the method, carrying out the calculation or explaining the result. And if an item has you stuck, leave it and come back later: one honest attempt at every item tells you far more about your Block A skills than a whole session spent on a single item.</p>

  <h4>Formative Audit Task: A Flawed Standard Deviation</h4>

  <div class="callout warning">
    <p><strong>Important:</strong> this task is formative practice only. It is not graded, it does not count toward assessment, and the model answer appears on this page. Do not reuse it as a secure test.</p>
  </div>

  <p>An AI-generated report claims that the sample standard deviation of the values 2, 4, 4, 4, 5, 5, 7, 9 is 2.00 and uses that value for inference about a population.</p>

  <p>Audit the claim using the C.R.O.S.S. sequence:</p>

  <ul>
    <li><strong>C</strong>ount the rows, groups and missing values.</li>
    <li><strong>R</strong>ecompute the headline result.</li>
    <li><strong>O</strong>ther-tool check in R, Python or Excel — the routes are balanced, none is primary.</li>
    <li><strong>S</strong>tatistical principles.</li>
    <li><strong>S</strong>ources and scope of the corrected conclusion.</li>
  </ul>

  <p>Before viewing the model answer, recompute the standard deviation yourself.</p>

  <p>For the values 2, 4, 4, 4, 5, 5, 7 and 9:</p>

  <div class="fsaeq">
  \[
  \bar{x}=5
  \]
  </div>

  <div class="fsaeq">
  \[
  SS=\sum (x-\bar{x})^2=32
  \]
  </div>

  <p>The AI's reported value comes from dividing by <em>n</em>.</p>

  <div class="fsaeq">
  \[
  \sigma=\sqrt{\frac{32}{8}}=2.00
  \]
  </div>

  <p>The correct sample standard deviation uses <em>n-1</em>.</p>

  <div class="fsaeq">
  \[
  s=\sqrt{\frac{32}{7}}\approx 2.14
  \]
  </div>

  <p><strong>Say it:</strong> 2.00 is the population SD. If the report claims to be using the sample SD for inference, the calculation is wrong. The corrected sample SD is approximately 2.14.</p>

  <h4>Model Answer Example</h4>

  <p>Consider the item:</p>

  <blockquote>
    Five waits: 4, 7, 9, 12, 40. Which centre would you report and why?
  </blockquote>

  <p>Read the question carefully. It asks for both a numerical summary and a justification.</p>

  <div class="fsaeq">
  \[
  \bar{x}=\frac{4+7+9+12+40}{5}=14.4
  \]
  </div>

  <div class="fsaeq">
  \[
  \text{Median}=9
  \]
  </div>

  <p><strong>Say it:</strong> the wait time of 40 pulls the mean upward. The median of 9 better represents the typical wait and should be reported.</p>

  <h4>Orientation Quiz</h4>

  <p>Before attempting the quiz, predict your score. Compare that prediction with the result afterwards.</p>

  <div class="callout note">
    <p><strong>Orientation quiz histogram</strong></p>

    <p>Scores are shown on a scale from 0 to 10 using a synthetic cohort. The cohort is generated for teaching purposes and exists only to provide a plausible comparison group.</p>

    <p>This figure is a mirror, not a league table. The important information is not your position in the distribution. The important information is which questions you missed and which lessons those mistakes point back to.</p>
  </div>

  <h4>Checking the Calculations in R</h4>

  <pre class="r-code">x <- c(2,4,4,4,5,5,7,9)

mean_x <- mean(x)
ss <- sum((x - mean_x)^2)

pop_sd <- sqrt(ss / length(x))
sample_sd <- sd(x)

y <- c(4,8,6,2)

s_try1 <- sd(y)

n <- 625
phat <- 0.54

se <- sqrt(phat * (1 - phat) / n)
moe <- 1.96 * se

lower <- phat - moe
upper <- phat + moe

Q1 <- 18
Q3 <- 30
IQR <- Q3 - Q1
upper_fence <- Q3 + 1.5 * IQR

waits <- c(4,7,9,12,40)

cat(sprintf("Mean: %g\n", mean_x))
cat(sprintf("SS: %g\n", ss))
cat(sprintf("Population SD: %.2f\n", pop_sd))
cat(sprintf("Sample SD: %.2f\n", sample_sd))
cat(sprintf("Try1 s: %.2f\n", s_try1))
cat(sprintf("SE: %.4f\n", se))
cat(sprintf("Margin: %.1f pp\n", moe * 100))
cat(sprintf("CI: %.1f%%-%.1f%%\n", lower * 100, upper * 100))
cat(sprintf("Upper fence: %g\n", upper_fence))
cat(sprintf("Wait mean: %g\n", mean(waits)))
cat(sprintf("Wait median: %g\n", median(waits)))</pre>

  <pre class="r-output">Mean: 5
SS: 32
Population SD: 2.00
Sample SD: 2.14
Try1 s: 2.58
SE: 0.0199
Margin: 3.9 pp
CI: 50.1%-57.9%
Upper fence: 48
Wait mean: 14.4
Wait median: 9</pre>

  <h4>Python Counterpart</h4>

  <pre><code>import math
import statistics

x = [2,4,4,4,5,5,7,9]

mean_x = sum(x) / len(x)
ss = sum((v - mean_x) ** 2 for v in x)

pop_sd = math.sqrt(ss / len(x))
sample_sd = statistics.stdev(x)

y = [4,8,6,2]

s_try1 = statistics.stdev(y)

n = 625
phat = 0.54

se = math.sqrt(phat * (1 - phat) / n)
moe = 1.96 * se

lower = phat - moe
upper = phat + moe

print("Mean:", mean_x)
print("SS:", ss)
print(f"Population SD: {pop_sd:.2f}")
print(f"Sample SD: {sample_sd:.2f}")
print(f"Try1 s: {s_try1:.2f}")
print(f"SE: {se:.4f}")
print(f"Margin: {moe*100:.1f} pp")
print(f"CI: {lower*100:.1f}%-{upper*100:.1f}%")
Q1 = 18
Q3 = 30
IQR = Q3 - Q1
upper_fence = Q3 + 1.5 * IQR

waits = [4,7,9,12,40]

print(f"Upper fence: {upper_fence:g}")
print("Wait mean:", statistics.mean(waits))
print("Wait median:", statistics.median(waits))</code></pre>

  <pre class="r-output">Mean: 5.0
SS: 32.0
Population SD: 2.00
Sample SD: 2.14
Try1 s: 2.58
SE: 0.0199
Margin: 3.9 pp
CI: 50.1%-57.9%
Upper fence: 48
Wait mean: 14.4
Wait median: 9</pre>

  <h4>Excel Counterpart</h4>

  <ul>
    <li>Population SD: <code>STDEV.P(...)</code> → 2.00</li>
    <li>Sample SD: <code>STDEV.S(...)</code> → 2.14</li>
    <li>Try 1 sample SD: <code>STDEV.S(4,8,6,2)</code> → 2.58</li>
    <li>Poll SE: <code>=SQRT(0.54*0.46/625)</code> → 0.0199</li>
    <li>Upper fence: <code>=30+1.5*(30-18)</code> → 48</li>
    <li>Median wait: <code>=MEDIAN(4,7,9,12,40)</code> → 9</li>
  </ul>

  <div class="workbench">
    <p><strong>WebR task</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Confirm the difference between population SD (2.00) and sample SD (2.14).</li>
      <li>Verify the sample SD for 4, 8, 6 and 2.</li>
      <li>Recompute the poll confidence interval.</li>
      <li>Check that the upper fence is 48 and determine whether 49 is flagged.</li>
      <li>Compare the mean and median wait times.</li>
    </ol>
  </div>

  <div class="practice">
    <p><strong>Try 1</strong>. Compute <em>s</em> for 4, 8, 6, 2 and interpret the result.</p>

    <div class="answers">
      <div class="fsaeq">
      \[
      \bar{x}=5,\quad
      SS=20,\quad
      s^2=\frac{20}{3}\approx 6.667,\quad
      s\approx 2.58
      \]
      </div>

      <p><strong>Say it:</strong> the observations typically vary by about 2.58 units around the mean.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 2</strong>. A poll of 625 random voters gives 54%. Is the statement “a majority supports” justified?</p>

    <div class="answers">
      <div class="fsaeq">
      \[
      SE=\sqrt{\frac{0.54(0.46)}{625}}
      \approx 0.0199
      \]
      </div>

      <div class="fsaeq">
      \[
      95\%\,CI
      \approx
      0.54 \pm 1.96(0.0199)
      \]
      </div>

      <div class="fsaeq">
      \[
      50.1\%
      \le p \le
      57.9\%
      \]
      </div>

      <p><strong>Say it:</strong> yes, but only just. The lower end of the interval is only slightly above 50%, so the evidence supports a majority but not a comfortable majority.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 3</strong>. Q1 = 18 and Q3 = 30. Is 49 flagged as an outlier?</p>

    <div class="answers">
      <div class="fsaeq">
      \[
      IQR=30-18=12
      \]
      </div>

      <div class="fsaeq">
      \[
      \text{Upper fence}
      =
      30+1.5(12)
      =
      48
      \]
      </div>

      <p><strong>Say it:</strong> yes. Since 49 &gt; 48, it is flagged as an outlier.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Write the formula.</li>
      <li>Show the substitution.</li>
      <li>Give the answer with units where appropriate.</li>
      <li>Finish with a one-line interpretation.</li>
    </ul>

    <p>Refusing an unsupported claim can be a full-mark answer when the reason is stated clearly.</p>

    <p>Allow about six minutes per item and use the timing to identify where difficulties occur.</p>

    <p>In 4.9.2, you will compare your Block A performance with the Week 1 pre-check and identify the topics that improved, the topics that still need work and the revision targets that matter most before moving into Week 5 and probability.</p>
  </div>

  <div class="callout note">
    <p><strong>Course material</strong>: no textbook reading is required for this subtopic.</p>
  </div>

<h3>4.9.2 Post-Check</h3>

  <p>In 4.9.1 you completed an unaided practice set. Now compare that performance with the Week 1 pre-check. The goal is not to decide whether you are “good” or “bad” at statistics. The goal is to identify which skills changed and which still need attention before Week 5 begins.</p>

  <div class="callout definition">
    <p><strong>What is the post-check for?</strong></p>

    <p>The post-check is parallel to the Week 1 pre-check. The skills are similar, but the questions use different numbers. This helps separate genuine learning from remembering a previous answer.</p>

    <p>The most useful output is not the total score. It is the pattern of strengths and weaknesses across item types.</p>
  </div>

  <p>A total score can hide important movements. You might improve substantially on denominators, missing data and chart interpretation while becoming less confident with margins of error. The overall score alone cannot show that story.</p>

  <div class="callout note">
    <p><strong>How to use the result</strong></p>

    <ul>
      <li>Record your pre-check score.</li>
      <li>Record your post-check score.</li>
      <li>Identify item types you still miss.</li>
      <li>Convert those misses into specific revision targets.</li>
    </ul>

    <p>A useful target is concrete: “redo margins-of-error questions from Week 2 without notes” is actionable. “Revise Week 2” is not.</p>
  </div>

  <p>Keep one assumption in mind whenever you compare scores. The interpretation assumes that the pre-check and post-check were equally difficult. If one form happened to be easier, part of the apparent gain reflects the change in difficulty rather than the change in skill.</p>

  <p>A lucky guess or a bad day adds noise of its own to any single pair of scores, so look at the pattern across item types instead: several items pointing the same way is evidence, while one total on its own tells you little more than a story about yourself.</p>

  <h4>Reading Your Own Gain</h4>

  <p>Before calculating anything, write down both scores. Keeping the starting point visible prevents the gain from becoming the whole story.</p>

  <p>The chart below represents a synthetic cohort. Each line joins one learner's pre-check score to their post-check score.</p>

  <div class="callout note">
    <p><strong>Post-check slope chart</strong></p>

    <p>L1–L12 represent individual learners. Scores are out of 10.</p>

    <p>The synthetic cohort has a mean pre-check score of 4.8 and a mean post-check score of 7.2.</p>

    <p>Read the slope, not just the endpoints. A learner who began near the top has less room to improve than a learner who started lower. A short upward line can represent just as much learning as a long one.</p>

    <p>After identifying your own line, ask which item types produced that change.</p>
  </div>

  <p>The synthetic cohort moved from a mean score of 4.8 to 7.2. That is a gain of 2.4 points out of 10. The gain itself is informative, but the item-level changes are more useful because they tell you what to revise.</p>

  <h4>Quiz Review</h4>

  <div class="callout note">
    <p><strong>Important</strong></p>

    <p>This quiz is formative practice. Your score is feedback, not assessment evidence.</p>

    <p>Each draw is a fresh sample from the same pool. Different draws are <strong>not statistically equated forms</strong>, so do not compare two draws as though they were identical tests.</p>

    <p>The pool contains 147 items from 33 topics already completed in Weeks 1–4.</p>

    <p>Each draw contains 8 sampled items plus 2 fixed items that require you to refuse an unsupported claim.</p>

    <p>Draw 1 uses seed 162.</p>
  </div>

  <h4>Quiz</h4>

  <p>Formative practice check. Your score is feedback for you, not assessment evidence.</p>

  <div class="practice">
    <p><strong>Q1</strong>. In tidy data, each column is…</p>
    <ul>
      <li>one unit observed</li>
      <li>one whole table</li>
      <li>one variable</li>
      <li>one day</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> one variable.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q2</strong>. Which encoding is judged most accurately?</p>
    <ul>
      <li>differences in colour hue</li>
      <li>position on a common scale</li>
      <li>the area of each symbol</li>
      <li>the angle of each slice</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> position on a common scale.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q3</strong>. Clause 1 asks the AI to first…</p>
    <ul>
      <li>give conclusions before checking the data</li>
      <li>draw a chart of every variable</li>
      <li>cite sources for each statement</li>
      <li>report rows, columns and missing values</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> report rows, columns and missing values.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q4</strong>. r = 0 means…</p>
    <ul>
      <li>no relationship of any kind</li>
      <li>perfect relationship</li>
      <li>no linear relationship</li>
      <li>x causes y</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> no linear relationship. r measures linear association only.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q5</strong>. A long tail to the right is called…</p>
    <ul>
      <li>left skew</li>
      <li>bimodal</li>
      <li>right skew</li>
      <li>uniform</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> right skew.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q6</strong>. Why divide by n − 1 when computing a sample variance (and the SD built from it)?</p>
    <ul>
      <li>because the software needs a whole number of degrees of freedom</li>
      <li>because the sample mean always equals the population mean</li>
      <li>to turn the variance into a measure of the middle half</li>
      <li>to correct the tendency of the sample variance to be too small</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> to correct the tendency of the sample variance to be too small.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q7</strong>. Which Excel function gives the sample standard deviation?</p>
    <ul>
      <li>STDEV.P</li>
      <li>VAR.P</li>
      <li>STDEV.S</li>
      <li>AVERAGE</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> STDEV.S.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q8</strong>. 'Representative' with a booth sample is…</p>
    <ul>
      <li>H1</li>
      <li>H2</li>
      <li>H4</li>
      <li>H5</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> H4. Calling a booth sample 'representative' over-reaches beyond what the design supports.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q9</strong>. AI: 'The survey of 300 gym members shows HK adults exercise 5 hours a week.' Accept?</p>
    <ul>
      <li>Accept</li>
      <li>Refuse: sample does not represent HK adults</li>
      <li>Accept with a footnote</li>
      <li>Refuse: n too small</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Refuse: sample does not represent HK adults.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Q10</strong>. AI: 'Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning.' Accept?</p>
    <ul>
      <li>Accept</li>
      <li>Refuse: association from observational data; temperature confounds</li>
      <li>Accept if p &lt; 0.05</li>
      <li>Refuse: r must be 1</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Refuse: association from observational data; temperature confounds.</p>
    </div>
  </div>

  <div class="workbench">
    <p><strong>WebR task</strong></p>

    <ol>
      <li>Verify the gain by hand: 7.2 &minus; 4.8 = 2.4 points.</li>
      <li>Confirm that the quiz contains 10 items made from 8 sampled items and 2 fixed items.</li>
      <li>Record two item types that still cause difficulty.</li>
      <li>Convert those item types into two concrete revision targets.</li>
    </ol>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Compare the post-check with the Week 1 pre-check.</li>
      <li>Remember that the comparison assumes similar difficulty.</li>
      <li>Focus on item types, not only total scores.</li>
      <li>Choose two specific revision targets.</li>
      <li>Keep a personal record if you may switch browsers or devices.</li>
    </ul>

    <p>Block A ends here. Week 5 begins Block B, where the focus shifts from describing observed data to modelling the chance processes that generate data. The habits developed in Weeks 1–4, checking denominators, recomputing claims and refusing conclusions that exceed the evidence, are exactly the habits probability will require next.</p>
  </div>

  <div class="callout note">
    <p><strong>Where this returns</strong></p>

    <p>You will meet these ideas again in <strong>7.9.3 Paired differences</strong> and <strong>5.1.1</strong>, including questions that require you to refuse unsupported claims and justify that refusal.</p>
  </div>

  <div class="callout note">
    <p><strong>Course material</strong>: no textbook reading is required for this subtopic.</p>
  </div>
</section>

## Change notes

### 4.9.1

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts appeared in the frozen source.
   - Retained the orientation-quiz and polling examples as provided.

2. **Equation boxes fixed**
   - Removed the empty EQUATION BLACKBOARD shell.
   - Added mathematics-only `fsaeq` blocks for:
     - Mean = 5, SS = 32.
     - Population SD = 2.00.
     - Sample SD = 2.14.
     - Try 1: SS = 20, s² = 20/3, s ≈ 2.58.
     - Try 2: SE ≈ 0.0199, 95% CI ≈ 50.1%–57.9%.
     - Try 3: upper fence = 48.
     - Waits: mean 14.4, median 9.
   - Added “Say it” interpretations after the calculations.

3. **R code / workbench added**
   - Added runnable R code deriving:
     - Mean 5.
     - SS 32.
     - Population SD 2.00.
     - Sample SD 2.14.
     - Try 1 sample SD 2.58.
     - SE 0.0199.
     - Margin 3.9 percentage points.
     - CI 50.1%–57.9%.
     - Upper fence 48.
     - Wait mean 14.4.
     - Wait median 9.
   - Added matching output block.
   - Added WebR workbench task.
   - Added Python counterpart covering all R-derived values and showing output.
   - Added Excel counterpart.

4. **Readings dropped or left empty**
   - No readings from the DELETE list.
   - The source explicitly states “Course material — no textbook reading”.
   - No textbook references were added.

5. **Examples / figures / widgets kept**
   - Builds on 4.8 and hands to 4.9.2.
   - Weeks 1–4 coverage explanation.
   - Formula → substitution → answer → interpretation workflow.
   - Refusal-with-reasons guidance.
   - Six-minutes-per-item timing guidance.
   - Flawed-R-output audit task.
   - C.R.O.S.S. audit sequence.
   - Values 2, 4, 4, 4, 5, 5, 7, 9.
   - Population SD 2.00 versus sample SD 2.14.
   - Worked example with waits 4, 7, 9, 12, 40.
   - Mean 14.4 and median 9.
   - Orientation-quiz histogram concept.
   - “Mirror, not a league table” interpretation.
   - Try 1, Try 2 and Try 3 with answers.
   - Cross-reference to 4.9.2.

6. **Anything uncertain**
   - The frozen source references a 10-item orientation quiz and histogram, but the individual Q1–Q10 item texts were not present in the provided source slice. They were therefore not reconstructed.
   - Hidden hints, answers and widget logic were not visible and were not recreated.

### 4.9.2

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts appeared in the frozen source.
   - Retained Hong Kong references already present (HK adults in Q9).

2. **Equation boxes fixed**
   - Deleted the empty EQUATION BLACKBOARD shell.
   - No `fsaeq` box was added because the packet explicitly states there is no mathematics requiring an equation box in this subtopic.
   - The gain from 4.8 to 7.2 is stated in prose rather than an equation box.

3. **R code / workbench**
   - Week 4 remediation (2026-12-15): the R, Python and Excel blocks in this subtopic only echoed stated constants (means 4.8/7.2, pool 147, draw 1, seed 162), so they were removed. The two computed quantities — gain 2.4 and 10 quiz items — already appear in the prose and the quiz-review callout, and the workbench now asks for the gain to be verified by hand (7.2 − 4.8 = 2.4). The topic still carries runnable R code in 4.9.1.

4. **Readings dropped or left empty**
   - No readings from the DELETE list.
   - The source explicitly states “Course material — no textbook reading”.
   - No textbook references were added.

5. **Examples / figures / widgets kept**
   - Parallel pre-check/post-check concept.
   - Interpretation focused on item types rather than totals.
   - Equal-difficulty assumption warning.
   - Browser-storage warning and revision-target concept.
   - Synthetic slope-chart interpretation.
   - L1–L12 learner traces.
   - Mean 4.8 → 7.2 synthetic cohort.
   - Gain of 2.4.
   - Quiz-pool facts:
     - 147 items.
     - 33 topics.
     - 8 sampled items.
     - 2 fixed refusal items.
     - Draw 1.
     - Seed 162.
     - Draws not statistically equated forms.
   - All ten quiz items with their questions, options and answers (the draft kept only an answer-key table — the questions and options are restored in the revision, following the 1.9.4 quiz precedent):
     - Q1 one variable.
     - Q2 position on a common scale.
     - Q3 report rows, columns and missing values.
     - Q4 no linear relationship.
     - Q5 right skew.
     - Q6 correction for underestimated sample variance.
     - Q7 STDEV.S.
     - Q8 H4.
     - Q9 refuse because sample does not represent HK adults.
     - Q10 refuse because association does not establish causation and temperature confounds.
   - Cross-references to 7.9.3 and 5.1.1.
   - Hand-off from Block A to Week 5 / Block B.

6. **Anything uncertain**
   - The rendered source text shows the quiz as an interactive widget (Draw 1, seed 162, "New draw") with no answers printed after the questions. The answers themselves live in the frozen build's quiz item bank (correct-answer index per item, plus the two fixed REFUSE items) and were verified against the lesson content during Week 4 remediation (2026-12-15): every one of the ten matches the teaching — Q1 tidy data (1.6/2.1), Q2 position encoding (4.4), Q3 Clause 1 data check (1.9.1), Q4 r measures linear association only (4.2), Q5 shape naming (3.x), Q6 n − 1 corrects the variance, not the SD (3.5; the frozen build's own audit note confirms the variance wording), Q7 STDEV.S (1.7/3.5), Q8 H4 over-reach — the same item as 2.8.4 Quick Check Q1 (2.8), Q9 selection bias (2.4/2.6), Q10 confounding, no causal design (4.2). The remediation prints each answer after its question in the 1.9.4 format and removes the bolding of the correct option, so the options no longer give the answer away.
   - The interactive quiz engine, scoring logic, slope-chart drawing logic and saved-browser implementation details were not reconstructed.
   - The L1–L12 chart values beyond the reported synthetic mean change (4.8 → 7.2) were not visible in the source and were therefore not invented.
