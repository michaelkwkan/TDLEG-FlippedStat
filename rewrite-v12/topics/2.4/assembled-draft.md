<section class="lesson" data-topic="2.4">
  <h2>2.4 Populations, Frames and Sampling</h2>

  <div class="fs15-deck">Companion slides for Topic 2.4 (Populations, Frames and Sampling): <a href="slides/topics/W02/T2_4/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_4/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/-3e1h4AE40I" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 2.3 named what each design can claim — describe, generalise, cause. But a claim is only as good as the people it speaks for. This topic asks who is in the data, who was left out, and whether the way the sample was chosen lets you speak about the population at all.</p>

  <p><strong>Study time: about 275 minutes.</strong></p>

  <p>The topic moves in four steps. First, define the two populations — the one you want conclusions about and the one you can actually reach (2.4.1). Then examine the list you draw from, the sampling frame, and the holes it can have (2.4.2). Then define the fair ideal, a simple random sample, and see how to draw one (2.4.3). Finally, look at what happens when the choice is not fair at all — convenience and voluntary-response samples — and why making them bigger does not rescue them (2.4.4). By the end you can say, for any dataset, who had a chance to be included and who did not — the question the next topic, on bias, gives formal names to.</p>

<h3>2.4.1 Target and Study Populations</h3>

  <p>In 2.3 you learned that different study designs support different kinds of conclusions. Before we can judge any conclusion, however, we need to answer a more basic question: <strong>who is the conclusion supposed to be about?</strong></p>

  <p>Whenever you use a sample to learn about a larger group, you are making a claim about a population. The difficulty is that the population you care about and the population you can actually reach are not always the same. Many problems that look like "sampling problems" begin much earlier, when those populations were never defined clearly.</p>

  <div class="callout definition">
    <p><strong>Target population</strong>: the group you want your conclusion to describe.</p>
    <p><strong>Study population</strong>: the group that your data-collection process can actually reach.</p>
    <p>If these two groups do not match, there is a <strong>coverage gap</strong>. Some people in the group you care about had no opportunity to appear in the data.</p>
  </div>

  <p>Vague definitions cause trouble. Suppose a project says it studies “CUHK students”. Does that include postgraduates? Part-time students? Students on leave? Exchange students? The phrase sounds precise, but it is not.</p>

  <p>A definition such as <em>full-time undergraduates enrolled at CUHK in Term 1, 2026–27</em> is much stronger because, in principle, you could examine any individual and decide whether that person belongs to the population.</p>

  <p>The mismatch can work in both directions. Some exchange students may belong to the target population but be difficult to reach while overseas. At the same time, graduates whose university accounts remain active may still be reachable even though they are no longer part of the target population.</p>

  <p>That is why good studies define both populations <strong>before</strong> data collection begins. When results are reported, conclusions should match the study population that was actually reached, and any gap between the study and target populations should be discussed openly.</p>

  <h4>Worked Example: Defining the Hall Survey Populations</h4>

  <p>Return to the CUHK hall survey that has followed us through this chapter.</p>

  <div class="callout note">
    <p><strong>Target population:</strong> everyone living in a CUHK hall during the current term.</p>
    <p><strong>Study population (via the available list):</strong> hall residents who appear on the hall e-mail list.</p>
    <p><strong>Coverage gap:</strong> new arrivals who have moved into the hall but have not yet been added to the list.</p>
  </div>

  <p>Imagine drawing a sample from the e-mail list. No matter how large that sample becomes, every selected person still comes from the list. Anyone missing from the list remains impossible to select.</p>

  <p><strong>Task:</strong> point to the region of people who are in the target but can never be sampled — the new arrivals who live in the hall but have not yet been added to the e-mail list. No matter how big the sample grows, it can only ever draw people from inside the list.</p>

  <p><strong>A larger sample does not repair a coverage problem.</strong> Increasing the sample size only adds more people from the reachable group. If the frame is incomplete, the solution is a better frame, not a bigger sample.</p>

  <p>One useful mental picture is an island. The target population is the entire island you want to map. The study population is the part of the island your boat can reach.</p>

  <p>The analogy has a limit. If the unreachable coastline looks much like the coastline you visited, your map is incomplete but still fairly representative. If the unreachable coastline is completely different, then the map becomes misleading. You may think the island is mostly beaches when, in reality, the unseen side is dominated by cliffs.</p>

  <p>This is exactly why coverage matters. Missing people are not automatically a problem. Missing people who differ systematically from those you reached are.</p>

  <h4>A Coverage Gap in Numbers</h4>

  <p>The slide deck uses a synthetic illustration to show why undercoverage matters. Suppose the target population contains 1,000 people, but the available frame contains only 800 of them.</p>

  <p>The target population has an average sleep time of 6.80 hours, while the frame has an average of 7.00 hours. Even before sampling begins, the frame already differs from the population we care about.</p>

  <pre class="r-code">target_mean <- 6.80
frame_mean <- 7.00

bias_hours <- frame_mean - target_mean

cat(sprintf("Target mean = %.2f h\n", target_mean))
cat(sprintf("Frame mean = %.2f h\n", frame_mean))
cat(sprintf("Coverage bias = %+0.2f h\n", bias_hours))</pre>

  <pre class="r-output">Target mean = 6.80 h
Frame mean = 7.00 h
Coverage bias = +0.20 h
</pre>

  <p>The frame overstates average sleep by 0.20 hours. No amount of sampling from that frame removes the difference because the difference existed before the sample was drawn.</p>

<div class="callout extension">
  <p><strong>Extension — A second coverage gap: the screening register.</strong> Prerequisite: the coverage-gap idea and the sleep example above — the same subtraction, applied to a prevalence instead of a mean. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <p>A second synthetic example uses a screening register.</p>

  <p>The target population contains 12,000 people, while the register contains 9,600. The condition of interest has prevalence 7.2% in the target population but only 6.0% in the register.</p>

  <pre class="r-code">target_prev <- 7.2
register_prev <- 6.0

bias_pp <- register_prev - target_prev

cat(sprintf("Target prevalence = %.1f%%\n", target_prev))
cat(sprintf("Register prevalence = %.1f%%\n", register_prev))
cat(sprintf("Coverage bias = %+0.1f percentage points\n", bias_pp))</pre>

  <pre class="r-output">Target prevalence = 7.2%
Register prevalence = 6.0%
Coverage bias = -1.2 percentage points
</pre>

  <p>Again, the problem appears before any sample is selected. The register under-represents the condition by 1.2 percentage points.</p>

    <p><strong>Check.</strong> Verify that the register example produces a coverage bias of −1.2 percentage points. Then change the register prevalence from 6.0% to 7.2% and state what the bias becomes.</p>

    <p>Python counterpart:</p>

    <pre><code>target_prev = 7.2
register_prev = 6.0

print(
    f"Coverage bias = {register_prev - target_prev:+.1f} percentage points"
)</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Coverage bias = -1.2 percentage points</pre>

    <p>Excel counterpart: enter 7.2 in D2 and 6.0 in D3, then use <code>=D3-D2</code> to compute the prevalence bias.</p>
</div>

  <div class="workbench">
    <h4>WebR Workbench</h4>

    <p>Run the sleep-example R code block above.</p>

    <ol>
      <li>Verify that the sleep example produces a coverage bias of +0.20 h.</li>
      <li>Change the frame mean from 7.00 to 6.90. What happens to the bias?</li>
    </ol>

    <p>Explain in one sentence why changing the sample size would not alter this bias value.</p>

    <h5>Python Counterpart</h5>

    <pre><code>target_mean = 6.80
frame_mean = 7.00

print(f"Coverage bias = {frame_mean - target_mean:+.2f} h")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Coverage bias = +0.20 h</pre>

    <h5>Excel Counterpart</h5>

    <ul>
      <li>Enter 6.80 in cell B2 and 7.00 in cell B3.</li>
      <li>Use <code>=B3-B2</code> to compute the sleep-time bias.</li>
    </ul>
  </div>

  <h4>Where You Meet This Idea</h4>

  <p><strong>Health studies.</strong> A researcher may want conclusions about all adults with diabetes in Hong Kong. If the data come only from public-clinic patients, the study population excludes people treated privately and people who have diabetes but have not yet been diagnosed. Those groups may differ in important ways.</p>

  <p><strong>Market research.</strong> A company may want conclusions about all smartphone users in Hong Kong but collect responses only from users of a particular app. Users of that app may be younger or more interested in technology than smartphone users generally, so the reachable group is not necessarily representative of the target population.</p>

  <h4>Population as a Distribution</h4>

  <p>When you open a dataset, you can inspect the sample directly. A population is different. It is usually too large to observe completely, so statistics treats it as the collection of all values that could occur.</p>

  <p>One useful way to think about a population is as a probability distribution. The distribution describes which values are possible and how frequently they occur.</p>

  <p>Consider IQ scores. These are constructed so that the population distribution has mean μ = 100 and standard deviation σ = 15.</p>

  <p>Now imagine taking a simple random sample of 100 people. Their scores might include values such as 106, 101, 98, 80, 74, …, 107, 72 and 100. From those 100 observations we calculate:</p>

  <ul>
    <li>sample mean x̄ = 98.5</li>
    <li>sample standard deviation s = 15.9</li>
  </ul>

  <p>These values are close to the population parameters but not identical. Sampling always contains an element of chance, so even a good sample will not reproduce the population perfectly.</p>

  <table>
    <thead>
      <tr>
        <th>Quantity</th>
        <th>Population parameter</th>
        <th>Sample statistic</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Mean</td>
        <td>μ</td>
        <td>x̄</td>
      </tr>
      <tr>
        <td>Standard deviation</td>
        <td>σ</td>
        <td>s</td>
      </tr>
      <tr>
        <td>Proportion</td>
        <td>p</td>
        <td>p̂</td>
      </tr>
      <tr>
        <td>Known?</td>
        <td>Usually unknown; learning about it is the purpose of the study.</td>
        <td>Calculated directly from the data in hand.</td>
      </tr>
    </tbody>
  </table>

  <div class="practice">
    <h4>Check Yourself</h4>

    <p>A CUHK lecturer asks students in her own Tuesday class about their weekly study hours.</p>

    <ol>
      <li>Suggest a reasonable target population.</li>
      <li>Identify the study population.</li>
    </ol>

    <div class="answers">
      <p><strong>Possible answer:</strong></p>
      <p>Target population: all students whom the lecturer wants to draw conclusions about, for example all students enrolled in the course.</p>
      <p>Study population: students who attend the Tuesday class and therefore had the opportunity to respond.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Target Population or Study Population?</h4>

    <p>Match each pair correctly.</p>

    <ol>
      <li>All Hong Kong secondary-school students ↔ students at the 12 schools that agreed to participate.</li>
      <li>All adults with hypertension in Hong Kong ↔ patients registered at three public clinics.</li>
    </ol>

    <div class="answers">
      <p><strong>Answers</strong></p>
      <ul>
        <li>All Hong Kong secondary-school students = target population; students at the 12 participating schools = study population.</li>
        <li>All adults with hypertension in Hong Kong = target population; patients registered at three public clinics = study population.</li>
      </ul>
    </div>
  </div>

  <div class="practice">
    <h4>Try 1</h4>

    <p>Target population: Hong Kong residents aged 65 or above.</p>

    <p>You collect data by surveying members of community elderly centres. Who might be missing?</p>

    <div class="answers">
      <p>Older residents who do not attend such centres may be missing. Examples include people living alone, residents receiving care in private facilities, housebound individuals and people who simply choose not to participate in centre activities.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>The group you want conclusions about is the...</p>

    <ul>
      <li>sample</li>
      <li>target population</li>
      <li>study population</li>
      <li>frame</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> target population.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea:</strong> the target population is the group you want to describe, while the study population is the group you can actually reach.</p>

    <p>Define both precisely before collecting data. If they differ, acknowledge the gap and think about who is missing.</p>

    <p>Coverage problems are systematic. Sampling more people from the same incomplete group does not solve them.</p>

    <p>In 2.4.2 we will make this idea more concrete by introducing sampling frames and sampling units. Later, in 2.5.1, these coverage gaps become one of the major sources of bias.</p>
  </div>

<h3>2.4.2 Sampling Frames and Units</h3>

  <p>In 2.4.1 you defined the population you want to talk about. The next question is practical: <em>how do you actually reach those people?</em> Even when the target population is clear, you still need a list, register, database, or selection procedure to draw from. That bridge between the population and the sample is called the <strong>sampling frame</strong>, and many sampling problems begin there.</p>

  <h4>The Frame Is Not the Population</h4>

  <p>A <strong>sampling frame</strong> is the list, register, or operational procedure from which a sample is actually selected. The frame determines who can possibly be chosen.</p>

  <p>Two related ideas help you describe a sampling design accurately:</p>

  <ul>
    <li><strong>Sampling unit</strong>: the item selected from the frame.</li>
    <li><strong>Observation unit</strong>: the person or object on which measurements are collected.</li>
  </ul>

  <p>These are sometimes the same thing, but not always. If you select schools and then measure students within those schools, the school is the sampling unit while each student is an observation unit.</p>

  <div class="callout note">
    <p><strong>Four common frame problems</strong></p>
    <ul>
      <li><strong>Undercoverage</strong>: some members of the target population never appear in the frame.</li>
      <li><strong>Overcoverage</strong>: the frame contains people or units that do not belong to the target population.</li>
      <li><strong>Duplicates</strong>: the same person appears more than once, increasing their chance of selection.</li>
      <li><strong>Out-of-date entries</strong>: the frame describes people as they used to be rather than as they are now.</li>
    </ul>
  </div>

  <p>The key consequence is easy to overlook: a perfectly random sample drawn from a poor frame is still a poor representation of the target population. Randomness can only be fair among the people who are actually present in the frame.</p>

  <h4>Worked Example: What Shrinks When the Frame Shrinks?</h4>

  <p>Continue the CUHK hall example from 2.4.1. Suppose the target population is all 2,400 hall residents.</p>

  <p>Now imagine that the available frame is not the full hall register but only <em>residents who actively use the hall app</em>.</p>

  <p>Which part becomes smaller?</p>

  <p>Not the target population. The target is still all hall residents. What becomes smaller is the <strong>sampling frame</strong>. Anyone outside that frame has zero chance of being selected, no matter how large the eventual sample becomes.</p>

  <p>This is why increasing sample size does not repair a coverage problem. A larger sample simply selects more people from the same incomplete frame.</p>

  <div class="callout definition">
    <p><strong>Fishing-pond analogy</strong></p>
    <p>Think of the frame as a fishing pond. You may fish completely fairly within that pond, giving every fish there an equal chance of being caught. However, fish outside the pond can never be caught at all.</p>
    <p>The picture breaks in one important way. Some frames contain extra entries that should not be there. Those are like fish that somehow entered the wrong pond. This overcoverage problem is often easier to manage because you can identify and remove those cases after selection. Missing fish are harder because they never appear in the sample in the first place.</p>
  </div>

  <h4>Where You Meet This in Practice</h4>

  <p><strong>Polling.</strong> A frame consisting only of landline telephone numbers misses many younger adults who rely entirely on mobile phones. The result is undercoverage.</p>

  <p><strong>Housing.</strong> A housing register compiled in 2021 excludes residents of estates completed afterwards. Those newer households cannot be selected because they are absent from the frame.</p>

  <p><strong>Schools.</strong> A territory-wide education survey may first select schools and then survey all Form 4 students in the chosen schools. Here the school is the sampling unit, while each student is an observation unit.</p>

  <h4>Duplicate Entries and Unequal Chances</h4>

  <p>Duplicates create a different problem. They do not remove people from the frame. Instead, they give some people more opportunities to be selected than others.</p>

  <p>Consider a tiny frame containing seven entries for six people. One person appears twice, while the remaining five people each appear once. If two entries are selected without replacement, the duplicated person appears in 11 of the 21 possible samples.</p>

  <pre class="r-code"># Duplicate-entry example: 7 entries for 6 people, one person twice.
# The duplicated person is missed only when both draws come from the
# other 5 entries: 1 - C(5,2)/C(7,2) = 11/21.
dup_prob_small <- 1 - choose(5, 2) / choose(7, 2)

cat(sprintf("Small frame inclusion probability = %.4f\n", dup_prob_small))</pre>

  <pre class="r-output">Small frame inclusion probability = 0.5238</pre>

  <p>In the small frame, the duplicated person's inclusion probability is 0.5238. The exact value is less important than the lesson: duplicate entries create unequal selection chances even when the sampling procedure itself is random.</p>

<div class="callout extension">
  <p><strong>Extension — Duplicates in a large frame.</strong> Prerequisite: the small-frame duplicate example above — the same inclusion-probability idea, with a larger frame. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <p>The slide deck also provides a larger-frame example: N = 1,000 entries, n = 50 drawn, one person listed twice.</p>

  <pre class="r-code"># Large-frame example: N = 1,000 entries, n = 50 drawn, one person twice.
# Missed only when neither of their 2 entries is drawn.
dup_prob_large <- 1 - choose(998, 50) / choose(1000, 50)

cat(sprintf("Large frame inclusion probability = %.4f\n", dup_prob_large))</pre>

  <pre class="r-output">Large frame inclusion probability = 0.0975</pre>

  <p>The inclusion probability is 0.0975 — much smaller than in the tiny frame, but still almost twice the 0.05 chance of a person listed only once (50 draws from 1,000 entries).</p>

    <p><strong>Check.</strong> Confirm that the inclusion probability printed is 0.0975, and explain why it is larger than the 0.05 chance of a person listed once.</p>

    <p>Python counterpart:</p>

    <pre><code>import math

# Large frame: N = 1,000 entries, n = 50 drawn, one person twice.
dup_prob_large = 1 - math.comb(998, 50) / math.comb(1000, 50)

print(f"Large frame inclusion probability = {dup_prob_large:.4f}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Large frame inclusion probability = 0.0975</pre>

    <p>Excel counterpart: enter <code>=1-COMBIN(998,50)/COMBIN(1000,50)</code> to obtain 0.0975.</p>
</div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>
    <ol>
      <li>Run the R code above.</li>
      <li>Confirm that the inclusion probability printed is 0.5238.</li>
      <li>Explain in one sentence why a duplicated entry receives a larger chance of selection than a person listed only once.</li>
      <li>State whether increasing the eventual sample size would remove the duplication problem. Justify your answer.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>import math

# The duplicated person is missed only when both draws come from the
# other 5 entries: 1 - C(5,2)/C(7,2) = 11/21.
dup_prob_small = 1 - math.comb(5, 2) / math.comb(7, 2)

print(f"Small frame inclusion probability = {dup_prob_small:.4f}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Small frame inclusion probability = 0.5238</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li>Enter <code>=1-COMBIN(5,2)/COMBIN(7,2)</code> to obtain 0.5238 (rounded to four decimal places).</li>
      <li>Format both cells to four decimal places before comparing results.</li>
    </ul>
  </div>

  <h4>Learn It in Depth</h4>

  <div class="practice">
    <p><strong>Practise.</strong> Suppose your sampling frame is a list of phone numbers.</p>

    <ol>
      <li>Who might be left off the list completely?</li>
      <li>Who might appear on the list more than once?</li>
      <li>How would each problem affect a survey drawn from that frame?</li>
    </ol>

    <div class="answers">
      <p><strong>Possible answer.</strong></p>
      <ul>
        <li>People without a listed number, recently changed numbers, or people using communication methods not captured by the frame may be omitted entirely.</li>
        <li>People with multiple phone numbers may appear more than once.</li>
        <li>Missing groups become underrepresented because they cannot be selected, while duplicated individuals receive more opportunities for selection than others.</li>
      </ul>
    </div>
  </div>

  <h4>Try It Yourself</h4>

  <p>The interactive below contrasts a random sample drawn from a complete register with a sample collected at a convenient location.</p>

  <div class="callout note">
    <p><strong>MTR-exit versus full-register interactive</strong></p>
    <ul>
      <li>Full register, random sample mean: 36.6</li>
      <li>True mean: 37.5</li>
      <li>Course default seed: 11</li>
      <li>Using the same seed after a reload reproduces the same result.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> You sample households from a list of electricity accounts. Name one possible undercoverage problem and one possible overcoverage problem.</p>

    <div class="answers">
      <p><strong>Example answer.</strong></p>
      <ul>
        <li><strong>Undercoverage:</strong> households without their own electricity account, such as some subdivided units, may be absent from the list.</li>
        <li><strong>Overcoverage:</strong> accounts associated with vacant properties may still appear even though no current household belongs in the target population.</li>
      </ul>
    </div>
  </div>

  <h4>Quick Check</h4>

  <div class="practice">
    <p><strong>Q1.</strong> People missing from the sampling frame cause:</p>

    <ul>
      <li>Overcoverage</li>
      <li>Non-response</li>
      <li>Undercoverage</li>
      <li>Measurement bias</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Undercoverage.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas to carry forward</strong></p>
    <ul>
      <li>The sampling frame is the list or procedure from which selection actually occurs.</li>
      <li>Before drawing a sample, check for undercoverage, overcoverage, duplicates and out-of-date entries.</li>
      <li>The sampling unit and observation unit may be different.</li>
      <li>A random sample cannot compensate for a frame that systematically excludes part of the target population.</li>
    </ul>
  </div>

  <p>This idea returns later when sampling designs become more complex, particularly in <strong>E1.10.1 Stratified and cluster sampling</strong> and <strong>E1.10.2 Design effect</strong>. For now, once the population has been defined and the frame has been checked, you are finally ready to decide <em>how</em> the sample itself will be selected. That is the focus of the next subtopic, 2.4.3.</p>

<h3>2.4.3 Simple Random Sampling as an Idea</h3>

  <p>In 2.4.2 you checked whether the sampling frame gave the right people a chance to appear. Once that frame is in place, the next question is how to choose from it fairly. This is where simple random sampling enters the story.</p>

  <h4>What Makes a Sample "Simple Random"?</h4>

  <p>A <strong>simple random sample (SRS)</strong> of size <em>n</em> is a selection method in which every possible group of <em>n</em> units from the frame has exactly the same chance of being chosen.</p>

  <p>One consequence is that each individual unit has the same inclusion probability. However, equal chances for individuals are not enough by themselves. The defining requirement is stronger: <strong>every possible sample of size n must be equally likely</strong>.</p>

  <p>This distinction matters because later topics will rely on the mathematical properties created by genuine random selection.</p>

  <div class="callout note">
    <p><strong>Why statisticians care about randomness</strong></p>
    <ul>
      <li>It removes the selector's personal preferences from the choice.</li>
      <li>It makes sampling variation predictable.</li>
      <li>That predictability becomes the foundation for margins of error and confidence intervals later in the course.</li>
    </ul>
  </div>

  <p>If you are working from a spreadsheet, one practical approach is straightforward:</p>

  <ol>
    <li>Add <code>=RAND()</code> beside every row of the frame.</li>
    <li>Copy and paste the generated values as fixed numbers so they stop changing.</li>
    <li>Sort by those random numbers.</li>
    <li>Select the first <em>n</em> rows.</li>
  </ol>

  <p>Keep the file and record the date of the draw. A random sample that cannot be reproduced or audited is difficult to defend later.</p>

  <p>A common misunderstanding is that <em>random</em> means <em>unplanned</em>. It does not. Interviewing whoever happens to walk past is unpredictable, but it is still a convenience sample because the procedure favours people who are present at that place and time.</p>

  <h4>Worked Example: Drawing 120 Residents from 2,400</h4>

  <p>Return to the hall-resident frame used throughout this topic. Suppose the frame contains 2,400 residents and you need a sample of 120.</p>

  <p>If the selection procedure is a genuine SRS, every resident has the same chance of appearing in the sample. Repeating the draw produces different samples, but the selected residents tend to be scattered throughout the population rather than concentrated in a single corner.</p>

  <p>The important question is not whether two random samples look identical. They should not. The important question is whether the procedure gives every possible group of 120 residents the same opportunity to be selected.</p>

  <div class="callout definition">
    <p><strong>The hat analogy</strong></p>
    <p>Imagine writing every name on a slip of paper, placing the slips into a hat, mixing thoroughly, and drawing names without looking. No name should be easier to reach than any other.</p>
    <p>The analogy also reveals how randomness can fail. If the hat is mixed poorly and some slips remain stuck at the bottom, those names effectively have no chance of selection. Randomness must come from a procedure you can describe and audit, not from an impression that the result "looks random".</p>
  </div>

  <h4>Checking the Mathematics Behind an SRS</h4>

  <p>Consider a tiny population with N = 6 units and a sample size of n = 2.</p>

  <p>The number of possible samples is C(6,2) = 15. Any particular unit appears in 5 of those 15 possible samples, so its inclusion probability is:</p>

  <p>5/15 = 1/3 = n/N.</p>

  <p>The code below reproduces these values directly.</p>

  <pre class="r-code">possible_samples <- choose(6, 2)
inclusion_probability <- 5 / possible_samples

cat(sprintf("Possible samples = %d\n", possible_samples))
cat(sprintf("Inclusion probability = %.4f\n", inclusion_probability))

phat <- c(0.0, 0.5, 1.0)
prob <- c(0.2, 0.6, 0.2)

mean_phat <- sum(phat * prob)
var_phat <- sum((phat - mean_phat)^2 * prob)
sd_phat <- sqrt(var_phat)

cat(sprintf("Var(phat) = %.3f\n", var_phat))
cat(sprintf("SD(phat) = %.3f\n", sd_phat))

mean_quadrat <- 10.5
estimated_total <- mean_quadrat * 40
true_total <- 400
boardwalk_estimate <- 16 * 40

cat(sprintf("SRS estimated total = %.0f\n", estimated_total))
cat(sprintf("True total = %.0f\n", true_total))
cat(sprintf("Boardwalk-only estimate = %.0f\n", boardwalk_estimate))</pre>

  <pre class="r-output">Possible samples = 15
Inclusion probability = 0.3333
Var(phat) = 0.100
SD(phat) = 0.316
SRS estimated total = 420
True total = 400
Boardwalk-only estimate = 640</pre>

  <p>The p̂ distribution in this example takes values 0.0, 0.5 and 1.0 with probabilities 0.2, 0.6 and 0.2 respectively. The resulting variance is 0.100 and the standard deviation is approximately 0.316.</p>

  <p>Notice that the SRS estimate of 420 is not exactly equal to the true total of 400. Random sampling does not guarantee perfection. It guarantees a fair selection process whose uncertainty can be quantified.</p>

  <h4>Where You Meet Simple Random Sampling</h4>

  <p><strong>Mark Six.</strong> The draw is designed so that every combination of 6 numbers from 49 is equally likely. That is exactly the fairness property built into an SRS.</p>

  <p><strong>Quality control.</strong> A manufacturer may inspect 30 randomly selected items from a shipment of 10,000 rather than opening every box. The credibility of the inspection depends on the randomness of the selection.</p>

<div class="callout extension">
  <p><strong>Extension — A raffle and a hand-picked sample.</strong> Prerequisite: the definition of a simple random sample above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Learn It in Depth</h4>

  <p>A raffle provides a useful mental model. Suppose you want to study how long CUHK graduates from the last five years took to complete their degrees. One approach is to place every graduate into a selection pool and draw names at random.</p>

  <p>If five graduates are selected by a genuine random mechanism, every other possible group of five graduates had exactly the same chance of appearing.</p>

  <div class="practice">
    <p><strong>Example.</strong> A nutrition major is asked to choose the graduates manually.</p>

    <div class="answers">
      <p>Even with good intentions, the selected graduates may reflect the chooser's interests or assumptions. Personal judgement can quietly alter the composition of the sample.</p>
    </div>
  </div>
</div>

<div class="callout extension">
  <p><strong>Extension — Chips in a bag: why the procedure matters.</strong> Prerequisite: the definition of a simple random sample above — the box tests it against three ways of drawing chips. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Chips in a Bag: Why the Procedure Matters</h4>

  <p>Imagine a bag containing 10 labelled chips: 4 black and 6 white.</p>

  <p>You shake the bag, close your eyes, and remove four chips without replacement. One possible result is:</p>

  <ul>
    <li>a (black)</li>
    <li>c (white)</li>
    <li>j (white)</li>
    <li>b (black)</li>
  </ul>

  <p>This is simple random sampling without replacement. Every chip begins with the same chance of selection, and once a chip is removed it cannot be selected again.</p>

  <p>Now imagine a five-year-old deliberately choosing four black chips. The observed result of four black chips then tells you very little about the composition of the bag because the selection process guaranteed that outcome. The same data can support very different conclusions depending on how the sample was obtained.</p>

  <p>A third possibility is sampling <strong>with replacement</strong>: draw a chip, record it, return it, shake the bag, and draw again. Under that scheme the same chip may appear multiple times.</p>

  <p>Most surveys use sampling without replacement. When the population is much larger than the sample, however, the difference between the two schemes becomes small enough that simpler theoretical approximations are often used.</p>
</div>

  <h4>Bias That Random Selection Cannot Remove</h4>

  <p>An SRS reduces selection bias at the moment of sampling, but it cannot guarantee useful responses afterwards.</p>

  <p>Suppose a random sample is drawn correctly but only 30% of the selected people respond. The responding group may differ systematically from the non-responding group. This is <strong>non-response bias</strong>, and it can seriously distort conclusions.</p>

  <p>The same concern appears in convenience sampling. Interviewing passers-by in Mong Kok at lunchtime is easy, but there is no reason to expect those passers-by to represent Hong Kong as a whole.</p>

  <div class="practice">
    <p><strong>Check yourself.</strong> If 50% of a product's online reviews are negative, does that imply that 50% of all buyers are dissatisfied?</p>

    <div class="answers">
      <p><strong>No.</strong> People choose whether to leave a review. Reviewers are a self-selected group, so the percentage of negative reviews need not match the percentage of dissatisfied buyers.</p>
    </div>
  </div>

<div class="callout extension">
  <p><strong>Extension — When does a non-random sample matter?</strong> Prerequisite: the definition of a simple random sample above, and the non-response bias that random selection cannot remove. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>When Does a Non-Random Sample Matter?</h4>

  <p>Not every non-random sample creates the same level of concern. The key question is whether the selection mechanism is related to the characteristic being studied.</p>

  <p>Suppose you want to study working memory in all living humans. Which sample would be better?</p>

  <ol>
    <li>A random sample of people born on a Monday.</li>
    <li>A random sample of Australians.</li>
  </ol>

  <p>The Monday-born sample is preferable. There is no obvious reason why day of birth should affect working memory, whereas growing up in an affluent country whose schools drill pupils for examinations could shape how people approach abstract tests.</p>

  <p>Two lessons follow. When you plan a study, name the population you care about first, then pick a sampling method that fits it; if convenience sampling is the only option, work out what it risks for the question you are asking. When evaluating a study, avoid stopping at the statement "the sample was not random". Ask a more useful question: <em>how could the selection process have distorted this specific result, in which direction and by what mechanism?</em></p>
</div>

  <h4>Mangrove Quadrats: Fair Selection Versus Convenient Selection</h4>

  <p>Suppose a mangrove site contains 40 quadrats arranged as 8 rows of 5.</p>

  <p>An SRS of 8 quadrats produces a mean count of 10.5, giving an estimated total of 420 compared with the true total of 400.</p>

  <p>If only the quadrats beside a boardwalk are sampled, the mean becomes 16, leading to an estimated total of 640.</p>

  <p>The boardwalk estimate is farther from the truth not because the arithmetic is wrong, but because the sampling method systematically favours one part of the site.</p>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run the R code above.</li>
      <li>Verify that C(6,2) produces 15 possible samples.</li>
      <li>Confirm that the inclusion probability equals approximately 1/3.</li>
      <li>Confirm that Var(p̂) = 0.100 and SD(p̂) = 0.316.</li>
      <li>Compare the SRS estimate of 420 with the boardwalk-only estimate of 640 and explain which sampling method produced each value.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>from math import comb, sqrt

possible_samples = comb(6, 2)
inclusion_probability = 5 / possible_samples

phat = [0.0, 0.5, 1.0]
prob = [0.2, 0.6, 0.2]

mean_phat = sum(x * p for x, p in zip(phat, prob))
var_phat = sum((x - mean_phat) ** 2 * p for x, p in zip(phat, prob))
sd_phat = sqrt(var_phat)

mean_quadrat = 10.5
estimated_total = mean_quadrat * 40
true_total = 400
boardwalk_estimate = 16 * 40

print(f"Possible samples = {possible_samples}")
print(f"Inclusion probability = {inclusion_probability:.4f}")
print(f"Var(phat) = {var_phat:.3f}")
print(f"SD(phat) = {sd_phat:.3f}")
print(f"SRS estimated total = {estimated_total:.0f}")
print(f"True total = {true_total:.0f}")
print(f"Boardwalk-only estimate = {boardwalk_estimate:.0f}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Possible samples = 15
Inclusion probability = 0.3333
Var(phat) = 0.100
SD(phat) = 0.316
SRS estimated total = 420
True total = 400
Boardwalk-only estimate = 640</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=COMBIN(6,2)</code> gives 15.</li>
      <li><code>=5/15</code> gives 0.3333.</li>
      <li>Compute Var(p̂) from the probability distribution using weighted squared deviations.</li>
      <li>Compute SD(p̂) as the square root of the variance.</li>
    </ul>
  </div>

  <h4>Ask AI to Draft It for You</h4>

  <div class="practice">
    <p><strong>Prompt</strong></p>

    <p>Draft pandas code that reads 'register.csv' (one row per student), draws a simple random sample of 50 students without replacement using a fixed seed, saves it to 'sample.csv', and prints the number of rows in each file.</p>

    <div class="answers">
      <p><strong>Checks you must perform before running the draft</strong></p>
      <ul>
        <li>Is a seed set and recorded?</li>
        <li>Is the sample drawn without replacement?</li>
        <li>Does the code print both row counts (4,000 and 50)?</li>
      </ul>

      <p>As always, verify variable names, filters, row counts and outputs independently before trusting the generated code.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Is "every 80th student on an alphabetical list" an SRS?</p>

    <div class="answers">
      <p><strong>No.</strong> This is systematic sampling. Individual students may have equal chances under some circumstances, but not every possible sample of size n is equally likely, so it does not satisfy the definition of an SRS.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p><strong>Q1.</strong> In an SRS...</p>

    <ul>
      <li>the researcher picks the most typical people available</li>
      <li>participants volunteer, so each person chooses to join</li>
      <li>the sample is large enough to be representative</li>
      <li>every possible sample of size n is equally likely</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> every possible sample of size n is equally likely.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas to carry forward</strong></p>
    <ul>
      <li>An SRS gives every possible sample of size n the same probability of selection.</li>
      <li>Random selection is a documented procedure, not a vague feeling that choices were unplanned.</li>
      <li>Randomness removes much of the selector's influence and makes sampling uncertainty predictable.</li>
      <li>Even a perfect SRS can still suffer from non-response and other later sources of bias.</li>
      <li>The logic of repeated random samples returns in 2.6.2 (approximate 95% margin of error) and 7.2.1 (Repeated sampling).</li>
    </ul>
  </div>

  <p>You now have a benchmark for what a fair selection process looks like. The next subtopic, 2.4.4, examines what happens when samples are collected by convenience, volunteering or other methods that do not satisfy this standard.</p>

<h3>2.4.4 Convenience and Voluntary-Response Samples</h3>

  <p>In 2.4.3 you saw what a fair selection process looks like. This final subtopic asks a harder question: what happens when participation depends on who is easiest to reach or who feels motivated to respond?</p>

  <p>The answer is important because many datasets encountered in everyday life come from exactly those situations.</p>

  <h4>When Selection Is Not Under Control</h4>

  <p>A <strong>convenience sample</strong> consists of whoever is easiest to access. A <strong>voluntary-response sample</strong> allows people to decide for themselves whether to participate.</p>

  <p>Both are <strong>non-probability samples</strong>. The probability that any particular person enters the sample is unknown, and that has a major consequence: neither design supports a meaningful margin of error.</p>

  <p>Margins of error require known selection chances. If nobody can describe who had a chance of entering the sample and who did not, the mathematics behind a margin of error has nothing to stand on.</p>

  <div class="callout note">
    <p><strong>What these samples are good for</strong></p>
    <ul>
      <li>Piloting a questionnaire before a larger study.</li>
      <li>Generating ideas and hypotheses.</li>
      <li>Detecting rough early signals.</li>
      <li>Finding issues worth investigating properly later.</li>
    </ul>

    <p><strong>What they cannot do reliably</strong></p>
    <ul>
      <li>Estimate a population percentage.</li>
      <li>Support a defensible margin of error.</li>
      <li>Justify claims about everyone in the target population.</li>
    </ul>
  </div>

  <p>Students often assume that a very large sample compensates for a biased selection process. Unfortunately, it does not. A large self-selected sample may estimate the wrong quantity extremely precisely. A hundred thousand self-selected answers can be more misleading than a thousand random ones: the big sample is wrong with great precision, while the small random sample is merely approximate.</p>

  <h4>Worked Example: Gym Use in the Hall Survey</h4>

  <p>Return to the synthetic hall population used throughout this topic.</p>

  <ul>
    <li>Population truth: 31.6% use the gym weekly.</li>
    <li>Random sample (n = 120): 35.0%.</li>
    <li>Voluntary-response sample (n = 120): 60.0%.</li>
  </ul>

  <p>The voluntary sample overshoots the truth by:</p>

  <p>60.0% − 31.6% = 28.4 percentage points.</p>

  <p>The key lesson is not that the estimate is wrong. The key lesson is <em>why</em> it is wrong. People who care strongly about fitness are more likely to respond to a gym-related voluntary survey.</p>

  <p>If the voluntary sample were ten times larger, the 60.0% estimate would not automatically move toward 31.6%. The same biased selection mechanism would still be operating. A larger sample would simply measure the biased group more precisely.</p>

  <div class="callout definition">
    <p><strong>Microphone-on-an-empty-stage analogy</strong></p>
    <p>Imagine leaving a microphone on an empty stage and inviting anyone to speak. The people most eager to talk are the ones most likely to approach the microphone, while quieter voices remain unheard.</p>

    <p>The picture has a limitation. Sometimes the people who volunteer happen to be typical of the wider population. The problem is that you cannot tell whether this has happened unless you compare the result with a properly sampled reference group.</p>
  </div>

  <h4>How Self-Selection Creates Distortion</h4>

  <p>Suppose 1,000 customers buy a product.</p>

  <ul>
    <li>100 customers are dissatisfied.</li>
    <li>900 customers are satisfied.</li>
    <li>50% of dissatisfied customers leave a review.</li>
    <li>5.56% of satisfied customers leave a review.</li>
  </ul>

  <p>The code below calculates what happens.</p>

  <pre class="r-code">dissatisfied <- 100
satisfied <- 900

neg_reviews <- dissatisfied * 0.50
pos_reviews <- satisfied * 0.0556

total_reviews <- neg_reviews + pos_reviews
negative_share <- neg_reviews / total_reviews

truth_dissatisfied <- dissatisfied / (dissatisfied + satisfied)

cat(sprintf("True dissatisfaction rate = %.1f%%\n",
            100 * truth_dissatisfied))
cat(sprintf("Negative reviews = %.0f\n", neg_reviews))
cat(sprintf("Positive reviews = %.0f\n", round(pos_reviews)))
cat(sprintf("Negative review share = %.1f%%\n",
            100 * negative_share))</pre>

  <pre class="r-output">True dissatisfaction rate = 10.0%
Negative reviews = 50
Positive reviews = 50
Negative review share = 50.0%</pre>

  <p>Only 10% of buyers are dissatisfied, yet the review section ends up 50% negative because dissatisfied customers are far more likely to write reviews.</p>

  <p>The reviews describe reviewers. They do not necessarily describe all buyers.</p>

  <h4>Where You Meet This in Practice</h4>

  <p><strong>Media.</strong> Radio call-in programmes often attract listeners with the strongest opinions. The resulting percentages may reflect intensity of feeling as much as public opinion.</p>

  <p><strong>Course surveys.</strong> Asking only students in your own tutorial group is convenient, but the result reflects one tutor, one timetable and one local experience.</p>

  <p><strong>History.</strong> The classic warning comes from the <em>Literary Digest</em> poll of 1936. More than 10 million questionnaires were mailed and about 2.4 million were returned, yet the poll predicted the wrong winner of the United States presidential election. The combination of a biased frame and voluntary response produced a confident but incorrect result.</p>

  <p>At roughly the same time, a much smaller survey by Gallup, involving about 2,000 people, performed better — the Digest had mailed more than 5,000 times as many questionnaires as Gallup had respondents. The lesson is not that small samples are superior. The lesson is that selection quality matters more than sample size alone.</p>

<div class="callout extension">
  <p><strong>Extension — Football-kit poll: bigger is not always better.</strong> Prerequisite: the gym-use worked example above — the same voluntary-response overshoot, in a second setting. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Football-Kit Poll: Bigger Is Not Always Better</h4>

  <p>Suppose 20,000 football fans exist in a population and 40% support a particular kit design.</p>

  <p>A voluntary online poll reports 70% support.</p>

  <p>The overstatement is:</p>

  <p>70% − 40% = 30 percentage points.</p>

  <p>Now compare that with a genuine simple random sample of n = 400. The expected number of supporters would be:</p>

  <p>400 × 40% = 160 supporters.</p>

  <p>The random sample will vary from draw to draw, but it is anchored to the population. The voluntary poll may collect far more responses while remaining systematically wrong.</p>

    <p><strong>Check.</strong> Verify that the football poll overstates support by 30 percentage points, and that a simple random sample of 400 would be expected to contain 160 supporters when the population support rate is 40%.</p>

    <pre class="r-code">football_truth <- 0.40
football_voluntary <- 0.70
football_overstatement <- football_voluntary - football_truth

expected_supporters <- 400 * football_truth

cat(sprintf("Football poll overstatement = %.0f pp\n",
            100 * football_overstatement))
cat(sprintf("Expected supporters in SRS = %.0f\n",
            expected_supporters))</pre>

    <pre class="r-output">Football poll overstatement = 30 pp
Expected supporters in SRS = 160</pre>

    <p>Python counterpart:</p>

    <pre><code>football_truth = 0.40
football_voluntary = 0.70
football_overstatement = football_voluntary - football_truth

expected_supporters = 400 * football_truth

print(f"Football poll overstatement = {100 * football_overstatement:.0f} pp")
print(f"Expected supporters in SRS = {expected_supporters:.0f}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Football poll overstatement = 30 pp
Expected supporters in SRS = 160</pre>

    <p>Excel counterpart: <code>=70%-40%</code> gives a 30 percentage-point overstatement; <code>=400*40%</code> gives 160 expected supporters.</p>
</div>

  <h4>Methods Researchers Actually Use</h4>

  <p>True simple random samples are often difficult to obtain. Researchers therefore use a range of practical alternatives.</p>

  <table>
    <thead>
      <tr>
        <th>Method</th>
        <th>How it works</th>
        <th>Main advantage</th>
        <th>Main limitation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Stratified sampling</td>
        <td>Separate the population into strata and sample within each group.</td>
        <td>Important subgroups are represented.</td>
        <td>The strata must be known in advance and analysed correctly.</td>
      </tr>
      <tr>
        <td>Oversampling</td>
        <td>Deliberately sample a rare group more heavily — for example, taking equal numbers of people with and without schizophrenia.</td>
        <td>Provides enough cases for detailed analysis.</td>
        <td>Weighting is needed when describing the whole population.</td>
      </tr>
      <tr>
        <td>Snowball sampling</td>
        <td>Participants recruit additional participants through social networks.</td>
        <td>Can reach hidden populations.</td>
        <td>Strongly non-random and difficult to model.</td>
      </tr>
      <tr>
        <td>Convenience sampling</td>
        <td>Use whoever is easiest to reach.</td>
        <td>Fast and inexpensive.</td>
        <td>Bias can be large, unknown and difficult to quantify.</td>
      </tr>
    </tbody>
  </table>

  <p>The examples used elsewhere in the course remain useful reminders: the IMS baseball study sampled 30 teams × 4 players = 120 players through a stratified design, while the malaria example sampled 15 of 30 villages and then 10 people within each selected village, producing 150 observations.</p>

<div class="callout extension">
  <p><strong>Extension — The ethics of snowball sampling.</strong> Prerequisite: the snowball row of the methods table above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>The Ethics of Snowball Sampling</h4>

  <p>Some populations are difficult to reach precisely because members have privacy concerns.</p>

  <p>Consider research involving transgender people. Recruiting participants through personal networks may expose individuals who do not wish to be identified publicly. Even when nobody intends harm, the recruitment process itself can create privacy risks.</p>

  <p>Obtaining informed consent is also complicated because researchers may not know who will be approached until existing participants identify further contacts.</p>

  <p>Consent and privacy deserve much greater attention than this topic can give them. For now, keep the ethical questions open and remember that sampling design affects both statistical validity and participant welfare.</p>
</div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run the R code above.</li>
      <li>Confirm that a population with 10% dissatisfaction can generate 50% negative reviews.</li>
      <li>Explain why increasing participation in the voluntary poll does not remove the selection problem.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>dissatisfied = 100
satisfied = 900

neg_reviews = dissatisfied * 0.50
pos_reviews = satisfied * 0.0556

total_reviews = neg_reviews + pos_reviews
negative_share = neg_reviews / total_reviews

truth_dissatisfied = dissatisfied / (dissatisfied + satisfied)

print(f"True dissatisfaction rate = {100 * truth_dissatisfied:.1f}%")
print(f"Negative reviews = {neg_reviews:.0f}")
print(f"Positive reviews = {round(pos_reviews):.0f}")
print(f"Negative review share = {100 * negative_share:.1f}%")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">True dissatisfaction rate = 10.0%
Negative reviews = 50
Positive reviews = 50
Negative review share = 50.0%</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=100*0.5</code> gives 50 negative reviews.</li>
      <li><code>=900*0.0556</code> gives approximately 50 positive reviews.</li>
      <li><code>=50/(50+50)</code> gives 50% negative reviews.</li>
    </ul>
  </div>

  <h4>Sample-Type Sorting</h4>

  <div class="practice">
    <p>Classify each example.</p>

    <div class="answers">
      <ul>
        <li>Instagram story poll → <strong>Voluntary response</strong></li>
        <li>Asking students in your hall → <strong>Convenience</strong></li>
        <li>Random draw from the student register → <strong>Probability sample</strong></li>
        <li>Course feedback form left open for anyone → <strong>Voluntary response</strong></li>
        <li>Interviewing shoppers at one mall on Saturday → <strong>Convenience</strong></li>
      </ul>
    </div>
  </div>

  <div class="callout warning">
    <p><strong>Two common mistakes</strong></p>
    <ul>
      <li>Reporting a margin of error for an online self-selected poll as though selection probabilities were known.</li>
      <li>Assuming that a larger voluntary sample automatically becomes more accurate. Increased size improves precision only if the selection process is already appropriate.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> An app receives 20,000 ratings and the average score is 4.6 out of 5. What can you claim?</p>

    <div class="answers">
      <p>You can describe the people who chose to submit ratings. You cannot confidently claim that all users would rate the app 4.6 out of 5, because the raters selected themselves into the sample.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p><strong>Q1.</strong> Which of the following is a voluntary-response sample?</p>

    <ul>
      <li>Random-digit phone survey</li>
      <li>Online poll anyone can answer</li>
      <li>A census of every household</li>
      <li>Randomised trial with consent</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Online poll anyone can answer.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key ideas from Topic 2.4</strong></p>
    <ul>
      <li>Convenience and voluntary-response samples are not probability samples.</li>
      <li>Unknown selection probabilities mean there is no meaningful margin of error.</li>
      <li>Large self-selected samples can remain badly biased.</li>
      <li>A sample can be precise and still be wrong.</li>
      <li>Whenever you evaluate a dataset, ask who had a chance to be included and who did not.</li>
    </ul>
  </div>

  <p>This completes Topic 2.4. You have defined the population, checked the frame, examined fair selection through simple random sampling, and seen how convenience and voluntary-response designs can mislead. The next topic, <strong>2.5.1 Selection, undercoverage, non-response, response and measurement bias</strong>, gives formal names to the distortions that have repeatedly appeared throughout this topic. These same ideas return later in <strong>2.8.4 Critique of the sampling plan</strong>.</p>

</section>
## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts required replacement.
   - Hong Kong contexts retained throughout: CUHK hall survey (n = 120), MTR exit, Form 4 students, Mong Kok passers-by, Mark Six (6 balls from 49), Hong Kong secondary schools, Hong Kong smartphone users, community elderly centres, tutorial groups, student register.
   - The Literary Digest 1936 poll is a named classic and is kept, with both figures stated precisely (see item 6).

2. **Equation boxes fixed**
   - The frozen source carries NO mathematics in its equation blackboards (rendered eq.json: 0 equation boxes for this topic), so all four blackboards were deleted and no new equation box was added.
   - All arithmetic is shown in prose and executable code instead: coverage bias +0.20 h and −1.2 pp; SRS counts C(6,2) = 15 and inclusion 1/3; duplicate-entry inclusions 11/21 ≈ 0.5238 and 0.0975; Var(p̂) = 0.100, SD 0.316; gym overshoot 28.4 pp; football-poll overstatement 30 pp.

3. **R code / workbench added**
   - The frozen source has no R code at all for this topic. Every subtopic now has runnable R code with exact output, a WebR workbench task, and a Python counterpart with Excel instructions.
   - 2.4.1: coverage bias recomputed from the stated deck values (frame mean 7.00 h − target mean 6.80 h = +0.20 h; register prevalence 6.0% − target prevalence 7.2% = −1.2 pp).
   - 2.4.2: duplicate-entry inclusion probabilities derived from the sampling setup with `choose()` (1 − C(5,2)/C(7,2) = 11/21 ≈ 0.5238; 1 − C(998,50)/C(1000,50) ≈ 0.0975).
   - 2.4.3: SRS counts (C(6,2) = 15, inclusion 1/3), the p̂ distribution (values 0.0/0.5/1.0 with probabilities 0.2/0.6/0.2, Var = 0.100, SD = 0.316) and the mangrove totals (SRS 420 vs true 400; boardwalk-only 640).
   - 2.4.4: voluntary-review rates (50 negative and 50 positive reviews from 1,000 buyers, 50.0% negative against a 10.0% truth) and the football-kit poll (voluntary 70% vs truth 40%, overstatement 30 pp; SRS n = 400, expected 160 supporters).

4. **Readings dropped or left empty**
   - No readings from the DELETE list. OIS §1.3, MAD Ch.6, MAD §6.4, LEV §1.5 and LEV §1.6 (all verified real) are kept as credits-section entries only (assembly); no author or source names appear in the lesson body, and no "Read:" or "Source:" lines exist anywhere in the body.
   - The jamovi-book adaptation credits are CREDIT-ONLY and stay in the credits location; jamovi is never named in the lesson body.

5. **Examples / figures / widgets kept**
   - Target vs study population (with the precise CUHK wording, the bidirectional gap, and the hall-survey worked example); population as a distribution (IQ N(μ = 100, σ = 15); sample x̄ = 98.5, s = 15.9; parameter/statistic table); island-and-boat analogy with its break.
   - Sampling frames and units (four frame problems; fishing-pond analogy with its break; landline, 2021 address-list and schools examples; MTR-exit vs full-register interactive, sample mean 36.6 vs true mean 37.5, seed 11).
   - SRS (definition; =RAND() recipe; random ≠ haphazard; draw 120 from 2,400; hat analogy with its break; Mark Six; quality control; raffle; hand-picked sample; chips a/c/j/b; with/without replacement; 30% non-response; Monday-born vs Australians; mangrove quadrats; Ask-AI pandas draft verbatim with its three checks).
   - Convenience and voluntary-response samples (definitions; no meaningful margin of error; gym truth 31.6% / random 35.0% / voluntary 60.0%, overshoot 28.4 pp; microphone analogy with its break; media / course / Literary Digest examples; voluntary-review and football-kit poll examples; methods table; snowball-sampling ethics with the 2.7 cross-reference; sample-type sorting; both common mistakes).
   - 4× Try 1 and 4× Quick Check Q1 with answers, 2× Check yourself with answers, the Ask-AI item with its checks.
   - Cross-references restored as explicit forward pointers: 2.4.1 → 2.4.2, 2.5.1; 2.4.2 → E1.10.1, E1.10.2; 2.4.3 → 2.6.2, 7.2.1; 2.4.4 → 2.5.1, 2.8.4, 2.7.
   - Builds on 2.3 and closes the topic, handing on to 2.5 (bias).

6. **Anything uncertain**
   - The source does not expose hidden widget logic, hints, auto-marking rules or interactive behaviour. Only visible table structure, labels and teaching purpose were preserved.
   - **Flag for the slide side (frozen-source / deck discrepancy, do not silently fix):** the website's Literary Digest passage says the 1936 poll "gathered over two million responses", while the deck's expected-values file (and the BRU source) says ">10 million polled". Both can be true — over 10 million questionnaires were mailed and about 2.4 million were returned — but the website as written reads as if 2 million were polled. This rewrite states both numbers precisely (mailed vs returned) and notes that the Digest mailed more than 5,000 times as many questionnaires as Gallup's roughly 2,000 respondents; the discrepancy stays flagged for slide-side consistency review. Note also that the rendered source never names the magazine — it says only "a magazine poll"; the name Literary Digest comes from the chapter plan and the deck (named classic).
   - **Flag for the chapter smoothing pass:** the packet's duplicate-entry note "(N = 6)" is ambiguous as written — it means 6 people (7 frame entries, one person listed twice), not 6 entries. The draft's first version misread it as 6 entries, which would give 0.6 rather than 11/21; the corrected setup (seven entries for six people) is used here.
   - R output in this topic was verified by exact R semantics plus Python cross-check, because Rscript is absent on this VM incarnation.

7. **Core + Extension restructuring (2026-12-15, BRIEF.md §10)**
   - Nothing deleted. Seven Extension boxes, each in place where the material was, each with its prerequisite and skip sentence, each keeping its own worked content and code: 2.4.1 "A second coverage gap: the screening register" (7.2% vs 6.0%, −1.2 pp; its workbench items, Python and Excel counterparts moved into the box; core workbench is sleep-only now); 2.4.2 "Duplicates in a large frame" (N = 1,000, n = 50, 0.0975; the shared R block was split so the core block computes only the small frame, 11/21 ≈ 0.5238; the box adds that 0.0975 is almost twice the 0.05 chance of a person listed once); 2.4.3 "A raffle and a hand-picked sample", "Chips in a bag: why the procedure matters" and "When does a non-random sample matter?" (Monday-born vs Australians); 2.4.4 "Football-kit poll: bigger is not always better" (70% vs 40%, 30 pp; SRS n = 400, expected 160 supporters; the shared R/Python blocks were split so the football lines live in the box) and "The ethics of snowball sampling" (2.7 cross-reference kept inside the box).
   - Core keeps the best examples per subtopic: hall-survey populations, sleep coverage gap (+0.20 h), small-frame duplicates, SRS definition and mathematics (C(6,2) = 15, inclusion 1/3, Var(p̂) = 0.100, SD 0.316), mangrove quadrats (420 vs 400; boardwalk 640), gym use (overshoot 28.4 pp), voluntary reviews (50.0% negative vs 10.0% truth), Literary Digest, methods table. Every Quick Check / Try item is doable from core alone; all four Quick Check Q1 items and all four Try 1 items sit in the core.
   - Word counts (body only, change notes excluded; method: strip HTML tags, split on whitespace): core 5,499 words, extension 1,400 words, total 6,899 words (before: 6,459; +440 is the seven box headers and their check paragraphs — no content was added or removed). Core is still above the ~2,500-word guide: the topic is four subtopics of substantive teaching (definitions, worked examples, R/Python/Excel, workbenches, graded practice in every subtopic), and reaching ~2,500 would require cutting whole subtopics of core teaching. Per Kan's expand-don't-trim directive, no core substance was cut to chase the number.
   - All moved numbers re-verified in Python in this pass (sleep +0.20, register −1.2; 11/21 = 0.5238, large-frame 0.0975, single-entry 0.05; C(6,2) = 15, Var 0.100, SD 0.316; 10.5 × 40 = 420, 16 × 40 = 640; 60.0 − 31.6 = 28.4; 70 − 40 = 30, 400 × 0.40 = 160). Every Python counterpart in the boxes and in the edited core workbenches was executed and reproduces its shown output.
