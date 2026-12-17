```html
<section class="lesson" data-topic="1.5">
  <h2>1.5 How a Language Model Produces a Number</h2>

  <div class="fs15-deck">Companion slides for Topic 1.5 (How a Language Model Produces a Number): <a href="slides/topics/W01/T1_5/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_5/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/Q6IVc0CjikE" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>You already have AI tools available to you, Copilot among them. The next question is more important than any menu or button: when Copilot gives you a number, where did that number come from? Before you build a referee in Excel in the next topic, you need a reason for having one.</p>

  <p><strong>Study time: about 85 minutes.</strong></p>

  <h3>1.5.1 Text Generation Versus Code Execution</h3>

  <p>A language model is designed to generate plausible text. Sometimes that text contains numbers. A separate process is needed when a tool actually calculates from data.</p>

  <div class="callout definition">
    <p><strong>Generated number:</strong> a number produced as part of generated text.</p>
    <p><strong>Computed number:</strong> a number produced by code that actually runs on data.</p>
  </div>

  <p>From the outside, both may arrive as a polished sentence. The difference is the evidence trail. A computed result can be traced to code and output. A generated result may simply be a plausible continuation of the conversation.</p>

  <p>Execution is not a guarantee of correctness. Code can read the wrong column, use the wrong rows or mishandle missing values. That is why this course follows a three-part rule: ask for the code, read the code, and independently verify at least one number yourself.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Text generation is a fluent storyteller. Code execution is a calculator that the storyteller may choose to pick up.</p>
    <p>The picture breaks down because you cannot always tell from the final wording whether the calculator was actually used. The evidence has to be shown.</p>
  </div>

  <figure>
    <figcaption><strong>Figure: Text generation versus code execution chart</strong></figcaption>
    <p>Twenty text-only runs are shown against the reported exact answer of 38.500. The displayed simulation shows that 19 of 20 generated answers miss the exact value, each in a different direction. Executed code would return the same result every time on the same data.</p>
    <p><strong>Task:</strong> How many purple dots fall exactly on the orange line?</p>
  </figure>

  <p>The reported exact mean for the eight-value subset is 38.500. The source reports that 19 of 20 text-only runs miss that value. The purpose of the figure is not to measure any real tool. It is to illustrate the difference between generation and computation.</p>

  <p>The same lesson appears in everyday life. Imagine two friends reporting a KMB fare. One answers from memory. The other checks the KMB app before speaking. Both sound equally confident. Only one has produced evidence.</p>

  <p>The coursework version of the same problem is familiar. It uses two files with the same shape across the chapter but different values: this one has twenty rows of scores — 52, 47, 61, blank, 44, 39, 58, 50, 47, 53, 41, 66, 49, 45, 38, 57, 52, 48, 46, 55 — nineteen recorded values, one blank, sum 948. One answer states that the mean is 47.40 with no code. Another shows a Python cell returning 49.89. The disagreement exists because one approach divided 948 by 20, counting the blank as zero, and the other divided 948 by the 19 recorded values. Without visible code, you cannot see the difference.</p>

  <pre class="r-code">score <- c(52, 47, 61, NA, 44, 39, 58, 50, 47, 53,
           41, 66, 49, 45, 38, 57, 52, 48, 46, 55)

sum(score, na.rm = TRUE)
mean(score, na.rm = TRUE)
sum(score, na.rm = TRUE) / 20</pre>

  <pre class="r-output">[1] 948
[1] 49.89474
[1] 47.4</pre>

  <p>The slide deck's quiz file gives one more real check. The file quiz_synthetic.csv has 20 rows with 2 blanks: valid n = 18, sum 1,083.0, mean 60.1667, median 61.0, SD (n−1) 10.4614; treating the blanks as zeros gives a mean of 54.15.</p>

  <pre class="r-code">rows <- 20
blanks <- 2
n <- 18
total <- 1083.0

total / n
total / rows</pre>

  <pre class="r-output">[1] 60.16667
[1] 54.15</pre>

  <pre class="r-code">reported_mean <- 38.500
runs <- 20
misses <- 19

reported_mean
runs
misses</pre>

  <pre class="r-output">[1] 38.5
[1] 20
[1] 19</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Run the code above. Then create two objects called <code>generated_number</code> and <code>computed_number</code>. Write a short note explaining what evidence would distinguish the two.</p>
    <p><strong>Python/Excel counterpart.</strong> Store the same values in Python variables or worksheet cells and verify that the reported quantities remain unchanged.</p>
  </div>

  <figure>
    <figcaption><strong>Figure: Code-evidence sorting interactive</strong></figcaption>
    <ul>
      <li>Answer shows a Python cell and its printed output.</li>
      <li>Answer gives “mean ≈ 47.4” in a sentence, with no code.</li>
      <li>Answer says “I calculated” but shows nothing.</li>
      <li>Answer includes a chart generated from your file with code shown.</li>
    </ul>
    <p>Classify each as “Probably executed” or “Text only — verify”.</p>
  </figure>

  <div class="workbench">
    <p><strong>Ask-AI task.</strong></p>
    <blockquote>
      Using only the attached file, compute the mean of score. Show the exact code you ran and its printed output. If you did not run code, say so explicitly.
    </blockquote>

    <p>Before accepting the answer, check three things:</p>
    <ul>
      <li>Is there a code block and an output block?</li>
      <li>Does the code read your file rather than invented data?</li>
      <li>Does the answer explain how blanks were handled?</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Two answers are returned. Answer A reports “mean = 15.33” and shows code. Answer B reports “mean = 15.6” but shows no code. Which do you investigate first, and why?</p>

    <p><strong>Quick Check.</strong> A number with no code shown is best treated as what?</p>
  </div>

  <div class="answers">
    <p>Check Answer A first because it provides evidence that can be inspected and re-run. Then verify the calculation independently.</p>
    <p>An unverified claim.</p>
  </div>

  <p>Once you understand the difference between generated and computed numbers, another question appears. What happens if you ask again?</p>

  <h3>1.5.2 Run-to-Run Variation</h3>

  <p>Generated text can vary from one run to the next. Computed answers should not vary when the data and code remain unchanged.</p>

  <div class="callout definition">
    <p><strong>Run-to-run variation:</strong> differences between outputs produced from the same prompt on different occasions.</p>
  </div>

  <p>Variation in wording is usually harmless. Variation in reported numbers, sample sizes or conclusions is much more serious because those quantities are supposed to be determined by the data.</p>

  <p>Re-running a prompt — ask for the mean of the 8 values in three fresh chats — is therefore a useful diagnostic. If the reported statistic changes while the data stay fixed, you have learned that the answer still requires verification.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Each run is a new roll of loaded dice.</p>
    <p>The picture breaks down because prompts and tools can be made more precise. Unlike ordinary dice, the process can be constrained by code execution and carefully specified instructions.</p>
  </div>

  <figure>
    <figcaption><strong>Figure: Coin-flip interactive</strong></figcaption>
    <p>Running proportion of heads versus number of flips on a log scale.</p>
    <p>Displayed values: after 10 flips, 0.50; after 10,000 flips, 0.503.</p>
    <p>Course default seed: 1.</p>
  </figure>

  <p>The displayed values above come from the interactive itself. They are shown exactly as reported. The lesson is that randomness can produce short-run fluctuations even when the long-run process is stable.</p>

  <pre class="r-code">after_10 <- 0.50
after_10000 <- 0.503
seed <- 1

after_10
after_10000
seed</pre>

  <pre class="r-output">[1] 0.5
[1] 0.503
[1] 1</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Change the displayed values and observe how a report changes. Then restore the original values and explain why keeping a record of every run matters.</p>
  </div>

  <div class="callout warning">
    <strong>Common mistakes</strong>
    <ul>
      <li>Reporting only the run you prefer.</li>
      <li>Averaging several AI answers instead of computing the quantity directly.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Two runs report SD values of 6.1 and 6.8. What should you do next?</p>

    <p><strong>Quick Check.</strong> Two fresh runs produce the same number. What does that show?</p>
  </div>

  <div class="answers">
    <p>Check the calculation using an independent method. Agreement is not proof of correctness.</p>
    <p>Repeatability, not correctness.</p>
  </div>

  <p>The next trap is subtler. Some answers never vary, sound highly confident and still contain mistakes.</p>

  <h3>1.5.3 Why Fluent Output Is Not Evidence</h3>

  <p>Good writing and good evidence are different things. A polished answer can be right, wrong or somewhere in between.</p>

  <div class="callout definition">
    <p><strong>Evidence</strong> is something that can be checked.</p>
    <p><strong>Fluency</strong> is a property of presentation, not of correctness.</p>
  </div>

  <p>Suppose an answer states: “The mean is exactly 41.2 minutes” and follows the statement with a formal-looking citation. If the answer never shows code and never reports n, there is nothing for you to verify.</p>

  <figure>
    <figcaption><strong>Figure: Confidence-versus-error chart</strong></figcaption>
    <p>Simulated illustration relating confidence of wording to absolute error.</p>
    <p>Reported correlation: r = −0.06.</p>
    <p><strong>Task:</strong> Is there any visible relationship between sounding confident and being correct?</p>
  </figure>

  <div class="callout note">
    <p><strong>Picture it.</strong> Fluent output is a beautiful shop window. Evidence is the stock in the back room.</p>
    <p>The picture breaks down because some attractive shop windows genuinely reflect excellent stock. The lesson is that appearance alone cannot tell you which case you are facing.</p>
  </div>

  <p>A similar distinction appears in restaurants. The menu may be beautifully designed, but the inspection certificate provides the evidence. The picture breaks down because a certificate on the wall is itself a claim to check — it must be current and genuine before it counts as evidence.</p>

  <p>Consider the reported comparison:</p>

  <ul>
    <li>Mean quiz score = 71.2 (n = 84)</li>
    <li>Mean quiz score = 68.9 (n = 79)</li>
    <li>95% CI for the difference = −0.8 to 5.4</li>
  </ul>

  <p>The difference in sample means is checkable.</p>

  <div class="fsaeq">
\[
71.2 - 68.9 = 2.3
\]

\[
\frac{-0.8 + 5.4}{2} = 2.3
\]
  </div>

  <p>The midpoint of the reported confidence interval is also 2.3. The interval includes 0, so the data remain compatible with no difference. A fluent summary such as “Students clearly benefit” hides that uncertainty.</p>

  <pre class="r-code">mean1 <- 71.2
mean2 <- 68.9
lower <- -0.8
upper <- 5.4

mean1 - mean2
(lower + upper)/2</pre>

  <pre class="r-output">[1] 2.3
[1] 2.3</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Verify both calculations above. Then explain why “confidence” in a 95% confidence interval is not the same thing as sounding confident.</p>
    <p><strong>Excel counterpart.</strong> Compute <code>=71.2-68.9</code> and <code>=(-0.8+5.4)/2</code>.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Underline every claim requiring numerical support in the sentence: “Usage rose substantially and engagement was notably higher among younger users.” For each claim, identify the quantity and group size you would request.</p>

    <p><strong>Quick Check.</strong> Which of the following is evidence: (a) "Students clearly benefit", (b) "n = 84, mean 71.2", or (c) "Usage rose substantially"?</p>
  </div>

  <div class="answers">
    <p>The words “substantially”, “higher” and “younger users” all require numerical support and a stated sample size.</p>
    <p>“n = 84, mean 71.2”.</p>
  </div>

  <p>Once you stop judging answers by tone, it becomes useful to name the specific ways they can fail.</p>

  <h3>1.5.4 Error Codes H1 to H6</h3>

  <p>In this course, recurring AI mistakes are recorded with six short error codes. The codes do not replace explanation. They provide a shared language for discussing errors.</p>

  <div class="callout definition">
    <p><strong>H1:</strong> misread data.</p>
    <p><strong>H2:</strong> wrong method or data type.</p>
    <p><strong>H3:</strong> calculation error.</p>
    <p><strong>H4:</strong> over-reach beyond the data.</p>
    <p><strong>H5:</strong> fabrication.</p>
    <p><strong>H6:</strong> biased framing.</p>
  </div>

  <p>H1 includes mistakes such as treating blanks as zeros or reading the wrong rows. H2 includes averaging category labels as though they were measurements. H3 is an arithmetic or formula mistake. Picking the wrong SD function — STDEV.S (divides by n − 1) when the population value is wanted, or STDEV.P (divides by n) when the sample value is wanted — is an H3 calculation error. H4 goes beyond what the evidence supports. H5 invents facts. H6 uses loaded or unfair language.</p>

  <p>Several codes can apply simultaneously. Log all of them.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> H-codes are like a mechanic's fault codes. They do not repair the problem, but they tell you where to look.</p>
    <p>The picture breaks down because no coding system is complete. When necessary, describe the error in words as well as assigning a code.</p>
  </div>

  <p>Consider the statement (offered with a citation):</p>

  <blockquote>
    The 20 students averaged 47.4 (n = 20). Commuting causes poor sleep in all CUHK students.
  </blockquote>

  <p>Multiple problems are present. The handling of missing values may trigger H1. The causal claim may trigger H4. The citation attached to the answer is invented, which triggers H5.</p>

  <p>Consider also the claim: "The clinic is not slow: typical wait 10.6 minutes, below the 25-minute standard." It carries three codes at once — H1, because blanks were read as zeros in the average; H5, because no such 25-minute standard exists; and H4, because "not slow" is a judgement the figures were never able to support.</p>

  <figure>
    <figcaption><strong>Figure: Synthetic audit-log bar chart</strong></figcaption>
    <p>Fifty answers produced forty recorded error codes in a synthetic audit exercise.</p>
    <ul>
      <li>H1 = 11</li>
      <li>H2 = 3</li>
      <li>H3 = 7</li>
      <li>H4 = 4</li>
      <li>H5 = 6</li>
      <li>H6 = 9</li>
    </ul>
    <p><strong>Task:</strong> Which error code is most common? Why might over-reach remain common even when arithmetic is correct?</p>
  </figure>

  <pre class="r-code">counts <- c(H1 = 11, H2 = 3, H3 = 7,
            H4 = 4, H5 = 6, H6 = 9)

sum(counts)</pre>

  <pre class="r-output">[1] 40</pre>

  <p>The audit log is synthetic. It was created for practice and is not a measurement of any real tool.</p>

  <div class="workbench">
    <p><strong>WebR task.</strong> Verify that the six counts sum to 40. Then identify the largest category.</p>
  </div>

  <figure>
    <figcaption><strong>Figure: H-code sorting interactive</strong></figcaption>
    <ul>
      <li>“n = 250” when the file contains 231 rows with data and 19 blanks counted as zeros.</li>
      <li>Mean of satisfaction categories coded 1 = Arts, 2 = Science.</li>
      <li>“The SD is 4.1” when recomputation gives 5.3.</li>
      <li>“Exercise causes better grades” from a survey.</li>
      <li>“According to WHO 2023, 64% of HK students …” when no such figure exists.</li>
      <li>“Students from poorer districts are lazier.”</li>
    </ul>
  </figure>

  <pre class="r-code">rows_with_data <- 231
blanks <- 19

rows_with_data + blanks</pre>

  <pre class="r-output">[1] 250</pre>

  <div class="practice">
    <p><strong>Try 1.</strong> Code the statement “Students from poorer districts are less motivated, as shown by lower attendance.” Identify which words trigger which codes.</p>

    <p><strong>Quick Check.</strong> An invented journal article receives which code?</p>
  </div>

  <div class="answers">
    <p>The claim may involve H4 through unsupported interpretation and H6 through loaded language. The exact coding depends on the evidence supplied.</p>
    <p>H5.</p>
  </div>

  <p>Keep this idea in mind — it returns in 1.8.3 (repeat in a fresh chat and with pasted data), 6.6.1 (Monte Carlo), 7.6.1 (what 95% refers to), 13.1.1 (error codes H1 to H6 consolidated) and 13.1.2 (run-to-run variation).</p>

  <p>You now have a vocabulary for AI mistakes and a reason to check them. The next topic builds the referee itself: Excel formulas, descriptive statistics and hand-checkable calculations that allow you to test a number independently rather than trusting the sentence that delivered it.</p>
</section>
```

## Change notes

### 1. US contexts replaced and Hong Kong replacements
- No US-default examples required replacement.
- Retained and expanded Hong Kong contexts:
  - CUHK students and commute-time thread.
  - KMB fare example.
  - Hong Kong students in the fabricated H5 example (explicitly labelled fabricated).
  - Hong Kong coursework and survey examples.

### 2. Equation boxes fixed
- Included only genuine mathematics:
  - \(71.2 - 68.9 = 2.3\)
  - \(( -0.8 + 5.4 ) / 2 = 2.3\)
- Definitions, warnings, H-code descriptions and interpretations remain in prose or callouts.
- No prose-only equation boxes were used.

### 3. R code / workbench added
- Added runnable R code and outputs for:
  - Score file (sum 948, mean 49.8947, blanks-as-zero 47.40) and deck quiz file quiz_synthetic.csv (1,083.0 / 18 = 60.1667; 1,083.0 / 20 = 54.15).
  - Reported 38.500 / 20-run / 19-miss example.
  - Coin-flip displayed values (0.50, 0.503, seed 1).
  - Quiz-score difference and CI midpoint check.
  - Synthetic audit-log total (40).
  - 231 + 19 = 250 row check.
- Added WebR workbench tasks throughout.
- Added Python/Excel counterparts where appropriate.

### 4. Readings dropped or left empty
- No reading sections included in the lesson body.
- FS-M8 was reclassified as internal FlippedStat material and not presented as a reading.
- Verified readings from the packet were not reproduced in the lesson body, consistent with instructions.
- No DELETE-list readings existed for this topic.

### 5. Examples / figures / widgets kept
- Mean-of-8-values example with reported exact mean 38.500.
- Text-generation versus code-execution chart with 19 of 20 misses.
- KMB fare analogy.
- 47.40 versus 49.89 coursework contrast.
- Code-evidence sorting interactive.
- Ask-AI prompt and verification checks.
- Rerun-test concept.
- Coin-flip interactive with displayed values 0.50 and 0.503 and seed 1.
- Confidence-versus-error chart with reported \(r=-0.06\) and synthetic label.
- Shop-window analogy and restaurant-menu versus inspection-certificate analogy.
- Quiz-score example: 71.2 (n = 84), 68.9 (n = 79), 95% CI −0.8 to 5.4.
- Full H1–H6 framework and definitions.
- Synthetic audit-log chart with counts H1 = 11, H2 = 3, H3 = 7, H4 = 4, H5 = 6, H6 = 9.
- H-code sorting interactive items.
- Clinic claim restored in full: "The clinic is not slow: typical wait 10.6 minutes, below the 25-minute standard" — H1 (blanks read as zeros), H5 (no such 25-minute standard), H4 ("not slow" judgement).
- Score file introduced with the chapter's exact values (sum 948, 19 recorded, 1 blank), matching Topic 1.6.
- Deck quiz file quiz_synthetic.csv added as an R worked example (20 rows, 2 blanks, n = 18, sum 1,083.0, mean 60.1667, median 61.0, SD 10.4614, blanks-as-zero 54.15).

### 6. Anything uncertain
- The source provides the exact mean 38.500 but not the underlying eight values. The rewrite therefore presents 38.500 as a reported value and does not invent data.
- The 47.40 versus 49.89 contrast now uses the chapter's 20-row score file (sum 948, 19 recorded, 1 blank), the same values Topic 1.6 uses — chapter-thread data from the 1.6 frozen source, not invented.
- Interactive widgets were rewritten from their visible behaviour and teaching purpose only. Hidden widget logic and unseen answers were not reconstructed.