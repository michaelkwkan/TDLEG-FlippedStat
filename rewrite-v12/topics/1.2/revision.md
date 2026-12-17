```html
<section class="lesson" data-topic="1.2">
  <h2>1.2 What Statistics Is</h2>

  <div class="fs15-deck">Companion slides for Topic 1.2 (What Statistics Is): <a href="slides/topics/W01/T1_2/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_2/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/El_niFei0Zg" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 1.1 you saw the route that every FlippedStat lesson follows. We now begin the first statistical idea in that route. Before you collect data, open Excel, run R, or ask Copilot for help, you need a question worth answering. This topic introduces four ideas that will stay with you throughout the course: statistical questions, variability, population versus sample, and the difference between description and inference.</p>

  <p><strong>Study time: about 100 minutes.</strong></p>

  <h3>1.2.1 Statistical Questions</h3>

  <p>The commute question introduced at the start of the week will guide this topic: <strong>How long do CUHK first-years commute?</strong> Notice that the question expects many different answers. Some students live in halls, some travel from Sha Tin, Tseung Kwan O, Tuen Mun or elsewhere. The variation is not a problem. It is the reason statistics exists.</p>

  <div class="callout definition">
    <p><strong>Definition.</strong> A statistical question is a question that expects variability in the answers and requires data from many cases to answer.</p>
  </div>

  <p>Compare the following:</p>

  <figure>
    <figcaption><strong>Figure: One-answer-versus-many-answers chart</strong></figcaption>
    <p>One question has a single answer; the other expects many answers spread across a scale from 0 to 150. The contrast is the point of the figure.</p>
  </figure>

  <ul>
    <li><strong>How tall am I?</strong> One person, one answer.</li>
    <li><strong>How long do CUHK first-years commute?</strong> Many students, many answers.</li>
  </ul>

  <p>A useful habit is to write every statistical question in three parts:</p>

  <ul>
    <li><strong>Who?</strong> The group of interest.</li>
    <li><strong>What?</strong> The variable being measured.</li>
    <li><strong>Compared with what?</strong> Any comparison that matters.</li>
  </ul>

  <p>For example, “Do hall residents sleep more than students who live at home?” identifies the group, the variable (sleep duration) and the comparison.</p>

  <p>Questions such as “Is social media bad?” are too vague to analyse. Bad for whom? Measured how? Compared with what? The sharpening process is part of statistical thinking and cannot be delegated entirely to Copilot.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> A statistical question is like a fishing net rather than a fishing line. You expect to collect many observations, not one. The picture breaks down because a poorly designed net still catches the wrong fish. A poorly defined question can collect the wrong data.</p>
  </div>

  <h4>Cases, Variables and How the Data Arrived</h4>

  <p>Imagine tapping an Octopus card at an MTR station. One new row appears in a dataset. The row records information about a single journey. The station, time and fare appear in columns. Throughout this course, ask three questions whenever you see a dataset:</p>

  <ol>
    <li>What occupies the rows?</li>
    <li>What occupies the columns?</li>
    <li>How did the rows arrive in the dataset?</li>
  </ol>

  <p>The third question is often the most important. A dataset can contain accurate values and still fail to answer the question you care about if the cases were collected badly.</p>

  <h4>Warm-up Checks</h4>

  <div class="practice">
    <p><strong>Check 1.</strong> One trial arm has 224 patients and the other has 227. Which is larger?</p>
    <p><strong>Check 2.</strong> Express 45 out of 224 as a percentage, correct to one decimal place.</p>
  </div>

  <div class="answers">
    <p>227 is larger by 3 patients.</p>
    <p>45 ÷ 224 × 100 = 20.1%.</p>
  </div>

  <h4>Anecdotes Are Not Populations</h4>

  <p>Consider three familiar arguments:</p>

  <ul>
    <li>A news story reports mercury poisoning after someone ate swordfish.</li>
    <li>You know two university students who took unusually long to complete a degree.</li>
    <li>A friend's relative received a new drug and later died.</li>
  </ul>

  <p>Each story may be true. None automatically answers a population question. A memorable case is not necessarily a representative case. Statistics asks whether the evidence stands for the wider group, not whether the story sounds convincing.</p>

  <p>A similar trap appeared when a February 2010 snowstorm was offered as evidence against global warming. One unusual event does not answer a population-level question about long-term climate patterns.</p>

  <p>This is why belief bias matters. People often accept arguments because the conclusion feels plausible rather than because the evidence supports it. Statistics acts like a seat belt for judgement. The analogy is imperfect because a seat belt works automatically; statistical thinking works only when you actively apply it.</p>

  <p>Similar traps appear in Simpson's paradox. Clinic X cures 90 of 100 patients and Clinic Y cures 85 of 100, yet the comparison may reverse once mild and severe cases are separated. Likewise, driving may appear 10 minutes faster than the MTR if driving is chosen only when roads are clear.</p>

  <h4>News Literacy</h4>

  <p>In one informal review of 20 recent news articles, 8 contained statistical claims and 6 of those 8 contained an identifiable error. The most common problem was a missing baseline.</p>

  <p>For example, a headline such as “30% of students who drink bubble tea daily report poor sleep” immediately raises a question: compared with what percentage among students who do not drink bubble tea daily?</p>

  <h4>AI Companion Task</h4>

  <p>A poor prompt asks Copilot to confirm a conclusion. A better prompt asks it to inspect evidence.</p>

  <div class="callout note">
    <p><strong>Rewrite this:</strong> “Confirm that this method works.”</p>
    <p><strong>As:</strong> “Using only survey300.csv and the columns exercise_h_week and sleep_h, report n, the number of blank values, the number of coded missing values (-99 and ‘NA’), and the mean after excluding missing values. Show the code and printed output. Do not interpret.”</p>
  </div>

  <div class="practice">
    <p><strong>Sorting activity.</strong> Which of these are statistical questions?</p>
    <ul>
      <li>How many hours did I sleep last night?</li>
      <li>How many hours do hall residents sleep on weeknights?</li>
      <li>What is the height of Lion Rock?</li>
      <li>How do rents vary among Sha Tin flats?</li>
      <li>Is the MTR or the bus usually faster on this route?</li>
      <li>What was the Hang Seng Index closing value today?</li>
    </ul>
  </div>

  <div class="answers">
    <p>Statistical questions: hall residents' weeknight sleep, Sha Tin flat rents, and MTR versus bus arrival times.</p>
    <p>Not statistical questions: sleep last night, the height of Lion Rock, and a single Hang Seng Index closing value.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Rewrite “Is the canteen food good?” as a statistical question.</p>
    <p><strong>Quick Check.</strong> Which is a statistical question?</p>
    <ul>
      <li>What is my GPA?</li>
      <li>How do GPAs vary among Year 2 students?</li>
      <li>When is the exam?</li>
      <li>What is 7 × 8?</li>
    </ul>
  </div>

  <div class="answers">
    <p>One possible answer: “How satisfied are CUHK students with canteen food, and does satisfaction differ across campuses?”</p>
    <p>Correct answer: “How do GPAs vary among Year 2 students?”</p>
  </div>

  <p>The moment you ask a statistical question, you expect different answers from different people. The next step is understanding that variation.</p>

  <h3>1.2.2 Variability</h3>

  <p>Statistical questions exist because values vary. The key issue is not whether two values differ, but whether the difference is large relative to the usual ups and downs.</p>

  <div class="callout definition">
    <p><strong>Variability</strong> means that observations differ from one another.</p>
  </div>

  <p>Three forms of variability appear throughout this course:</p>

  <ul>
    <li><strong>Natural variability:</strong> people genuinely differ.</li>
    <li><strong>Measurement variability:</strong> repeated measurements differ slightly.</li>
    <li><strong>Sampling variability:</strong> different samples produce different statistics.</li>
  </ul>

  <p>Suppose a learner recorded daily steps for 30 days. The average was 9,111 steps and the standard deviation was 2,162 steps. A new day records 8,000 steps.</p>

  <p>To judge whether 8,000 is unusual, compare it with the typical swing.</p>

  <div class="fsaeq">
\[
z=\frac{x-\bar{x}}{s}
=\frac{8000-9111}{2162}
=-0.514 \approx -0.51
\]
  </div>

  <p>A z-score of −0.51 means the new day is about half a standard deviation below the learner's average. That is comfortably within normal day-to-day variation.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Variability is the background noise at a crowded gathering. A signal matters only if it stands out from the usual noise. The analogy breaks down because variability is often the object of study itself.</p>
  </div>

  <figure>
    <figcaption><strong>Figure: 30-day steps chart with variability slider</strong></figcaption>
    <p>The chart shows 30 days of steps centred on 9,111, with a standard deviation of 2,162. Use the slider to compare days of 4,000, 6,000, 8,000, 12,000 and 14,000 steps against the usual range of about one standard deviation on either side of the mean.</p>
  </figure>

  <h4>Sampling Variability</h4>

  <p>The sleep simulation contains a population of 400 observations with population mean μ = 6.73 hours. Draw a sample of 20, calculate x̄, and repeat. The population mean stays fixed, but the sample mean changes from sample to sample.</p>

  <h4>R Example</h4>

  <pre class="r-code">mean_steps &lt;- 9111
sd_steps &lt;- 2162
new_day &lt;- 8000

z &lt;- (new_day - mean_steps) / sd_steps
round(z, 2)</pre>

  <pre class="r-output">[1] -0.51</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Change <code>new_day</code> to 4000, 6000, 12000 and 14000. Compare the resulting z-scores. Which values appear genuinely unusual and which fall within ordinary variation?</p>
  </div>

  <p><strong>Excel counterpart:</strong></p>

  <pre>= (8000 - 9111) / 2162</pre>

  <div class="practice">
    <p><strong>Try 1.</strong> Daily steps: 8k, 11k, 7k, 12k, 9k, 10k, 8k. Is 7k unusually low?</p>
    <p><strong>Quick Check.</strong> Measuring the same object several times and obtaining different values demonstrates which type of variability?</p>
  </div>

  <div class="answers">
    <p>No. The value should be judged relative to the week's overall variation, and nothing here suggests that 7k lies far outside the normal range.</p>
    <p>Measurement variability.</p>
  </div>

  <p>Variability creates the need for another distinction: the whole group we care about and the subset we actually observe.</p>

  <h3>1.2.3 Population, Sample, Parameter and Statistic</h3>

  <p>Suppose the question concerns all CUHK first-years. We usually cannot measure everyone, so we observe only part of the group.</p>

  <div class="callout definition">
    <p><strong>Population:</strong> the complete group of interest.</p>
    <p><strong>Sample:</strong> the subset actually observed.</p>
    <p><strong>Parameter:</strong> a numerical summary of the population.</p>
    <p><strong>Statistic:</strong> a numerical summary of the sample.</p>
  </div>

  <p>The memory rule is simple:</p>

  <ul>
    <li>Population ↔ Parameter</li>
    <li>Sample ↔ Statistic</li>
  </ul>

  <p>The commute example will accompany us through the chapter. Consider a synthetic population of 4,000 first-year students with a population mean commute time of μ = 47.87 minutes.</p>

  <p>Different samples produce different sample means. The interactive shows five samples whose sample means range from 41.83 to 47.93 minutes. The lesson is that sample statistics vary even when the population remains unchanged.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> The population is the soup pot. The sample is a spoonful. The parameter is the true flavour of the whole pot. The statistic is what the spoonful tells you. The analogy works only if the soup has been stirred properly.</p>
  </div>

  <h4>Classic Examples</h4>

  <ul>
    <li>Mercury in Atlantic swordfish: population = all Atlantic swordfish; case = one fish.</li>
    <li>Time to degree among CUHK graduates over a defined period: population = all graduates in that period; case = one graduate.</li>
    <li>A new drug for severe heart disease: population = all eligible patients; case = one patient.</li>
  </ul>

  <h4>Guided Practice</h4>

  <p>Name the population for each question:</p>

  <ul>
    <li>How long do CUHK graduates take to complete a degree? The population is all CUHK graduates in the defined period.</li>
    <li>What proportion of Hong Kong residents aged 65 or above received a flu vaccine? The population is all Hong Kong residents aged 65 or above.</li>
  </ul>

  <h4>Polling and Quality Control</h4>

  <ul>
    <li>1,000 voters sampled; 52% support a policy. The 52% is a statistic.</li>
    <li>50 phone batteries tested from a batch of 10,000. The sample average lifetime is a statistic.</li>
    <li>60 swordfish sampled to estimate average mercury concentration in the wider population.</li>
  </ul>

  <h4>R Example</h4>

  <pre class="r-code">population_mean &lt;- 47.87
sample_mean_range &lt;- c(41.83, 47.93)

population_mean
sample_mean_range</pre>

  <pre class="r-output">[1] 47.87
[1] 41.83 47.93</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Explain which value is a parameter and which values are statistics. Then describe why the sample means do not exactly equal μ even when the samples come from the same population.</p>
  </div>

  <div class="practice">
    <p><strong>Sorting activity.</strong> Decide whether each quantity is a parameter or a statistic.</p>
    <ul>
      <li>Mean height of all 4,000 first-years.</li>
      <li>Mean height of 120 surveyed first-years.</li>
      <li>Proportion of all Hong Kong voters who support a proposal.</li>
      <li>58% of 400 polled students support longer library hours.</li>
      <li>Standard deviation of commute times for every CUHK student.</li>
    </ul>
  </div>

  <div class="answers">
    <p>Parameters: mean height of all 4,000 first-years; proportion of all Hong Kong voters; standard deviation of commute times for every CUHK student.</p>
    <p>Statistics: mean height of 120 surveyed first-years; 58% of 400 polled students support longer library hours.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> In a survey of 250 Sha Tin households, the mean monthly electricity bill was HK$612. Identify the population, sample, parameter and statistic.</p>
    <p><strong>Quick Check.</strong> x̄ is a parameter, population, variable or statistic?</p>
  </div>

  <div class="answers">
    <p>Population: all relevant Sha Tin households. Sample: the 250 surveyed households. Parameter: the true mean electricity bill of the population. Statistic: HK$612.</p>
    <p>Statistic.</p>
  </div>

  <p>Once a statistic has been calculated, a new question appears: are we merely describing the sample, or trying to learn about the population?</p>

  <h3>1.2.4 Descriptive and Inferential Aims</h3>

  <p>The same dataset can support two different jobs.</p>

  <div class="callout definition">
    <p><strong>Descriptive statistics</strong> summarise the data observed.</p>
    <p><strong>Inferential statistics</strong> use sample data to say something about a wider population, while acknowledging uncertainty.</p>
  </div>

  <p>Consider the commute sample of 60 students.</p>

  <ul>
    <li>Mean commute = 43.92 minutes.</li>
    <li>Median commute = 47.0 minutes.</li>
    <li>Range = 3 to 72 minutes.</li>
    <li>Reported 95% CI = 39.2 to 48.6 minutes.</li>
  </ul>

  <p>“In our sample of 60 students, the mean commute was 43.92 minutes” is descriptive.</p>

  <p>“CUHK first-years commute about 39 to 49 minutes on average” is inferential because it extends beyond the 60 students actually observed.</p>

  <p>The same distinction appears in everyday figures. “Our sample shows average monthly food spending of HK$2,350” is descriptive: it summarises only the spending observed. “Typical monthly food spending is likely to be about HK$2,300–2,500” is inferential: it reaches beyond the sample to a wider group.</p>

  <p>Likewise, the pass rate in this class is descriptive — it summarises the students observed. “This teaching method improves pass rates” is inferential, because it claims something about other classes and future students, not only the class in front of you.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Descriptive statistics are like a photograph of one room. Inferential statistics try to say something about the whole building from that photograph. The picture breaks down because inference carries explicit uncertainty, and a photograph does not.</p>
  </div>

  <p>The reported interval of 39.2 to 48.6 minutes is carried forward exactly as given. The machinery behind confidence intervals is introduced later in Topic 7.7.</p>

  <h4>R Example</h4>

  <pre class="r-code">mean_commute &lt;- 43.92
median_commute &lt;- 47.0
range_commute &lt;- c(3, 72)
ci95 &lt;- c(39.2, 48.6)

mean_commute
median_commute
range_commute
ci95</pre>

  <pre class="r-output">[1] 43.92
[1] 47
[1]  3 72
[1] 39.2 48.6</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Label each reported number as descriptive information or inferential information. Explain why the confidence interval attempts to speak about a population rather than only the observed sample.</p>
  </div>

  <p><strong>Excel counterpart:</strong></p>

  <pre>=AVERAGE(range)
=MEDIAN(range)
=MIN(range)
=MAX(range)</pre>

  <p>Later in the chapter you will verify these quantities independently rather than accepting them from an AI tool.</p>

  <div class="practice">
    <p><strong>Try 1.</strong> Rewrite “Students prefer online lectures” as a purely descriptive statement based on a poll of 45 students in one course.</p>

    <p><strong>Sorting exercise.</strong></p>
    <ul>
      <li>The median rent in our 80 listings is HK$14,500.</li>
      <li>About 55%–61% of CUHK students support the policy.</li>
      <li>Our class of 30 had 4 students absent on Monday.</li>
      <li>The drug lowers blood pressure in adults with hypertension.</li>
    </ul>

    <p><strong>Quick Check.</strong> A confidence interval belongs to descriptive statistics, data entry, inferential statistics or sampling?</p>
  </div>

  <div class="answers">
    <p>Example answer: “In a poll of 45 students from one course, responses about lecture format were collected.” No count preferring online lectures is reported, so none should be invented.</p>
    <p>Descriptive, Inferential, Descriptive, Inferential.</p>
    <p>Inferential statistics.</p>
  </div>

  <h4>Summary</h4>

  <p>A statistical question expects variation. Variability explains why statistics is needed. Populations and parameters describe the wider group; samples and statistics describe what we actually observe. Description summarises the data in hand, while inference reaches beyond them.</p>

  <p>In the next topic we move from questions to variables. Once you know what population you care about, you must decide exactly what is being measured, how it is recorded, and which analyses make sense for that type of variable.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Duke undergraduates' time-to-degree example replaced with a CUHK graduates/time-to-degree version while preserving the population–case logic.
   - Bus, MTR, CUHK, Sha Tin, Hong Kong voters, HK$ spending and Hong Kong housing examples retained or strengthened.
   - Atlantic swordfish mercury example retained as a clearly labelled classic textbook-style population example (allowed by packet instructions).
   - New-drug example kept as a generic medical population example.

2. **Equation boxes fixed**
   - Removed prose-only equation blackboards.
   - Included only genuine mathematics:
     - z-score formula:
       \[
       z=\frac{x-\bar{x}}{s}
       \]
       with worked calculation for 8,000 steps.
   - No prose, warnings or definitions placed inside equation boxes.

3. **R code / workbench added**
   - Added runnable R code and outputs for:
     - Steps z-score example (producing −0.51).
     - Population mean and reported sample-mean range for commute example.
     - Commute descriptive statistics and reported 95% CI.
   - Added WebR workbench tasks after each code section.
   - Added Excel counterparts where appropriate.

4. **Readings dropped or left empty**
   - No reading lists included in the lesson body.
   - No DELETE-list readings existed for this topic.
   - Verified readings were not reproduced in the lesson body, consistent with packet instructions.

5. **Examples / figures / widgets kept in substance**
   - Statistical vs non-statistical questions.
   - CUHK first-year commute thread.
   - Hall vs home comparison idea.
   - Octopus-card dataset example.
   - Anecdotal-evidence examples.
   - 224 vs 227 and 45/224 = 20.1%.
   - 20 articles, 8 statistical, 6 errors.
   - Bubble-tea headline baseline example.
   - Belief bias and seat-belt analogy.
   - Simpson's paradox preview.
   - survey300.csv AI-prompt exercise.
   - Steps example (9,111; 2,162; 8,000).
   - Sleep population μ = 6.73.
   - Population 4,000; μ = 47.87; sample-mean range 41.83–47.93.
   - Polling, battery-testing and swordfish examples.
   - Commute sample statistics (43.92, 47.0, 3–72, 39.2–48.6).
   - HK$2,350 food-spending example (descriptive) and HK$2,300–2,500 population prediction (inferential) explicitly restored in 1.2.4.
   - Class pass-rate versus teaching-method claim contrast restored in 1.2.4.
   - Photo-of-a-room versus whole-building analogy restored, with its limitation.
   - February 2010 snowstorm anecdote restored in 1.2.1.
   - Statistical-question sorting activity restored in 1.2.1 (sleep last night; hall residents' weeknight sleep; height of Lion Rock; Sha Tin flat rents; MTR versus bus arrival; Hang Seng Index closing value).
   - Parameter/statistic sorting activity restored in 1.2.3 (mean height of all 4,000 first-years; mean height of 120 surveyed; proportion of all Hong Kong voters; 58% of 400 polled; SD of commute times for every CUHK student).
   - Guided-practice population examples restored in 1.2.3, including Hong Kong residents aged 65+ and flu vaccination.
   - One-answer-versus-many chart and 30-day steps chart named in place.

6. **Uncertainties**
   - The packet required “verbatim output” for recomputation of five-sample commute means, but the packet also explicitly forbids inventing the five individual sample means. Therefore only the reported population mean and reported range (41.83–47.93) were used.
   - The packet requests recomputation from synthetic datasets whose raw values are not included in the packet. Consequently, only calculations directly supported by supplied numbers (notably the z-score correction) were fully recomputed. The reported commute CI (39.2–48.6) was retained exactly as instructed and not reverse-engineered from invented data.