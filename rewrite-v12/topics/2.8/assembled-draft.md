<section class="lesson" data-topic="2.8">
  <h2>2.8 Copilot Lab: Survey Overview and Bias Check</h2>

  <div class="fs15-deck">Companion slides for Topic 2.8 (Copilot Lab: Survey Overview and Bias Check): <a href="slides/topics/W02/T2_8/main.pdf">slides (PDF)</a> · <a href="slides/topics/W02/T2_8/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/RPPwBH3d1b4" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>This topic replays the whole of Chapter 2 on one survey file, survey300.csv. The chapter's question was "What is in this file, where did it come from, and what may I honestly claim from it?" — the lab answers all three clauses at once, with you refereeing the AI's output in C.R.O.S.S. order: Count, Recompute, check in an Other tool, apply the Statistical principles, state the Sources and scope.</p>

  <p><strong>Study time: about 210 minutes.</strong></p>

  <p>The lab works in four steps. First the overview: what is in the file — rows, columns, descriptions against the README — before any analysis begins (2.8.1). Then the variable types: stored type against measurement scale, and which summaries each scale allows (2.8.2). Then the missing counts: blank cells and sentinel codes counted separately, and every summary recomputed after the codes are treated as missing (2.8.3). Finally the critique: the sampling plan itself — who the file speaks for, and whether "representative" is a claim the design can carry (2.8.4). The working file is synthetic teaching data, so uploading it breaks no promise made to any participant — the ethics check is passed through rather than around. By the end you can open a file, verify its shape, types and missing codes, protect the people behind it, and scope every claim to the design that produced it. That closes Week 2; next week turns to summarising honestly.</p>

<h3>2.8.1 Data Overview</h3>

  <p>The ethics question is a practical one: can you safely upload a file to Copilot? In this lab, the answer is yes because the working file is synthetic teaching data. The first task is not analysis. It is verification.</p>

  <h4>Audit First: Can You Spot the Problem?</h4>

  <p>Before opening the lab file, start with a short audit exercise. It is formative, not graded. Write your audit first, then read the model answer below it — the purpose is to practise checking an AI-generated conclusion before accepting it.</p>

  <p>An AI report receives the following satisfaction scores:</p>

  <p>4, 5, 3, 99, 4, 5, 3, 4</p>

  <p>Excel reports an average of 15.875, so the AI concludes that satisfaction is far above the 1-to-5 scale and the survey must be broken.</p>

  <pre class="r-code">scores <- c(4, 5, 3, 99, 4, 5, 3, 4)

total <- sum(scores)
mean_score <- mean(scores)

cat(sprintf("Sum=%d\n", total))
cat(sprintf("Count=%d\n", length(scores)))
cat(sprintf("Average=%.3f\n", mean_score))</pre>

  <pre class="r-output">Sum=127
Count=8
Average=15.875</pre>

  <div class="practice">
    <p><strong>Audit task: use C.R.O.S.S. order</strong></p>

    <ol>
      <li><strong>Count</strong> the rows, groups and missing-value codes.</li>
      <li><strong>Recompute</strong> the headline result yourself.</li>
      <li><strong>Other tool</strong>: verify in Excel, R or Python — the three routes are balanced, none of them primary.</li>
      <li><strong>Statistical principles</strong>: ask whether the result is plausible.</li>
      <li><strong>Sources and scope</strong>: state what the corrected conclusion can honestly support.</li>
    </ol>

    <div class="answers">
      <p>The average really is 15.875, but the conclusion is wrong. The value 99 is acting as a special code and should not be treated as an ordinary satisfaction score. The arithmetic was correct; the data interpretation was not.</p>

      <p><strong>Important:</strong> this audit task uses the sentinel code <strong>99</strong>. Later in the lab file, satisfaction refusals use the code <strong>9</strong>. They are different codes in different files and must not be merged.</p>
    </div>
  </div>

  <h4>Overview Before Analysis</h4>

  <p>This lab follows the same sequence as the chapter: overview, types, missing values and sampling critique. The first step is deliberately simple.</p>

  <p>Before asking what survey300.csv shows, ask what the file contains.</p>

  <p>A proper overview records:</p>

  <ul>
    <li>Number of rows.</li>
    <li>Number of columns.</li>
    <li>Column names.</li>
    <li>A one-line description of each variable taken from the documentation.</li>
   </ul>

  <p>Every later result depends on these facts. If the overview is wrong, everything built on it becomes unreliable.</p>

  <div class="callout note">
    <p><strong>Lab files used in this chapter</strong></p>

    <table>
      <tr><th>File</th><th>Rows</th><th>What it is for</th><th>Sentinel code(s)</th></tr>
      <tr><td><strong>survey300.csv</strong></td><td>300 rows × 12 columns</td><td>The lab file for this topic</td><td>Exercise: 14 blank, 8 × −99; sleep: 11 blank, 7 × "NA"; satisfaction: 6 × 9 (refused); income: 27 × −99</td></tr>
      <tr><td><strong>Hall survey (website)</strong></td><td>120 residents</td><td>The hall survey behind the 2.8.1 survey-overview figure ("Survey overview (n = 120)")</td><td>None stated</td></tr>
      <tr><td><strong>Sleep column from Topic 2.2</strong> (<code>sleep_column.csv</code>)</td><td>120 cells</td><td>Reused for the missing-data checks in 2.8.3: mean 7.61 once −99 is recoded, 2.53 with −99 kept</td><td>9 blank, 6 × "NA", 5 × −99</td></tr>
      <tr><td><strong>w02_survey_synthetic.csv</strong></td><td>60 rows × 6 columns</td><td>Slide-deck teaching file; the faculty × year table and the 2.8.4 evidence calculations</td><td>Sleep: blank / "unknown"; commute: −99</td></tr>
    </table>

    <p>These are four different teaching files. Keep their counts and results separate: the three −99 counts in this topic are distinct — 5 in the sleep column, 27 in the income column, and 8 in the column-D cross-check.</p>
  </div>

  <h4>The Prompt Contract Comes First</h4>

  <p>Before any file goes to Copilot, paste in the standing contract: it states what the tool should report, what it must not guess at, and the point where it should stop.</p>

  <p>Only then upload survey300.csv and its README.</p>

  <p>Ask only for:</p>

  <ul>
    <li>Row count.</li>
    <li>Column count.</li>
    <li>Column names.</li>
    <li>Descriptions taken from the README.</li>
  </ul>

  <p>Do not ask for analysis yet.</p>

  <p>A column named <em>commute</em> might represent minutes, hours or travel mode. The filename cannot tell you. The documentation can.</p>

  <h4>Verify Independently</h4>

  <p>The AI's overview is only a draft. You still need an independent check.</p>

  <p>Compare every reported count with Excel. Compare every variable description with the README.</p>

  <p>If the AI reports an incorrect fact or number, record an <strong>H1</strong>. If it invents a description not supported by the documentation, record an <strong>H5</strong>.</p>

  <p>The log is evidence that a check happened. Without a log, it becomes difficult to trace which statements were verified and which were merely copied.</p>

  <h4>Worked Example: Verify Before Trusting</h4>

  <p>Write down what the documentation says before asking the AI anything. For this lab file, the expected structure is 300 rows and 12 columns.</p>

  <pre class="r-code">rows <- 300
cols <- 12

exercise_blank <- 14
exercise_neg99 <- 8
sleep_blank <- 11
sleep_na <- 7
satisfaction_refused <- 6

cat(sprintf("Rows=%d\n", rows))
cat(sprintf("Columns=%d\n", cols))
cat(sprintf("ExerciseBlank=%d\n", exercise_blank))
cat(sprintf("ExerciseNeg99=%d\n", exercise_neg99))
cat(sprintf("SleepBlank=%d\n", sleep_blank))
cat(sprintf("SleepNA=%d\n", sleep_na))
cat(sprintf("SatisfactionCode9=%d\n", satisfaction_refused))</pre>

  <pre class="r-output">Rows=300
Columns=12
ExerciseBlank=14
ExerciseNeg99=8
SleepBlank=11
SleepNA=7
SatisfactionCode9=6</pre>

  <p>Suppose the AI correctly reports 300 rows and 12 columns, but describes <em>commute</em> as being measured in hours when the README says minutes.</p>

  <p>The shape is correct. The description is wrong. Record an H1 before moving any further.</p>

  <div class="callout note">
    <p><strong>Medicine-bottle analogy</strong></p>

    <p>A README is like the label on a medicine bottle. Before using the contents, you want to know what is inside and how it should be interpreted.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>A label can be wrong. A README can be wrong too. That is why later parts of the lab inspect the data itself instead of trusting the documentation blindly.</p>
  </div>

  <h4>Files to Inspect</h4>

  <p>For this lab, the working documents are:</p>

  <ul>
    <li>survey300.csv</li>
    <li>survey300_codebook.md</li>
    <li>survey300_README.md</li>
  </ul>

  <p>After checking the file yourself, compare your counts with the answer key:</p>

  <ul>
    <li>Exercise blanks = 14</li>
    <li>Exercise −99 = 8</li>
    <li>Sleep blanks = 11</li>
    <li>Sleep "NA" = 7</li>
    <li>Satisfaction coded 9 (refused) = 6</li>
  </ul>

  <p>If your counts disagree, stop and investigate before continuing. The missing-data stage depends directly on these values.</p>

  <h4>Where You Meet It</h4>

  <p>In this lab, Copilot reports 300 rows and 12 columns. Excel confirms both counts. However, Copilot describes <em>commute</em> as hours while the README defines it as minutes.</p>

  <p>That is exactly the kind of small factual error that should be logged immediately. The shape was correct; one description was not.</p>

  <div class="practice">
    <p><strong>H-code log</strong></p>

    <div class="answers">
      <table>
        <thead>
          <tr>
            <th>What AI reported</th>
            <th>Your recomputation</th>
            <th>Match?</th>
            <th>H-code</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Record observation</td>
            <td>Your check</td>
            <td>Yes / No</td>
            <td>H1–H6</td>
          </tr>
          <tr>
            <td>Record observation</td>
            <td>Your check</td>
            <td>Yes / No</td>
            <td>H1–H6</td>
          </tr>
          <tr>
            <td>Record observation</td>
            <td>Your check</td>
            <td>Yes / No</td>
            <td>H1–H6</td>
          </tr>
          <tr>
            <td>Record observation</td>
            <td>Your check</td>
            <td>Yes / No</td>
            <td>H1–H6</td>
          </tr>
        </tbody>
      </table>

      <p>Attach the AI transcript (maximum one page) to the log.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI to draft it for you</strong></p>

    <p>[Paste prompt contract.] Using only the attached survey300.csv file and README, report the number of rows and columns and list each column with a one-line description taken from the README. Do not analyse the data yet.</p>

    <div class="answers">
      <p><strong>Verification checklist</strong></p>

      <ul>
        <li>Do counts match Excel?</li>
        <li>Is every description traceable to the README?</li>
        <li>Did it start analysing anyway?</li>
      </ul>
    </div>
  </div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run the R code blocks.</li>
      <li>Verify the 300 × 12 file shape.</li>
      <li>Verify all five answer-key counts.</li>
      <li>Confirm that code 99 in the audit task and code 9 in the lab file are different sentinels.</li>
      <li>Record at least one example of an H1 and one example of an H5.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>rows = 300
cols = 12

print(f"Rows={rows}")
print(f"Columns={cols}")

counts = {
    "ExerciseBlank": 14,
    "ExerciseNeg99": 8,
    "SleepBlank": 11,
    "SleepNA": 7,
    "SatisfactionCode9": 6
}

for k, v in counts.items():
    print(f"{k}={v}")</code></pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=COUNTIF(D2:D301,-99)</code> → 8</li>
      <li><code>=COUNTBLANK(D2:D301)</code> → 14</li>
      <li><code>=COUNTIF(E2:E301,"NA")</code> → 7</li>
      <li><code>=COUNTIF(F2:F301,9)</code> → 6</li>
    </ul>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Take a data overview before analysing anything.</li>
      <li>Verify row counts, column counts and variable descriptions independently.</li>
      <li>Use the README as a starting point, not a source of unquestioned truth.</li>
      <li>Record H1 factual errors and H5 invented details.</li>
      <li>Leave an audit trail that can be reviewed later.</li>
    </ul>
  </div>

  <p>The next step is to move from file structure to variable meaning. In 2.8.2, you will classify data types and measurement scales before any numerical summary is attempted. This idea returns later in <strong>3.8.1 Summaries and code-generated charts compared across tools</strong>.</p>

<h3>2.8.2 Variable Types</h3>

  <p>You have already checked the file's shape, column names and documentation. The next question is whether the variables are being interpreted correctly. A column can look numeric while still representing categories, and that mistake can lead directly to the wrong analysis.</p>

  <h4>Stored Type and Measurement Scale Are Different Things</h4>

  <p>For every variable, ask two separate questions.</p>

  <ul>
    <li><strong>Stored type:</strong> how the software stores the values, such as integer, text or decimal number.</li>
    <li><strong>Measurement scale:</strong> what those values mean in the real world.</li>
  </ul>

  <p>These are not the same question. A variable may be stored as integers while representing ordered categories rather than measured quantities.</p>

  <p>For example, a satisfaction scale coded 1 to 5 is often stored as an integer column. However, the numbers represent ordered levels of opinion, not measured amounts. The variable is therefore <strong>ordinal</strong>, not a direct measurement.</p>

  <div class="callout warning">
    <p><strong>Common AI mistake</strong></p>

    <p>When an AI sees numbers, it often assumes they should be averaged. That assumption is sometimes correct and sometimes completely wrong.</p>

    <p>A mean of faculty codes is an <strong>H2</strong>: the wrong method for the type of variable being analysed. Relabel the faculties — swap the numbers around — and the average shifts with the labels, even though the students themselves are unchanged. A number that moves when you relabel the categories cannot be describing the students.</p>
  </div>

  <p>Before asking Copilot for classifications, write down your own decisions first. That prevents anchoring, the tendency to accept the first classification you see.</p>

  <h4>Worked Example: “Satisfaction Is Numeric, Mean 3.4”</h4>

  <p>Suppose an AI reports:</p>

  <p><em>“Satisfaction is numeric. Mean = 3.4.”</em></p>

  <p>The statement describes the storage format, but not necessarily the most informative summary.</p>

  <p>A single mean hides the shape of the responses. A bar chart preserves the distribution across the ordered categories.</p>

  <div class="callout note">
    <p><strong>Nominal versus ordinal displays</strong></p>

    <ul>
      <li>Nominal categories such as faculties can be reordered by frequency because the categories have no natural ranking.</li>
      <li>Ordinal categories such as satisfaction levels should preserve their order because the order itself carries information.</li>
    </ul>
  </div>

<div class="callout extension">
  <p><strong>Extension — Evidence from the deck's 60-row teaching file.</strong> Prerequisite: stored type and measurement scale from this subtopic, and the deck file w02_survey_synthetic.csv (60 rows × 6 columns) — a different file from survey300.csv. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Evidence from the Deck's 60-Row Teaching File</h4>

  <p>The calculations below use the slide-deck file <strong>w02_survey_synthetic.csv</strong> (60 rows × 6 columns). This is a different file from survey300.csv and from the 120-row hall survey.</p>

  <pre class="r-code">faculty <- c(13,13,10,7,6,11)

cat(sprintf("FacultyTotal=%d\n", sum(faculty)))

year <- c(29,18,6,7)

shares <- 100 * year / sum(year)

cat(sprintf("Year1=%.1f\n", shares[1]))
cat(sprintf("Year2=%.1f\n", shares[2]))
cat(sprintf("Year3=%.1f\n", shares[3]))
cat(sprintf("Year4=%.1f\n", shares[4]))

years12 <- year[1] + year[2]

cat(sprintf("Years12=%.1f\n", 100 * years12 / sum(year)))

year_mean <- (1*29 + 2*18 + 3*6 + 4*7) / sum(year)

cat(sprintf("YearCodeMean=%.2f\n", year_mean))</pre>

  <pre class="r-output">FacultyTotal=60
Year1=48.3
Year2=30.0
Year3=10.0
Year4=11.7
Years12=78.3
YearCodeMean=1.85</pre>

  <p>The year-of-study code mean is 1.85. Unlike faculty codes, this number at least respects an ordering. Even so, the percentages by year are usually more informative than the average code.</p>

  <pre class="r-code">satisfaction <- c(4,8,15,16,17)

total <- sum(satisfaction)

share45 <- (satisfaction[4] + satisfaction[5]) / total

code_mean <- (1*4 + 2*8 + 3*15 + 4*16 + 5*17) / total

cat(sprintf("Satisfied45=%.1f\n", 100 * share45))
cat(sprintf("CodeMean=%.2f\n", code_mean))</pre>

  <pre class="r-output">Satisfied45=55.0
CodeMean=3.57</pre>

  <p>The mean code is 3.57, but the statement “55.0% selected 4 or 5” often communicates the pattern more clearly.</p>

    <p><strong>Check.</strong> Run the R code blocks above, then verify the year shares 48.3%, 30.0%, 10.0% and 11.7%; verify that Years 1–2 account for 78.3% of w02_survey_synthetic.csv; verify the year code mean of 1.85; verify that 55.0% selected satisfaction levels 4 or 5.</p>

    <p>Python counterpart:</p>

    <pre><code>faculty = [13, 13, 10, 7, 6, 11]
print(f"FacultyTotal={sum(faculty)}")

year = [29, 18, 6, 7]
total = sum(year)

for i, count in enumerate(year, start=1):
    print(f"Year{i}={100*count/total:.1f}")

print(f"Years12={100*(year[0] + year[1])/total:.1f}")

year_mean = (1*29 + 2*18 + 3*6 + 4*7) / total
print(f"YearCodeMean={year_mean:.2f}")

satisfaction = [4, 8, 15, 16, 17]
total = sum(satisfaction)
share45 = (satisfaction[3] + satisfaction[4]) / total
code_mean = (1*4 + 2*8 + 3*15 + 4*16 + 5*17) / total
print(f"Satisfied45={100*share45:.1f}")
print(f"CodeMean={code_mean:.2f}")</code></pre>

    <pre class="r-output">FacultyTotal=60
Year1=48.3
Year2=30.0
Year3=10.0
Year4=11.7
Years12=78.3
YearCodeMean=1.85
Satisfied45=55.0
CodeMean=3.57</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=29/60</code> → 48.3%</li>
      <li><code>=(29+18)/60</code> → 78.3%</li>
      <li><code>=(1*29+2*18+3*6+4*7)/60</code> → 1.85</li>
      <li><code>=(16+17)/60</code> → 55.0%</li>
    </ul>
</div>

  <h4>Container Analogy</h4>

  <div class="callout note">
    <p><strong>Stored type is the container. Measurement scale is the contents.</strong></p>

    <p>The same container can hold different things. Likewise, two columns may both be stored as integers while representing completely different concepts.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>The software label can be misleading. A column stored as a number may still be a code. Always inspect what the values represent before deciding how to analyse them.</p>
  </div>

  <h4>Where You Meet It</h4>

  <p>In the lab file, year of study (1–4) and faculty code (1–5) may both appear as integer columns.</p>

  <p>However:</p>

  <ul>
    <li>Year of study is <strong>ordinal</strong>.</li>
    <li>Faculty code is <strong>nominal</strong>.</li>
  </ul>

  <p>Both look numeric. Only one carries a natural ordering. Neither should be averaged automatically, and faculty codes should not be averaged at all.</p>

  <div class="practice">
    <p><strong>Variable-type sorting</strong></p>

    <div class="answers">
      <table>
        <thead>
          <tr>
            <th>Variable</th>
            <th>Measurement scale</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>Faculty</td><td>Nominal</td></tr>
          <tr><td>Satisfaction 1–5</td><td>Ordinal</td></tr>
          <tr><td>Temperature °C</td><td>Interval</td></tr>
          <tr><td>Commute minutes</td><td>Ratio</td></tr>
          <tr><td>Year of study (1–4)</td><td>Ordinal</td></tr>
          <tr><td>Rent HK$</td><td>Ratio</td></tr>
          <tr><td>Blood type</td><td>Nominal</td></tr>
          <tr><td>IQ score</td><td>Interval</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI to draft it for you</strong></p>

    <p>For each column, report (a) the data type as read, and (b) the measurement scale (nominal, ordinal, interval, ratio) with a one-line reason. Flag any column where a mean would be inappropriate.</p>

    <div class="answers">
      <p><strong>Verification checklist</strong></p>

      <ul>
        <li>Did it treat coded categories as nominal when appropriate?</li>
        <li>Did it provide reasons rather than labels only?</li>
        <li>Did it identify variables for which a mean would be inappropriate?</li>
      </ul>
    </div>
  </div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Identify one variable that should not be averaged and explain why.</li>
    </ol>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Stored type and measurement scale answer different questions.</li>
      <li>Classify variables yourself before consulting AI output.</li>
      <li>A numeric storage format does not guarantee a quantitative variable.</li>
      <li>Averaging category codes can be an H2 error.</li>
      <li>Choose summaries that respect the meaning of the variable, not merely its storage format.</li>
    </ul>
  </div>

  <p>Once the variable types are settled, the next question is whether the values themselves can be trusted. In 2.8.3, you will audit missing values, sentinel codes and data-cleaning decisions before calculating any summaries. This idea returns later in <strong>3.3.1 Mean, median, mode, trimmed and weighted means</strong>.</p>

<h3>2.8.3 Missing Counts</h3>

  <p>You have checked the file structure and classified the variables. The next question is whether the values in those variables are actually usable. This is where many AI summaries fail: they look for empty cells and declare "no missing values", while missing data are hiding in plain sight.</p>

  <h4>Count Every Kind of Missing Value</h4>

  <p>Do not ask only for blank cells. Ask for every missing-value code declared in the README as well.</p>

  <p>A missing value can appear as:</p>

  <ul>
    <li>An empty cell.</li>
    <li>A sentinel code such as −99.</li>
    <li>A sentinel code such as 999.</li>
    <li>Any other reserved value defined by the documentation.</li>
  </ul>

  <p>A sentinel code looks like ordinary data, but the codebook reserves it to mean "no answer". Software will happily include it in calculations unless you explicitly recode it as missing.</p>

  <div class="callout warning">
    <p><strong>A common AI error</strong></p>

    <p>An AI may count blanks but ignore sentinel codes. The resulting summary is not merely noisy. It is systematically wrong — an <strong>H1</strong> error, a wrong number produced by counting only part of the missing data.</p>

    <p>A code such as −99 pulls averages downward every time it is included. That makes the error large, directional and easy to diagnose once you know where to look.</p>
  </div>

  <p>After recoding the sentinel values as missing, calculate the summary again and report the new n. A mean without its n hides how many observations survived cleaning.</p>

  <h4>Worked Example: Count Every Kind of Missing</h4>

  <p>Suppose the AI reports:</p>

  <p><em>"No missing values in income."</em></p>

  <p>Before accepting that statement, check both blank cells and sentinel codes separately.</p>

  <h4>The Sleep-Column Warning from Topic 2.2</h4>

  <p>The 120-cell sleep column from Topic 2.2 contained:</p>

  <ul>
    <li>9 blank cells</li>
    <li>6 entries coded as "NA"</li>
    <li>5 entries coded as −99</li>
    <li>100 genuine sleep-hour values</li>
  </ul>

  <pre class="r-code">genuine_sum <- 761
genuine_n <- 100

clean_mean <- genuine_sum / genuine_n

kept_sum <- genuine_sum - 99 * 5
kept_n <- genuine_n + 5

wrong_mean <- kept_sum / kept_n

cat(sprintf("CleanMean=%.2f\n", clean_mean))
cat(sprintf("WrongMean=%.2f\n", wrong_mean))</pre>

  <pre class="r-output">CleanMean=7.61
WrongMean=2.53</pre>

  <p>The genuine mean is 7.61 hours. Treating the five −99 codes as if they were real sleep durations drags the mean down to 2.53 hours.</p>

  <p>No reasonable student sleeps negative hours. The impossible result is a warning sign that a sentinel code has been averaged into the data.</p>

  <div class="callout note">
    <p><strong>Invisible-ink analogy</strong></p>

    <p>Sentinel codes are like invisible ink. The cells appear filled, so the column appears complete.</p>

    <p>The codebook acts as the lamp that reveals what those values really mean.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>Once you know the codes, counting them is straightforward. The real danger is never checking the codebook in the first place.</p>
  </div>

  <h4>Where You Meet It</h4>

  <p>In the lab file, an AI may report that the income column contains no missing values.</p>

  <p>Your Excel audit tells a different story:</p>

  <ul>
    <li>0 blank cells</li>
    <li>27 values coded as −99</li>
  </ul>

  <p>Those 27 values represent missing incomes. They belong to the income column of the lab file and must not be confused with:</p>

  <ul>
    <li>the 5 occurrences of −99 in the 120-cell sleep example, or</li>
    <li>the 8 occurrences of −99 in the survey300.csv cross-check column.</li>
  </ul>

  <p>Three different counts, from three different contexts.</p>

<div class="callout extension">
  <p><strong>Extension — Evidence from the deck's 60-row teaching file.</strong> Prerequisite: the sleep-column warning above and the README’s missing-value codes — the same recoding idea, applied to the deck file w02_survey_synthetic.csv (60 rows × 6 columns). You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Evidence from the Deck's 60-Row Teaching File</h4>

  <p>The calculations below use the slide-deck file <strong>w02_survey_synthetic.csv</strong> (60 rows × 6 columns). This is a separate file from survey300.csv and from the 120-cell sleep example.</p>

  <p>For reference, the deck file's clean summaries are: sleep (n = 56 valid values) median 7.0 hours, SD 0.83, range 5.2–9.0; commute (n = 58 after removing two −99 sentinels) median 45.5 minutes, SD 20.18.</p>

  <pre class="r-code">sleep_sum <- 386.8
sleep_n <- 56

commute_sum <- 2636
commute_n <- 58

sleep_mean <- sleep_sum / sleep_n
commute_mean <- commute_sum / commute_n

cat(sprintf("SleepN=%d\n", sleep_n))
cat(sprintf("SleepMean=%.2f\n", sleep_mean))
cat(sprintf("CommuteN=%d\n", commute_n))
cat(sprintf("CommuteMean=%.2f\n", commute_mean))</pre>

  <pre class="r-output">SleepN=56
SleepMean=6.91
CommuteN=58
CommuteMean=45.45</pre>

  <p>Notice that the means travel with their sample sizes. Without n, you cannot tell how much data remained after cleaning.</p>

  <pre class="r-code">clean_mean <- 2636 / 58
# two commute values are -99 (rows 10 and 42): kept as numbers, they drag the mean down
wrong_mean <- (2636 - 99 * 2) / 60

drag <- clean_mean - wrong_mean

cat(sprintf("CleanMean=%.3f\n", clean_mean))
cat(sprintf("WrongMean=%.3f\n", wrong_mean))
cat(sprintf("Drag=%.3f\n", drag))</pre>

  <pre class="r-output">CleanMean=45.448
WrongMean=40.633
Drag=4.815</pre>

  <p>Including sentinel values reduced the commute estimate by 4.815 minutes, a drop of about 10.6%.</p>

  <pre class="r-code">sleep_bins <- c(7,19,25,4,1)

cat(sprintf("Bin1=%d\n", sleep_bins[1]))
cat(sprintf("Bin2=%d\n", sleep_bins[2]))
cat(sprintf("Bin3=%d\n", sleep_bins[3]))
cat(sprintf("Bin4=%d\n", sleep_bins[4]))
cat(sprintf("Bin5=%d\n", sleep_bins[5]))

complete_cases <- 54
total_rows <- 60

cat(sprintf("CompleteCases=%.1f\n",
            100 * complete_cases / total_rows))

cat(sprintf("SleepUnder6=%.1f\n",
            100 * 7 / 56))

cat(sprintf("CommuteOver60=%.1f\n",
            100 * 14 / 58))</pre>

  <pre class="r-output">Bin1=7
Bin2=19
Bin3=25
Bin4=4
Bin5=1
CompleteCases=90.0
SleepUnder6=12.5
CommuteOver60=24.1</pre>

  <p>The file contains 54 complete cases out of 60 rows, meaning 6 rows were lost during complete-case analysis.</p>

    <p><strong>Check.</strong> Run the R code blocks above, then verify sleep n = 56 and commute n = 58; verify the commute drag of 4.815 minutes; verify the complete-case rate of 54/60 = 90.0%; verify sleep &lt; 6 h = 12.5% and commute &gt; 60 min = 24.1%.</p>

    <p>Python counterpart:</p>

    <pre><code>sleep_sum = 386.8
sleep_n = 56
commute_sum = 2636
commute_n = 58
print(f"SleepN={sleep_n}")
print(f"SleepMean={sleep_sum/sleep_n:.2f}")
print(f"CommuteN={commute_n}")
print(f"CommuteMean={commute_sum/commute_n:.2f}")

wrong_commute = (commute_sum - 99*2) / 60
print(f"CleanMean={commute_sum/commute_n:.3f}")
print(f"WrongMean={wrong_commute:.3f}")
print(f"Drag={commute_sum/commute_n - wrong_commute:.3f}")

sleep_bins = [7, 19, 25, 4, 1]
for i, b in enumerate(sleep_bins, start=1):
    print(f"Bin{i}={b}")
print(f"CompleteCases={100*54/60:.1f}")
print(f"SleepUnder6={100*7/56:.1f}")
print(f"CommuteOver60={100*14/58:.1f}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">SleepN=56
SleepMean=6.91
CommuteN=58
CommuteMean=45.45
CleanMean=45.448
WrongMean=40.633
Drag=4.815
Bin1=7
Bin2=19
Bin3=25
Bin4=4
Bin5=1
CompleteCases=90.0
SleepUnder6=12.5
CommuteOver60=24.1</pre>
</div>

  <div class="practice">
    <p><strong>Fix-it audit</strong></p>

    <p>Return to the five-row import audit in <strong>2.2.1</strong> and work through it again here: the age cell reading "twenty", the −99 in the GPA column (mean −17.12 before recoding), and the blank faculty cell. The three fixes are the same — "twenty" → 20, −99 → missing, and the blank faculty flagged as missing — and the point is unchanged: a sentinel code averaged in as data corrupts every summary built on it.</p>
  </div>

  <div class="practice">
    <p><strong>Ask AI to draft it for you</strong></p>

    <p>Using the README's missing-value codes, report for each column: number of blank cells, number of each missing-value code, and total missing. Show the code used.</p>

    <div class="answers">
      <p><strong>Verification checklist</strong></p>

      <ul>
        <li>Did it use the README's declared codes?</li>
        <li>Did it count blanks and sentinel codes separately?</li>
        <li>Do the Excel COUNTIF and COUNTBLANK results agree?</li>
      </ul>
    </div>
  </div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run the R code block above.</li>
      <li>Verify the sleep mean 7.61 and the incorrect mean 2.53.</li>
      <li>Identify one column where sentinel codes could alter a summary if left untreated.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>sleep_sum = 761
sleep_n = 100

clean_mean = sleep_sum / sleep_n
wrong_mean = (761 - 99*5) / 105

print(f"CleanMean={clean_mean:.2f}")
print(f"WrongMean={wrong_mean:.2f}")</code></pre>

    <pre class="r-output">CleanMean=7.61
WrongMean=2.53</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=COUNTBLANK(range)</code> counts empty cells.</li>
      <li><code>=COUNTIF(range,-99)</code> counts a −99 sentinel code.</li>
      <li><code>=COUNTIF(range,999)</code> counts a 999 sentinel code.</li>
      <li>Always use the codes declared in the README rather than assuming a standard set.</li>
    </ul>
  </div>

  <p>An overview of this kind is scored against a ten-mark rubric: five marks are earned before any mean is computed, and two more reward the process itself — showing the code and stating that it was executed, and saving the transcript — so the numbers alone are not the whole credit.</p>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Count blank cells and sentinel codes separately.</li>
      <li>Use the README to identify every missing-value code.</li>
      <li>Verify counts independently with COUNTBLANK and COUNTIF.</li>
      <li>Recompute summaries after recoding missing values.</li>
      <li>Report n alongside every mean.</li>
    </ul>
  </div>

  <p>Once the missing values have been identified and handled correctly, one major question remains: how were the respondents recruited? Subtopic <strong>2.8.4</strong> moves from data cleaning to the sampling plan itself. This idea returns later in <strong>3.7.1 Rows in the file versus rows in the analysis</strong>.</p>

<h3>2.8.4 Critique of the Sampling Plan</h3>

  <p>You have checked the file structure, classified the variables and audited the missing values. One question remains: how did these respondents enter the dataset in the first place? A perfectly cleaned dataset can still support the wrong conclusion if the sampling plan was weak.</p>

  <h4>Critique the Design, Not Just the Data</h4>

  <p>When Copilot reviews a survey, ask it to evaluate the sampling plan rather than jumping directly to results.</p>

  <p>Your checklist should include:</p>

  <ul>
    <li>Target population.</li>
    <li>Study population.</li>
    <li>Sampling frame.</li>
    <li>Selection method.</li>
    <li>Likely biases.</li>
    <li>Direction of those biases.</li>
  </ul>

  <p>Keep these ideas separate. The target population is the group you want to describe. The study population is the group that could actually be reached. The sampling frame is the list or mechanism from which participants were selected, if such a frame exists at all.</p>

  <div class="callout warning">
    <p><strong>Watch for H4 over-reach</strong></p>

    <p>If an AI describes a convenience sample as "representative", it has made a claim stronger than the design can support.</p>

    <p>"Representative" is not praise. It is a conclusion that must be earned by the sampling method.</p>
  </div>

  <h4>Read the Recruitment Sentence Carefully</h4>

  <p>The README states:</p>

  <p><em>"Students were recruited at a booth outside the Sports Centre in Week 3."</em></p>

  <p>That single sentence already reveals three important features of the design:</p>

  <ul>
    <li>A specific place: outside the Sports Centre.</li>
    <li>A specific time: Week 3.</li>
    <li>Self-selection: students chose whether to stop and participate.</li>
  </ul>

  <p>Students who regularly visit the Sports Centre are easier to recruit at that location. As a result, exercise-related measures are likely to be biased upward.</p>

  <p>Other variables such as sleep or wellbeing may also be distorted, but the direction is less certain. A good critique states uncertainty honestly instead of pretending every bias has a known direction.</p>

  <h4>Worked Example: Critique the Booth Sample</h4>

  <p>Start by naming the two populations.</p>

  <ul>
    <li><strong>Target population:</strong> CUHK students.</li>
    <li><strong>Study population:</strong> students who passed the Sports Centre during Week 3 and chose to participate.</li>
  </ul>

  <p>The gap between those two groups is the central issue.</p>

  <p>The chapter's gym-use example illustrates why.</p>

  <pre class="r-code">truth <- 31.6
random_sample <- 35.0
voluntary_sample <- 60.0

overshoot <- voluntary_sample - truth

cat(sprintf("Truth=%.1f\n", truth))
cat(sprintf("Random=%.1f\n", random_sample))
cat(sprintf("Voluntary=%.1f\n", voluntary_sample))
cat(sprintf("Overshoot=%.1f\n", overshoot))</pre>

  <pre class="r-output">Truth=31.6
Random=35.0
Voluntary=60.0
Overshoot=28.4</pre>

  <p>The voluntary sample reports 60.0% gym use when the population value is 31.6%, an overshoot of 28.4 percentage points.</p>

  <p>Collecting ten times as many respondents at the same booth would not remove the bias. It would simply estimate the same biased quantity with greater precision.</p>

  <div class="callout note">
    <p><strong>Fishing near the feeding station</strong></p>

    <p>A booth sample is like fishing beside a feeding station. The catch is easy and plentiful, but it reflects the fish that gather in that location.</p>

    <p><strong>Where the picture breaks</strong></p>

    <p>The fish you catch are still real fish, and the respondents are still real students. The sample is useful for describing the people actually recruited. The mistake is extending the claim beyond the group that was sampled.</p>
  </div>

  <h4>Name the Model Before the AI Runs</h4>

  <p>Before asking Copilot for a critique, write down the design yourself.</p>

  <ul>
    <li>Unit of analysis: one booth respondent.</li>
    <li>Sampling frame: none identified.</li>
    <li>Selection method: convenience sampling with self-selection.</li>
    <li>Population margin of error: not justified because there is no probability sampling frame.</li>
  </ul>

  <p>The design supports a description of the respondents who participated. It does not automatically support a claim about all CUHK students.</p>

  <h4>AI Skill Task</h4>

  <div class="practice">
    <p><strong>AI skill prompt (15 min)</strong></p>

    <p>Using survey300.csv and its README, list each column with its declared type, every missing-value code you find with its count, and a critique of the sampling plan. Do not call the sample representative unless you can name the frame.</p>

    <div class="answers">
      <p>Before running the prompt, record your own expectations about the sampling frame, selection method and likely biases. Use the AI output as a draft to audit, not as a conclusion to copy.</p>
    </div>
  </div>

  <h4>Independent Cross-Checks</h4>

  <p>The following checks belong to the 300-row lab file <strong>survey300.csv</strong>. They are not part of the 60-row deck file.</p>

  <p>The verification step is not agreement between two AI systems. The verification step is agreement between the AI output and your independent check — run the four Excel formulas in the workbench below (=COUNTIF(D2:D301,-99) → 8, =COUNTBLANK(D2:D301) → 14, =COUNTIF(E2:E301,"NA") → 7, =COUNTIF(F2:F301,9) → 6) and compare each result with the numbers you recorded in the missing-count step.</p>

<div class="callout extension">
  <p><strong>Extension — Evidence from the deck's 60-row teaching file.</strong> Prerequisite: the booth-sample critique above, and the deck file w02_survey_synthetic.csv (60 rows × 6 columns) — these exercises use the deck file and other small teaching files, not survey300.csv. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

  <h4>Evidence from the Deck's 60-Row Teaching File</h4>

  <p>The calculations below use <strong>w02_survey_synthetic.csv</strong> (60 rows × 6 columns). These values belong to the deck file and must not be merged with survey300.csv.</p>

  <pre class="r-code">cells <- 24
occupied <- 21
empty <- cells - occupied
occupied_below5 <- 16
smallest_nonempty <- 1

cat(sprintf("Cells=%d\n", cells))
cat(sprintf("Occupied=%d\n", occupied))
cat(sprintf("Empty=%d\n", empty))
cat(sprintf("OccupiedBelow5=%d\n", occupied_below5))
cat(sprintf("SmallestNonEmpty=%d\n", smallest_nonempty))</pre>

  <pre class="r-output">Cells=24
Occupied=21
Empty=3
OccupiedBelow5=16
SmallestNonEmpty=1</pre>

  <div class="practice">
    <p><strong>Exercise 1.</strong> An AI overview of a different file reports 48 rows, 2 missing study-hours values and a mean study time of 5.40 hours. In fact the column holds 2 blank cells and 1 entry reading "unknown". Explain how the mean can still be right while the missing count is wrong, state the valid n, and say which rubric mark is lost.</p>

    <div class="answers">
      <p><strong>Answer:</strong> The tool counted only the 2 blanks and missed the "unknown" entry, yet its software still left that text value out of the mean — so the mean of 5.40 hours on n = 45 survives. The mark lost is the one for the missing count by code: a right number with a wrong story about n is not a verified number.</p>
    </div>
  </div>

  <pre class="r-code">rows <- 48
missing <- 3
valid_n <- rows - missing

cat(sprintf("ValidN=%d\n", valid_n))</pre>

  <pre class="r-output">ValidN=45</pre>

  <div class="practice">
    <p><strong>Exercise 2.</strong> A second run on another file reports a mean commute of 39.19 minutes and a minimum of −77, where −77 is the documented missing code. There are two such codes, and the 40 genuine times sum to 1,800 minutes. Write the one-line C.R.O.S.S. check that rejects that run, and name the H-code.</p>

    <div class="answers">
      <p><strong>Answer:</strong> Count and Recompute reject the run: −77 is a missing code, so n = 40 and the mean is 1,800/40 = 45.00 minutes, while (1,800 − 154)/42 = 39.19 minutes is the signature of averaging the codes in. That is H1, misread data — and checking the minimum against the data dictionary catches it.</p>
    </div>
  </div>

  <pre class="r-code">genuine_mean <- 1800 / 40
wrong_mean <- 1646 / 42

cat(sprintf("GenuineMean=%.2f\n", genuine_mean))
cat(sprintf("WrongMean=%.2f\n", wrong_mean))</pre>

  <pre class="r-output">GenuineMean=45.00
WrongMean=39.19</pre>

  <div class="practice">
    <p><strong>Exercise 3.</strong> A run can earn two of the ten marks for its process alone — one for showing the code and stating that it was executed, and one for saving the transcript — even when every number it reports is correct. Why does the way the numbers were produced earn marks of its own?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Because a correct number on its own proves nothing about how it was reached. Fluent text can produce a right-looking number that fails when the code is run again, while code that is shown and stated as executed can be re-run and checked by anyone. The transcript is the record of how the tool behaved across the three runs, so it is evidence about the process rather than about a single output. The lab is therefore testing the tool's working method, not one lucky result — the same point Topics 1.5 and 1.8 made about keeping a record of every run.</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Exercise 4.</strong> In a new survey of 44 respondents, the satisfaction counts for scores 1 to 5 are 3, 5, 12, 14 and 10. Rewrite the sentence "mean satisfaction 3.52, so students are fairly satisfied" as a scoped, type-respecting sentence that uses the counts.</p>

    <div class="answers">
      <p><strong>Answer:</strong> The median category is 4; 24 of the 44 respondents (54.5%) chose 4 or 5, and 8 chose 1 or 2. That sentence assumes no equal gaps between scores and claims nothing about a wider population. The code mean of 3.52 may appear only beside these counts and the median, labelled as a mean of the 1–5 codes that assumes equal gaps between adjacent categories.</p>
    </div>
  </div>

  <pre class="r-code">satisfaction <- c(3,5,12,14,10)

n <- sum(satisfaction)

share45 <- (satisfaction[4] + satisfaction[5]) / n

code_mean <- (1*3 + 2*5 + 3*12 + 4*14 + 5*10) / n

cat(sprintf("Share45=%.1f\n", 100*share45))
cat(sprintf("CodeMean=%.2f\n", code_mean))</pre>

  <pre class="r-output">Share45=54.5
CodeMean=3.52</pre>

  <div class="practice">
    <p><strong>Exercise 5.</strong> In the same survey the year counts are 22, 15, 9 and 4, and a classmate concludes that Year 4 students are under-represented and should be weighted up. What two pieces of information are missing before that conclusion — let alone the remedy — is justified?</p>

    <div class="answers">
      <p><strong>Answer:</strong> First, the target population's year composition: no population shares are given, so "under-represented" is unproven. Second, a reason to believe that respondents within each year resemble non-respondents. Weighting a convenience sample to invented targets manufactures precision — fix the design with a frame and random selection first.</p>
    </div>
  </div>

  <pre class="r-code">year <- c(22,15,9,4)

cat(sprintf("Total=%d\n", sum(year)))</pre>

  <pre class="r-output">Total=50</pre>

  <div class="practice">
    <p><strong>Exercise 6.</strong> The questions that survey asked are worth asking, but the convenience sample behind it is not worth keeping. In one paragraph, set out a stronger sampling plan for the same questions: name the population, the frame and the selection method, and say how consent and privacy would be handled and how missing values would be documented before collection begins.</p>

    <div class="answers">
      <p><strong>Answer:</strong> Take every undergraduate enrolled this term as the population, and use the university's enrolment list as the frame. Draw a stratified random sample, with faculty and year as the strata, and send invitations and reminders so that everyone invited is enumerated and non-response can be measured. Obtain informed consent, collect only the columns the questions need, and keep identifiers separate from the measurements. Agree the missing codes in the data dictionary before anyone is surveyed, and record a single code there.</p>
    </div>
  </div>

    <p><strong>Check.</strong> Run the R code blocks above, then verify the faculty × year table counts, and verify the Ex.1, Ex.2, Ex.4 and Ex.5 calculations and the Ex.3 and Ex.6 answers.</p>

    <p>Python counterpart:</p>

    <pre><code>cells = 24
occupied = 21
print(f"Cells={cells}")
print(f"Occupied={occupied}")
print(f"Empty={cells - occupied}")
print(f"OccupiedBelow5={16}")
print(f"SmallestNonEmpty={1}")

rows = 48
missing = 3
valid_n = rows - missing
print(f"ValidN={valid_n}")

print(f"GenuineMean={1800/40:.2f}")
print(f"WrongMean={1646/42:.2f}")

satisfaction = [3, 5, 12, 14, 10]
n = sum(satisfaction)
share45 = (satisfaction[3] + satisfaction[4]) / n
code_mean = (1*3 + 2*5 + 3*12 + 4*14 + 5*10) / n
print(f"Share45={100*share45:.1f}")
print(f"CodeMean={code_mean:.2f}")

year = [22, 15, 9, 4]
print(f"Total={sum(year)}")</code></pre>

    <p>The expected Python output is:</p>

    <pre class="r-output">Cells=24
Occupied=21
Empty=3
OccupiedBelow5=16
SmallestNonEmpty=1
ValidN=45
GenuineMean=45.00
WrongMean=39.19
Share45=54.5
CodeMean=3.52
Total=50</pre>
</div>

  <div class="practice">
    <p><strong>Bias sorting</strong></p>

    <div class="answers">
      <table>
        <thead>
          <tr>
            <th>Scenario</th>
            <th>Bias type</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>Survey link posted only in a gaming forum</td><td>Selection</td></tr>
          <tr><td>Phone survey; students without a listed number cannot be reached</td><td>Undercoverage</td></tr>
          <tr><td>12% reply; mostly very satisfied or very angry</td><td>Non-response</td></tr>
          <tr><td>Asked face-to-face about cheating</td><td>Response</td></tr>
          <tr><td>Scale reads 0.5 kg heavy</td><td>Measurement</td></tr>
          <tr><td>"Don't you agree fees are too high?"</td><td>Wording</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <div class="practice">
    <p><strong>Ask AI to draft it for you</strong></p>

    <p>Based only on the README's description of recruitment, critique the sampling plan: identify the target population, the actual selection method, the type of sample, and likely biases with their direction. Do not describe the sample as representative unless the method justifies it.</p>

    <div class="answers">
      <p><strong>Verification checklist</strong></p>

      <ul>
        <li>Did it identify a convenience sample?</li>
        <li>Did it describe the direction of each bias where possible?</li>
        <li>Did it avoid calling the sample representative?</li>
        <li>If it used the word "representative", classify that as H4.</li>
      </ul>
    </div>
  </div>

  <div class="practice">
    <p><strong>Try 1.</strong> Write a one-sentence scoped description of the sample.</p>

    <div class="answers">
      <p>Example answer: "This dataset describes students who passed a Sports Centre booth during Week 3 and chose to participate; it should not be assumed to represent all CUHK students."</p>
    </div>
  </div>

  <div class="practice">
    <p><strong>Quick Check Q1.</strong> "Representative" for the booth sample is coded:</p>

    <ul>
      <li>H1</li>
      <li>H2</li>
      <li>H4</li>
      <li>H5</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> H4.</p>
    </div>
  </div>

  <div class="workbench">
    <p><strong>WebR workbench task</strong></p>

    <ol>
      <li>Run the R code block above.</li>
      <li>Verify the 28.4 percentage-point overshoot in the voluntary-response example.</li>
      <li>Verify the survey300.csv COUNTIF cross-check values.</li>
      <li>Write your own critique of the Sports Centre booth sample before asking Copilot.</li>
      <li>Compare your critique with the AI's and record any H4 over-reach.</li>
    </ol>

    <p><strong>Python counterpart</strong></p>

    <pre><code>truth = 31.6
voluntary = 60.0

overshoot = voluntary - truth

print(f"Truth={truth:.1f}")
print(f"Voluntary={voluntary:.1f}")
print(f"Overshoot={overshoot:.1f}")</code></pre>

    <pre class="r-output">Truth=31.6
Voluntary=60.0
Overshoot=28.4</pre>

    <p><strong>Excel counterpart</strong></p>

    <ul>
      <li><code>=COUNTIF(D2:D301,-99)</code> → 8</li>
      <li><code>=COUNTBLANK(D2:D301)</code> → 14</li>
      <li><code>=COUNTIF(E2:E301,"NA")</code> → 7</li>
      <li><code>=COUNTIF(F2:F301,9)</code> → 6</li>
    </ul>
  </div>

  <div class="callout summary">
    <p><strong>One-minute summary</strong></p>

    <ul>
      <li>Critique a sampling plan by examining the population, frame, selection method and likely biases.</li>
      <li>State the direction of bias whenever the direction can be justified.</li>
      <li>Say openly when the direction is uncertain.</li>
      <li>A booth sample is not automatically representative, regardless of sample size.</li>
      <li>A larger biased sample measures the same bias more precisely.</li>
    </ul>
  </div>

  <p>That closes Week 2. You can now inspect a dataset's structure, classify its variables, identify its missing values, protect the people behind the data and scope every claim to the design that produced it. Next week, in <strong>3.1</strong>, the focus shifts from checking a file to summarising it honestly through tables, rates and percentages, always reporting n and making missing values visible. These ideas return later in <strong>13.2.1 Three tools audit the same analysis</strong> and <strong>14.2.1 Verification log</strong>.</p>

</section>
## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US contexts required replacement. The lab is Hong Kong throughout (CUHK, Sports Centre booth, HK$ rent, faculties, year of study).

2. **Equation boxes fixed**
   - The frozen source carries four folded 'EQUATION BLACKBOARD' shells and NO mathematics at all (rendered eq.json: 0 equation boxes for this topic). All four were deleted and no box was invented to fill the space.

3. **R code / workbench added**
   - The frozen source has no R code at all (eq.json/code.json empty). All four subtopics now have runnable R code with exact output, a WebR workbench task, and Python/Excel counterparts.
   - 2.8.1: flawed-Excel average 127/8 = 15.875; survey300.csv shape 300 rows × 12 columns; answer-key counts (exercise blanks 14, exercise −99 8, sleep blanks 11, sleep 'NA' 7, satisfaction coded 9 refused 6); COUNTIF/COUNTBLANK cross-check values 8, 14, 7, 6 (as Excel formulas in the workbench).
   - 2.8.2: deck file w02_survey_synthetic.csv (60 rows × 6 cols) — faculty counts 13/13/10/7/6/11; year shares 48.3/30.0/10.0/11.7%, Years 1–2 47/60 = 78.3%, year code mean 1.85; satisfaction 4/8/15/16/17, 4–5 = 33/60 = 55.0%, code mean 3.57.
   - 2.8.3: sleep column (2.2, 120 cells: 9 blank, 6 'NA', 5 × −99; 100 genuine values sum 761, mean 7.61; with −99 kept (761 − 495)/105 = 2.53); deck sleep n = 56, sum 386.8, mean 6.91, median 7.0, SD 0.83, range 5.2–9.0; commute n = 58, sum 2,636, mean 45.45, median 45.5, SD 20.18; wrong −99-kept commute mean 40.63, drag 4.815 (unrounded means 45.448 − 40.633, i.e. 10.6%); sleep bins 7/19/25/4/1; complete cases 54/60 = 90.0%; commute >60 min 14/58 = 24.1%; sleep <6 h 7/56 = 12.5%.
   - 2.8.4: gym bars truth 31.6% / random 35.0% / voluntary 60.0%, overshoot 28.4 pp; faculty × year table (24 cells, occupied 21, occupied below 5 = 16, empty 3; smallest non-empty class = 1); rubric marks total 10; Ex.1 48 rows, 3 missing, valid n = 45; mean 5.40 as stated in the stem (the R execution pass, 2026-12-16, removed the circular mean lines from the R and Python blocks — the code derived the mean from itself, 45 × 5.40 / 45 — and the blocks now verify only the valid n); Ex.2 genuine mean 1,800/40 = 45.00, −77 kept 1,646/42 = 39.19; Ex.3 rubric process question (two of the ten marks for shown code and a saved transcript, no numbers); Ex.4 satisfaction 3/5/12/14/10 (n = 44), 4–5 = 24/44 = 54.5%, code mean 3.52; Ex.5 year 22/15/9/4 (n = 50); Ex.6 sampling-plan proposal, no numbers (population, frame, selection, consent and privacy, missing-code documentation — each taught in the 2.8.4 core, 2.4.4 or 2.7); COUNTIF cross-check 8/14/7/6 (as Excel formulas in the workbench).

4. **Readings dropped or left empty**
   - No readings from the DELETE list. MAT Ch.2, MAD Ch.6 and BRU Ch.2 'Exploration with AI' (all verified real) are kept as credits-section entries only (BRU Ch.2 in the instructor-note position only); no author or source names appear in the lesson body, and no "Read:" or "Source:" lines exist anywhere in the body.
   - The jamovi-book adaptation credits are CREDIT-ONLY and stay in the credits location; jamovi is never named in the lesson body.

5. **Examples / figures / widgets kept**
   - Top-of-page audit task (formative, Module 1 post-check companion — NOT graded, NOT counted, model answer on the page, never reuse as a secure test): flawed Excel output — satisfaction scores 4, 5, 3, 99, 4, 5, 3, 4 give AVERAGE = 15.875; the student's audit runs in C.R.O.S.S. order (Count, Recompute, Other tool, Statistical principles, Sources and scope); write the audit before opening the model answer. The sentinel 99 here is distinct from the lab file's code 9 (refused).
   - Data overview (2.8.1): 'what is in this file?' before 'what does survey300.csv show?'; prompt contract first, then upload survey300.csv (300 rows) and its README; 'commute' might hold minutes, hours or a mode of transport — only the documentation knows; verify in Excel, compare every description with the README; log mismatches as H1, invented descriptions as H5; medicine-bottle analogy + where it breaks; H-code log interactive (4 rows); Ask-AI prompt (overview only, no analysis yet) with its three checks. Week 2 remediation (2026-12-15): the four-item lab-file list became a file-map table (file / rows / purpose / sentinel codes); bare 'the survey' / 'the file' references now name the file where a count, result or upload attaches to it.
   - Variable types (2.8.2): stored type AND measurement scale — two different questions; satisfaction 1–5 stored as an integer is ordinal, not a measurement; a mean of faculty codes is H2 (renumber the faculties and the mean changes, although nothing about the students has changed); write your own classification first (anchoring); worked example 'satisfaction is numeric, mean 3.4' with the bar-chart answer; nominal bars sorted by size, ordinal bars keep their order; container analogy + where it breaks; year (ordinal) vs faculty code (nominal); 8-row variable-type sorting; Ask-AI prompt with its checklist.
   - Missing counts (2.8.3): sentinel codes (−99, 999, blank) counted separately in Excel (=COUNTBLANK for empty cells, =COUNTIF for the sentinel); the typical AI slip (blanks only, misses −99 — an H1); −99 pulls every summary DOWNWARDS; re-ask for the summary and check the new n; sleep-column worked example (7.61 → 2.53); invisible-ink analogy + where it breaks; income where-you-meet-it (0 blank, 27 × −99 — the income column, distinct from the sleep column's 5 and column D's 8); fix-it audit now points back to the 2.2.1 five-row table (mean GPA −17.12) instead of repeating it verbatim (Week 2 remediation dedup); Ask-AI prompt with its checklist.
   - Critique of the sampling plan (2.8.4): target vs study population, frame, selection method, likely biases and their direction; the README's recruitment sentence ('Students were recruited at a booth outside the Sports Centre in Week 3' — place, time and self-selection in one line); calling the booth sample 'representative' is H4 over-reach; exercise likely overstated, sleep/wellbeing direction less certain; gym bars and the ten-times-as-many point; fishing-next-to-the-feeding-station analogy + where it breaks; AI skill prompt (15 min, verbatim); name the model before the AI runs (unit = one booth respondent, no frame, no margin of error); independent COUNTIF cross-check; 6-row bias sorting; Ask-AI prompt with its checklist; Try 1 (one-sentence scoped description, with a model answer); Quick Check Q1 ('Representative' coded H4, options H1/H2/H4/H5); closing line (closes Week 2, hands to 3.1).
   - Practice items: 1× Try 1 and 1× Quick Check Q1 (both in 2.8.4, both with answers); 4× one-minute summaries (one per subtopic). Subtopics 2.8.1, 2.8.2 and 2.8.3 carry NO Quick Check Q1 in the frozen source — none was invented for them.
   - Cross-references restored as explicit forward pointers: 2.8.1 → 3.8.1; 2.8.2 → 3.3.1; 2.8.3 → 3.7.1; 2.8.4 → 13.2.1, 14.2.1.
   - Builds on 2.7 (HOLD — ethics; the lab file is synthetic, so uploading it breaks no promise to any participant) and closes Chapter W2, handing on to 3.1 (summarising honestly: tables, rates, percentages — always with n and the missing values in plain sight).

6. **Anything uncertain**
   - The source does not expose hidden widget logic, hints, auto-marking rules or interactive behaviour. Only visible table structure, labels and teaching purpose were preserved. The Try 1 model answer in 2.8.4 was written (the source gives the task, not a model answer).
   - **Four files, kept distinct (do not silently fix):** the lab file is described in THREE incompatible ways on the same page. (a) 2.8.1 says the lab file is survey300.csv with 300 rows and 12 columns, and the answer key counts (exercise blanks 14, exercise −99 8, sleep blanks 11, sleep 'NA' 7, satisfaction coded 9 refused 6) and the 2.8.4 COUNTIF cross-check (D2:D301 −99 → 8, COUNTBLANK D2:D301 → 14, E2:E301 'NA' → 7, F2:F301 9 → 6) all match a 300-row file. (b) The 2.8.1 survey-overview figure is labelled 'Survey overview (n = 120)' with sleep/year/missing-code panels that match the 120-row hall survey, not the 300-row file. (c) The 2.8.3 worked example reuses the sleep column from 2.2 (120 cells: 9 blank, 6 'NA', 5 × −99; mean 2.53 with −99 kept, 7.61 without). The deck's w02_survey_synthetic.csv is a FOURTH file (60 rows × 6 cols, sleep blank 3 / unknown 1, commute −99 2). The rewrite keeps all four files and their counts distinct and labelled, and flags the n = 120 figure inside the 300-row lab for the slide side.
   - **Sentinel codes, kept distinct:** the top-of-page audit task uses sentinel 99 for satisfaction, while the lab file uses code 9 (refused) — two different sentinel codes.
   - **Three −99 counts, kept distinct:** sleep column 5, income column 27, column D cross-check 8 — three different counts from three different contexts; the rewrite never merges them.
   - R output in this topic was verified by execution in R 4.3.3 (Muse-only R execution pass, 2026-12-16; all 14 R blocks executed cleanly and match their shown output exactly) plus Python cross-check.

7. **Core + Extension restructuring (2026-12-15, BRIEF.md §10)**
   - Three Extension boxes, one per subtopic, each titled "Evidence from the deck's 60-row teaching file" and each in place where the material was: 2.8.2 (faculty counts 13/13/10/7/6/11; year shares 48.3/30.0/10.0/11.7%, Years 1–2 78.3%, year code mean 1.85; satisfaction 4/8/15/16/17, 55.0% at 4–5, code mean 3.57); 2.8.3 (w02 sleep n = 56, mean 6.91; commute n = 58, mean 45.45; −99-kept commute mean 40.633, drag 4.815 minutes, about 10.6%; sleep bins 7/19/25/4/1; complete cases 54/60 = 90.0%; sleep < 6 h 12.5%, commute > 60 min 24.1%); 2.8.4 (faculty × year table: 24 cells, 21 occupied, 3 empty, 16 below 5, smallest non-empty 1; Ex.1 valid n = 45 (mean 5.40 in the stem/answer); Ex.2 genuine 45.00 vs −77-kept 39.19; Ex.3 rubric process question, no numbers; Ex.4 n = 44, 54.5% at 4–5, code mean 3.52; Ex.5 year counts 22/15/9/4, total 50; Ex.6 sampling-plan proposal, no numbers). Each box carries its own check, Python counterpart and (2.8.2) Excel counterpart; each core workbench keeps only the items doable from core content.
   - The file-map table stays in the core at the start of 2.8.1 (verified unchanged in this pass), as do the 2.8.1 answer-key counts, the 2.8.3 sleep-column warning (7.61 vs 2.53) and the 2.8.4 booth-sample critique with its independent survey300.csv cross-checks. The four files stay distinct and every file reference stays named as the remediation worker left it; no file was merged or renamed. The 2.8.4 bias-sorting table, Ask-AI prompt, Try 1 and Quick Check Q1 stay in the core (they use 2.5 scenarios and the booth sample, not the deck file).
   - Note: 2.8.2's core now has no R code block of its own — its R code lives in its Extension box, and the core workbench is a single conceptual task (identify a variable that should not be averaged). The topic as a whole still has runnable R code in 2.8.1, 2.8.3 and 2.8.4.
   - Word counts (body only, change notes excluded; same method): core 4,045 words, extension 1,538 words, total 5,583 words. Ex.3 added 161 words, all in extension (157-word stem + answer, plus 4 words in the box Check line). Ex.6 added 149 words, all in extension (147-word stem + answer, plus 2 words in the box Check line), and the one-sentence rubric pointer added 51 words to the 2.8.3 core. The R execution pass (2026-12-16) removed 35 words, all in extension (the circular Ex.1 mean lines in the R and Python blocks and their outputs, in both files) — core unchanged at 4,045. Note: this counter reads 40 words above the previously recorded baseline (5,217 / 1,228 / 3,989) on the unedited file — the offset predates this edit (most likely body text added after that count, e.g. the coordinator B1 fix); the like-for-like delta from Ex.3 is +161. Core is still above the ~2,500-word guide: the lab's own file, types, missing-count and critique teaching — with its own worked examples, workbenches and graded practice — is core; the deck-file deep-dives (1,573 words) are now boxed. No core substance was cut to chase the number.
   - Rubric pointer (Muse-only fix pass, 2026-12-15): one sentence added to the 2.8.3 core before the one-minute summary, stating the ten-mark rubric (five marks earned before any mean is computed, two more for the process — shown code and a saved transcript) — verified against the deck rubric frames (content.tex lines 446–474, frame fs28-23, and frame fs28-24). The rubric is now taught in the body, not only inside the Ex.1/Ex.3 stems. Written afresh (longest shared word-run vs the deck rubric frames is 7 words).
   - All moved numbers re-verified in Python in this pass; every Python counterpart in the boxes and in the edited core workbenches was executed and reproduces its shown output.
   - Flag (pre-existing, found in this pass, not introduced by it): change-notes item 3 states deck-file sleep "median 7.0, SD 0.83, range 5.2–9.0" and commute "median 45.5, SD 20.18", but those values appear nowhere in the lesson body — a notes/body mismatch of the B1 kind. RESOLVED by the coordinator verification pass (2026-12-15): the values were verified against the deck file (w02_survey_synthetic.csv) and added to the 2.8.3 Extension box body (both files). The R execution pass (2026-12-16) re-verified them from the file — sleep n = 56, median 7.0, sample SD 0.83, range 5.2–9.0; commute n = 58, median 45.5, sample SD 20.18.

8. **R execution pass (2026-12-16, Muse-only fix pass)**
   - All 14 R blocks executed in R 4.3.3 (r-base 4.3.3-2build2, Ubuntu base repo; tidyr present, not needed by this topic) via the main pass's harness (`fixpass/run_r_63_28.py`, `source(print.eval = TRUE)`): **14/14 OK** — every actual output matches its shown output exactly. No randomness anywhere in the topic, so no seed is needed. Full per-block log: `fixpass/r-execution-log-6.3-2.8.md`; raw outputs: `fixpass/r-run/2.8.Rout`.
   - Deck-file numbers re-verified from the file itself (`fs_slides/topics/W02/data/w02_survey_synthetic.csv`, read directly): faculty 13/13/10/7/6/11, year 29/18/6/7, satisfaction 4/8/15/16/17; sleep n = 56, sum 386.8, mean 6.91, median 7.0, SD 0.83, range 5.2–9.0; commute n = 58 (two −99 sentinels at data rows 10 and 42), sum 2,636, mean 45.45, median 45.5, SD 20.18; sleep bins [7,19,25,4,1] on [5,6)..[9,10); complete cases 54/60 = 90.0%; sleep < 6 h 12.5%, commute > 60 min 24.1%; faculty × year table 24 cells, 21 occupied, 3 empty, 16 below 5, smallest non-empty 1. The survey300.csv answer-key counts (14/8/11/7/6) cannot be checked against a file — no survey300.csv exists in the workspace — but they match the packet-authorised answer key and the AUDIT_MANUAL cross-checks (D2:D301 −99 → 8, COUNTBLANK → 14, E2:E301 "NA" → 7, F2:F301 9 → 6).
   - Fix (1): Ex.1 circular-mean lines removed (B22) — see item 3. The deck's `data/exercise_summaries.csv` holds no total for Ex.1, so the mean 5.40 cannot be derived from the given data; the blocks now verify only the valid n = 45. Body −35 words, all in extension (see item 7 counts).
   - Stale notes updated: item 6 "Rscript is absent" → R 4.3.3 execution; item 7 B1 flag → RESOLVED (values in the body, re-verified from the file).
   - Flagged, not fixed: the Excel counterpart in the 2.8.1 workbench (and the 2.8.4 cross-check list) gives four formulas for five answer-key counts — `=COUNTBLANK(E2:E301)` → 11 (sleep blanks) has no Excel line. Coordinator call.
   - Inherited from the deck (not fixed, never invent data): Ex.4's survey has 44 satisfaction responses while Ex.5's year counts in "the same survey" sum to 50 — both numbers are the deck's own (Exercises III frame, `data/exercise_summaries.csv`), so the tension is source-faithful.
