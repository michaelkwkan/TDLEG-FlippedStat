# Script — T1_7_video: Fresh Run, Honest Mean (workflow format, pilot v5 standard)

One insight: a printed mean is trustworthy only when the run is fresh and reproducible, with counts and blank rule printed before the result so the denominator can be checked. Deck-faithful; simulated generic editor+console (R and Python balanced); verbatim deck code/outputs; synthetic labels; no website link; no gated answers (sensor variant posed unanswered).

## B00 (title, 4.0s, deck F2 (fs17-2))

[No narration. Ambient bed.]

*Visual:* Title scene FlippedStat, Fresh Run, Honest Mean, Topic 1.7, soft pill logo plate

## B01 (hook, 19.7s, deck F1 (fs17-1), F5 (fs17-5))

Watch this console. Three scores go in, and sixty comes out, neat and plausible. Then I quietly add a fourth score, one hundred, and rerun only that line. The screen still says sixty. Is that number describing current memory, or an earlier run?

*Visual:* Simulated generic editor and console; scores typed, run, mean 60; fourth score added, data line rerun, stale 60 remains

## B02 (predict, 16.1s, deck F1 (fs17-1))

Pause and commit. Option one, sixty remains correct. Option two, seventy has already replaced it. Option three, nothing new has been calculated. Which state is the machine actually in?

*Visual:* Predict cards: still 60 / already 70 / nothing recalculated; question token hops

## B03 (trap, 24.6s, deck F3 (fs17-3), F6 (fs17-6), F7 (fs17-7), F9 (fs17-9))

Option three. The display kept an old answer, while memory now holds fifty, sixty, seventy, one hundred: four values, no fresh average. Rerunning would produce seventy, yet no warning appears. Restarting and running every line in order removes that hidden history. That gap is invisible from the page alone.

*Visual:* Page output 60 stale vs kernel tiles n=4; rerun reveals 70; restart sweep clears history

## B04 (build, 26.4s, deck F11 (fs17-11), F60 (fs17-52), F61 (fs17-53), F64 (fs17-56))

Now a synthetic quiz file, twenty rows, with two blank scores. In R, I type the deck's script: read the file, print column names, then rows, blanks and used count, before requesting any summary. Notice the blank-removal switch is written explicitly. The file itself is synthetic teaching data, so every row can be inspected.

*Visual:* Generic editor analysis.R simulated; deck R code typed line by line, run sweep, verbatim R console output streams

## B05 (build, 26.9s, deck F12 (fs17-12), F62 (fs17-54), F63 (fs17-55), F65 (fs17-57), F66 (fs17-58))

Python gets the same job, same order. Names first, counts next, summaries last. Its console agrees: twenty read, two blank, eighteen used; mean sixty point one seven, median sixty-one, spread ten point four six. Pandas quietly omitted blanks; printed counts expose that choice. Two languages, one denominator, same answer.

*Visual:* Generic editor analysis.py simulated; deck Python code typed, run sweep, verbatim Python console output; agreement seal

## B06 (build, 24.9s, deck F44 (fs17-41), F45 (fs17-42), F66 (fs17-58), F70 (fs17-62))

Here is the verification moment. Twenty row tiles, two hollow, leave eighteen scores. Their total, one thousand eighty-three, divided by eighteen, rebuilds sixty point one seven. Divide by twenty instead and fifty-four point one five appears: blanks smuggled in as zeroes. Reject that denominator.

*Visual:* 20 tiles, 2 hollow blanks separate; animated 1083/18=60.17 vs 1083/20=54.15 crossed

## B07 (formalise, 24.3s, deck F13 (fs17-13), F15 (fs17-14), F16 (fs17-15), F17 (fs17-16))

Before scaling up, test either program on five scores you can settle manually: forty-eight, fifty-four, sixty, sixty-two, seventy. It must return mean fifty-eight point eight, median sixty, and sample standard deviation eight point three two. Agreement here earns permission to trust the larger run.

*Visual:* Five score dots on number line; mean and median markers; hand values seal-checked

## B08 (trap, 24.6s, deck F46 (fs17-43), F47 (fs17-44), F49 (fs17-45), F67 (fs17-59))

Why insist on counts? Try sixty, seventy and one blank. R answers N A until instructed to omit missing values, then sixty-five on two observations. Pandas reaches sixty-five immediately. Neither default is automatically wrong; the danger is an invisible decision changing your method.

*Visual:* Same 60, 70, blank tiles split to R NA then na.rm 65.0 n=2 and pandas 65.0 n=2

## B09 (trap, 25.0s, deck F34 (fs17-33), F35 (fs17-34), F37 (fs17-36), F66 (fs17-58))

Reproducible still does not mean right. Seed forty-two produces different draw sequences in R and Python, because each generator starts differently. Worse, a script treating blanks as zeroes would faithfully reproduce fifty-four point one five every time. Repeatability certifies the procedure, never its denominator.

*Visual:* Seed 42 draw dots diverge R vs Python; reproducible 54.15 stamped wrong denominator

## B10 (formalise, 24.5s, deck F9 (fs17-9), F10 (fs17-10), F44 (fs17-41), F73 (fs17-64), F81 (fs17-70))

So make trust procedural. Restart clean, run from the first line downward, print names and counts before summaries, state how blanks are handled, then recompute or cross-check. Only then quote sixty point one seven, explicitly on eighteen of twenty rows. That sequence is the audit trail.

*Visual:* Editor replay: console clears, run sweep top to bottom, counts then mean, quotable 60.17 on n=18 seal

## B11 (trap, 18.9s, deck F53 (fs17-48), F54 (fs17-48b))

Your turn, unanswered. A synthetic air sensor should record ten hourly readings, but two hours are offline. What must a fresh script print before averaging, and what must you ask about when those gaps occurred? Decide before consulting the deck.

*Visual:* Ten hour tiles, two offline hollow; question pills; sensor variant posed unanswered, no mean shown

## B12 (takeaway, 14.4s, deck F81 (fs17-70))

A printed mean earns trust only after a fresh, ordered run, with its denominator visible. Counts first, result second; reproducibility is evidence, not decoration.

*Visual:* Takeaway serif centre stage, run-triangle seal, no link

## B13 (credits, 5.0s, deck F81 (fs17-70))

[No narration. Ambient bed.]

*Visual:* Credits logo plate plus FlippedStat by Department of Statistics and Data Science CUHK
