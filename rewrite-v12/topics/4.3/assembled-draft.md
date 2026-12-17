<section class="lesson" data-topic="4.3">
  <h2>4.3 Transformations</h2>

  <div class="fs15-deck">Companion slides for Topic 4.3 (Transformations): <a href="slides/topics/W04/T4_3/main.pdf">slides (PDF)</a> · <a href="slides/topics/W04/T4_3/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/FQkQg8IpvnU" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Week 4 began by learning to see a comparison. Topic 4.1 put groups side by side; Topic 4.2 put two numerical variables in one picture, and met relationships that curve away from a straight line, and distributions with a long tail trailing off to one side. This topic takes the next step: when the picture itself is the problem — when most of the data are squashed into one corner and the differences that matter cannot be seen — reshape the variable so the picture can be seen at all, and then carry the result back to the units the reader recognises.</p>

  <p><strong>Study time: about 155 minutes.</strong></p>

  <p>The topic moves in three steps. First, the transformations themselves — log, square root and reciprocal — and the ladder that orders them by strength. Then the judgement: when a transformation is justified, and when the original scale is already the right one. Finally, the return journey: carrying a result worked out on a transformed scale back into ordinary units, so that it can be reported and acted on.</p>

<h3>4.3.1 Log, Square-Root and Reciprocal Transformations</h3>

  <h4>When the Pattern Is Hidden by the Scale</h4>

  <p>Topic 4.2 ended with relationships that bent away from a straight line and distributions that stretched into a long right tail. Sometimes the problem is not the data themselves but the scale on which we are looking at them. If most observations are compressed into one corner of a graph, important differences among typical cases can become almost invisible.</p>

  <p>A <strong>transformation</strong> applies the same mathematical rule to every value in a dataset. Nothing is selected by hand and nothing is treated differently. The ordering of the observations is preserved, but the spacing between them changes. That change in spacing is often enough to reveal a pattern that was hidden on the original scale.</p>

  <div class="callout definition">
    <p><strong>Ladder of powers</strong></p>
    <p>x² → x → √x → log(x) → −1/√x → −1/x</p>
    <p>As you move down the ladder, a long right tail is pulled in more strongly. The goal is usually to choose the mildest transformation that makes the structure visible rather than automatically choosing the strongest one.</p>
  </div>

  <p>The square-root transformation is often useful for count data. Logarithms are common for money, sizes and rates because proportional comparisons such as “twice as much” or “half as much” are often more meaningful than absolute differences. The reciprocal family is stronger still, but should be used carefully.</p>

  <div class="callout warning">
    <p><strong>Logarithms require positive values.</strong> Neither log<sub>10</sub>(0) nor ln(0) exists. If a dataset contains zeros and you choose a transformation such as log(x + 1), report that decision explicitly because the interpretation changes.</p>
  </div>

  <h4>Worked Example: 500 Synthetic Household Incomes</h4>

  <p>Consider a synthetic dataset of 500 household incomes ranging from HK$3,100 to HK$212,000. On the original scale the distribution is strongly right-skewed, with skewness 2.07 (Excel <code>=SKEW()</code>). Most households are packed into the lower-income region, while a relatively small number of high-income households stretch the scale far to the right.</p>

  <p>The accompanying figure compares three views of the same dataset:</p>

  <ul>
    <li>Original scale (HK$)</li>
    <li>Square-root scale</li>
    <li>Base-10 logarithmic scale</li>
  </ul>

  <p>On the original scale, differences among typical households are difficult to see. The square-root transformation spreads the bulk of the distribution slightly. The log<sub>10</sub> transformation spreads it much more effectively, reducing skewness from about 2.1 to approximately −0.10.</p>

  <div class="callout note">
    <p><strong>Interactive note:</strong> the course interactive uses a different synthetic draw (seed 8). Its reported skewness is 2.31, with arithmetic mean HK$35.4k, median HK$28.2k and geometric mean HK$27.9k. These are not the same dataset as the worked example and should not be treated as matching values.</p>
  </div>

  <div class="callout analogy">
    <p><strong>Picture it.</strong> A log scale behaves like a map drawn so that moving one step east always multiplies the distance from the start, letting places enormously far apart share one page.</p>
    <p><strong>Where the picture breaks:</strong> readers expect equal spacing to mean equal differences. A log axis must therefore be labelled clearly. Without that information, equal visual gaps may be mistaken for equal numerical changes when they actually represent equal ratios.</p>
  </div>

  <h4>Why Logarithms Work</h4>

  <p>A logarithm answers the question: “Which power produces this number?” Statistics commonly uses both base-10 logarithms and natural logarithms.</p>

  <div class="fsaeq">
  \[
  10^3 = 1000
  \Longleftrightarrow
  \log_{10}(1000)=3
  \]
  </div>

  <div class="fsaeq">
  \[
  e^x=\exp(x)
  \Longleftrightarrow
  \ln(\exp(x))=x
  \]
  </div>

  <p>Here, e ≈ 2.718282. The functions ln and exp undo each other in exactly the same way that powers and logarithms undo each other.</p>

  <p>This compression effect is easy to see numerically. Values from 1,000 to 1,000,000 span a factor of one thousand on the original scale, yet become only 3 to 6 on a base-10 log scale:</p>

  <ul>
    <li>log<sub>10</sub>(1,000) = 3</li>
    <li>log<sub>10</sub>(1,000,000) = 6</li>
  </ul>

  <p>The next subtopic examines when such a transformation is justified. For now, focus on the basic mechanism: multiplication becomes addition, and extreme ranges become easier to display and analyse.</p>

  <h4>Where You Meet It</h4>

  <p>Logarithms are already part of everyday measurement. Take earthquake magnitudes: they are measured on a logarithmic scale, so moving from magnitude 6 to magnitude 7 does not add a fixed amount of energy — it multiplies it. That is why one step on the Richter scale can dominate the headlines. Sound works the same way. On the decibel scale, raising the level by 10 dB multiplies the intensity tenfold, so a sound 20 dB louder carries a hundred times the intensity — even though 10 and 20 look like small, close numbers. Bacterial counts tell the same story: a colony's size can span many orders of magnitude in one experiment, so counts are reported as log<sub>10</sub> CFU, and a tenfold growth shows up as a single step of 1.</p>

  <h4>Creating Transformed Variables</h4>

  <p>Transformations are not only for skewed distributions. Sometimes a transformed variable represents the quantity we actually want to study.</p>

  <p>Consider the textbook questionnaire item:</p>

  <p><em>“Dinosaurs are awesome”</em>, rated from 1 (strongly disagree) to 7 (strongly agree).</p>

  <p>If 4 represents a neutral position, we can centre the scale by subtracting 4 from every response.</p>

  <div class="fsaeq">
  \[
  \texttt{likert.centred}
  =
  \texttt{likert.raw}-4
  \]
  </div>

  <p>The transformed scale now runs from −3 to +3, placing neutrality at zero and putting disagreement and agreement on opposite sides of the same reference point.</p>

  <pre class="r-code">likert.centred <- likert.raw - 4</pre>

  <div class="callout note">
    <p><strong>Excel equivalent:</strong> <code>=B2-4</code>, filled down the column.</p>
  </div>

  <p>If interest lies in the strength of an opinion rather than its direction, a second transformation can be created:</p>

  <div class="fsaeq">
  \[
  \texttt{opinion.strength}
  =
  |\texttt{x}-4|
  \]
  </div>

  <p>The same idea scales well. If twenty questionnaire items require identical recoding, write the rule once and apply it consistently to all twenty variables rather than editing each column manually.</p>

  <h4>Recompute It Yourself</h4>

  <p>The following summary statistics come from an Australian textbook dataset of AFL winning margins (n = 176). This is a textbook example, not Hong Kong data.</p>

  <pre>        n      mean    median        sd
176.00000  35.31818  30.50000  26.12237
  25%   75%
13.00 50.25</pre>

  <p>Equivalent calculations can be produced in Python and Excel:</p>

  <ul>
    <li>Python: use sample standard deviation (<code>ddof=1</code>).</li>
    <li>Excel: <code>=AVERAGE()</code>, <code>=MEDIAN()</code>, <code>=STDEV.S()</code>, <code>=QUARTILE.INC()</code>.</li>
  </ul>

  <p>Because quartile definitions differ across software, always state which convention is being used.</p>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>
    <ol>
      <li>Create a vector containing Likert responses from 1 to 7.</li>
      <li>Compute <code>likert.centred <- likert.raw - 4</code>.</li>
      <li>Confirm that the minimum is −3 and the maximum is +3.</li>
      <li>Create <code>opinion.strength <- abs(likert.raw - 4)</code>.</li>
      <li>Explain in one sentence the difference between direction of opinion and strength of opinion.</li>
    </ol>
  </div>

  <h4>Working Safely with Transformations</h4>

  <p>When using Copilot or any other AI assistant to draft code, preserve the original variable and create new variables with clear names such as <code>log10_income</code> and <code>sqrt_income</code>.</p>

  <p>Before running any generated code, check the following:</p>

  <ul>
    <li>Are zero and negative values counted before a logarithm is applied?</li>
    <li>Does the code report how many such values exist?</li>
    <li>Has the code silently dropped observations?</li>
    <li>Has the code silently added 1 or made another adjustment without reporting it?</li>
  </ul>

  <p>Verification means comparing the output with an independent calculation rather than accepting the code because it ran successfully.</p>

  <h4>Practice</h4>

  <div class="practice">
    <p><strong>Basic 1.</strong> In R and Python, what is the difference between <code>==</code> and <code>=</code>?</p>

    <p><strong>Basic 2.</strong> Why should logical conditions joined by AND, OR and NOT be read aloud before use?</p>

    <p><strong>Core.</strong> Why can text sorting appear unusual when capital letters and lower-case letters are mixed?</p>

    <p><strong>Try 1.</strong> What is log<sub>10</sub>(1,000,000)?</p>

    <div class="answers">
      <p><strong>Basic 1:</strong> <code>==</code> tests equality; <code>=</code> assigns a value (except in Excel formulas).</p>
      <p><strong>Basic 2:</strong> A misplaced logical operator can select the wrong rows without producing an error.</p>
      <p><strong>Core:</strong> Computers compare character codes; capital letters usually sort before lower-case letters.</p>
      <p><strong>Try 1:</strong> 6.</p>
    </div>
  </div>

  <h4>Quick Check and Looking Ahead</h4>

  <div class="practice">
    <p><strong>Q1.</strong> Which transformation pulls in a long right tail most strongly?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Reciprocal (−1/x).</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Summary</strong></p>
    <ul>
      <li>A transformation applies the same rule to every value.</li>
      <li>Transformations preserve ordering but change spacing.</li>
      <li>Square-root transformations are often useful for counts.</li>
      <li>Logarithms are especially useful for money, sizes and rates.</li>
      <li>Log transformations require positive values and must be reported clearly.</li>
      <li>A result on a transformed scale is only part of the story; later in this topic you will return to the original scale and interpret what the transformed result means in practical terms, and the idea returns again in 10.5.4, where log transformations and their interpretation are revisited.</li>
    </ul>
  </div>

  <p><strong>Go deeper (optional).</strong> The Python route for this subtopic follows Think Stats — optional, not counted in core hours.</p>

  <p>In the next subtopic, the question changes from “How do transformations work?” to “When is a transformation justified?” After reshaping the variable, we can start deciding whether the reshaping is actually helping us answer the question.</p>

<h3>4.3.2 When and Why to Transform</h3>

  <h4>Choosing a Transformation for a Reason</h4>

  <p>You now know several ways to reshape a variable. The harder skill is deciding whether any transformation is justified in the first place. A transformation is not a decoration and it is not a ritual step in an analysis. It should solve a problem that you can point to in the data.</p>

  <p>Good reasons include:</p>

  <ul>
    <li>A strong right tail is hiding the bulk of the observations.</li>
    <li>The spread grows as the values become larger, producing the fan shape introduced in Topic 4.2.</li>
    <li>Ratios are more meaningful than differences.</li>
    <li>The values span several orders of magnitude.</li>
  </ul>

  <div class="callout note">
    <p><strong>Not every variable needs a transformation.</strong> If the original units are already easy to understand, the distribution is not causing problems, and the intended audience thinks naturally in those units, leaving the variable unchanged is often the better choice.</p>
  </div>

  <p>Meaningful zeros deserve particular care. A day with zero rainfall is information. It is not a nuisance value that should disappear simply because a logarithm cannot be taken directly.</p>

  <p>Think of a transformation as a pair of glasses. You wear them because they help you see something more clearly. You do not wear them simply because glasses exist.</p>

  <div class="callout analogy">
    <p><strong>Where the analogy breaks:</strong> glasses change how the scene appears, not the underlying reality. A transformation does the same. Distances, averages and patterns may look different after transformation, so any important conclusion must eventually be expressed again in the original units before anyone makes a decision.</p>
  </div>

  <h4>Worked Example: Rent and Flat Size</h4>

  <p>Suppose a synthetic dataset records monthly rent (HK$) against flat size (sq ft). On the raw scale, larger flats show much more variation in rent than smaller flats. The scatterplot opens outward as size increases, creating the fan shape discussed in Topic 4.2.</p>

  <p>When rent is viewed on a log scale, the fan closes and the spread becomes much more even across the range of flat sizes. The purpose of the transformation is not to make the graph look nicer. The purpose is to create a scale on which the variation is more stable and easier to model fairly.</p>

  <div class="callout note">
    <p><strong>Interactive task:</strong> switch between rent and log10(rent). Ask whether the vertical spread still increases from left to right, and check the residual fan plot alongside the scatterplot. If the fan largely disappears, the transformation has solved a specific problem rather than applying mathematics for its own sake. The latest draw used seed 41 (the course default); the same seed gives the same result after a reload.</p>
  </div>

  <h4>Situations Where Transformations Help</h4>

  <h5>Housing</h5>

  <p>Housing data often become more variable as prices or rents increase. A logarithmic scale can make the spread more even and prepare the data for later regression modelling.</p>

  <h5>Epidemic Growth</h5>

  <p>Imagine daily case counts that double every three days:</p>

  <div class="fsaeq">
  \[
  50 \times 2^k
  \]
  </div>

  <p>This sequence produces values such as 50, 100, 200 and 400. On a logarithmic axis, each doubling adds the same vertical step. Exponential growth therefore appears as a straight line rather than an accelerating curve.</p>

  <div class="fsaeq">
  \[
  50 \rightarrow 100 \rightarrow 200 \rightarrow 400
  \]
  </div>

  <p>If the line begins to bend, that is evidence that the doubling pattern itself is changing.</p>

  <h5>When No Transformation Is Needed</h5>

  <p>Adult heights are already approximately symmetric and are naturally interpreted in centimetres. There is no hidden structure that requires a new scale, so the original measurement remains the best choice.</p>

  <h4>Hong Kong Example: Daily Rainfall, 2016–2025</h4>

  <p>The file <code>hk_hko_daily_rainfall_HKO_2016_2025.csv</code> contains official daily rainfall totals recorded at the Hong Kong Observatory between 2016 and 2025. The extract covers 3,653 complete days.</p>

  <p>This dataset is useful because rainfall spans a very wide range. Many days record little or no rain, while a small number of days record extremely large totals. That range creates exactly the kind of scale problem that transformations are designed to address.</p>

  <p>The 18 Hong Kong district populations would not serve the same purpose. Their values span less than one order of magnitude, so they cannot demonstrate the effect of a logarithmic scale nearly as clearly as rainfall can.</p>

  <div class="callout warning">
    <p>Dry days create zeros. If a logarithmic transformation is required, a method such as log(x + 1) may be used, but that choice must be reported explicitly because it changes the interpretation.</p>
  </div>

  <h4>A Textbook Illustration: Population Across Orders of Magnitude</h4>

  <p>A separate textbook illustration uses the populations of 3,142 US counties. This example is not Hong Kong data and is included only because it demonstrates a genuine orders-of-magnitude effect.</p>

  <p>After applying a base-10 logarithm, axis labels become powers of ten. The histograms of county populations tell the same story before and after the transformation: a long right tail on the original scale is pulled into a roughly symmetric shape on the log<sub>10</sub> scale.</p>

  <div class="fsaeq">
  \[
  10^4 = 10{,}000
  \]
  </div>

  <div class="fsaeq">
  \[
  10^5 = 100{,}000
  \]
  </div>

  <p>Values that appeared extremely uneven on the original scale become much more balanced after transformation. The same idea can reveal associations in scatterplots that are difficult to see on a highly skewed axis.</p>

  <h4>Transforming Versus Banding</h4>

  <p>Transformations preserve information because every observation remains distinct. Banding does the opposite.</p>

  <p>Consider the ages:</p>

  <p>60, 58, 24, 26, 34, 42, 31, 30, 33, 2, 9</p>

  <p>These can be grouped into:</p>

  <ul>
    <li>Young: 0–20</li>
    <li>Adult: 21–40</li>
    <li>Older: 41–60</li>
  </ul>

  <p>A nested IF statement can perform the classification — three opening brackets need three closing ones — but information is lost immediately. A 21-year-old and a 40-year-old become identical once both are labelled “adult”.</p>

  <div class="callout warning">
    <p>Banding should have a defensible purpose. Without one, it reduces precision, weakens later analyses and can create categories that mean very little for the actual question being asked.</p>
  </div>

  <h4>Recomputing Key Ideas in R</h4>

  <pre class="r-code">cases <- c(50, 100, 200, 400)
log10(cases)

c(10^4, 10^5)

log10(c(0, 1, 10, 100) + 1)</pre>

  <pre class="r-output">[1] 1.69897 2.00000 2.30103 2.60206
[1] 1e+04 1e+05
[1] 0.000000 0.301030 1.041393 2.004321</pre>

  <p><strong>Python counterpart</strong></p>

  <pre><code>import numpy as np
np.log10([50,100,200,400])
10**4, 10**5
np.log10(np.array([0,1,10,100])+1)</code></pre>

  <p><strong>Excel counterpart</strong></p>

  <ul>
    <li><code>=LOG10(A1)</code></li>
    <li><code>=10^4</code></li>
    <li><code>=LOG10(A1+1)</code></li>
  </ul>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>
    <ol>
      <li>Create the sequence 50, 100, 200, 400.</li>
      <li>Compute the base-10 logarithm of each value.</li>
      <li>Verify that equal doublings produce approximately equal steps on the log scale.</li>
      <li>Evaluate log10(x + 1) for x = 0, 1, 10 and 100.</li>
      <li>Explain why the +1 changes the interpretation and therefore must be reported.</li>
    </ol>
  </div>

  <h4>Using AI Responsibly</h4>

  <p>If Copilot suggests a transformation, ask it to justify the choice. A valid answer should point to a visible feature such as skewness, fanning spread or an orders-of-magnitude range. “Because transformations are commonly used” is not sufficient.</p>

  <p>Always verify that:</p>

  <ul>
    <li>Meaningful zeros have been handled intentionally.</li>
    <li>No observations were dropped without explanation.</li>
    <li>The transformed variable is stored separately from the original variable.</li>
    <li>The reason for the transformation can be stated in plain language.</li>
  </ul>

  <div class="practice">
    <p><strong>Transform or leave as is?</strong></p>

    <ol>
      <li>Household income, strongly right-skewed</li>
      <li>Adult heights, roughly symmetric</li>
      <li>Epidemic counts over time</li>
      <li>Exam marks out of 100 with mild left skew</li>
      <li>Company revenues ranging from HK$1 million to HK$10 billion</li>
    </ol>

    <div class="answers">
      <ol>
        <li>Transform (log)</li>
        <li>Leave as is</li>
        <li>Transform (log)</li>
        <li>Usually leave as is</li>
        <li>Transform (log)</li>
      </ol>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Daily case counts rise from 50 to 100 to 200 to 400. Why would a log axis help?</p>

    <div class="answers">
      <p>Because equal multiplicative growth becomes equal vertical steps, making exponential growth easier to recognise and compare.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check</strong></p>
    <p>Q1. A good reason to log-transform is…</p>

    <div class="answers">
      <p><strong>Answer:</strong> Spread growing with the level.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Summary</strong></p>
    <ul>
      <li>Transform only for a reason you can name.</li>
      <li>Common reasons include strong skewness, fanning spread, multiplicative relationships and orders-of-magnitude ranges.</li>
      <li>Do not transform simply because software makes it easy.</li>
      <li>Keep meaningful zeros in view.</li>
      <li>Avoid unnecessary banding because it discards information.</li>
      <li>The next step is learning how to carry conclusions back into the original units so that readers can interpret them correctly. The idea returns in 10.5.2, on unequal variance, and in 10.5.4, on log transformations and their interpretation.</li>
    </ul>
  </div>

<h3>4.3.3 Interpreting on the Original Scale</h3>

  <h4>Finishing the Journey Back to the Units People Understand</h4>

  <p>A transformation can reveal a pattern, stabilise spread or make a model behave more fairly. None of that changes the audience's problem: people make decisions in HK$, millimetres, cases and percentages, not in logarithms. A result is therefore unfinished until it has been translated back to the original scale.</p>

  <p>When a variable has been analysed on a log scale, every important result should be expressed again in the units the reader recognises. This includes centres, differences and intervals.</p>

  <div class="callout definition">
    <p><strong>Key idea.</strong> The back-transformed mean of logarithms is the <strong>geometric mean</strong>. It represents a multiplicative centre and is often close to the median in a right-skewed distribution.</p>
  </div>

  <p>Differences on a log scale become <strong>ratios</strong> on the original scale. A statement such as “0.30 higher on the log scale” is usually not what the reader needs to hear. The useful question is: “How much larger is it in the original units?”</p>

  <h4>Worked Example: Typical Household Income</h4>

  <p>Throughout this topic we have used synthetic household incomes. To keep the topic internally consistent, we adopt a mean log<sub>10</sub> income of <strong>4.45</strong>. This matches the topic's interactive examples and is used throughout the interpretation stage.</p>

  <p>The geometric mean is obtained by back-transforming the mean of the logarithms.</p>

  <div class="fsaeq">
  \[
  10^{4.45} \approx 28,184
  \]
  </div>

  <p>The result is approximately HK$28,184. This is the geometric mean income, not the ordinary arithmetic mean income.</p>

  <p>The accompanying chart contrasts two different quantities, on an axis marked 3.2k, 10k, 31.6k and 100k:</p>

  <ul>
    <li>the mean of the logarithms (back-transformed to the original scale), and</li>
    <li>the logarithm of the ordinary arithmetic mean.</li>
  </ul>

  <p>They are not the same quantity and should not be reported as if they were interchangeable.</p>

  <div class="callout analogy">
    <p><strong>Picture it.</strong> Working on a log scale is like travelling in a foreign currency. Calculations may be easier while you are there, but the final bill must be converted back into HK$ before anyone can decide whether it is affordable.</p>

    <p><strong>Where the picture breaks.</strong> Currency exchange is not perfectly symmetric, and neither is back-transformation. A symmetric interval on the log scale becomes an asymmetric interval on the original scale. That asymmetry is meaningful information, not a mistake to be corrected.</p>
  </div>

  <h4>Turning Log Differences into Useful Statements</h4>

  <p>Suppose two groups differ by 0.30 on a base-10 logarithmic scale.</p>

  <div class="fsaeq">
  \[
  10^{0.30} \approx 2
  \]
  </div>

  <p>The correct interpretation is therefore “about twice as high”, not “0.30 higher”. The original scale expresses the practical meaning.</p>

  <p>Natural logarithms have a similarly useful interpretation. Small differences on the natural-log scale correspond approximately to percentage differences.</p>

  <div class="fsaeq">
  \[
  e^{0.05}-1 \approx 0.051
  \]
  </div>

  <p>A natural-log difference of 0.05 therefore corresponds to an increase of about 5.1%. In everyday work, many analysts would describe this as “about 5%”.</p>

  <div class="callout note">
    <p>The same idea appears later when regression models use a logged response. Learning the interpretation now makes those later models much easier to read.</p>
  </div>

  <h4>Back-Transforming Intervals</h4>

  <p>Intervals must be converted endpoint by endpoint. Never back-transform the centre and then attach a symmetric plus-or-minus value.</p>

  <p>For a log<sub>10</sub>-scale interval of 4.45 ± 0.05:</p>

  <div class="fsaeq">
  \[
  10^{4.40} \approx 25,119
  \]
  </div>

  <div class="fsaeq">
  \[
  10^{4.45} \approx 28,184
  \]
  </div>

  <div class="fsaeq">
  \[
  10^{4.50} \approx 31,623
  \]
  </div>

  <p>The back-transformed result is:</p>

  <ul>
    <li>Geometric mean: HK$28,184</li>
    <li>Interval: HK$25,119 to HK$31,623</li>
  </ul>

  <p>Notice that the interval is not symmetric. The lower endpoint lies HK$3,065 below the centre, while the upper endpoint lies HK$3,439 above it. The unequal distances are a natural consequence of the transformation.</p>

  <h4>Where You Meet This in Practice</h4>

  <h5>Finance</h5>

  <p>Investment growth compounds multiplicatively. For that reason, long-run growth is usually summarised using geometric means rather than arithmetic averages of returns.</p>

  <p>A simple example is a loss of 50% followed by a gain of 100%. The investment returns to its starting value even though the arithmetic average return appears positive. Multiplicative processes require multiplicative summaries.</p>

  <h5>Environmental Monitoring</h5>

  <p>Pollutant concentrations often show strong right skew with occasional extreme episodes. Geometric means provide a more representative description of a typical level than arithmetic means dominated by a small number of unusually high observations.</p>

  <h4>Recomputing the Back-Transformation</h4>

  <pre class="r-code">10^4.40
10^4.45
10^4.50

10^0.30

exp(0.05) - 1</pre>

  <pre class="r-output">[1] 25118.86
[1] 28183.83
[1] 31622.78
[1] 1.995262
[1] 0.0512711</pre>

  <p><strong>Python counterpart</strong></p>

  <pre><code>import numpy as np
10**4.40
10**4.45
10**4.50

10**0.30

np.exp(0.05)-1</code></pre>

  <p><strong>Excel counterpart</strong></p>

  <ul>
    <li><code>=10^4.40</code></li>
    <li><code>=10^4.45</code></li>
    <li><code>=10^4.50</code></li>
    <li><code>=10^0.30</code></li>
    <li><code>=EXP(0.05)-1</code></li>
  </ul>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>
    <ol>
      <li>Compute 10^4.40, 10^4.45 and 10^4.50.</li>
      <li>Write the resulting interval in HK$.</li>
      <li>Calculate 10^0.30 and explain it as a ratio.</li>
      <li>Calculate exp(0.05)-1 and express the result as a percentage.</li>
      <li>Write one sentence suitable for a non-specialist reader describing the typical income and interval.</li>
    </ol>
  </div>

  <h4>Checking AI-Generated Interpretations</h4>

  <p>If Copilot or another AI tool produces a back-transformed interpretation, verify every number independently.</p>

  <ul>
    <li>Does 10^4.45 really give about HK$28,184?</li>
    <li>Were both interval endpoints converted separately?</li>
    <li>Is the result described as a geometric mean rather than an ordinary mean?</li>
    <li>Has a log difference been translated into a ratio or percentage?</li>
  </ul>

  <p>A fluent explanation is not evidence that the arithmetic is correct. Recompute the values yourself.</p>

  <div class="callout warning">
    <p><strong>Common mistakes</strong></p>
    <ul>
      <li>Quoting a mean log income of 4.45 to readers who cannot be expected to undo the logarithm in their heads.</li>
      <li>Calling the back-transformed result “the mean income” when it is specifically the geometric mean.</li>
      <li>Forcing a symmetric interval onto a quantity whose back-transformed interval is naturally asymmetric.</li>
    </ul>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> The natural-log difference between two groups is 0.10. What percentage difference does this represent?</p>

    <div class="answers">
      <p>Using the exact calculation:</p>
      <p>e<sup>0.10</sup> − 1 ≈ 0.105 = 10.5%</p>
      <p>Using the small-difference rule, it may be described as approximately 10%.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check</strong></p>
    <p>Back-transforming the mean of logarithms gives:</p>

    <div class="answers">
      <p><strong>Answer:</strong> The geometric mean.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Summary</strong></p>

    <ul>
      <li>Back-transform results before reporting them.</li>
      <li>The mean of logarithms back-transforms to the geometric mean.</li>
      <li>Log-scale differences become ratios or percentages on the original scale.</li>
      <li>Intervals must be converted endpoint by endpoint.</li>
      <li>Asymmetric intervals after back-transformation are expected and informative.</li>
    </ul>

    <p>Topic 4.3 began by reshaping variables so that patterns could be seen more clearly. With interpretation now returned to the original units, the next question is different: if several honest pictures are available, which one should be chosen? Topic 4.4 turns from transforming the data to choosing the chart. The idea returns in 10.5.4, on log transformations and their interpretation, and in 13.4.1, on intervals and ranges in plain language.</p>
  </div>

</section>

## Change notes (topic 4.3, assembled 2026-12-15)

Assembled by Muse from the three audited subtopic revisions (4.3.1, 4.3.2,
4.3.3 — each PASS after 1 Muse-patched revision). One topic-level lead-in was
written fresh for the assembly; subtopic headings were demoted one level
(H2→H3, H3→H4, H4→H5) into a single `<section data-topic="4.3">`, matching
the 4.1 topic format. No subtopic body text was altered in assembly except
the "Quick Check" capitalisation standardisation (4.3.1).

1. **US / non-Hong Kong contexts and their handling**
   - 3,142 US counties illustration (4.3.2): kept, explicitly labelled as a
     separate US textbook illustration; HKO daily rainfall 2016–2025 is the
     primary Hong Kong example for orders of magnitude.
   - AFL winning margins (4.3.1, n = 176): kept, explicitly labelled as an
     Australian textbook dataset, not Hong Kong data.
   - 'Dinosaurs are awesome' Likert item (4.3.1): kept, labelled as a
     textbook example.
   - Household incomes, rent/flat sizes, rainfall, district populations:
     Hong Kong contexts throughout.

2. **Equation boxes fixed**
   - All equation boxes now hold real mathematics only (log/exp inverse pair;
     doubling sequence 50 × 2^k; back-transformation arithmetic). Definitions,
     interpretations and warnings are in prose or labelled callouts.

3. **R code / workbench**
   - 4.3.1: kept the source's Likert-centring code and AFL summary; added a
     WebR workbench task.
   - 4.3.2 and 4.3.3: the frozen source had no R code — added R code with
     verbatim outputs (recomputed in audit), Python/Excel counterparts and a
     WebR workbench task each. No rainfall series or rent data invented; all
     code works from the summaries the source gives.

4. **Readings**
   - Kept, credits-only, never in the body: OIS §2.1 (transformations);
     BMJ Statistics Notes 'Transformations, means, and confidence intervals'
     (Bland & Altman 1996). No readings deleted for this topic.

5. **Frozen-source inconsistencies resolved (not carried forward)**
   - Mean of log₁₀ income: the worked example said 4.4656 (≈ HK$29,215) but
     the interactives use 4.45 → HK$28,184. Adopted **4.45** throughout
     (recomputed: 10^4.45 = 28,183.83; 10^4.4656 = 29,214.60, 4.71% above the
     27.9k figure). The 4.4656 value is flagged for the slide side, not kept
     as a website value.
   - Skewness 2.07 (worked example) vs 2.31 (interactive): different
     synthetic draws of the 500 incomes — labelled as separate draws, never
     presented as one dataset. The interactive's geometric mean 27.9k belongs
     to its own draw (seed 8); the topic's worked-example value is 4.45 →
     HK$28,184.

6. **Examples / figures / widgets kept**
   - All nine keep-list examples and all seven figures/widgets are present
     (see assembly-audit.md for the item-by-item check): 500 incomes and its
     interactive; Richter / decibels / log₁₀ CFU; Likert centring and opinion
     strength; AFL summary; rent fan; epidemic doubling; adult heights; HKO
     rainfall; age banding; US-county illustration; interval interactive;
     typical-income chart; transform-or-leave sorting; all practice items,
     Try 1s and Quick Checks; all three analogies with their
     "where the picture breaks".

7. **Anything uncertain**
   - Hidden widget internals, hint/answer contents and interactive logic were
     not visible in the rendered source and were not reconstructed; answer
     slots are left for assembly from the widget definitions.
   - Skewness values (2.07 / −0.10 / 2.31) are preserved from the source;
     they cannot be independently recomputed because no dataset or seed for
     the worked-example draw is in the source.
   - AFL R code itself was not visible in the rendered source; only its
     reported output was preserved.
   - Study time (planning information, not lesson-body chrome): 4.3.1 26 min,
     4.3.2 17 min, 4.3.3 24 min — total 67 min. Session plan 45 min
     (5 preview, 25 lessons/examples/visuals, 10 Try-it and Ask-AI,
     5 quick checks/reflection).

8. **CSV recovery (2026-12-16, Muse-only fix pass)**
   - The AFL summary was presented as the `r-output` of the Likert-centring
     code (`likert.centred <- likert.raw - 4`), which it is not: the code is
     a bare assignment that prints nothing, and the summary is the frozen
     source's reported R 4.3.3 output for a different dataset (verified:
     n = 176, mean 35.31818, median 30.5, SD 26.12237). Reclassified the
     summary block from `r-output` to a plain `<pre>` stated summary; the
     prose already frames it as summary statistics from the AFL dataset.
     The Likert line itself needs the vector the workbench task has the
     student create first, so it is not self-contained by design; the code
     pattern was verified separately with a test vector (1–7 → centred
     −3 to +3, as the workbench claims).
