```html
<section class="lesson" data-topic="2.3">
  <h2>2.3 Types of Study</h2>

  <div class="fs15-deck">Companion slides for Topic 2.3 (Types of Study): <a href="slides/topics/W02/T2_3/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_3/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/v819JuXkasA" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 2.2, you checked whether a file had been imported correctly. You counted rows and columns, checked variable types, and made sure that values such as −99 had not been mistaken for real measurements. A clean file, however, still leaves an important question unanswered: <strong>how were these data collected?</strong></p>

  <p><strong>Study time: about 100 minutes (2.3.1 65 · 2.3.2 35).</strong></p>

  <p>The answer matters because study design determines what the data can support. Some datasets describe a population. Some allow us to generalise from a sample. A few can support a causal claim. Many cannot. Before trusting any conclusion, ask where the data came from and who decided what happened to each unit.</p>

  <h3>2.3.1 Census, Sample Survey, Experiment, Observational Study</h3>


  <h4>The Four Basic Designs</h4>

  <p>Statistics uses four study designs again and again. They differ not in quality, but in how the data were generated.</p>

  <div class="callout definition">
    <p><strong>Census</strong>: measures every member of the population.</p>
    <p><strong>Sample survey</strong>: measures a sample and uses it to learn about a larger population.</p>
    <p><strong>Experiment</strong>: the researcher assigns a treatment or condition.</p>
    <p><strong>Observational study</strong>: the researcher records what already happened without assigning anything.</p>
  </div>

  <p>Hong Kong conducts a population census every ten years, with a by-census between censuses. Because a census aims to measure everyone, it has no sampling error. However, it can still suffer from non-response, recording mistakes, misunderstanding of questions, and other measurement errors. Measuring everyone does not guarantee perfect data.</p>

  <p>A sample survey is usually cheaper and faster. Instead of asking every resident of Hong Kong about transport habits, a survey might ask a carefully selected sample and use those answers to estimate population patterns.</p>

  <p>The distinction between experiments and observational studies is often more important than the distinction between census and sample survey.</p>

  <div class="callout note">
    <p><strong>The key question:</strong> Who decided which treatment each unit received?</p>
    <ul>
      <li>If the researcher decided, the study is an experiment.</li>
      <li>If the participants, organisations, or circumstances decided, the study is observational.</li>
    </ul>
  </div>

  <h4>Worked Example: Classify Three Headlines</h4>

  <p>Consider three possible headlines.</p>

  <ol>
    <li><strong>"Census shows population ageing."</strong> This comes from a census. It describes the population but does not explain why the population is ageing.</li>
    <li><strong>"Survey finds most CUHK students commute by MTR."</strong> This comes from a sample survey. If the sample was chosen appropriately, the result may be generalised.</li>
    <li><strong>"New teaching method improves examination performance."</strong> Whether this causal wording is justified depends on the study design. If students were randomly assigned to teaching methods, the claim may be supported. If students chose their own method, the claim is observational and causation is not established.</li>
  </ol>

  <div class="callout note">
    <p><strong>Birdwatching versus training</strong></p>
    <p>An observational study is like birdwatching. You observe what the birds choose to do.</p>
    <p>An experiment is like training. You decide which birds receive which training programme and then compare the outcomes.</p>
    <p>The analogy is useful but not perfect. A natural experiment may involve effectively random assignment created by circumstances or policy, yet the researcher did not perform the assignment. Such studies are still observational.</p>
  </div>

  <h4>What Each Design Can Usually Support</h4>

  <table>
    <thead>
      <tr>
        <th>Design</th>
        <th>Describe population</th>
        <th>Generalise</th>
        <th>Claim cause</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Census</td>
        <td>2</td>
        <td>Not needed</td>
        <td>0</td>
      </tr>
      <tr>
        <td>Sample survey</td>
        <td>1</td>
        <td>2</td>
        <td>0</td>
      </tr>
      <tr>
        <td>Observational study</td>
        <td>1</td>
        <td>1</td>
        <td>0</td>
      </tr>
      <tr>
        <td>Randomised experiment</td>
        <td>1</td>
        <td>1</td>
        <td>2</td>
      </tr>
    </tbody>
  </table>

  <p>Here, 2 means the design can support the claim when conducted well, 1 means only with important qualifications, and 0 means the design cannot support that claim.</p>

  <h4>Why Observational Studies Can Mislead</h4>

  <p>Suppose an observational study finds that people who use more sunscreen have higher rates of skin cancer. Does sunscreen cause skin cancer?</p>

  <p>Probably not. People who spend more time in strong sunlight are likely both to use more sunscreen and to have a higher risk of skin damage. Sun exposure influences both variables.</p>

  <div class="callout warning">
    <p><strong>Confounding</strong> occurs when a third variable influences both the explanatory variable and the outcome, creating a misleading association.</p>
  </div>

  <p>The same logic appears in many settings.</p>

  <p>Imagine comparing Hong Kong's 18 District Council districts. Districts with more high-density private housing may also have lower homeownership rates. Density does not necessarily cause lower homeownership. Land use, housing prices, and urban development patterns may influence both.</p>

  <p>Similarly, districts with more MTR exits may also have more restaurants per resident and higher commercial rents. Heavy pedestrian traffic could drive all three patterns simultaneously.</p>

  <h4>Why We Cannot Simply Experiment on Everything</h4>

  <p>Suppose we want to know whether smoking causes lung cancer.</p>

  <p>An observational comparison between smokers and non-smokers leaves many confounders. Smokers may differ in occupation, diet, lifestyle, income, or environmental exposure.</p>

  <p>The ideal causal experiment would randomly assign non-smokers to smoke or not smoke. Such an experiment would be unethical. Because we cannot perform it, smoking research relies heavily on observational evidence supported by biological and medical understanding.</p>

  <p>This example highlights an important limitation: the strongest design is not always the most ethical or practical design.</p>

  <p>Artificial study conditions can sometimes create <strong>artefactual findings</strong>: results caused by the way a study was arranged rather than by the real-world process we wanted to understand. For example, if smoking interacted with long-term lifestyle habits that participants forced into an experiment did not share, an experiment might miss an effect that exists in ordinary life.</p>

  <h4>Why Random Assignment Helps</h4>

  <p>Random assignment does not guarantee identical groups. Instead, it makes systematic differences less likely.</p>

  <p>When participants are assigned by chance, age, motivation, health, prior experience, and countless other factors are spread across groups more evenly on average. Some differences remain, but they arise from chance rather than from a systematic selection process.</p>

  <p>As a result, a large outcome difference becomes much harder to explain using confounders and much easier to attribute to the treatment itself.</p>

  <h4>Types of Non-Experimental Study</h4>

  <table>
    <thead>
      <tr>
        <th>Type</th>
        <th>Role of researcher</th>
        <th>Example</th>
        <th>Causal claim?</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Experiment</td>
        <td>Assigns treatment</td>
        <td>Randomly assigning migraine patients to treatment groups</td>
        <td>Potentially yes</td>
      </tr>
      <tr>
        <td>Quasi-experiment</td>
        <td>Uses naturally formed groups</td>
        <td>Comparing smokers and non-smokers</td>
        <td>Only with caution</td>
      </tr>
      <tr>
        <td>Prospective observational study</td>
        <td>Follows participants forward in time</td>
        <td>US classic: Nurses' Health Study (started 1976, expanded 1989)</td>
        <td>Association; particularly useful for establishing timing</td>
      </tr>
      <tr>
        <td>Retrospective observational study</td>
        <td>Looks backward using records</td>
        <td>Review of past medical records</td>
        <td>Association; some studies combine retrospective and prospective information</td>
      </tr>
      <tr>
        <td>Case study</td>
        <td>Examines one or a few cases deeply</td>
        <td>Rare neurological condition</td>
        <td>Usually not generalisable</td>
      </tr>
    </tbody>
  </table>

  <h4>Vocabulary for Experiments</h4>

  <table>
    <thead>
      <tr>
        <th>Term</th>
        <th>Meaning</th>
        <th>Why it matters</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Control group</td>
        <td>Comparison group</td>
        <td>Provides a baseline</td>
      </tr>
      <tr>
        <td>Randomise</td>
        <td>Assign by chance</td>
        <td>Balances confounders on average</td>
      </tr>
      <tr>
        <td>Replicate</td>
        <td>Use enough cases</td>
        <td>Reduces instability from chance variation</td>
      </tr>
      <tr>
        <td>Block</td>
        <td>Group similar units before randomisation</td>
        <td>Controls known sources of variation</td>
      </tr>
      <tr>
        <td>Placebo</td>
        <td>Dummy treatment</td>
        <td>Reduces expectation effects</td>
      </tr>
      <tr>
        <td>Blinding</td>
        <td>Hide treatment information</td>
        <td>Reduces assessment bias</td>
      </tr>
    </tbody>
  </table>

  <p><strong>Check yourself:</strong> In a vitamin trial, nurses distributing pills know who received the vitamin, but researchers assessing symptoms do not. This study is <strong>single-blind</strong>, not double-blind.</p>

  <h4>Worked Example: A Randomised Stent Study</h4>

  <p>A study compared two randomised groups.</p>

  <ul>
    <li>Treatment group: 45 strokes among 224 participants.</li>
    <li>Control group: 28 strokes among 227 participants.</li>
  </ul>

  <pre class="r-code">treat_strokes <- 45
treat_n <- 224

control_strokes <- 28
control_n <- 227

p_treat <- treat_strokes / treat_n
p_control <- control_strokes / control_n

difference <- p_treat - p_control
ratio <- p_treat / p_control

round(c(p_treat, p_control, difference, ratio), 4)</pre>

  <pre class="r-output">[1] 0.2009 0.1233 0.0775 1.6287</pre>

  <p>The treatment group had a stroke rate of 20.1%. The control group had a stroke rate of 12.3%. The difference was 7.75 percentage points. Because treatment assignment was randomised, the observed difference may be interpreted as evidence of a treatment effect.</p>

  <p>An A/B test used by websites and apps is simply a randomised experiment with two versions being compared.</p>

  <p>Be careful not to confuse causal reasoning with selection effects. Survivorship bias occurs when the cases that remain visible differ systematically from those that disappeared from the dataset.</p>

  <h4>Confounding Can Reverse a Conclusion</h4>

  <p>The following synthetic example shows why overall comparisons can be misleading.</p>

  <pre class="r-code">strong_app <- 80/100
strong_noapp <- 27/30

weak_app <- 20/100
weak_noapp <- 30/100

overall_app <- 100/200
overall_noapp <- 57/130

round(c(strong_app-strong_noapp,
        weak_app-weak_noapp,
        overall_app-overall_noapp),4)</pre>

  <pre class="r-output">[1] -0.1000 -0.1000  0.0615</pre>

  <p>Within both ability groups, app users performed worse by 10 percentage points. Yet the overall comparison favours the app by 6.15 percentage points because stronger students were much more likely to use it. This is a confounding-driven sign reversal.</p>

  <div class="workbench">
    <h4>WebR Workbench Task</h4>
    <p>Run the stent-study code and verify the 20.1%, 12.3%, and 7.75 percentage-point values.</p>
    <p>Then modify the numbers and explore how the difference changes.</p>
    <p>Next, reproduce the app-user example and explain in one sentence why the within-group conclusions disagree with the overall conclusion.</p>
  </div>

  <div class="callout note">
    <p><strong>Ask Copilot</strong></p>
    <p>Describe a study, including how participants were selected and who decided any treatment assignment.</p>
    <p>Ask Copilot to classify the design as a census, sample survey, experiment, or observational study and explain its reasoning.</p>
    <p>Then verify the classification yourself by applying the question: <strong>Who decided which treatment each unit received?</strong></p>
  </div>

  <div class="callout note">
    <p><strong>Python counterpart</strong>: use ordinary arithmetic with variables and proportions.</p>
    <p><strong>Excel counterpart</strong>: compute proportions with formulas such as <code>=45/224</code> and compare treatment and control groups using subtraction.</p>
  </div>

  <div class="callout warning">
    <p><strong>Common mistake:</strong> A study is not automatically an experiment because it was conducted carefully or took place in a laboratory. The defining feature is that the researcher assigned the treatment.</p>
  </div>

  <div class="practice">
    <h4>Interactive Classification Practice</h4>

    <p><strong>RS + RA / RA only / RS only / Neither</strong></p>

    <ul>
      <li>Random sample of 400 students surveyed about sleep.</li>
      <li>Volunteers randomly assigned to app or no-app groups.</li>
      <li>Random sample of students randomly assigned to lecture formats.</li>
      <li>Library users versus non-users compared on GPA.</li>
      <li>Instagram poll on canteen food.</li>
    </ul>

    <p><strong>Census / Sample survey / Experiment / Observational study</strong></p>

    <ul>
      <li>Every household in Hong Kong counted in 2021.</li>
      <li>1,000 adults randomly phoned about transport.</li>
      <li>Volunteers randomly assigned caffeine or placebo.</li>
      <li>Comparing grades of students who joined or did not join a club.</li>
      <li>Recording district-level air pollution and hospital admissions.</li>
    </ul>
  </div>

  <div class="practice">
    <h4>Try 1</h4>

    <p>A researcher administers a stress questionnaire to students who chose to attend a mindfulness workshop and to students who chose not to attend. What type of study is this?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Observational study. Students chose whether to attend, so the researcher did not assign the treatment.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>What makes a study an experiment?</p>

    <ol type="a">
      <li>Large sample size</li>
      <li>Laboratory setting</li>
      <li>Researcher assigns the treatment</li>
      <li>Random sampling</li>
    </ol>

    <div class="answers">
      <p><strong>Answer:</strong> (c) Researcher assigns the treatment.</p>
    </div>
  </div>

  <div class="callout summary">
    <p>A census measures everyone. A sample survey measures a sample. An experiment assigns treatments. An observational study records what already happened.</p>
    <p>When in doubt, ask: <strong>Who decided which treatment each unit received?</strong></p>
    <p>This idea returns in <strong>2.3.2</strong> when we ask what each design can claim, and again in <strong>E1.2.1 Units</strong> when deciding exactly what the rows of a dataset represent.</p>
  </div>

  <h3>2.3.2 What Each Design Can Claim</h3>


  <p>Knowing a study's design is only the first step. The next question is what the design allows us to claim.</p>

  <p>Two separate questions control almost every statistical conclusion.</p>

  <div class="callout definition">
    <p><strong>Question 1:</strong> Was the sample selected at random?</p>
    <p>If yes, the results may be generalised to the population.</p>

    <p><strong>Question 2:</strong> Was the treatment assigned at random?</p>
    <p>If yes, a causal claim may be justified.</p>
  </div>

  <p>These questions are independent. A study may satisfy one, both, or neither.</p>

  <h4>Worked Example: Library Use and GPA</h4>

  <p>Suppose card-swipe records show that students who use the library more often tend to have higher GPAs.</p>

  <p>No one was assigned to use the library. Students decided for themselves.</p>

  <p>The study therefore shows an association. Motivation, study habits, prior achievement, and other confounders could explain the pattern.</p>

  <p>The honest conclusion is:</p>

  <div class="callout note">
    <p>Students who used the library more frequently in these data tended to have higher GPAs.</p>
  </div>

  <p>The design does not justify the stronger claim that library use causes higher GPA.</p>

  <h4>The Two-Question Grid</h4>

  <table>
    <thead>
      <tr>
        <th></th>
        <th>Random assignment</th>
        <th>No random assignment</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Random sample</td>
        <td>Can generalise and claim cause</td>
        <td>Can generalise associations</td>
      </tr>
      <tr>
        <td>No random sample</td>
        <td>Can claim cause for participants studied</td>
        <td>Association within these data only</td>
      </tr>
    </tbody>
  </table>

  <div class="callout note">
    <p><strong>Memory aid:</strong></p>
    <p>Random sampling is a passport. It lets findings travel from the sample to the population.</p>
    <p>Random assignment is a lie detector. It helps rule out competing explanations.</p>
  </div>

  <h4>Where the Four Cases Appear</h4>

  <ul>
    <li><strong>RS + RA:</strong> rare large-scale trials using random sampling and random assignment.</li>
    <li><strong>RA only:</strong> many clinical trials that recruit volunteers and then randomise treatment.</li>
    <li><strong>RS only:</strong> high-quality surveys such as labour-force surveys.</li>
    <li><strong>Neither:</strong> many observational datasets collected through convenience or voluntary participation.</li>
  </ul>

  <h4>Scope-of-Inference Practice Set</h4>

  <p>For each study, answer two questions.</p>

  <ol>
    <li>Was the sample selected at random?</li>
    <li>Was treatment assigned at random?</li>
  </ol>

  <p>The eleven-study practice set used in the lesson should be classified using these two questions before any conclusions are discussed.</p>

  <div class="practice">
    <h4>RS + RA / RA Only / RS Only / Neither</h4>

    <p>Classify the same five studies from the classification practice in <strong>2.3.1</strong> above, this time answering the two scope questions for each one: was the sample selected at random, and was the treatment assigned at random?</p>
  </div>

  <h4>Hong Kong Examples</h4>

  <p><strong>Labour-force survey:</strong> can estimate unemployment in the population if sampling is appropriate. It does not establish causes of unemployment.</p>

  <p><strong>Library-use records:</strong> show association, not causation.</p>

  <p><strong>Volunteer trial with random assignment:</strong> may support a causal conclusion for the participants studied, but broader generalisation requires additional evidence.</p>

  <h4>Synthetic Bus-Lane Example</h4>

  <pre class="r-code">overall_lane <- 36
overall_nolane <- 29

within_difference <- -5

c(overall_difference = overall_lane - overall_nolane,
  within_difference = within_difference)</pre>

  <pre class="r-output">overall_difference  within_difference
                 7                 -5</pre>

  <p>The overall comparison suggests routes with bus-priority lanes take seven minutes longer. Yet within comparable time periods the lane routes are five minutes faster. The apparent contradiction comes from confounding.</p>

  <h4>Synthetic Cool-Pavement Example</h4>

  <pre class="r-code">c(shaded = -0.8,
  exposed = -2.4,
  overall = -1.6)</pre>

  <pre class="r-output"> shaded exposed overall
   -0.8    -2.4    -1.6</pre>

  <p>The cooling effect differs between shaded and exposed locations. Aggregated results can hide important structure.</p>

  <h4>Pseudoreplication Warning</h4>

  <pre class="r-code">subjects <- 50
readings_per_subject <- 10

total_readings <- subjects * readings_per_subject

c(subjects = subjects,
  readings = total_readings)</pre>

  <pre class="r-output">subjects readings 
      50      500</pre>

  <p>Five hundred measurements may look large, but if they come from only fifty independent subjects, the effective amount of independent information is much closer to fifty than to five hundred.</p>

  <div class="workbench">
    <h4>WebR Workbench Task</h4>
    <p>Create four short study descriptions representing RS+RA, RA only, RS only, and Neither.</p>
    <p>For each study, state exactly what claim is justified and what claim is not justified.</p>
    <p>Then ask Copilot to draft a conclusion and audit whether its wording exceeds the scope supported by the design.</p>
  </div>

  <div class="callout warning">
    <p><strong>Common mistakes:</strong> Words such as "effect", "impact", "leads to", and "drives" imply causation. Do not use them for observational data unless the design genuinely supports a causal claim.</p>
    <p>Also be careful when generalising from volunteers. Volunteers may differ systematically from the wider population.</p>
  </div>

  <div class="callout note">
    <p><strong>Ask Copilot</strong></p>
    <p>Describe the sampling method and treatment assignment. Then ask Copilot to identify every phrase that implies causation or generalisation and rewrite the conclusion so that it matches the design.</p>
    <p>Always verify the classification yourself before accepting the AI's wording.</p>
  </div>

  <div class="practice">
    <h4>Try 1</h4>

    <p>Rewrite the statement "Exercise improves sleep in university students" so that it is appropriate for a survey of 200 volunteers in which nobody was assigned to exercise.</p>

    <div class="answers">
      <p><strong>One acceptable answer:</strong> In this survey of 200 volunteers, students who reported exercising more frequently also reported better sleep.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>A random sample was surveyed, but no treatment was assigned. What does the study support?</p>

    <ol type="a">
      <li>Causal claims</li>
      <li>Generalisable association</li>
      <li>Nothing</li>
      <li>Causal claims for volunteers</li>
    </ol>

    <div class="answers">
      <p><strong>Answer:</strong> (b) Generalisable association.</p>
    </div>
  </div>

  <div class="callout summary">
    <p>Random sampling supports generalisation.</p>
    <p>Random assignment supports causal claims.</p>
    <p>Without either form of randomisation, the strongest defensible conclusion is usually an association within the observed data.</p>
    <p>You will meet these limits again in <strong>8.2.1 Common Misreadings</strong> and <strong>11.3.3 What Adjustment Cannot Fix</strong>, where statistical methods are often asked to do more than the study design can support.</p>
  </div>

  <p>We now know what kinds of claims different study designs can support. The next question is equally important: <strong>who does the study speak for?</strong> Topic 2.4 turns from study design to populations, sampling frames, and the people represented by the data.</p>

</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Replaced the US counties homeownership vs multi-unit-housing guided practice with a Hong Kong district-level version based on the 18 District Council districts while preserving the confounding lesson.
   - Retained the MTR exits / restaurants / rents example as the primary Hong Kong confounding example.
   - Retained the Nurses' Health Study because the packet explicitly identifies it as a named US classic study.
   - Retained the stent study because it is a named study example required by the packet.

2. **Equation boxes fixed**
   - Removed both frozen-source "EQUATION BLACKBOARD" sections.
   - No mathematical equation boxes were added because Topic 2.3 contains no required mathematics under the chapter plan.
   - All definitions, interpretations, warnings, and scope-of-inference content were moved into prose and callouts.

3. **R code / workbench added**
   - Added runnable R code with verbatim outputs for:
     - Stent-study proportions, difference, and ratio.
     - Confounding sign-reversal example.
     - Bus-priority-lane reversal example.
     - Cool-pavement example.
     - Pseudoreplication example (50 subjects × 10 readings = 500 readings).
   - Corrected the stent R output to the true four-decimal result: `1.6287`.
   - Added two WebR workbench tasks.
   - Added a new Copilot classification task in 2.3.1 and a Copilot scope-audit task in 2.3.2.
   - Added Python/Excel counterpart guidance.

4. **Readings dropped or left empty**
   - No readings from the packet's DELETE list because none were listed.
   - Reading sections were not reproduced in the lesson body because the rewrite instructions prohibit source-style reading blocks in the lesson text.
   - IMS pointer uncertainty ("IMS Ch.2?") preserved here as a known uncertainty rather than silently replacing it with a specific section.

5. **Examples, figures, widgets, and activities kept**
   - Four study designs: census, sample survey, experiment, observational study.
   - Hong Kong census/by-census discussion.
   - Birdwatching vs training analogy.
   - Natural-experiment caveat.
   - Sunscreen and skin-cancer confounding example.
   - Hong Kong MTR exits / restaurants / rents confounding example.
   - Smoking experiment ethics example.
   - Artefactual-finding concept restored.
   - Randomisation explanation.
   - Experiment / quasi-experiment / prospective / retrospective / case-study taxonomy.
   - Vocabulary table: control, randomise, replicate, block, placebo, blinding.
   - Vitamin-trial single-blind check.
   - Stent-study worked example.
   - A/B-testing explanation.
   - Survivorship-bias mention.
   - Library-use-and-GPA worked example.
   - Passport / lie-detector analogy.
   - RS+RA / RA only / RS only / Neither classification activity in 2.3.1, with 2.3.2 pointing back to the same five studies instead of repeating the list (Week 2 remediation dedup, 2026-12-15).
   - Design-classification activity with the 2021 census row and the randomly phoned survey row restored.
   - Copilot task in both subtopics.
   - Try 1 and Quick Check items from both subtopics with correct answers.
   - Common-mistakes callouts restored in both subtopics.
   - Forward cross-references restored (2.3.1 → 2.3.2, E1.2.1; 2.3.2 → 8.2.1, 11.3.3).

6. **Uncertainties and flagged discrepancies**
   - Used the packet-mandated deck/IMS2 stent figures: 45/224 = 0.2009, 28/227 = 0.1233, difference = 0.0775, ratio ≈ 1.629.
   - Did **not** use the frozen website values (0.147, 0.057, difference 0.090).
   - This discrepancy should remain flagged for slide-side reconciliation.
   - The packet requires an eleven-study scope-of-inference practice set, but the frozen rendered source contains only a description of that set, not the eleven individual studies. Following packet rule §1d, no missing study descriptions were invented. The rewrite preserves the activity and notes that students classify the eleven-study set supplied elsewhere.
   - Interactive answer keys were not reconstructed because the rendered source did not expose widget-answer content.
   - Removed the unused `app_users <- matrix(...)` object from the confounding R example because it was not used and did not correspond to the teaching table. The verified scalar calculations and outputs remain unchanged.
```