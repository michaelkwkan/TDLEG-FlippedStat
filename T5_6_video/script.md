# Script — T5_6_video: Swap the Denominator (Topic 5.6 Multiplication law and conditional probability, pilot v5)

One insight only: conditioning swaps the denominator — same numerator, different surviving world, so P(A|B) != P(B|A), catastrophically when rare. Synthetic/illustrative labels as in deck. No website link. Gated exercise answers not used. B13 EXTENSION posed unanswered. Narration: fresh English TTS avocado_v2:MAI_03 speed 87 (speed 93 measured 149 wpm speech, above the 130-145 gate, so regenerated slower), beats retimed to measured mp3 + 0.8s (predict +2.0s).

## B00 (title, 4.0s, deck titlepage)

[No narration. Ambient bed.]

*Visual:* Title: Swap the Denominator, Topic 5.6 Multiplication law and conditional probability, soft pill logo plate y=-1.15

## B01 (hook, 18.0s, deck fs56-when-the-swap-is-catastrophic-rare-events)

A synthetic factory runs one thousand machines. Only ten carry a fault, and nine of those trigger an alarm. The alarm sounds. Ninety percent faulty, surely? Hold that instinct; it is about to collide with a denominator.

*Visual:* Synthetic signpost; machine tokens, 10 faulty ringed, 9 alarm dots, bell icon pulses, 90% ? chip

## B02 (predict, 17.4s, deck fs56-predict-first, fs56-predict-first-4)

Commit to a number before any counting. Among machines with alarms sounding, what share truly carry a fault: near ninety percent, near half, or far below half? Point at one, then keep it in view.

*Visual:* Predict chips near 90% / near half / far below; ? token over alarm world; pause signpost

## B03 (build, 17.2s, deck fs56-predict-first, fs56-new-information-changes-the-denominator, fs56-answering-the-die-question-by-counting, fs56-conditioning-shrinks-the-sample-space, fs56-reading-the-conditioning-figure)

Start smaller. Roll a fair die, then learn the face landed even. Odd faces leave the room; two, four, six remain. Two of those three pass three, so the chance climbs from one half to two thirds.

*Visual:* Die faces 1-6 drop in; odd faces sink/fade out; surviving world bracket {2,4,6}; 4,6 glow; 3/6 morphs to 2/3

## B04 (formalise, 19.1s, deck fs56-definition-restrict-then-renormalise, fs56-reading-the-definition-carefully, fs56-reading-the-definition-carefully-continued)

That shrinking room is conditioning. Write A for the event we want, B for the news received. Divide their overlap by the whole surviving world. No surviving world, no conditional probability: division by zero stays undefined, never zero.

*Visual:* Venn A/B, overlap glows; MathTex P(A|B)=P(A cap B)/P(B) built term by term with highlights; P(B)>0 chip

## B05 (build, 19.5s, deck fs56-the-multiplication-law, fs56-example-two-aces-without-replacement)

Rearrange that fraction and paths multiply. Two aces, no replacement: four from fifty two, then three from fifty one, because the pack itself has changed. Product: one in two hundred twenty one, about zero point four five percent.

*Visual:* Deck stack shrinks 52 to 51; ace tokens 4 then 3; MathTex P(A cap B)=P(B)P(A|B) and 4/52 x 3/51 = 1/221 highlights

## B06 (build, 19.1s, deck fs56-predict-first-2, fs56-conditionals-live-in-two-way-tables, fs56-joint-marginal-and-conditional-probabilities, fs56-pass-rates-within-each-attendance-group, fs56-reading-the-pass-rate-figure, fs56-worked-reading-of-the-tutorial-table, fs56-association-is-not-yet-causation)

Now a synthetic class of two hundred. Attenders pass at eighty percent; non attenders at forty five. Overall, sixty two point five, between both groups, as weighted averages must sit. Association, yes; proof tutorials caused it, no.

*Visual:* Synthetic signpost; table cells 80/20/45/55 assemble; pass-rate bars 0.80 vs 0.45 grow; overall 0.625 marker between; association-not-causation chip

## B07 (trap, 21.1s, deck fs56-worked-reading-of-the-tutorial-table, fs56-solution-three-conditionals-three-denominators, fs56-predict-first-4, fs56-same-cell-different-questions, fs56-why-the-report-s-second-number-is-wrong, fs56-the-ratio-of-the-two-conditionals, fs56-proof-and-numerical-check-of-the-ratio, fs56-one-numerator-two-denominators)

Watch one cell refuse to move. Eighty attended and passed. Among one hundred attenders, that is eighty percent. Among one hundred twenty five passers, sixty four. Same numerator; the denominator swapped, so the answer changed. Their ratio mirrors the base rates.

*Visual:* 80 numerator token fixed centre; denominator frame morphs 100 attenders to 125 passers; bars 0.80 to 0.64; ratio equation highlights

## B08 (build, 18.8s, deck fs56-predict-first-3, fs56-trees-multiply-along-paths-add-across-paths, fs56-reading-the-tree-diagram, fs56-total-probability-over-a-partition, fs56-example-the-second-ball-from-the-urn)

Trees make denominators visible. Five red, three blue, draw twice without putting any back. Multiply along each route, add routes ending red: twenty plus fifteen over fifty six. Five eighths again, exactly where symmetry promised.

*Visual:* Urn 5R/3B; tree branches grow with conditional labels; RR/RB/BR/BB path chips; BR+RR routes glow and sum 35/56=5/8

## B09 (build, 22.2s, deck fs56-total-probability-over-a-partition, fs56-hong-kong-context-a-rainy-morning-commute-to-cuhk, fs56-solution-two-directions-in-the-commute-table)

Synthetic rainy commute next. Late rates: fifteen percent by MTR, thirty by road. Weight by group shares, sixty forty, and overall lateness lands at twenty one percent, matching forty two from two hundred. Reverse it: eighteen of forty two latecomers rode MTR.

*Visual:* Synthetic signpost; commute table 18/102/24/56; weighted-average bar 0.60x0.15+0.40x0.30=0.21; reverse chip 18/42=0.429

## B10 (trap, 21.1s, deck fs56-when-the-swap-is-catastrophic-rare-events, fs56-solution-most-alarms-are-false-alarms)

Return to the alarm. Faulty machines contribute nine alarms; nine hundred ninety healthy machines contribute ninety nine. The sounding world holds one hundred eight, only nine genuine: one twelfth, roughly eight percent. Rarity lets false alarms swamp true ones.

*Visual:* Synthetic signpost; denominator bars 10 faulty vs 108 alarms; 9 genuine tokens vs 99 false; 9/10 morphs to 9/108=1/12

## B11 (workflow, 24.4s, deck fs56-how-ai-helps-here-and-where-it-goes-wrong, fs56-how-ai-helps-here-and-where-it-goes-wrong-continued, fs56-weak-prompt-versus-improved-prompt, fs56-the-improved-prompt-in-full, fs56-the-improved-prompt-continued, fs56-the-improved-prompt-continued-2, fs56-generated-r-code-ai-generated-code-checked-by-runnin, fs56-generated-r-code-continued, fs56-generated-r-code-continued-2, fs56-generated-python-code-ai-generated-code-checked-by-r, fs56-generated-python-code-continued, fs56-generated-python-code-continued-2, fs56-actual-r-output-verbatim, fs56-actual-r-output-verbatim-continued, fs56-actual-python-output-verbatim, fs56-actual-python-output-verbatim-continued, fs56-reading-the-output-and-verifying-it-ourselves, fs56-reading-the-output-and-verifying-it-ourselves-continued, fs56-comparing-r-and-python-where-defaults-differ, fs56-comparing-r-and-python-where-defaults-differ-continued, fs56-verification-the-denominator-check)

Software helps only when denominators get named. Ask a generic assistant for both directions, counts over named totals, diagnostics first, no causal verbs. Its console returns zero point one five, zero point three, and reversed zero point four two nine. Spreadsheet ranges tell the same story.

*Visual:* Simulated generic chat typing prompt ingredients; generic console streams verbatim output lines; Excel formula chips =B2/SUM(B2:C2) vs =B2/SUM(B2:B3)

## B12 (trap, 21.3s, deck fs56-predict-first-5, fs56-ai-and-verification-the-transposed-conditional, fs56-diagnosing-the-ai-output, fs56-ai-and-verification-the-c-r-o-s-s-audit, fs56-verification-the-denominator-check)

Audit the invented claim that ninety percent detection means ninety percent faulty. Count cases, recompute both directions, cross check with a table, invoke base rates, respect synthetic scope. Verdict: eight point three percent, and shutdown needs costs nobody supplied.

*Visual:* Illustrative invented claim chip crossed; C.R.O.S.S. rail lights; fix tokens 0.90 vs 0.083; synthetic scope label

## B13 (trap, 27.9s, deck EXTENSION (deck fs56-solution-most-alarms-are-false-alarms base-rate mechanism, unanswered))

Harder, unanswered. Suppose, in the same one thousand machines, faults become ten times commoner, while alarm behaviour within each machine type stays fixed. Predict whether genuine alarms become a majority, about half, a minority, or stay rare, and which denominator grows fastest. No calculation yet; commit first.

*Visual:* EXTENSION unanswered: faulty group ghost-grows x10, same 1,000 total + alarm rates fixed chips, majority/about half/minority/stay rare chips, ? tokens

## B14 (takeaway, 18.7s, deck fs56-reading-a-conditional-probability-aloud, fs56-one-numerator-two-denominators)

Keep one habit. Read every conditional aloud with the word among, then name that group and its size. Numerator tells who qualifies; denominator tells which world you inhabit. Swap worlds carelessly, and ninety becomes eight.

*Visual:* Among signpost; numerator token over morphing denominator frame; takeaway lines; gold rule

## B15 (credits, 5.0s, deck fs56-credits-and-data-sources)

[No narration. Ambient bed.]

*Visual:* Credits: logo plate y=+1.35, FlippedStat by the Department of Statistics and Data Science, The Chinese University of Hong Kong
