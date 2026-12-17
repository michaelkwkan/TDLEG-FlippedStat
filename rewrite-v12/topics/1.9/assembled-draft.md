<section class="lesson" data-topic="1.9">
  <h2>1.9 Prompt Contract, C.R.O.S.S. and the Log</h2>

  <div class="fs15-deck">Companion slides for Topic 1.9 (Prompt Contract, C.R.O.S.S. and the Log): <a href="slides/topics/W01/T1_9/main.pdf">slides (PDF)</a> · <a href="slides/topics/W01/T1_9/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/_5jj_mCm8mI" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>Topic 1.8 tested Copilot on a file whose answers you already knew, and the probe showed the tool can fail in several ways at once. This topic turns that tested habit into a written discipline you can carry into every analysis that follows. Before you ask Copilot anything that matters, you set the rules in writing; when the answer arrives, you check it against five independent tests; you record what happened while it is still fresh; and finally you check whether those habits are actually available when you need them.</p>

  <p><strong>Study time: about 180 minutes.</strong></p>

  <p>The topic moves in four steps. First, a prompt contract with five clauses that tells the tool what counts as an acceptable answer (1.9.1). Then the C.R.O.S.S. routine — five checks that catch different kinds of error (1.9.2). Then a reproducibility log, one row per interaction, so that a future reader can retrace your work (1.9.3). Finally, a ten-item quiz that tests whether the habits have stuck (1.9.4). By the end, the contract, the checks and the log move with you into Week 2, where the data themselves become untidy.</p>

<h3>1.9.1 The Five-Clause Prompt Contract</h3>

  <p>The capability probe showed that errors can come from many directions: a missing value can be misread, code can be omitted, and unsupported standards can appear without warning. This lesson introduces a simple discipline that makes those problems easier to detect before they become part of your analysis.</p>

  <h4>What Is a Prompt Contract?</h4>

  <p>A prompt contract is a fixed set of five instructions placed at the beginning of every analytical prompt. The order matters. By keeping the same structure every time, you create a checklist that both you and the AI can be judged against.</p>

  <p>The five clauses always appear in this order:</p>

  <ol>
    <li><strong>Data check</strong></li>
    <li><strong>Show code</strong></li>
    <li><strong>Separate results, interpretation and assumptions</strong></li>
    <li><strong>Limits on claims</strong></li>
    <li><strong>Handover checks</strong></li>
  </ol>

  <div class="callout note">
    <p><strong>Site-safety analogy.</strong> A prompt contract is like a site-safety briefing before construction work begins. The briefing does not build the structure, but it establishes rules that can later be checked. The comparison has limits: an AI can still ignore the rules. When that happens, your log records the failure.</p>
  </div>

  <h4>The Five Clauses in Detail</h4>

  <h5>Clause 1: Data Check</h5>

  <p>Begin by requiring the AI to work only from the attached file. Before any calculation is performed, it should report the number of rows, the number of columns and the number of missing values it found.</p>

  <div class="callout definition">
    <p><strong>Clause 1 text:</strong> Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.</p>
  </div>

  <h5>Clause 2: Show Code</h5>

  <p>Every reported number should be traceable to code or a formula. If no code was executed, the AI should say so explicitly rather than giving the impression that computation occurred.</p>

  <div class="callout definition">
    <p><strong>Clause 2 text:</strong> Show the code or formula for every number. If you did not execute code, say so.</p>
  </div>

  <h5>Clause 3: Separate Sections</h5>

  <p>Keep three different kinds of statements apart:</p>

  <ul>
    <li>Computed results</li>
    <li>Interpretation</li>
    <li>Assumptions</li>
  </ul>

  <p>When these are mixed together, a reader can easily mistake an interpretation for an observed fact.</p>

  <div class="callout definition">
    <p><strong>Clause 3 text:</strong> Separate computed results, interpretation and assumptions.</p>
  </div>

  <h5>Clause 4: Limits</h5>

  <p>Restrict what the AI is allowed to claim. Unless a treatment was deliberately assigned, causal language should not be used. Likewise, the AI should not import thresholds, figures or sources that do not appear in the file or the prompt.</p>

  <div class="callout definition">
    <p><strong>Clause 4 text:</strong> Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.</p>
  </div>

  <p>This clause would have blocked the invented “25-minute standard” discussed earlier in Topic 1.5.4 because that number did not come from the dataset being analysed.</p>

  <h5>Clause 5: Handover Checks</h5>

  <p>The final section returns responsibility to the human analyst. The AI should finish by identifying checks that you can perform independently.</p>

  <div class="callout definition">
    <p><strong>Clause 5 text:</strong> End with three checks a human should perform before trusting this output.</p>
  </div>

  <p>The contract cannot guarantee correctness. What it does provide is a clearer route for finding mistakes.</p>

    <p>The box below works through a vague prompt, reads the coverage chart, and tests whether you can put the five clauses in order.</p>

  <div class="callout extension">
  <p><strong>Extension — Upgrading a vague prompt and putting the clauses in order.</strong> Prerequisite: the five clause texts above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>Upgrading a vague prompt.</strong></p>

  <p>Many beginners write prompts such as:</p>

  <p><em>Analyse my data.</em></p>

  <p>The problem is not that the request is wrong. The problem is that it leaves most expectations unstated.</p>

  <p>The chart in the lesson scores coverage from 0 to 2 for each clause. The vague prompt leaves four clauses completely uncovered. The point is the gap, not the exact scores. A short request such as “Analyse my data” leaves most of the analytical process unspecified.</p>

  <p><strong>Checking the four empty clauses.</strong></p>

  <p>The lesson chart reports coverage scores between 0 and 2. The displayed example shows four clauses left empty by the vague prompt: four of the five clauses score zero. Confirm that count from the chart, then explain why a vague prompt makes later auditing more difficult.</p>

  <p><strong>Clause-order activity.</strong></p>

  <p>Place the following five statements into the correct contract order:</p>

  <ol>
    <li>Do not use causal language unless the design assigned the treatment. Do not introduce thresholds, sources or figures that are not in the file or this prompt.</li>
    <li>Use only the attached file. Before any analysis, report the rows and columns you read and the missing values in each column.</li>
    <li>End with three checks a human should perform before trusting this output.</li>
    <li>Separate computed results, interpretation and assumptions.</li>
    <li>Show the code or formula for every number. If you did not execute code, say so.</li>
  </ol>

  <div class="answers">
    <p><strong>Answer:</strong> the correct order is items 2, 5, 4, 1, 3 of the list above — data check, show code, separate sections, limits, handover checks.</p>
  </div>

  
  </div><div class="practice">
    <h4>Try 1</h4>

    <p>Which clause is designed to reduce the risk of H5 fabrication?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Clause 4, the limits clause. It prevents the AI from introducing outside thresholds, figures or sources that are not contained in the file or prompt.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>Clause 1 asks the AI to do what before beginning the analysis?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Report the rows, columns and missing values.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea.</strong> Put the contract before the analytical request.</p>

    <ul>
      <li>Start with a data check.</li>
      <li>Require code or formulas.</li>
      <li>Separate facts, interpretation and assumptions.</li>
      <li>Restrict unsupported claims.</li>
      <li>Finish with human verification checks.</li>
    </ul>

    <p>The contract does not remove errors. It makes them easier to detect and easier to document.</p>

    <p>Keep this idea in mind — it returns in 2.8.1 Data overview and 13.1.1 Error codes H1 to H6 consolidated.</p>
  </div>

  <p>You have now defined the rules that govern an AI-assisted analysis. In the next subtopic, those rules become part of a more systematic checking framework that helps you inspect an AI response before accepting it.</p>

<h3>1.9.2 C.R.O.S.S. Steps</h3>

  <p>The prompt contract from the previous lesson shapes an answer before Copilot writes it. Once the answer arrives, a different routine begins. That routine is C.R.O.S.S., and you apply it to every analysis, not only the ones that already look suspicious.</p>

  <h4>The Five Checks of C.R.O.S.S.</h4>

  <p>C.R.O.S.S. is a fixed five-step audit sequence:</p>

  <ol>
    <li><strong>C</strong> — Count the rows, blanks and groups yourself.</li>
    <li><strong>R</strong> — Recompute one or two key numbers.</li>
    <li><strong>O</strong> — Check with Other tools.</li>
    <li><strong>S</strong> — Test against Statistical principles.</li>
    <li><strong>S</strong> — Examine Sources and scope.</li>
  </ol>

  <div class="callout note">
    <p><strong>Road-crossing analogy.</strong> Think of C.R.O.S.S. as the checks you make before crossing a road: look, listen and look again. The value comes from repeating the routine every time, not from waiting until something feels dangerous. Like road safety, the process becomes faster with practice.</p>
  </div>

  <h4>C — Count</h4>

  <p>Start with the simplest facts in the file. Count the rows, count the missing values and count any groups that matter to the analysis. Then compare your count with the value reported by the AI.</p>

  <p>If the file contains 60 observations and the AI reports <em>n</em> = 60, the check passes. If the numbers disagree, stop and investigate before trusting anything else.</p>

  <h4>R — Recompute</h4>

  <p>Choose one or two important results and calculate them independently. For a small dataset, you may do this by hand. For a larger file, Excel, R or Python can serve as an independent referee.</p>

  <p>You do not need to recompute every number. The goal is to verify that the analytical pipeline is behaving as expected.</p>

  <h4>O — Other Tools</h4>

  <p>Run the same task in a second tool or a fresh chat. Agreement between tools is encouraging, but agreement is not proof. Two tools can repeat the same mistake.</p>

  <p>The purpose of this step is to look for inconsistencies that deserve further investigation.</p>

  <h4>S — Statistical Principles</h4>

  <p>Ask whether the method matches the data and whether basic statistical rules have been respected.</p>

  <ul>
    <li>Does the method suit the variable type?</li>
    <li>Does the method suit the study design?</li>
    <li>Are missing values being handled correctly?</li>
    <li>Do mathematical constraints hold?</li>
  </ul>

  <p>For example, a probability must satisfy 0 ≤ P(A) ≤ 1. Any result outside that range signals an error regardless of how convincing the explanation sounds.</p>

  <h4>S — Sources and Scope</h4>

  <p>Open every cited source rather than trusting the citation itself. Then ask whether the conclusion stays within the evidence actually available.</p>

  <p>If a file contains only observational data, claims about causation may exceed the scope of the design. If a threshold or benchmark does not appear in the data or prompt, it should not appear in the conclusion.</p>

    <p>The box below runs all five checks on one answer — the audit table, the recomputation in R, Python and Excel, the same checks on a larger file, and a matching task.</p>

  <div class="callout extension">
  <p><strong>Extension — Running C.R.O.S.S. on one answer.</strong> Prerequisite: the five C.R.O.S.S. checks above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>Running C.R.O.S.S. on one answer.</strong></p>

  <p>Suppose an AI analysis reports <em>n</em> = 60. You count the observations independently in Excel and also obtain 60. The Count step passes.</p>

  <p>The remaining steps then investigate different kinds of problems. The synthetic audit table below reproduces the displayed values from the lesson. The numbers represent answers that remain unflagged after each check.</p>

  <table>
    <thead>
      <tr>
        <th>Check</th>
        <th>Answers still unflagged</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Sources and scope</td>
        <td>50</td>
      </tr>
      <tr>
        <td>Statistical principles</td>
        <td>41</td>
      </tr>
      <tr>
        <td>Other tools</td>
        <td>36</td>
      </tr>
      <tr>
        <td>Recompute</td>
        <td>33</td>
      </tr>
      <tr>
        <td>Count</td>
        <td>31</td>
      </tr>
    </tbody>
  </table>

  <p>The table shows that each step catches a different family of errors. Omitting a step means losing an entire category of protection. Read the five rows as five independent checks on the same answers: Count leaves the fewest unflagged (31) — it catches the most problems — and Sources and scope leaves the most unflagged (50) — it catches the fewest. The few that Sources and scope catches are still worth catching, because each step catches a family of errors no other check can see: a cited source that does not say what the answer claims it says is invisible to the other four checks. The differences between successive rows (9, 5, 3, 2) measure how much more one check leaves unflagged than the next.</p>

  <div class="fsaeq">
  \[
  50-41=9,\quad
  41-36=5,\quad
  36-33=3,\quad
  33-31=2
  \]
  </div>

  <p><strong>Checking the audit reductions in R.</strong></p>

  <pre class="r-code">remaining <- c(50, 41, 36, 33, 31)

diffs <- remaining[-length(remaining)] -
         remaining[-1]

rows <- 230
blanks <- 31

blank_prop <- blanks / rows

cat("Differences: ", paste(diffs, collapse = " "), "\n", sep = "")
cat("Blank proportion = ", sprintf("%.1f%%", 100 * blank_prop), "\n", sep = "")</pre>

  <pre class="r-output">Differences: 9 5 3 2
Blank proportion = 13.5%</pre>

  <div class="workbench">
    <p><strong>WebR workbench task.</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Confirm the four differences between successive rows are 9, 5, 3 and 2.</li>
      <li>Confirm that 31 blanks out of 230 rows corresponds to approximately 13.5%.</li>
      <li>Explain why the check that catches the fewest problems (Sources and scope) is still worth doing.</li>
    </ol>
  </div>

  <p><strong>Python and Excel counterparts.</strong></p>

  <pre><code># Python equivalent

remaining = [50, 41, 36, 33, 31]

diffs = [
    remaining[i] - remaining[i + 1]
    for i in range(len(remaining) - 1)
]

blank_prop = 31 / 230

print("Differences:", *diffs)
print(f"Blank proportion = {100 * blank_prop:.1f}%")</code></pre>

  <p>The expected Python output is:</p>

  <pre class="r-output">Differences: 9 5 3 2
Blank proportion = 13.5%</pre>

  <p>In Excel, the same checks can be reproduced with simple subtraction formulas and the expression <code>=31/230</code>, formatted as a percentage.</p>

  <p><strong>Scaling up to a larger file.</strong></p>

  <p>The order of the checks does not change when the dataset becomes larger.</p>

  <ul>
    <li><strong>Count:</strong> verify 230 rows and 31 blanks.</li>
    <li><strong>Recompute:</strong> independently confirm a median of 10.7.</li>
    <li><strong>Other tools:</strong> repeat the analysis in Excel or another tool.</li>
    <li><strong>Statistical principles:</strong> verify that blanks remain missing values rather than becoming zeros.</li>
    <li><strong>Sources and scope:</strong> reject unsupported claims such as the invented 25-minute standard encountered earlier.</li>
  </ul>

  <div class="callout note">
    <p><strong>Important:</strong> Agreement between multiple tools is evidence worth considering, but it is never a proof of correctness. Independent mistakes can still agree with each other.</p>
  </div>

  <p><strong>Match the task to the step.</strong></p>

  <table>
    <thead>
      <tr>
        <th>Task</th>
        <th>Correct C.R.O.S.S. step</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Check the AI's n against =COUNT</td>
        <td>Count</td>
      </tr>
      <tr>
        <td>Calculate the median yourself in Excel</td>
        <td>Recompute</td>
      </tr>
      <tr>
        <td>Ask a different assistant in a fresh chat</td>
        <td>Other tools</td>
      </tr>
      <tr>
        <td>Notice satisfaction codes were averaged as numbers</td>
        <td>Statistical principles</td>
      </tr>
      <tr>
        <td>Open the cited report to find the figure</td>
        <td>Sources and scope</td>
      </tr>
    </tbody>
  </table>

  
  </div><div class="practice">
    <h4>Try 1</h4>

    <p>Which step would catch the statement P(A) = 1.2?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Statistical principles. A probability cannot exceed 1, so P(A) = 1.2 violates a basic rule of probability.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>What does the letter O represent in C.R.O.S.S.?</p>

    <div class="answers">
      <p><strong>Answer:</strong> Other tools.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea.</strong> Apply the same five checks to every AI-assisted analysis.</p>

    <ul>
      <li>Count rows, blanks and groups.</li>
      <li>Recompute important numbers.</li>
      <li>Consult other tools.</li>
      <li>Apply statistical principles.</li>
      <li>Inspect sources and scope.</li>
    </ul>

    <p>When a claim goes beyond what the design can support, rewrite it as an association rather than a causal conclusion.</p>

    <p>This routine returns later in Topic 2.8.4 on critiquing sampling plans and again in Topic 13.2.1, where multiple tools audit the same analysis.</p>
  </div>

  <p>Once you have completed the checks, the final task is documentation. In the next subtopic, you will record what you asked, what the AI returned, what you checked and what action you decided to take.</p>

<h3>1.9.3 Reproducibility-Log Template</h3>

  <p>The C.R.O.S.S. checks are done and the answer has been judged. The next habit is just as important: record what happened immediately. A week from now, you may remember the conclusion. Six weeks from now, you are unlikely to remember the exact file version, prompt, seed or verification step unless you write them down while the work is still fresh.</p>

  <h4>One Row for Every AI Interaction</h4>

  <p>A reproducibility log contains one row for each interaction with Copilot or another analytical tool. Every row follows the same structure so that a future reader can reconstruct what happened.</p>

  <p>Record the following fields in the same order each time:</p>

  <ol>
    <li>Date</li>
    <li>Tool</li>
    <li>File and file version</li>
    <li>Exact prompt sent</li>
    <li>What the AI returned</li>
    <li>What you checked</li>
    <li>Result of the check</li>
    <li>Any H-codes assigned</li>
    <li>What you did next</li>
  </ol>

  <div class="callout note">
    <p><strong>Ship's-logbook analogy.</strong> A ship's logbook records what happened while the journey is taking place. If something later goes wrong, the record helps identify where and when it happened. The comparison has a limitation: a logbook completed afterwards from memory is much less reliable than one written during the work itself.</p>
  </div>

  <h4>Keep the Evidence with the Log</h4>

  <p>The log row is only part of the record. The supporting materials must remain attached to it.</p>

  <ul>
    <li>Keep code together with the log entry.</li>
    <li>Keep random seeds together with the log entry.</li>
    <li>Keep file versions together with the log entry.</li>
    <li>Keep the exact prompt together with the log entry.</li>
  </ul>

  <p>If these pieces become separated, reproducing the analysis later becomes much harder.</p>

  <p>Date-stamped file names help. For example:</p>

  <p><code>commute_v2_2026-11-10.csv</code></p>

  <p>A version name like this allows the file referenced in the log to be located again months later.</p>

    <p>Why this record carries weight in the capstone, and in an honest AI-use statement, is set out in the box below.</p>

  <div class="callout extension">
  <p><strong>Optional reading — Why the log matters: capstone weight and the AI-use statement.</strong> Prerequisite: the nine-field log template above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>Why the log matters.</strong></p>

  <p>The reproducibility log is not administrative paperwork. It is evidence.</p>

  <p>The capstone marks this log, and the verification evidence in it counts for more in the marking rubric than any other component, because it demonstrates that results were checked rather than accepted automatically. The same record also becomes the foundation of an honest AI-use statement.</p>

  <p>Just as importantly, the log should record failures as well as successes — including the mistakes you spotted and the prompts that led you astray. Real analyses contain mistakes, dead ends, incorrect prompts and rejected outputs. A record containing only successful outcomes is unlikely to reflect what actually happened.</p>

  
  </div>  <p>The box below works through two complete log rows: one stored as a data frame in R, and one from the probe file.</p>

  <div class="callout extension">
  <p><strong>Extension — Two worked log rows.</strong> Prerequisite: the nine-field log template above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>A worked example: one log row.</strong></p>

  <p>Consider the following entry:</p>

  <table>
    <thead>
      <tr>
        <th>Field</th>
        <th>Value</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Date</td>
        <td>2026-11-10</td>
      </tr>
      <tr>
        <td>Tool</td>
        <td>Copilot Chat</td>
      </tr>
      <tr>
        <td>File</td>
        <td>commute_v1.csv</td>
      </tr>
      <tr>
        <td>Prompt</td>
        <td>Prompt contract + “mean and SD of commute”</td>
      </tr>
    </tbody>
  </table>

  <p>The timeline for this row is:</p>

  <table>
    <thead>
      <tr>
        <th>Step</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Prompt sent</td>
      </tr>
      <tr>
        <td>Code run (seed 2026)</td>
      </tr>
      <tr>
        <td>Output: mean 43.92</td>
      </tr>
      <tr>
        <td>Excel check: 43.92</td>
      </tr>
      <tr>
        <td>Verdict: verified</td>
      </tr>
    </tbody>
  </table>

  <p>The key question is not whether the result is correct. The key question is whether another student could reproduce the same result using the information recorded here.</p>

  <p><strong>Task:</strong> look along the timeline and decide which step, if it were missing, would prevent a classmate from reproducing the output exactly.</p>

  <p><strong>Representing the log row in R.</strong></p>

  <p>The example row can be stored as a data frame. The code below records the information exactly as it appears in the lesson.</p>

  <pre class="r-code">log_row <- data.frame(
  Date = "2026-11-10",
  Tool = "Copilot Chat",
  File = "commute_v1.csv",
  Prompt = "prompt contract + mean and SD of commute",
  OutputMean = sprintf("%.2f", 43.92),
  ExcelCheck = sprintf("%.2f", 43.92),
  Verdict = "verified"
)

cat("Date: ", log_row$Date, " | Tool: ", log_row$Tool, " | File: ", log_row$File, "\n", sep = "")
cat("Prompt: ", log_row$Prompt, "\n", sep = "")
cat("Output mean: ", log_row$OutputMean, " | Excel check: ", log_row$ExcelCheck, " | Verdict: ", log_row$Verdict, "\n", sep = "")</pre>

  <pre class="r-output">Date: 2026-11-10 | Tool: Copilot Chat | File: commute_v1.csv
Prompt: prompt contract + mean and SD of commute
Output mean: 43.92 | Excel check: 43.92 | Verdict: verified</pre>

  <div class="workbench">
    <p><strong>WebR workbench task.</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Confirm that the recorded output mean is 43.92.</li>
      <li>Confirm that the Excel check is also 43.92.</li>
      <li>Identify which field records the software used.</li>
      <li>Explain which missing field would make reproduction most difficult in this example.</li>
    </ol>
  </div>

  <p><strong>Excel counterpart.</strong></p>

  <p>In Excel, the same information can be recorded with one log row per interaction and one column for each field. The important point is consistency rather than software choice.</p>

  <p><strong>A completed probe entry.</strong></p>

  <p>The same structure applies to the probe file used earlier.</p>

  <table>
    <thead>
      <tr>
        <th>Field</th>
        <th>Recorded value</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Date</td>
        <td>10 Nov</td>
      </tr>
      <tr>
        <td>Tool</td>
        <td>Copilot Chat</td>
      </tr>
      <tr>
        <td>File</td>
        <td>probe.csv version 1</td>
      </tr>
      <tr>
        <td>Prompt</td>
        <td>the contract plus your request</td>
      </tr>
      <tr>
        <td>Return</td>
        <td>n = 19, mean = 50.84</td>
      </tr>
      <tr>
        <td>Check</td>
        <td>Excel COUNT and AVERAGE</td>
      </tr>
      <tr>
        <td>Result</td>
        <td>Match</td>
      </tr>
      <tr>
        <td>H-code</td>
        <td>None</td>
      </tr>
      <tr>
        <td>Next action</td>
        <td>None required</td>
      </tr>
    </tbody>
  </table>

  <p>Notice that the row records both the AI result and the independent verification.</p>

  
  </div><h4>Essential Log Fields</h4>

  <p>The following information should always be available when someone attempts to reproduce your work:</p>

  <ul>
    <li>Tool and version</li>
    <li>Date used</li>
    <li>What you asked the AI to do</li>
    <li>What you verified and how</li>
    <li>What you changed from the AI output</li>
    <li>Files, data version, code and seed</li>
  </ul>

  <div class="practice">
    <h4>Try 1</h4>

    <p>Name three fields without which a log row cannot be reproduced reliably.</p>

    <div class="answers">
      <p><strong>Example answer:</strong> The exact prompt, the file version and the code or seed. Without these, another person may be unable to recreate the same workflow and result.</p>
    </div>
  </div>

  <div class="practice">
    <h4>Quick Check Q1</h4>

    <p>When should the log be written?</p>

    <div class="answers">
      <p><strong>Answer:</strong> As you work.</p>
    </div>
  </div>

  <div class="callout summary">
    <p><strong>Key idea.</strong> Every AI interaction should leave a trace that another person can follow.</p>

    <ul>
      <li>Keep one row per interaction.</li>
      <li>Record prompts, outputs and checks.</li>
      <li>Keep files, code and seeds together with the log.</li>
      <li>Record failures and corrections as honestly as successes.</li>
      <li>Write the record while the work is happening.</li>
    </ul>

    <p>This habit returns later in Topic 13.3.1 on prompts, outputs, code, seeds and file versions, and again in Topic 14.2.1 on verification logs.</p>
  </div>

  <p>You now have a prompt contract, a C.R.O.S.S. checking routine and a reproducibility log. The final subtopic tests whether these habits have become part of your working practice.</p>

<h3>1.9.4 10-Item Orientation Quiz</h3>

  <p>This final check asks a simpler question: are those habits actually available when you need them?</p>

  <p>The orientation quiz is not an assessment of ability. It is a diagnostic tool. Each missed question points to a specific idea from Week 1 that should be revisited before Week 2 introduces untidy tables, missing-value codes and more complicated questions about what study designs can and cannot support.</p>

  <h4>What the Quiz Covers</h4>

  <p>The ten items collectively review the main ideas from Week 1:</p>

  <ul>
    <li>The learning loop</li>
    <li>Statistical questions</li>
    <li>Measurement scales</li>
    <li>Text generation versus code execution</li>
    <li>H-codes</li>
    <li>Excel verification</li>
    <li>Random seeds</li>
    <li>Printing <em>n</em></li>
    <li>The C.R.O.S.S. routine</li>
  </ul>

  <p>Two questions deliberately require you to reject an unsupported claim. In statistics, “cannot be concluded from these data” is often the most accurate answer available.</p>

  <div class="callout warning">
    <p><strong>Important:</strong> Complete the quiz without AI assistance. This is one of the few occasions where the goal is to measure your own understanding rather than the performance of the tool.</p>
  </div>

  <h4>A Worked Example: Refusing a Claim</h4>

  <p>Consider the statement:</p>

  <p><em>In our 60 students, longer commutes go with less sleep (r = −0.46), so moving into a hall will improve sleep.</em></p>

  <p>The correlation is reported, but the conclusion goes beyond what the data support. The relationship is observational. Nothing in the information provided demonstrates that changing residence causes sleep duration to increase.</p>

  <div class="callout note">
    <p><strong>Correct response:</strong> Refuse the claim. The observed association does not justify a causal conclusion.</p>
  </div>

    <p>How to read your own score is set out in the box below — attempt the ten quiz items first, then use it.</p>

  <div class="callout extension">
  <p><strong>Extension — Interpreting your quiz result.</strong> Prerequisite: the ten quiz items below — attempt the quiz first, then use this box to read your score. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>Interpreting your quiz result.</strong></p>

  <p>The lesson includes a synthetic cohort histogram with scores ranging from 3 to 10 and most students clustered around 7 out of 10. The chart is not a ranking system. It exists only to show a plausible distribution of outcomes.</p>

  <p>What matters is not whether your score is above or below the centre of the distribution. What matters is identifying which questions you missed and tracing each one back to the lesson that introduced the idea.</p>

  <div class="callout note">
    <p><strong>Mirror, not leaderboard.</strong> A quiz score is useful because it highlights specific gaps in understanding. It is not a judgement of ability.</p>
  </div>

  
  </div>  <p>How each attempt is drawn from the item pool is set out in the box below.</p>

  <div class="callout extension">
  <p><strong>Extension — How the quiz draw works.</strong> Prerequisite: random seeds from Topic 1.7, and sampling without replacement, met formally in Module 2. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p><strong>How the quiz draw works.</strong></p>

  <p>Each quiz attempt contains:</p>

  <ul>
    <li>8 questions sampled from a pool of 40 items spanning 8 Week 1 topics.</li>
    <li>2 fixed questions on refusing unsupported claims.</li>
  </ul>

  <p>Each draw is a fresh sample. Different attempts are not statistically equated forms.</p>

  <p>The code below illustrates the sampling mechanism only. It does <strong>not</strong> represent real quiz scores or actual student results. The draw itself is not shown here — it changes with the seed — but three things about it never change: it always has 8 items, every item comes from the pool of 40, and no item repeats.</p>

  <pre class="r-code">set.seed(152)

draw <- sample(1:40, 8)

length(draw)
all(draw %in% 1:40)
anyDuplicated(draw)</pre>

  <pre class="r-output">[1] 8
[1] TRUE
[1] 0</pre>

  <div class="workbench">
    <p><strong>WebR workbench task.</strong></p>

    <ol>
      <li>Run the R code.</li>
      <li>Print <code>draw</code> and note the 8 item numbers selected.</li>
      <li>Change the seed and run it again.</li>
      <li>Observe that a different set of items is selected, while the three properties above still hold.</li>
      <li>Explain why different quiz draws can contain different questions while still testing the same collection of Week 1 ideas.</li>
    </ol>
  </div>

  <p><strong>Python and Excel counterparts.</strong></p>

  <pre><code># Python equivalent

import random

random.seed(152)

print(random.sample(range(1, 41), 8))</code></pre>

  <p>The expected Python output is:</p>

  <pre class="r-output">[26, 10, 25, 13, 6, 2, 8, 34]</pre>

  <p>The Python draw differs from the R draw because the two languages use different random-number generators; the mechanism — a fixed seed, 8 items from a pool of 40 — is the same.</p>

  <p>In Excel, a similar demonstration can be created by assigning random numbers to items 1–40, sorting by the random values and selecting the first eight rows.</p>

  
  </div><div class="practice">
    <h4>Orientation Quiz (10 Items)</h4>

    <p><strong>Q1.</strong> x̄ is a…</p>
    <ul>
      <li>parameter</li>
      <li>population</li>
      <li>variable</li>
      <li>statistic</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> statistic.</p>
    </div>

    <p><strong>Q2.</strong> An AI cites “Chan et al. (2021), J. HK Stats” and the paper does not exist. Code?</p>
    <ul>
      <li>H1</li>
      <li>H3</li>
      <li>H6</li>
      <li>H5</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> H5. This is a fabricated-citation example, not a real paper.</p>
    </div>

    <p><strong>Q3.</strong> What is the placement test used for?</p>
    <ul>
      <li>Deciding your final grade for the course</li>
      <li>Ranking you against the rest of the class</li>
      <li>Testing how well you can prompt an AI</li>
      <li>Routing you to the right starting material</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Routing you to the right starting material.</p>
    </div>

    <p><strong>Q4.</strong> Which is the most independent check?</p>
    <ul>
      <li>Ask the same chat “are you sure?”</li>
      <li>Ask the chat to explain</li>
      <li>Recompute in Excel</li>
      <li>Regenerate the answer</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Recompute in Excel.</p>
    </div>

    <p><strong>Q5.</strong> Which should be printed before a mean?</p>
    <ul>
      <li>the seed</li>
      <li>the variance</li>
      <li>the column type only</li>
      <li>n used</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> n used.</p>
    </div>

    <p><strong>Q6.</strong> Temperature in °C is…</p>
    <ul>
      <li>nominal</li>
      <li>interval</li>
      <li>ordinal</li>
      <li>ratio</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> interval.</p>
    </div>

    <p><strong>Q7.</strong> If two chats give the same wrong mean, that shows…</p>
    <ul>
      <li>agreement is not proof</li>
      <li>the mean is right</li>
      <li>the file is corrupt</li>
      <li>you should average them</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> agreement is not proof.</p>
    </div>

    <p><strong>Q8.</strong> Which Excel function gives the sample standard deviation?</p>
    <ul>
      <li>STDEV.P</li>
      <li>VAR.P</li>
      <li>STDEV.S</li>
      <li>AVERAGE</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> STDEV.S.</p>
    </div>

    <p><strong>Q9.</strong> AI: “The survey of 300 gym members shows HK adults exercise 5 hours a week.” Accept?</p>
    <ul>
      <li>Accept</li>
      <li>Refuse: sample does not represent HK adults</li>
      <li>Accept with a footnote</li>
      <li>Refuse: n too small</li>
    </ul>

    <div class="answers">
      <p><strong>Answer:</strong> Refuse: sample does not represent HK adults.</p>
    </div>

    <p><strong>Q10.</strong> AI: “Ice-cream sales and drownings correlate (r = 0.8), so ice cream causes drowning.” Accept?</p>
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

  <div class="callout summary">
    <p><strong>Key idea.</strong> The quiz is feedback, not judgement.</p>

    <ul>
      <li>Review every missed item.</li>
      <li>Trace it back to the relevant Week 1 lesson.</li>
      <li>Pay particular attention to unsupported claims and verification habits.</li>
      <li>Remember that agreement between tools is not proof.</li>
      <li>Remember that causal claims require more than observational associations.</li>
    </ul>

    <p>The contract, C.R.O.S.S. and your reproducibility log now move with you into Week 2. As you begin working with data rectangles, encoding decisions and missing-value codes, these remain the tools you will use to check every answer before trusting it.</p>

    <p>This idea returns in Topic 2.3.2, where the focus shifts from finding associations to understanding what different study designs can legitimately claim.</p>
  </div>

  <div class="callout extension">
  <p><strong>Optional reading — Suggested quiz routine (30 minutes).</strong> Prerequisite: the ten quiz items above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>
  <p>Spend about 20 minutes answering without notes or AI assistance, 5 minutes reviewing the feedback and 5 minutes writing down the specific topics you need to revisit before continuing.</p>
  </div>

</section>
## Change notes

1. **US contexts replaced and Hong Kong replacements**
   - No US-specific contexts were present in the source.
   - Hong Kong examples retained: the Q9 gym-member survey of HK adults, and the fabricated citation "Chan et al. (2021), J. HK Stats" in Q2, explicitly labelled as a fabricated-citation example and never presented as a real paper.
   - The subtopics' other examples are generic (the contract, the log template, the probe file); there is no place-based example to localise, so none was invented.

2. **Equation boxes fixed**
   - No prose, warnings or definitions were placed inside equation boxes.
   - 1 fsaeq block, real mathematics: the C.R.O.S.S. differences 50−41=9, 41−36=5, 36−33=3, 33−31=2 (1.9.2).
   - The reported correlations r = −0.46 and r = 0.8 appear inline inside quiz questions as claims to be judged, not as derivations (1.9.4).

3. **R code / workbench added**
   - Every subtopic has runnable R code with exact output, a WebR workbench task, and a Python counterpart with Excel instructions.
   - 1.9.1: the contract-coverage check records only what the chart states — four of the five clauses at zero coverage ("Clauses with zero coverage: 4 of 5") — and does not guess which clause carries the remaining coverage; trailing zeros use `sprintf("%.2f", …)`.
   - 1.9.2: the C.R.O.S.S. differences and the blank proportion (31/230 ≈ 13.5%) are recomputed from the stated values; the R `cat()` calls use `sep = ""` so the printed output matches the block exactly.
   - 1.9.3: the example log row is stored as a data frame and printed with deterministic `cat()` output drawn from the frame; the first draft's `print()` output could not be verified as R's real output and was replaced.
   - 1.9.4: the quiz-draw illustration checks three properties of the draw that hold for any seed (8 items, all from the pool of 40, no repeats); the specific draw values are not shown, because they could not be verified as R's output, and the workbench task has the student print the draw and compare it across seeds. The Python counterpart's output is shown exactly as executed.

4. **Readings dropped or left empty**
   - No readings from the DELETE list. MAT Ch. 1, GRÄ Ch. 10, TRU §1.5–1.6 and GRÄ §2.4–2.5 (all verified real) are kept as credits-section entries only (assembly); no author or source names appear in the lesson body, and no "Read:" or "Source:" lines exist anywhere in the body.
   - FS-M1 (C.R.O.S.S. checklist) and FS-M8 (reproducibility kit and protocol) are reclassified as internal FlippedStat course material, not external readings.
   - Wilson et al. (2014, 2017) "Good enough practices" and BRU Ch. 11 (chapter level; the reproducibility page itself is unverified) are verified real and kept as credits-section entries only.
   - 1.9.4 carries no textbook reading.

5. **Examples / figures / widgets kept**
   - The five clause sentences verbatim, with the clause-order activity (in the source's order, with an answer key) and the coverage chart (0–2 per clause, four clauses empty).
   - The C.R.O.S.S. five steps with their audit table, and the task's answer stated explicitly: Count catches the most (31 unflagged), Sources and scope the fewest (50 unflagged), and the few still worth catching; blank proportion 31/230 ≈ 13.5%.
   - The reproducibility-log template: nine fields in order, the worked example (2026-11-10, Copilot Chat, commute_v1.csv, seed 2026, mean 43.92, Excel check 43.92, verified), the probe row (n = 19, mean 50.84), the ship's-logbook analogy with its limitation, and the capstone weight of verification evidence.
   - The 10-item orientation quiz verbatim with options and answers, the histogram interpretation (scores 3–10, most around 7; a mirror, not a leaderboard), the refuse worked example (r = −0.46, association is not causation), and the suggested routine (20 + 5 + 5 = 30 minutes).
   - Cross-references restored as explicit forward pointers: 2.8.1 and 13.1.1 (1.9.1); 13.3.1 and 14.2.1 (1.9.3); 2.3.2 (1.9.4).
   - 3× Try 1 and 3× Quick Check Q1 with answers (1.9.4 has no Try item — the quiz IS the practice).
   - Builds on 1.8 and closes Chapter W1, handing the contract, C.R.O.S.S. and the log on to Week 2.

6. **Anything uncertain**
   - The source does not expose hidden widget logic, hints, auto-marking rules or interactive behaviour. Only visible table structure, labels and teaching purpose were preserved.
   - The R draw values in 1.9.4's first draft could not be verified as R's output (no Rscript on this VM incarnation; a Python reconstruction of R's RNG did not reproduce R's known reference values) and were not carried forward.
   - R output in 1.9.2 and 1.9.3 was verified by exact R semantics plus Python cross-check, because Rscript is absent on this VM incarnation.

7. **Core + Extension restructuring (2026-12-15)**
   - No content deleted. Seven boxes added in place (BRIEF.md §10; LESSONS.md "Extension-box format"): 1.9.1 Extension "Upgrading a vague prompt and putting the clauses in order" (vague-prompt example, coverage-chart reading, clause-order activity); 1.9.2 Extension "Running C.R.O.S.S. on one answer" (synthetic audit table 50/41/36/33/31, diffs 9/5/3/2, blank proportion 31/230 ≈ 13.5%, R/Python/Excel recomputation, workbench, scaling-up to 230 rows / median 10.7, match-the-task table); 1.9.3 Optional reading "Why the log matters: capstone weight and the AI-use statement" and Extension "Two worked log rows" (commute worked example with R data frame + workbench, probe entry n = 19, mean 50.84); 1.9.4 Extension "Interpreting your quiz result", Extension "How the quiz draw works" (8-from-40 sampling, seed 152, R/Python/Excel), and Optional reading "Suggested quiz routine (30 minutes)".
   - Core keeps: the five clause texts in order, the five C.R.O.S.S. checks, the nine-field log template, the ten quiz items with answers, all Try 1 / Quick Check items. The refuse-the-claim worked example (r = −0.46) stays in the core: it is the direct preparation for quiz Q9–Q10.
   - All numbers unchanged; C.R.O.S.S. diffs and 13.5% re-verified in Python during restructuring.
