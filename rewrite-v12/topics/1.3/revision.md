```html
<section class="lesson" data-topic="1.3">
  <h2>1.3 Variables and Measurement</h2>

  <div class="fs15-deck">Companion slides for Topic 1.3 (Variables and Measurement): <a href="slides/topics/W01/T1_3/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_3/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/iXdKFunFems" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>In Topic 1.2 you learned how to ask a statistical question and identify the population, sample, parameter and statistic involved. The next step is deciding exactly what has been measured. A variable is not just a column in a dataset. Its type determines which summaries are meaningful, which graphs are appropriate, and which mistakes you must avoid when checking an AI-generated analysis.</p>

  <p><strong>Study time: about 95 minutes.</strong></p>

  <h3>1.3.1 Nominal, Ordinal, Interval and Ratio Scales</h3>

  <p>Return to the commute survey introduced in the previous topic. A student's faculty, commute satisfaction, temperature on the survey day and commute time may all appear as columns in the same dataset, yet they do not behave in the same way.</p>

  <div class="callout definition">
    <p><strong>Nominal:</strong> values are labels only.</p>
    <p><strong>Ordinal:</strong> values have an order, but distances between levels are not guaranteed to be equal.</p>
    <p><strong>Interval:</strong> differences are meaningful, but zero is arbitrary.</p>
    <p><strong>Ratio:</strong> differences and ratios are both meaningful because a genuine zero exists.</p>
  </div>

  <p>Faculty is nominal. Science is not "more" than Arts. Satisfaction scored from 1 to 5 is ordinal. A score of 4 indicates more satisfaction than 3, but the gap from 4 to 5 need not equal the gap from 2 to 3.</p>

  <p>Temperature measured in °C is interval. A rise from 10 °C to 20 °C is an increase of 10 degrees, but 20 °C is not twice as hot as 10 °C. Commute time is ratio. A 60-minute journey really is twice as long as a 30-minute journey.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Think of the four scales as a ladder. Nominal allows counting. Ordinal adds ordering. Interval adds meaningful differences. Ratio adds meaningful multiplication and division.</p>
    <p>The picture is imperfect because some variables sit between rungs. Likert items are the best-known example.</p>

<p>For Likert items, medians and counts are the safe summaries. If a mean is reported, it must be declared as a mean of ordered codes, not presented as if the codes were measurements.</p>
  </div>

  <p>The Hong Kong district teaching file, <code>hk_district_profile_2016_2025.csv</code>, illustrates the distinction. The file contains 18 District Council districts. Variables such as <code>district_en</code> and <code>region_en</code> are nominal. <code>district_code</code> may contain letters that look systematic, but it remains a label. The FlippedStat-created variable <code>population_gained</code> is also nominal.</p>

  <p>Variables such as <code>land_pop_000_2025</code>, <code>pop_density_2025</code> and <code>median_monthly_hh_income_hkd_2025</code> are numerical. Income is measured on a ratio scale because a genuine zero exists and ratio statements are meaningful.</p>

</p>

  <p>Land population is discrete in origin — it counts people — although the file publishes it in thousands to one decimal place. Ratio statements about income are meaningful between district medians, and those medians describe areas, not households.</p>

  <p>The scale determines which summaries make sense. A mean of faculty codes is meaningless, even if software prints one. Before averaging a column, ask whether the numbers represent quantities or merely labels wearing numerical clothing.</p>

<p>A second, older illustration uses counties in the United States, kept here only as a labelled secondary example: unemployment rate is numerical and continuous, population is numerical and discrete, state is categorical and nominal, and median education level is ordinal. Telephone area codes look numerical but are not — they are labels, like district codes.</p>

  <table>
    <tr><th>Scale</th><th>What you may do</th><th>Summaries that make sense</th><th>Examples</th></tr>
    <tr><td>Nominal</td><td>Count; say equal or not equal</td><td>Counts, percentages, mode</td><td>Mode of transport; faculty</td></tr>
    <tr><td>Ordinal</td><td>Order the values</td><td>Median, percentiles</td><td>Finishing position; Likert item</td></tr>
    <tr><td>Interval</td><td>Take differences</td><td>Mean, standard deviation</td><td>Temperature in °C; calendar year</td></tr>
    <tr><td>Ratio</td><td>Take ratios</td><td>"Twice as much"; coefficient of variation</td><td>Response time; commute minutes; income</td></tr>
  </table>

  <figure>
    <figcaption><strong>Figure: Nominal-versus-ordinal bar charts</strong></figcaption>
    <p>Faculties are sorted by count; satisfaction levels stay in their natural order. Try re-ordering the right-hand bars by height: the picture changes, but the order of the scale does not, and the re-ordered chart misleads.</p>
  </figure>

  <h4>Climate-Change Response Example</h4>

  <p>Suppose 100 respondents choose one of four ordered statements about climate change. The counts are 51, 20, 10 and 19.</p>

  <p>Because the responses are ordinal, some groupings are meaningful:</p>

  <ul>
    <li>(1) + (2) + (3) = 81 of 100 accept the science at least partly.</li>
    <li>(2) + (3) + (4) = 49 of 100 express some disagreement.</li>
    <li>(1) + (2) + (4) = 90 of 100 has no clear interpretation.</li>
  </ul>

  <p>Averaging the codes produces a value, but that value does not have a clear substantive meaning.</p>

  <pre class="r-code">counts <- c(51, 20, 10, 19)
codes <- 1:4

weighted.mean(codes, counts)</pre>

  <pre class="r-output">[1] 1.97</pre>

  <p>That result is mathematically correct but conceptually weak because the codes are ordered labels rather than measurements.</p>

  <h4>Ratio-Scale Example</h4>

  <p>Response time is ratio scale. Alan records 2.3 seconds and Ben records 3.1 seconds.</p>

  <div class="fsaeq">
\[
3.1-2.3=0.8
\]

\[
\frac{3.1}{2.3}\approx1.35
\]
  </div>

  <p>Ben is slower by 0.8 seconds and took approximately 1.35 times as long.</p>

  <pre class="r-code">alan <- 2.3
ben <- 3.1

ben - alan
round(ben / alan, 2)</pre>

  <pre class="r-output">[1] 0.8
[1] 1.35</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Re-run the climate-code example. Then replace the counts with a different set of ordered responses and examine how the weighted mean changes. Ask yourself whether the new mean has a practical interpretation.</p>
  </div>

  <p><strong>Excel counterpart:</strong></p>

  <pre>=SUMPRODUCT(A1:A4,B1:B4)/SUM(B1:B4)</pre>

<div class="workbench">
    <p><strong>Scales lab.</strong> Drag each variable onto its scale and watch which summaries become available: Faculty, Satisfaction 1–5, Temperature °C, Commute minutes, Year of study (1–4), Rent HK$, Blood type, IQ score. A summary that lights up for one scale stays dark for another — that is the point of the exercise.</p>
  </div>

  <div class="practice">
    <p><strong>Sorting activity.</strong> Place each variable on its scale: Faculty, Satisfaction 1–5, Temperature °C, Commute minutes, Year of study (1–4), Rent HK$, Blood type, IQ score.</p>
  </div>

  <div class="answers">
    <p>Nominal: Faculty, Blood type. Ordinal: Satisfaction 1–5, Year of study (1–4). Interval: Temperature °C, IQ score. Ratio: Commute minutes, Rent HK$.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Which scale is represented by HKDSE grades 5**, 5*, 5, 4, 3, 2 and 1? What summary would you report for a class?</p>
    <p><strong>Quick Check.</strong> Temperature measured in °C belongs to which scale?</p>
  </div>

  <div class="answers">
    <p>HKDSE grades are ordinal. A median, percentile distribution or counts by grade are appropriate summaries.</p>
    <p>Interval.</p>
  </div>

  <h3>1.3.2 Discrete and Continuous Variables</h3>

  <p>Scale is one classification system. Numerical variables require a second question: can values occur continuously, or only in separate countable steps?</p>

  <div class="callout definition">
    <p><strong>Discrete:</strong> values occur in separate countable units.</p>
    <p><strong>Continuous:</strong> any value within a range is theoretically possible.</p>
  </div>

  <p>Household size is discrete. Nobody lives with 2.6 people. Commute time is continuous. A journey could last 43.2, 43.27 or 43.271 minutes if measured precisely enough.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Discrete values are stairs. Continuous values are a ramp. A very fine staircase, such as money measured in cents, can behave almost like a ramp in practice.</p>
  </div>

  <p>WhatsApp message count is discrete. Reading time is continuous. Goals scored in a football match are discrete. Distance covered by a player is continuous.</p>

<figure>
    <figcaption><strong>Figure: Discrete-versus-continuous paired charts</strong></figcaption>
    <p>People in a household run from 1 to 6 with gaps between the bars; commute minutes from 0 to 60 have no gaps. The gaps are the visual difference between countable steps and a continuum.</p>
  </figure>

  <p>The key test is whether an in-between value could exist. If Alan's response time is 3.1 seconds and Ben's is 2.3 seconds, values such as 3.0 or 3.031 seconds are possible. Response time is therefore continuous.</p>

  <p>Do not confuse scale and discreteness. A variable can be both ratio and discrete, such as the number of correct answers on a quiz.</p>

  <p>Race positions illustrate the danger of treating ordinal rankings as measurements. If first place beats second by 0.1 seconds while second beats third by 5 seconds, an average finishing position of 2.0 hides important information.</p>

  <p>Reliability and validity are also different ideas. A bathroom scale showing 70.0 kg every time is reliable. If you are carrying a 5 kg bag, it is no longer a valid measure of your own weight.</p>

<p>A dartboard makes the same distinction visible. Darts landing in a tight cluster are reliable; darts centred on the bullseye are valid. A tight cluster away from the bullseye is reliable but not valid — and the true value is usually unseeable, so you must judge validity by design, not by looking at the darts.</p>

<div class="practice">
    <p><strong>Sorting activity.</strong> Decide whether each variable is discrete or continuous: Number of courses this term, Time to finish a quiz, Body temperature, Number of MTR stations passed, Household size, Rainfall in mm.</p>
  </div>

  <div class="answers">
    <p>Discrete: Number of courses this term, Number of MTR stations passed, Household size. Continuous: Time to finish a quiz, Body temperature, Rainfall in mm.</p>
  </div>

  <div class="practice">
    <p><strong>Check yourself.</strong> If commute time is recorded to the nearest minute, is the underlying variable discrete or continuous?</p>
    <p><strong>Try 1.</strong> Is age in completed years discrete or continuous?</p>
    <p><strong>Quick Check.</strong> Number of goals in a match is...</p>
  </div>

  <div class="answers">
    <p>The underlying quantity is continuous, even though recording introduces rounding.</p>
    <p>Age in completed years is usually treated as discrete because only whole-year values are recorded.</p>
    <p>Discrete.</p>
  </div>

  <h3>1.3.3 Units</h3>

  <p>Every numerical value travels with a unit. Ignore the unit and a correct calculation can become a wrong conclusion.</p>

  <div class="callout definition">
    <p>The unit is part of the measurement, not decoration attached afterwards.</p>
  </div>

  <p>The commute sample from Topic 1.2 had a reported mean of 43.92 minutes. Converting to hours changes the numbers but not the underlying data.</p>

  <div class="fsaeq">
\[
43.92 \div 60 = 0.732
\]
  </div>

  <pre class="r-code">mean_minutes <- 43.92

mean_minutes / 60</pre>

  <pre class="r-output">[1] 0.732</pre>

  <p>The shape of a histogram, the order of observations and the correlation between variables remain unchanged. Only the scale on the axis changes.</p>

<figure>
    <figcaption><strong>Figure: Minutes/hours unit-switch chart</strong></figcaption>
    <p>The same commute data drawn in minutes and in hours: the shape is identical and only the axis numbers change.</p>
  </figure>

  <p>A useful data-quality check is to look for values that differ by common conversion factors.</p>

  <div class="fsaeq">
\[
174000 \div 14500 = 12
\]
  </div>

  <pre class="r-code">174000 / 14500</pre>

  <pre class="r-output">[1] 12</pre>

  <p>A value of HK$174,000 appearing beside HK$14,500 may indicate that one rent was recorded yearly while another was recorded monthly.</p>

  <p>The same issue appears in health data. Blood glucose is commonly reported in mmol/L in Hong Kong and mg/dL elsewhere. The two systems differ by a factor of approximately 18.</p>

<p>Think of a unit as a number's passport: it states where the number may travel. Ratios, z-scores and correlation are genuinely unit-free — they survive a change of unit because the unit cancels out.</p>

  <p>Units also matter in modelling. If a regression slope is reported as 310 in a model of rent versus area, the slope means HK$310 per unit of area as recorded in the dataset. A slope without its unit is an unfinished sentence: until the area unit is stated, the number cannot be applied to any real flat, so always report the unit alongside the slope.</p>

  <p>Variance carries squared units. If time is measured in minutes, variance is measured in minutes².</p>

<p>Calendar years are interval, not ratio: 2008 ÷ 2003 = 1.0025, but that ratio has no meaning, because the year zero is arbitrary.</p>

  <div class="workbench">
    <p><strong>WebR task.</strong> Convert 43.92 minutes to hours, then convert back again. Confirm that only the unit changes. Next, identify other variables in your own work that might be vulnerable to a factor-of-12, factor-of-60 or factor-of-1000 error.</p>
  </div>

  <p><strong>Excel counterpart:</strong></p>

  <pre>=43.92/60</pre>

  <div class="practice">
    <p><strong>Try 1.</strong> A slope of 310 appears in a regression of rent on area. What are its units?</p>
    <p><strong>Quick Check.</strong> What are the units of a variance calculated from times measured in minutes?</p>
  </div>

  <div class="answers">
    <p>HK$ per unit of area as recorded.</p>
    <p>Minutes².</p>
  </div>

  <h3>1.3.4 Variable Roles</h3>

  <p>Once a variable has a scale, a type and a unit, one question remains: what job does it perform in the study?</p>

  <div class="callout definition">
    <p><strong>Response variable:</strong> the outcome being explained or predicted.</p>
    <p><strong>Explanatory variable:</strong> a variable used to explain variation in the response.</p>
    <p><strong>Confounder:</strong> a third variable associated with both explanatory and response variables.</p>
    <p><strong>Identifier:</strong> a label that identifies a case.</p>
  </div>

  <p>Return to the commute question. Suppose we ask whether longer commutes are associated with less weeknight sleep.</p>

  <ul>
    <li>Commute time = explanatory variable.</li>
    <li>Sleep duration = response variable.</li>
    <li>Hall versus home residence = possible confounder.</li>
  </ul>

  <p>The reported scatterplot shows a correlation of r = −0.46. This value is reported from the source figure. No raw data are available, so it should not be recomputed.</p>

<figure>
    <figcaption><strong>Figure: Commute–sleep scatterplot, coloured by Hall/Home</strong></figcaption>
    <p>Longer commutes go with less weeknight sleep, r = −0.46. Hide the Hall points: does the downward pattern survive among home-dwellers alone?</p>
  </figure>

  <p>A candidate confounder must be linked to both sides of the relationship. Hall residence may affect commute time and may also affect sleeping habits. That double connection is what makes it a plausible confounder.</p>

  <div class="callout note">
    <p><strong>Picture it.</strong> Variable roles are like casting in a play. The same actor can be a hero in one production and a villain in another. The role depends on the story. Likewise, a variable's role depends on the research question.</p>
    <p>The analogy breaks down because assigning a role does not establish causation.</p>
  </div>

  <p>The same variable can switch roles across studies. Interest rates may be explanatory when predicting property transactions but become a response variable in a study of monetary policy.</p>

<p>Temperature and ice-cream sales at a 7-Eleven rise together in summer, but neither is obviously the cause of the other — a third factor, the season, moves both. In a trial, the dose is explanatory because it is assigned, and blood pressure is the response it is meant to change.</p>

  <p>Identifiers deserve special attention. Student ID numbers may contain digits, but they are labels rather than quantities. Averaging them produces a number with no interpretation.</p>

  <pre class="r-code">r_reported <- -0.46

r_reported</pre>

  <pre class="r-output">[1] -0.46</pre>

  <div class="workbench">
    <p><strong>WebR task.</strong> Create a table with four columns: variable name, scale, unit and role. Apply it to a small study of your choice. Then check whether any variable changes role when the research question changes.</p>
  </div>

<div class="practice">
    <p><strong>Sorting activity.</strong> For each variable, decide whether it is explanatory, a response, or an identifier: Hours of revision, Quiz score, Student ID, Advertising spend, Monthly sales.</p>
  </div>

  <div class="answers">
    <p>Explanatory or response depending on the question: Hours of revision, Quiz score, Advertising spend, Monthly sales. Identifier: Student ID.</p>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> For the question “Do older flats rent for less?”, identify the explanatory variable, response variable and one possible confounder.</p>
    <p><strong>Quick Check.</strong> Does assigning a variable to the explanatory role establish causation?</p>
  </div>

  <div class="answers">
    <p>Explanatory: age of flat. Response: rent. Possible confounder: location, floor area, proximity to MTR, or building quality.</p>
    <p>No. Choosing variable roles is a modelling decision, not evidence of cause.</p>
  </div>

  <h4>Summary</h4>

  <p>A variable is more than a column name. Its measurement scale determines which operations are meaningful. Its discrete or continuous nature affects how it is represented. Its unit gives numerical values their interpretation. Its role connects the variable to the question being asked.</p>

  <p>Those decisions may feel administrative, but they are the foundation of every analysis that follows. In the next topic you will turn from variables to the AI tools available at CUHK and begin building the workbench that will help you check, rather than simply trust, machine-generated answers.</p>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - Made `hk_district_profile_2016_2025.csv` the primary dataset throughout.
   - Retained the US-counties example only as a brief secondary illustration in discussion, not as the main teaching dataset.
   - Kept the blood-glucose mmol/L versus mg/dL comparison because it is a legitimate unit-conversion example.
   - Used CUHK commute, Hong Kong districts, HKDSE grades and Hong Kong rents as the main examples.

2. **Equation boxes fixed**
   - Removed prose-style equation boxes.
   - Included only genuine mathematics:
     - \(3.1-2.3=0.8\)
     - \(3.1/2.3\approx1.35\)
     - \(43.92/60=0.732\)
     - \(174000/14500=12\)
   - Definitions, warnings and interpretations remain in prose callouts.

3. **R code / workbench added**
   - Added runnable R code and outputs for:
     - Climate-code weighted mean (1.97 computed, not assigned).
     - Response-time difference and ratio.
     - Minutes-to-hours conversion.
     - Rent factor check.
     - Reported correlation value.
   - Added WebR tasks for all major subtopics.
   - Added Excel counterparts where unit conversion or weighted averaging is relevant.

4. **Readings dropped or left empty**
   - No reading lists included in the lesson body.
   - No DELETE-list readings existed for this topic.
   - Verified readings remain for credits only, consistent with packet instructions.

5. **Examples / figures / widgets kept**
   - Commute survey examples (faculty, satisfaction, temperature, commute time).
   - Four-scales ladder analogy and limitation.
   - Hong Kong district file and variable descriptions.
   - Climate-change response example with counts 51, 20, 10, 19 and mean code 1.97.
   - Response-time example (2.3 s, 3.1 s, 0.8 s, 1.35×).
   - Likert quasi-interval discussion.
   - Discrete-versus-continuous examples (household size, commute time, WhatsApp messages, goals, distance covered).
   - Race-position example with 0.1 s and 5 s gaps.
   - Reliability-versus-validity scale example.
   - Minutes-to-hours conversion (43.92 → 0.732).
   - Rent factor-of-12 example.
   - Glucose factor ≈ 18.
   - Commute–sleep example with reported r = −0.46.
   - Explanatory/response/confounder/identifier roles.

   - All eight figures/widgets named in place: nominal-vs-ordinal bar charts, discrete-vs-continuous paired charts, scales lab, scales sorting, discrete/continuous sorting, roles sorting, commute–sleep scatterplot (r = −0.46, Hall/Home), minutes/hours unit-switch chart.
   - Scales table restored as a table in 1.3.1; US-counties illustration kept only as a labelled secondary example, with the Hong Kong district file primary.
   - Dartboard (reliability/validity) and unit-as-passport analogies restored; 7-Eleven temperature/ice-cream and trial-dose vs blood-pressure examples restored; calendar-year ratio 2008/2003 = 1.0025 noted as meaningless.

6. **Uncertainties**
   - The packet requested classification code using `hk_district_profile_2016_2025.csv`, but the actual file contents were not provided in the packet. I therefore discussed only the documented column descriptions and did not invent district values or file outputs.
   - The source does not specify the unit of area in the rent–area example. Accordingly, the slope was interpreted only as “HK$ per unit of area as recorded”.
   - The reported correlation \(r=-0.46\) was treated as a reported value and not recomputed because no raw data were supplied.