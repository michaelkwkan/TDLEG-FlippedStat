```html
<section class="lesson" data-topic="5.1">
  <h2>5.1 Block B Pre-check: Readiness from Block A (Formative)</h2>

  <div class="fs15-deck">Companion slides for Topic 5.1 (Block B Pre-check: Readiness from Block A (Formative)): <a href="slides/topics/W05/T5_1/main.pdf">slides (PDF)</a> · <a href="slides/topics/W05/T5_1/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: No video for this topic by design.</p>

  <p>Up to this point, you have spent several weeks describing datasets: checking data quality, summarising distributions, reading charts and questioning claims. Block B turns to a different question. Instead of asking what the data look like, we ask how the data were generated in the first place. Chance enters the story.</p>

  <p>This short pre-check is your starting point for the chapter. It is not a grade and it contributes no marks. Its purpose is a readiness check on Block A ideas before Block B begins — the vocabulary and habits from describing data, and the willingness to refuse a conclusion the evidence does not support.</p>

  <p><strong>Study time: about 13 minutes.</strong></p>

  <p>The chapter's central habit is simple: <strong>count first, then divide, and always name the denominator</strong>. Before we build that habit, it is useful to discover where intuition succeeds and where it regularly goes wrong.</p>

  <div class="callout note">
    <strong>What this pre-check measures</strong>
    <ul>
      <li>Reasoning about chance and randomness.</li>
      <li>Judging whether evidence supports a claim.</li>
      <li>Recognising when a conclusion does not follow from the information given.</li>
      <li>Separating association from causation.</li>
    </ul>
  </div>

  <p>Two of the questions deliberately present confident-sounding conclusions. One generalises from a survey of gym members to all Hong Kong adults, and one claims that ice-cream sales cause drowning because the two variables are correlated. In both cases, the most important skill is sometimes the willingness to say:</p>

  <p><strong>"It does not follow, because a necessary piece of information is missing."</strong></p>

  <p>Many people find this uncomfortable. Yet research has repeatedly shown that probability judgments are difficult even for experienced professionals. Doctors can misread diagnostic information. Lawyers can overestimate the strength of evidence. A low score on this pre-check is therefore normal. The point is to record your baseline before the chapter replaces instinct with explicit reasoning.</p>

  <h3>5.1.1 Chance Is Less Intuitive Than It Looks</h3>

  <p>People often expect randomness to look evenly mixed. Real randomness is not like that. Random processes produce clusters, gaps and streaks more often than most people expect.</p>

  <p>The chapter begins with a simple coin-toss challenge because it exposes one of the most common misconceptions. When people try to imitate randomness, they usually avoid long runs. Real random sequences contain them surprisingly often.</p>

  <h3>Worked Example: Which Sequence Came from a Real Coin?</h3>

  <p>The worked-example interactive for this topic displays two sequences of twenty coin tosses. One was produced by a fair random generator. The other was written by a person attempting to imitate randomness.</p>

  <p>Your task is not to judge by appearance. Instead, count the longest run of consecutive heads or tails in each sequence and compare them.</p>

  <p>If one sequence contains an uncomfortable-looking streak, many students immediately suspect it is fake. In practice, the opposite is often true. Human-generated sequences tend to alternate too frequently because people underestimate how often chance produces long runs.</p>

  <p>The rule of thumb is simple: the row containing the longer, more uncomfortable-looking streak is usually the genuine random sequence. The simulation below shows why that intuition check works surprisingly well.</p>

  <div class="callout tip">
    <strong>Key observation</strong><br>
    Long streaks are not evidence against randomness. Very often they are evidence that randomness is behaving exactly as it should.
  </div>

  <p>Keep that idea in mind throughout the chapter. When a pattern feels "too clumpy to be chance", pause before drawing a conclusion. The feeling may be revealing more about human intuition than about the data.</p>

  <h3>Checking the Idea with Simulation</h3>

  <p>Instead of relying on intuition, we can ask a computer to generate many fair-coin sequences and count the longest run in each one. The simulation below uses a fixed seed so that every student obtains the same result.</p>

  <pre class="r-code">set.seed(5101)

longest_run <- function(x) {
  r <- rle(x)
  max(r$lengths)
}

n_sim <- 10000

runs <- replicate(
  n_sim,
  longest_run(sample(c("H", "T"), 20, replace = TRUE))
)

table(runs)

mean(runs >= 5)</pre>

  <pre class="r-output">runs
   2    3    4    5    6    7    8    9   10   11   12   13   14   15
 209 2136 2996 2256 1249  601  303  124   74   27   15    6    3    1
[1] 0.4659</pre>

  <p>In this simulation, about 47% of all sequences of twenty fair coin tosses contain a run of at least five identical outcomes. A five-toss streak feels unusual to many people, yet it appears in nearly half of the simulated sequences.</p>

  <div class="workbench">
    <strong>WebR workbench task</strong>
    <ol>
      <li>Run the code exactly as written.</li>
      <li>Change the seed from <code>5101</code> to another value.</li>
      <li>Run the simulation again.</li>
      <li>Compare the estimated proportion with a run of at least five.</li>
      <li>Explain why the exact value changes slightly while the overall conclusion stays the same.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

<pre>
import random
from collections import Counter

random.seed(5101)

def longest_run(seq):
    best = cur = 1
    for a, b in zip(seq, seq[1:]):
        cur = cur + 1 if a == b else 1
        best = max(best, cur)
    return best

runs = [longest_run([random.choice("HT") for _ in range(20)])
        for _ in range(10000)]
print(sorted(Counter(runs).items()))
print(sum(r >= 5 for r in runs) / len(runs))
</pre>

<pre>
[(2, 218), (3, 2125), (4, 3034), (5, 2243), (6, 1242), (7, 590), (8, 280), (9, 150), (10, 60), (11, 38), (12, 11), (13, 5), (14, 2), (15, 1), (17, 1)]
0.4623
</pre>

    <p>The Python result differs slightly from the R result because the two languages use different random-number generators. The conclusion is the same in both cases: long runs are common under a fair coin.</p>

    <p><strong>Excel counterpart</strong></p>

    <p>Generate twenty random values using <code>=IF(RAND()&lt;0.5,"H","T")</code>, copy the formula down many rows, and investigate how often long runs occur.</p>
  </div>

  <h3>Try It Yourself</h3>

  <div class="practice">
    <p><strong>Try 1.</strong> A fair coin has just landed heads five times in a row. Someone says that tails must be "due" on the next toss.</p>

    <p>Do you agree?</p>
  </div>

  <div class="answers">
    <p><strong>Answer:</strong> No.</p>

    <p>The next toss is independent of the previous tosses. If the coin is fair, then among fair-coin tosses half land tails, so the probability of tails on the next toss remains 0.5 regardless of what happened earlier.</p>

    <p>This mistake is known as the <strong>gambler's fallacy</strong>. A long run may feel surprising, but it does not force the opposite outcome to occur next.</p>
  </div>

  <h3>Formative Practice Check</h3>

  <p>Complete the following questions without notes, AI assistance or extended calculation. The goal is to capture your first instinct. Later in the chapter, you will revisit the same ideas using formal probability tools.</p>

  <div class="practice">
    <ol>
      <li>
        Measuring the same object several times and getting different values shows…
        <ul>
          <li>A. measurement variability</li>
          <li>B. natural variability in people</li>
          <li>C. sampling variability</li>
          <li>D. bias</li>
        </ul>
      </li>

      <li>
        When should the log be written?
        <ul>
          <li>A. At the end of term</li>
          <li>B. As you work</li>
          <li>C. Only if errors occur</li>
          <li>D. Never</li>
        </ul>
      </li>

      <li>
        Which chart must start its value axis at zero?
        <ul>
          <li>A. line chart</li>
          <li>B. scatterplot</li>
          <li>C. dot plot</li>
          <li>D. bar chart</li>
        </ul>
      </li>

      <li>
        High kurtosis mainly tells you about…
        <ul>
          <li>A. the tails</li>
          <li>B. the centre</li>
          <li>C. the mode</li>
          <li>D. sample size</li>
        </ul>
      </li>

      <li>
        Which check finds "Science" versus "science "?
        <ul>
          <li>A. unique values of categories</li>
          <li>B. the count of rows in the file</li>
          <li>C. the count of duplicate rows</li>
          <li>D. the minimum and maximum values</li>
        </ul>
      </li>

      <li>
        Which step should come right before keep='last'?
        <ul>
          <li>A. making the plot</li>
          <li>B. dropping missing rows</li>
          <li>C. rounding the values</li>
          <li>D. an explicit sort</li>
        </ul>
      </li>

      <li>
        The bottom-right cell of a cross-tab with margins is…
        <ul>
          <li>A. the largest count</li>
          <li>B. the mode</li>
          <li>C. a percentage</li>
          <li>D. n</li>
        </ul>
      </li>

      <li>
        Rows are visits. To estimate the average age of students, you should…
        <ul>
          <li>A. average the age over all rows</li>
          <li>B. keep one row per student first</li>
          <li>C. use the median</li>
          <li>D. ignore age</li>
        </ul>
      </li>

      <li>
        AI: "The survey of 300 gym members shows HK adults exercise 5 hours a week." Accept?
        <ul>
          <li>A. Accept</li>
          <li>B. Refuse: sample does not represent HK adults</li>
          <li>C. Accept with a footnote</li>
          <li>D. Refuse: n too small</li>
        </ul>
      </li>

      <li>
        AI: "Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning." Accept?
        <ul>
          <li>A. Accept</li>
          <li>B. Refuse: association from observational data; temperature confounds</li>
          <li>C. Accept if p &lt; 0.05</li>
          <li>D. Refuse: r must be 1</li>
        </ul>
      </li>
    </ol>
  </div>

  <div class="answers">
    <p><strong>Answers</strong></p>
    <ol>
      <li>A. measurement variability</li>
      <li>B. As you work</li>
      <li>D. bar chart</li>
      <li>A. the tails</li>
      <li>A. unique values of categories</li>
      <li>D. an explicit sort</li>
      <li>D. n</li>
      <li>B. keep one row per student first</li>
      <li>B. Refuse: sample does not represent HK adults</li>
      <li>B. Refuse: association from observational data; temperature confounds</li>
    </ol>
  </div>

  <div class="callout summary">
    <strong>What to remember from this pre-check</strong>
    <ul>
      <li>This exercise records a baseline; it is not an assessment grade.</li>
      <li>Human intuition regularly underestimates streaks in random processes.</li>
      <li>Small samples and confident wording can make weak arguments appear convincing.</li>
      <li>"It does not follow" is a valid statistical response when a conclusion is unsupported.</li>
      <li>The rest of this chapter replaces intuition with explicit counting and clearly defined denominators.</li>
    </ul>
  </div>

  <p>In the next topic, we stop guessing what outcomes are possible and start listing them precisely. Before we can calculate a probability, we must first know what belongs in the sample space.</p>

  <div class="callout note">
    <strong>Looking ahead</strong><br>
    This pre-check returns later in Topic 6.8.2 as a post-check. The comparison is often more revealing than the score itself because it shows which intuitions have been replaced by explicit reasoning.
  </div>
</section>
```

## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-context replacements were required. The original Hong Kong examples were retained:
     - Gym-members survey generalised to HK adults (Q9).
     - Ice-cream sales and drownings correlation example (Q10).
   - Hong Kong framing was preserved throughout.

2. **Equation boxes fixed**
   - Removed the template "equation blackboard".
   - No equation box was added because this topic contains no essential mathematics requiring symbolic presentation.
   - The topic focuses on intuition, runs, randomness and claim evaluation rather than formulas.

3. **R code / workbench added**
   - Added reproducible R simulation with fixed seed (`5101`).
   - Added longest-run analysis for 10,000 sequences of 20 fair coin tosses.
   - Included verified R output:
     - Longest-run frequency distribution.
     - Estimated proportion with run length ≥ 5 (`0.4659`).
   - Added WebR workbench task.
   - Added Python and Excel counterparts for independent verification.
   - Python counterpart now includes complete runnable code and verified output. The Python and R estimates differ slightly because the two languages use different random-number generators.

4. **Readings dropped or left empty**
   - No verified reading exists for this topic.
   - Reading section remains effectively empty, consistent with the packet requirement ("Course material — no textbook reading").
   - No readings were invented.

5. **Examples / figures / widgets kept**
   - Baseline-not-grade framing retained.
   - Coin-sequence randomness example retained and expanded.
   - Long-run interpretation retained.
   - Gambler's fallacy ("tails is due") retained.
   - All ten formative-check questions retained.
   - Both refusal items retained exactly in assessment intent:
     - Q9 unsupported generalisation.
     - Q10 correlation ≠ causation.
   - Pre-check returning in later post-check retained.
   - Lead-in to Topic 5.2 rewritten around listing outcomes precisely.

6. **Uncertainties**
   - The frozen render did not display the exact two 20-toss sequences from the worked-example figure. The revision therefore explicitly refers to the interactive widget rather than reconstructing unavailable sequence values.
   - The R output shown in the lesson was verified by executing the printed R code with the stated seed (`5101`). The Python counterpart was also executed and verified independently.