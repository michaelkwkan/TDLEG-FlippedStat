<section class="lesson" data-topic="2.5">
  <h2>2.5 Bias</h2>

  <div class="fs15-deck">Companion slides for Topic 2.5 (Bias): <a href="slides/topics/W02/T2_5/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_5/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/q-hfV3B4sAk" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 2.4 ended with a puzzle: the voluntary gym survey reported 60.0% gym use against a population value of 31.6%, and making the sample bigger would not have moved it. That is the difference between being wrong by chance and being wrong on purpose — or at least wrong in a fixed direction. This topic names the second kind of error.</p>

  <p><strong>Study time: about 110 minutes.</strong></p>

  <p>Bias is not noise. It pushes one way, it does not shrink with sample size, and no calculation applied afterwards can recover the information a biased design never collected. The topic works in two steps. First, the five kinds of bias — selection, undercoverage, non-response, response and measurement — with the designs that prevent each one, and the selection effects that look like causes but are not (2.5.1). Then the bias that lives in the question itself: wording, loaded words, double-barrelled items, unbalanced scales, order and mode, where the words alone can move an answer by twenty points (2.5.2). By the end you can say, for any survey, which way it is likely to be wrong and why — and the next topic, on proportions and margin of error, will quantify the error that bias leaves behind: the sampling wobble that calculation can describe.</p>

<h3>2.5.1 Selection, Undercoverage, Non-Response, Response and Measurement Bias</h3>

  <p>The voluntary gym survey in Topic 2.4 did not miss the truth by accident. It consistently pushed the estimate upward, reporting 60.0% gym use instead of the population value of 31.6%. A consistent directional error like that is called <strong>bias</strong>.</p>

  <h4>Bias and Random Error Are Different Problems</h4>

  <p><strong>Bias</strong> is systematic error. It pushes estimates in a particular direction and does not disappear simply because more observations are collected.</p>

  <p><strong>Random error</strong> behaves differently. Random variation has no preferred direction, and its effect becomes smaller as the sample size increases.</p>

  <p>Because the two problems have different causes, they need different solutions. A larger sample helps with random error. Better study design is needed to reduce bias.</p>

  <div class="callout definition">
    <p><strong>Five common sources of bias</strong></p>
    <ul>
      <li><strong>Selection bias:</strong> entry into the sample is related to the outcome being studied.</li>
      <li><strong>Undercoverage bias:</strong> part of the target population is missing from the sampling frame.</li>
      <li><strong>Non-response bias:</strong> respondents differ systematically from non-respondents.</li>
      <li><strong>Response bias:</strong> answers are distorted by social desirability, fear, embarrassment or poor recall.</li>
      <li><strong>Measurement bias:</strong> the measuring instrument itself is systematically wrong.</li>
    </ul>
  </div>

  <p>Each type has its own design-stage remedy: a better frame for undercoverage, stronger follow-up for non-response, anonymity for sensitive questions, and validated instruments for measurement problems. No formula applied after data collection can recover information that was never collected correctly.</p>

  <h4>The Bathroom-Scale Picture</h4>

  <p>Imagine a bathroom scale that is calibrated 2 kg too light. If you weigh yourself once, the reading is wrong. If you weigh yourself one hundred times and average the readings, the average is still wrong by 2 kg.</p>

  <p>Repeated measurement reduced random fluctuation but left the systematic error untouched.</p>

  <div class="callout note">
    <p><strong>Where the picture breaks</strong></p>
    <p>Some biases do more than shift every value by a constant amount. They may affect one group more than another. In that case the bias can distort comparisons as well as overall averages.</p>
  </div>

  <h4>Worked Example: Non-Response by Year of Study</h4>

  <p>Suppose a hall survey is sent to students from all years. The following response rates are illustrative values designed to show the mechanism:</p>

  <ul>
    <li>Year 1: 62%</li>
    <li>Year 2: 48%</li>
    <li>Year 3: 40%</li>
    <li>Year 4: 31%</li>
  </ul>

  <p>If Year 4 students sleep the least, then lower response among Year 4 students pushes the estimated mean sleep <strong>upward</strong>. The shortest sleepers are less likely to appear in the completed dataset.</p>

  <p>The lesson is important: randomness at invitation cannot repair selectivity at reply.</p>

<div class="callout extension">
  <p><strong>Extension — Mean squared error: bias dominates large datasets.</strong> Prerequisite: the distinction between bias and random error above. Mean squared error is developed fully in Module 3 — this box is a first look at it. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Bias Can Dominate Large Datasets</h4>

  <p>A useful way to think about estimation error is through mean squared error (MSE).</p>

  <div class="fsaeq">
  \[
  \text{MSE}=\text{Variance}+\text{Bias}^2
  \]
  </div>

  <p>The variance component can shrink as the sample grows. The bias component remains.</p>

  <pre class="r-code">bias <- 0.03
n <- c(100, 1000, 10000, 1000000)
variance <- 1 / (4 * n)
rmse <- sqrt(variance + bias^2)

for (i in seq_along(n)) {
  cat(sprintf("n=%d RMSE=%.4f\n", n[i], rmse[i]))
}</pre>

  <pre class="r-output">n=100 RMSE=0.0583
n=1000 RMSE=0.0339
n=10000 RMSE=0.0304
n=1000000 RMSE=0.0300</pre>

  <p>With a fixed bias of 0.03, the RMSE approaches 0.03 as the sample size becomes enormous. Eventually the remaining error is almost entirely bias.</p>

    <p><strong>Check.</strong> Verify the RMSE values for n = 100, 1,000, 10,000 and 1,000,000, and explain why the RMSE approaches 0.03 as the sample size grows.</p>

    <p>Python counterpart:</p>

    <pre><code>bias = 0.03
for n in (100, 1000, 10000, 1000000):
    rmse = (1 / (4 * n) + bias ** 2) ** 0.5
    print(f"n={n} RMSE={rmse:.4f}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">n=100 RMSE=0.0583
n=1000 RMSE=0.0339
n=10000 RMSE=0.0304
n=1000000 RMSE=0.0300</pre>

    <p>Excel counterpart: compare the RMSE values against the fixed bias value 0.03.</p>
</div>

  <h4>Where You Meet Bias</h4>

  <p><strong>Health:</strong> self-reported weight is often lower than measured weight, a classic response-bias problem.</p>

  <p><strong>Transport:</strong> a traffic sensor that misses motorbikes understates traffic volume, creating measurement bias.</p>

  <p><strong>Elections:</strong> if supporters of one party are less willing to speak to pollsters, non-response bias can move poll estimates even when sampling was otherwise sound.</p>

  <h4>Selection Bias and Non-Response in Research</h4>

  <p>Suppose Group A is 80% female while Group B is 50% female. If treatment effectiveness differs by sex, the comparison between groups becomes distorted before treatment even begins.</p>

  <p>Random assignment helps because chance tends to balance important characteristics across groups.</p>

  <p>Now consider a survey sent to 1,000 people where only 300 respond.</p>

  <pre class="r-code">response_rate <- 300/1000
respondent_support <- 0.60

lower <- response_rate * respondent_support
upper <- lower + (1 - response_rate)

overall <- 0.3 * 0.6 + 0.7 * 0.4
overstatement <- 0.60 - overall

cat(sprintf("Bounds=[%.2f, %.2f]\n", lower, upper))
cat(sprintf("Overall=%.2f\n", overall))
cat(sprintf("Overstatement=%.2f\n", overstatement))</pre>

  <pre class="r-output">Bounds=[0.18, 0.88]
Overall=0.46
Overstatement=0.14</pre>

  <p>Without assumptions about the non-responders, the true support could plausibly lie anywhere between 0.18 and 0.88. Under the specific scenario where non-responders support the issue at a rate of 40%, the respondents' figure overstates support by 0.14.</p>

  <h4>Missing Data: Ask Why It Is Missing</h4>

  <p>Suppose 80 of the 300 respondents leave one question blank.</p>

  <p>If the omitted question happened to be on a page that became detached during handling, the missingness is largely unrelated to the answers themselves and is comparatively minor.</p>

  <p>Before deleting missing observations, ask why the values are missing.</p>

  <h4>Regression to the Mean</h4>

  <p>Every observed score combines a stable component and a temporary component. If you select people because they scored at an extreme, you also select people who were unusually lucky or unusually unlucky.</p>

  <p>The temporary component does not tend to repeat. At the next measurement, the group's average naturally moves closer to the overall mean.</p>

  <p>This phenomenon is called <strong>regression to the mean</strong>. It is a selection effect, not evidence that a treatment worked or failed.</p>

  <div class="practice">
    <p><strong>Applied exercise.</strong> Explain an apparent decline in exercise among participants chosen because they had exceptionally high exercise scores at baseline.</p>

    <div class="answers">
      <p>The decline may be entirely due to regression to the mean. Selecting extreme performers captures unusually favourable observations, and those favourable fluctuations are unlikely to repeat.</p>
    </div>
  </div>

  <h4>Additional Examples of Systematic Error</h4>

  <pre class="r-code">true_value <- 50
recorded <- 1.2 * true_value + 5

completer <- 3.0
all_randomised <- 2.1

reported <- 92.5
deployed <- 82.5

scale_error <- -1   # kg: the scale reads 1 kg light
cuff_error <- 8     # units: the cuff reads 8 units high

cat(sprintf("Sensor=%0.f\n", recorded))
cat(sprintf("DropoutOverstatement=%.1f\n",
            completer - all_randomised))
cat(sprintf("AIGap=%.1f\n",
            reported - deployed))
cat(sprintf("Scale error = %.0f kg\n", scale_error))
cat(sprintf("Cuff error = +%.0f units\n", cuff_error))</pre>

  <pre class="r-output">Sensor=65
DropoutOverstatement=0.9
AIGap=10.0
Scale error = -1 kg
Cuff error = +8 units</pre>

  <p>A sensor that records <code>1.2 × true + 5</code> creates measurement bias. Reporting only clinical-trial completers can exaggerate treatment effects by 0.9 units compared with analysing all randomised participants. A model reporting 92.5% performance during development but achieving 82.5% after deployment illustrates how selection effects can create overly optimistic results.</p>

  <p>A bathroom scale that reads 1 kg light and a clinic blood-pressure cuff that reads 8 units high are both measurement bias of the same kind: every reading is shifted by the same fixed amount, so the sample mean inherits the shift and averaging more readings cannot move it back.</p>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>
    <ol>
      <li>Run both R code blocks.</li>
      <li>Verify the assumption-free bounds [0.18, 0.88].</li>
      <li>Verify that 0.3 × 0.6 + 0.7 × 0.4 = 0.46.</li>
      <li>Explain which outputs illustrate random error and which illustrate bias.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>response_rate = 300 / 1000
respondent_support = 0.60
lower = response_rate * respondent_support
upper = lower + (1 - response_rate)
overall = 0.3 * 0.6 + 0.7 * 0.4
overstatement = 0.60 - overall
print(f"Bounds=[{lower:.2f}, {upper:.2f}]")
print(f"Overall={overall:.2f}")
print(f"Overstatement={overstatement:.2f}")

recorded = 1.2 * 50 + 5
print(f"Sensor={recorded:.0f}")
print(f"DropoutOverstatement={3.0 - 2.1:.1f}")
print(f"AIGap={92.5 - 82.5:.1f}")
print(f"Scale error = {-1:.0f} kg")
print(f"Cuff error = +{8:.0f} units")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Bounds=[0.18, 0.88]
Overall=0.46
Overstatement=0.14
Sensor=65
DropoutOverstatement=0.9
AIGap=10.0
Scale error = -1 kg
Cuff error = +8 units</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=0.3*0.6+0.7*0.4</code> returns 0.46.</li>
      <li><code>=0.60-0.46</code> returns 0.14.</li>
      <li><code>=1.2*50+5</code> returns 65.</li>
    </ul>
  </div>

  <h4>Bias-Type Sorting</h4>

  <div class="practice">
    <p><strong>Classifications</strong></p>

    <div class="answers">
      <ul>
        <li>Survey link posted only in a gaming forum → Selection</li>
        <li>Phone survey; students without a listed number cannot be reached → Undercoverage</li>
        <li>12% reply; mostly very satisfied or very angry → Non-response</li>
        <li>Asked face-to-face about cheating → Response</li>
        <li>Scale reads 0.5 kg heavy → Measurement</li>
        <li>“Don't you agree fees are too high?” → Wording</li>
        <li>Only students who used the service replied → Non-response</li>
        <li>Students without email not on the list → Undercoverage</li>
        <li>People under-report alcohol use face to face → Response</li>
        <li>Thermometer reads 1 °C high → Measurement</li>
      </ul>
    </div>
  </div>

  <div class="callout warning">
    <p><strong>Common mistakes</strong></p>
    <ul>
      <li>Believing that a larger sample fixes bias.</li>
      <li>Using the word “bias” without naming the type, the direction and the design feature causing it.</li>
    </ul>
  </div>

  <h4>Ask AI to Draft It for You</h4>

  <div class="practice">
    <p><strong>Prompt</strong></p>

    <p>Here is a description of how a survey was conducted: [paste]. List possible sources of selection, undercoverage, non-response, response and measurement bias, and for each the likely direction of the bias on the main result. Mark anything that is speculation.</p>

    <div class="answers">
      <ul>
        <li>Is each bias linked to a specific feature of the design?</li>
        <li>Is a direction (up/down) argued, not just named?</li>
        <li>Did it label speculation?</li>
      </ul>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> A survey about cheating is conducted face to face by lecturers. What is the main bias and what direction would it likely push the result?</p>

    <div class="answers">
      <p>Response bias. Students are likely to under-report cheating behaviour.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> Which error shrinks as the sample size grows?</p>

    <ul>
      <li>Selection bias in the frame</li>
      <li>Random sampling error</li>
      <li>Non-response bias</li>
      <li>Measurement bias</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Random sampling error.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas to carry forward</strong></p>
    <ul>
      <li>Bias is systematic error; random error is sampling wobble.</li>
      <li>Selection, undercoverage, non-response, response and measurement bias arise through different mechanisms.</li>
      <li>Larger samples reduce random error but do not remove bias.</li>
      <li>Good design prevents bias more effectively than any later statistical adjustment.</li>
    </ul>
  </div>

  <p>In 2.5.2 you will examine another source of systematic distortion: the wording of the question itself. Later, in <strong>2.6.2 Approximate 95% margin of error</strong> and <strong>E1.11.1 Non-response bias</strong>, you will separate sampling variability from bias and see why they must never be treated as the same thing.</p>

<h3>2.5.2 Question Wording</h3>

  <p>Even if you sample the right population using a sound random procedure, the answers can still be biased if the question itself nudges people towards a particular response.</p>

  <h4>Questions Do Not Merely Record Opinions</h4>

  <p>Question wording can change answers without changing the underlying opinions being measured. The wording becomes part of the measurement process.</p>

  <div class="callout definition">
    <p><strong>Common wording problems</strong></p>
    <ul>
      <li><strong>Leading questions:</strong> suggest the preferred answer, such as “Don't you agree...?”</li>
      <li><strong>Loaded words:</strong> words such as “wasteful” or “vital” carry judgement before the respondent answers.</li>
      <li><strong>Double-barrelled questions:</strong> ask two questions at once.</li>
      <li><strong>Unbalanced response options:</strong> provide more positive choices than negative ones.</li>
      <li><strong>No ‘don't know’ option:</strong> forces uncertain respondents to invent an opinion.</li>
      <li><strong>Order effects:</strong> earlier questions influence later answers.</li>
      <li><strong>Mode effects:</strong> answers differ across face-to-face, telephone and anonymous online surveys.</li>
    </ul>
  </div>

  <p>A question such as “Is the course useful and well organised?” is difficult to interpret because a respondent might think the course is useful but poorly organised. A single “no” does not tell you which part is being rejected.</p>

  <p>Response scales matter as well. A scale reading “Excellent, Very good, Good, Fair” offers no genuinely negative option. The structure of the answers pushes responses upward before anyone has expressed an opinion.</p>

  <p>Survey mode can also affect results. Face-to-face and telephone surveys often produce more socially desirable answers than anonymous online questionnaires because respondents know another person is listening.</p>

  <p>A practical defence is simple: pilot the questionnaire and ask people what they think each question means. Their paraphrases often reveal unintended wording effects.</p>

  <h4>Worked Example: A Split-Ballot Test</h4>

  <p>The cleanest way to test wording is to randomly split respondents into groups and ask different versions of the same question.</p>

  <p>In this illustrative example, one group receives the neutral question:</p>

  <p><em>“Should the hall gym extend opening hours?”</em></p>

  <p>The neutral wording produces 41% support. A leading version produces 63% support.</p>

  <p>The policy is unchanged. The respondents are comparable. Only the wording changes.</p>

  <div class="practice">
    <p><strong>Task.</strong> Which word in the leading version is doing the pushing?</p>

    <div class="answers">
      <p>The persuasive or emotionally favourable term is the likely source of the shift. The lesson is not the specific word but the mechanism: wording can move support even when the policy itself is unchanged.</p>
    </div>
  </div>

  <div class="callout note">
    <p><strong>The lens analogy</strong></p>
    <p>Think of a survey question as a lens through which opinion is viewed. Tilt the lens and every answer bends in the same direction.</p>

    <p><strong>Where the picture breaks</strong></p>
    <p>No wording is perfectly neutral. The practical goal is to minimise avoidable influence and, when tracking opinion over time, keep the wording unchanged so that any movement reflects changing views rather than changing questions.</p>
  </div>

  <h4>Where You Meet Wording Effects</h4>

  <p><strong>Politics.</strong> A classic US example shows that describing the same policy as “welfare” rather than “assistance to the poor” changes measured support even though the policy itself is identical.</p>

  <p><strong>Course evaluation.</strong> Asking “How much did you enjoy this excellent course?” already assumes the course was excellent. Respondents must disagree with the wording before they can answer the substantive question.</p>

  <h4>A Second Split-Ballot Comparison</h4>

  <p>A separate synthetic example uses random halves of 800 respondents, with 400 respondents receiving each wording. The draw used seed 3 — the course default — so re-running it with the same seed reproduces the same result. This example is distinct from the 41% versus 63% worked example above.</p>

  <p>The wording labelled A produces support of 0.72. The wording labelled B produces support of 0.41.</p>

  <pre class="r-code">pA <- 0.72
pB <- 0.41
nA <- 400
nB <- 400

difference <- pA - pB
se <- sqrt(pA*(1-pA)/nA + pB*(1-pB)/nB)
ratio <- difference / se

lower <- difference - 1.96 * se
upper <- difference + 1.96 * se

cat(sprintf("Difference=%.2f\n", difference))
cat(sprintf("SE=%.4f\n", se))
cat(sprintf("DiffOverSE=%.1f\n", ratio))
cat(sprintf("Interval=(%.3f, %.3f)\n", lower, upper))</pre>

  <pre class="r-output">Difference=0.31
SE=0.0333
DiffOverSE=9.3
Interval=(0.245, 0.375)</pre>

  <p>The observed difference is 0.31. Relative to an SE of 0.0333, the effect is about 9.3 standard errors away from zero. The interval (0.245, 0.375) remains far from zero.</p>

  <p>This is why wording effects are treated as systematic bias rather than ordinary sampling noise.</p>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Verify the difference of 0.31.</li>
      <li>Verify the SE of 0.0333.</li>
      <li>Verify that 0.31 / 0.0333 ≈ 9.3.</li>
      <li>Explain why a wording effect of this size cannot plausibly be dismissed as ordinary sampling fluctuation.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>from math import sqrt

pA = 0.72
pB = 0.41
nA = nB = 400

difference = pA - pB
se = sqrt(pA*(1-pA)/nA + pB*(1-pB)/nB)
lower = difference - 1.96 * se
upper = difference + 1.96 * se

print(f"Difference={difference:.2f}")
print(f"SE={se:.4f}")
print(f"DiffOverSE={difference/se:.1f}")
print(f"Interval=({lower:.3f}, {upper:.3f})")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Difference=0.31
SE=0.0333
DiffOverSE=9.3
Interval=(0.245, 0.375)</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li>Enter 0.72 and 0.41 in separate cells.</li>
      <li>Compute <code>=0.72-0.41</code> to obtain 0.31.</li>
      <li>Compute the SE using <code>=SQRT(0.72*(1-0.72)/400+0.41*(1-0.41)/400)</code>.</li>
      <li>Compute <code>=0.31/SE</code> to obtain approximately 9.3.</li>
    </ul>
  </div>

  <h4>Wording Classification</h4>

  <div class="practice">
    <p><strong>Classify each item.</strong></p>

    <div class="answers">
      <ul>
        <li>“Don't you agree the canteen is overpriced?” → <strong>Leading</strong></li>
        <li>“Is the shuttle bus fast and comfortable?” → <strong>Double-barrelled</strong></li>
        <li>Options: Excellent / Very good / Good → <strong>Unbalanced options</strong></li>
        <li>“How would you rate canteen prices? (1 very poor – 5 very good)” → <strong>Fine</strong></li>
      </ul>
    </div>
  </div>

  <h4>Ask AI to Draft It for You</h4>

  <div class="practice">
    <p><strong>Prompt</strong></p>

    <p>Review these survey questions for leading wording, loaded terms, double-barrelled questions, unbalanced response options, and order effects. For each issue, quote the question, name the problem, and propose a neutral rewrite. Questions: [paste]</p>

    <div class="answers">
      <p><strong>Checks to apply</strong></p>
      <ul>
        <li>Does each issue quote the original?</li>
        <li>Are rewrites genuinely neutral rather than leading in the opposite direction?</li>
        <li>Did it identify possible order effects across questions?</li>
      </ul>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Fix the question: “How satisfied are you with the new, improved timetable?”</p>

    <div class="answers">
      <p>Remove the evaluative wording. For example: <em>“How satisfied are you with the timetable?”</em></p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> “Is the library quiet and well-lit?” is:</p>

    <ul>
      <li>a leading question</li>
      <li>fine as written</li>
      <li>badly unbalanced</li>
      <li>double-barrelled</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> double-barrelled.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas from Topic 2.5</strong></p>
    <ul>
      <li>Question wording, response scales, question order and survey mode can all change answers.</li>
      <li>Leading questions, loaded language and double-barrelled items create systematic distortion.</li>
      <li>Split-ballot comparisons help identify wording effects.</li>
      <li>Pilot testing is one of the most effective ways to detect wording problems before data collection begins.</li>
      <li>Bias can originate from sampling, response behaviour, measurement or the wording itself.</li>
    </ul>
  </div>

  <p>This completes Topic 2.5. You have now seen several forms of systematic error that remain even when large amounts of data are collected. This idea returns in E1.8.2 Leading and double-barrelled items, where the same wording faults appear in the exercise set. Topic 2.6 turns to a different question: once bias has been minimised, how large is the remaining sampling variability, and how can it be quantified through margins of error?</p>

</section>
## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - The 'welfare' vs 'assistance to the poor' wording example is a named US politics example — labelled explicitly as a US example (the packet's permitted option), keeping the teaching point (the same policy, different label, different measured support).
   - All other examples are CUHK / Hong Kong settings (hall survey, traffic sensor, canteen, shuttle bus, course evaluation).

2. **Equation boxes fixed**
   - The frozen source carries NO mathematics in its equation blackboards (rendered eq.json: 0 equation boxes for this topic), so both blackboards were deleted and no box was invented to fill the space.
   - The one piece of real mathematics in this topic is MSE = variance + bias², shown as mathematics in an Extension box in 2.5.1, introduced and interpreted in words (the bias dominates as n grows: RMSE 0.0583 → 0.0339 → 0.0304 → 0.0300 as n goes 100 → 1,000 → 10,000 → 1,000,000 at bias 0.03).
   - All other arithmetic is shown in prose and in R code: non-response bounds [0.18, 0.88], the q = 0.40 scenario (overall 0.46, overstatement 0.14), the split-ballot difference 0.31, SE 0.0333, diff/SE 9.3, interval (0.245, 0.375).

3. **R code / workbench added**
   - The frozen source has no R code at all for this topic. Both subtopics now have runnable R code with exact output, a WebR workbench task, and a Python counterpart with Excel instructions.
   - 2.5.1: MSE = variance + bias² table derived from variance 1/(4n) and bias 0.03 (not echoed from literals); non-response bounds and the q = 0.40 scenario computed from the stated values; sensor recorded = 1.2 × true + 5; clinical dropout completer 3.0 vs all-randomised 2.1, overstatement 0.9; AI scenario 92.5% vs 82.5%; scale −1 kg and cuff +8 units as measurement-bias illustrations.
   - 2.5.2: split-ballot interactive computed from the stated values (A 0.72, B 0.41, n = 400 each): difference 0.31, SE 0.0333, diff/SE 9.3, interval (0.245, 0.375).

4. **Readings dropped or left empty**
   - No readings from the DELETE list. MAD Ch.1 §1.7–1.10, MAD Ch.6, LOF Ch.3 and OIS §1.3 (all verified real) are kept as credits-section entries only (assembly); no author or source names appear in the lesson body, and no "Read:" or "Source:" lines exist anywhere in the body.
   - The jamovi-book adaptation credits are CREDIT-ONLY and stay in the credits location; jamovi is never named in the lesson body.

5. **Examples / figures / widgets kept**
   - Bias vs random error; the five kinds of bias with design-stage fixes; bathroom-scale 2 kg-light analogy with its break; non-response by year (62/48/40/31%, illustrative, direction UP); group A 80% female vs group B 50%; 1,000 → 300 respondents; missing-data question (80 of 300, final page loose, ask WHY before deleting); regression to the mean with its applied exercise; health / transport / elections examples.
   - Question wording: leading, loaded, double-barrelled, unbalanced scales, no 'don't know', order effects, mode effects; pilot defence with paraphrases; split-ballot worked example (41% neutral vs 63% leading, no sample size); lens analogy with its break; politics and course-evaluation examples.
   - Bias-type sorting (10 distinct rows — the 11th was a duplicate gaming-forum wording, removed in the Week 2 remediation) and wording classification (all 4 rows) with answers; both common mistakes; both Ask-AI prompts with their checks; both Try 1 items with answers; both Quick Check Q1 items with options and answers. Week 2 remediation (2026-12-15): one-line MSE preview signpost added ("preview: mean squared error is developed fully in Module 3"); MSE/RMSE numbers re-verified in Python (0.0583 / 0.0339 / 0.0304 / 0.0300 at bias 0.03). No two-proportion z-interval was found in 2.5, so no signpost was needed for one. Core + Extension restructuring (2026-12-15): the signpost was replaced by the Extension box itself, which carries the MSE equation, the RMSE table and its own check; the two-proportion non-finding was re-confirmed in this pass (assembled draft + both subtopic revisions searched).
   - Cross-references restored as explicit forward pointers: 2.5.1 → 2.6.2, E1.11.1; 2.5.2 → E1.8.2.
   - Builds on 2.4 (the voluntary gym survey that was wrong in a consistent direction) and closes the topic, handing on to 2.6 (bias is the error no calculation removes; 2.6 quantifies the sampling wobble calculation can describe).

6. **Anything uncertain**
   - The source does not expose hidden widget logic, hints, auto-marking rules or interactive behaviour. Only visible table structure, labels and teaching purpose were preserved.
   - **Flag for the slide side (frozen-source / deck discrepancy, do not silently fix):** the website's second split-ballot interactive reports 72% vs 43% support (n = 400 each, seed 3), while the deck's expected-values file computes the split-ballot as A 0.72 (n = 400) vs B 0.41 (n = 400), difference 0.31, SE 0.0333, diff/SE 9.3, interval (0.245, 0.375). The 43% and the 41% cannot both be the same ballot — the deck's numbers are internally consistent with 41% (if B were 0.43 the difference would be 0.29 and the SE 0.0334), so the rewrite uses 41% and records the website interactive's 43% as the outlier figure, flagged for slide-side consistency review. Note also that the deck's own crosswalk (§12) lists the interactive as 72% vs 43%, so the deck is internally inconsistent on this figure as well.
   - **Keep the two ballots distinct:** the worked example (41% neutral vs 63% leading, same people, same policy, only the words change, NO sample size stated) and the interactive (72% vs 41%, random halves of 800 respondents, n = 400 per wording, seed 3) are DIFFERENT wordings/policies — they are not merged anywhere in this rewrite.
   - The leading version's actual wording in the split-ballot worked example is not in the rendered source (it sits in a hidden micro-step), so the task "which word does the pushing" is answered at the level of the mechanism, not by naming a word that cannot honestly be named.
   - R output in this topic was verified by exact R semantics plus Python cross-check, because Rscript is absent on this VM incarnation.

7. **Core + Extension restructuring (2026-12-15, BRIEF.md §10)**
   - One Extension box in 2.5.1: "Mean squared error: bias dominates large datasets" (MSE = Variance + Bias², RMSE table 0.0583 / 0.0339 / 0.0304 / 0.0300 at bias 0.03 for n = 100 / 1,000 / 10,000 / 1,000,000). The one-line preview signpost added in the Week 2 remediation is replaced by the box itself; the box's prerequisite states that MSE is developed fully in Module 3. The box carries its own check, Python counterpart and Excel line; the core workbench is now two R blocks (bounds [0.18, 0.88], overall 0.46) with no RMSE item.
   - Word counts (body only, change notes excluded; same method): core 2,572 words, extension 204 words, total 2,776 words. Core sits essentially at the ~2,500-word guide (+72 words); no further core material qualifies as Extension — the remaining 2.5.2 split-ballot computation (difference 0.31, SE 0.0333, interval (0.245, 0.375)) is core teaching of wording effects, not later-module material.
   - MSE/RMSE numbers re-verified in Python in this pass from variance 1/(4n) + bias² at bias 0.03; bounds [0.18, 0.88], overall 0.46, overstatement 0.14 re-verified. The box Python counterpart was executed and reproduces its shown output; the edited core workbench Python block was executed and reproduces its shown output.
   - Two-proportion z-interval: re-searched in this pass (assembled draft + both subtopic revisions) — still no two-proportion z-interval anywhere in 2.5, so no signpost was needed for one. (The 2.5.2 split-ballot computation is never named a two-proportion z-interval; it is presented as a wording-effect comparison, and it was not relabelled or moved.)
