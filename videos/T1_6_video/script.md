# Script — T1_6_video (Topic 1.6, Count First: Blanks Stay Blank)

Narration: English TTS (series voice, speeds 84-86 in beats.csv); public release pending Kan. No website link.
One insight: Excel verification starts by counting; blanks stay blank, so AVERAGE divides by COUNT of recorded scores, not rows.
Beats retimed to measured TTS + ~1.0s natural pause; total 241.1s.

## B00 (title, 4.0s, deck F2 (fs16-1))
(no narration)

## B01 (hook, 18.4s, deck F72 (fs16-34), F2 (fs16-1))
Spot the flaw in this sheet. Twenty rows sit here, yet two score cells hold nothing at all. A polished reply still claims fifty four point one five across twenty students. Which cells did that denominator quietly invent?

## B02 (predict, 15.6s, deck F1 (fs16-predict-core))
Pause and commit. When we average these scores, should the divisor be eighteen or twenty? And if somebody types nought into each empty cell, will that average climb or sink?

## B03 (build, 18.3s, deck F4 (fs16-2))
Rewind, and let the grid answer. I select the score range, then type COUNT into the formula bar. Watch only numbered cells light up. Eighteen answer back. The two hollow cells stay dark, because nothing was recorded there.

## B04 (build, 21.1s, deck F4 (fs16-2), F5 (fs16-3))
Now interrogate the emptiness itself. COUNTBLANK returns two. COUNTA, counting anything present, also gives eighteen for scores, while the identity column gives twenty rows. Eighteen plus two reconciles every row. Nothing is unaccounted for.

## B05 (build, 21.5s, deck F7 (fs16-5))
Only now may summarising begin. SUM gathers one thousand eighty three marks. AVERAGE then divides by the counted scores, eighteen, giving sixty point one seven. Median sixty one, lowest thirty three, highest eighty two: all describe those same eighteen.

## B06 (formalise, 22.2s, deck F51 (fs16-excel-targets), F38 (fs16-27), F75 (fs16-35))
Here is the verification moment. In a separate cell, I rebuild the result as SUM over COUNT. Sixty point one seven appears again, independently. Tracing precedents draws our eye back to the selected range. Two routes, one denominator, agreement earned.

## B07 (trap, 20.7s, deck F13 (fs16-10))
Test the sheet, though. Type the word absent into one empty cell. COUNTA rises to nineteen and COUNTBLANK falls to one, yet COUNT stays eighteen. The average refuses to budge. Text is present, but it is never a score.

## B08 (trap, 22.2s, deck F13 (fs16-10), F14 (fs16-11))
Now the dangerous edit. Type nought into both empty cells. Suddenly COUNT claims twenty numbers, and the average plunges to fifty four point one five. Nobody scored worse. We manufactured two failures. Undo, restore the blanks, and sixty point one seven returns.

## B09 (trap, 19.9s, deck F6 (fs16-4), F23 (fs16-17))
One subtler trap hides behind a formula returning empty text. That cell looks blank, yet COUNTA counts it, and COUNTBLANK counts it too. Appearance is not evidence. Inspect what a cell contains before trusting any count.

## B10 (build, 19.3s, deck EXTENSION (Sheets transfer))
A brief transfer note. These same COUNT, COUNTBLANK, SUM and AVERAGE formulas carry identical syntax into Google Sheets, with identical results here. The surrounding interface changes; the counting discipline must not.

## B11 (trap, 19.3s, deck F39 (fs16-28))
Your turn, unanswered. A synthetic clinic sheet lists ten appointments, eight waits recorded, plus two people still waiting. A polished claim averages fourteen point eight minutes over ten. Which denominator would you defend, and why?

## B12 (takeaway, 13.6s, deck F5 (fs16-3), F7 (fs16-5))
Remember the workbench rule. Count before averaging, keep missing cells missing, and make every denominator show itself. A blank is information, never a nought.

## B13 (credits, 5.0s, deck F2 (fs16-1))
(no narration)

