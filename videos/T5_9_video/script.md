# Script — T5_9_video (The Curve Below Ninety)

## B00 (title, 4.0s, deck F2)
(silent)

Visual: Title: The Curve Below Ninety, Topic 5.9 Screening and base rates, soft pill logo plate y=-1.15

## B01 (hook, 17.1s, deck F2, F3, F63)
Invented summary, synthetic test. It catches ninety percent of cases, clears ninety-five percent of healthy people, then claims a positive means ninety-two percent certainty, whatever the prevalence. One dial will dismantle that claim.

Visual: Synthetic + illustrative signposts; Se/Sp tokens; 92% claim chip; prevalence dial appears

## B02 (predict, 17.1s, deck F1, F2)
Commit first. Prevalence sits at one percent, and your result returns positive. Is the chance you truly have it near ninety, roughly fifty-fifty, or far lower? Point at one answer, then watch the dial.

Visual: Predict chips near 90 / about 50 / far lower drop; dial at 1%; pause signpost

## B03 (build, 15.4s, deck F5, F6, F7)
Separate the directions. Sensitivity starts from illness; specificity starts from health. Predictive values begin with the result in your hand. Developers advertise the first pair; patients live inside the second.

Visual: Two direction arrows: truth-first Se/Sp vs result-first PPV/NPV MathTex

## B04 (build, 19.6s, deck F10, F11, F12, F13)
Count ten thousand synthetic people at one percent. One hundred are ill, ninety flag positive. Nine thousand nine hundred are healthy, yet four hundred ninety-five still flag. Positives total five hundred eighty-five; genuine share, fifteen point four percent.

Visual: Population split 100 / 9900; positive column bar 90 green vs 495 coral crosses; 90/585

## B05 (build, 15.4s, deck F14)
Negatives tell the mirror story. Nine thousand four hundred five true negatives beside ten misses: ninety-nine point eight nine percent reassuring, largely because rarity did the work before testing began.

Visual: Negative column bar 9405 vs 10; NPV 0.9989 seal; rarity token

## B06 (build, 15.3s, deck F16, F17, F18)
Now turn only the prevalence dial, to ten percent. Same kit, same rates. Genuine positives jump to nine hundred; false alarms ease to four hundred fifty. Two-thirds of positives are genuine now.

Visual: Dial sweeps 1% to 10%; positive bar morphs 90/495 to 900/450; 0.667

## B07 (build, 19.0s, deck F22, F25, F26, F27)
Sweep continuously and a curve appears. At nought point one percent prevalence, predictive value is one point eight percent; at one, fifteen; at ten, sixty-seven; at twenty, eighty-two. Sensitivity, dashed at ninety, towers above early on.

Visual: PPV curve draws with travelling marker 0.001/0.01/0.10/0.20; dashed Se=0.90 line

## B08 (formalise, 15.7s, deck F8, F9, F23, F27)
Why so low early? The healthy crowd is enormous, so five percent leakage there outproduces the tiny ill group entirely. Bayes puts prevalence inside both terms; odds multiply by eighteen.

Visual: Bayes PPV equation builds, pi terms highlight; crowd bars; LR+ 18 odds chip

## B09 (build, 18.2s, deck F24, F28, F29)
Meanwhile reassurance quietly erodes. Negative predictive value slips from ninety-nine point eight nine to ninety-eight point eight four, because misses form a growing slice of negatives. Report prevalence, population, both predictive values, counts.

Visual: NPV gauge falls 0.9989 to 0.9884; FN slice grows; report tokens drop

## B10 (build, 17.6s, deck F35, F36, F37)
Transfer it. A made-up fare-gate flag, purely synthetic, never an MTR statistic: ninety-two genuine flags among four hundred ninety. Under a fifth genuine, so a flag earns a polite check, never proof.

Visual: Fare-gate tokens; flag bar 92 vs 398; 92/490=0.188; synthetic signpost

## B11 (build, 18.1s, deck F40, F45, F54, F56, F58, F59)
Software should expose counts before ratios. Pin the synthetic file, prevalence, population size, conditioning direction. Generic console: four rows, no missing cells, both predictive values, checks pass. Watch missing-value defaults and floor division.

Visual: Simulated generic chat ingredients; generic console verbatim-style output; NA/NaN and // chips

## B12 (trap, 17.8s, deck F63, F64, F65)
Audit the ninety-two claim. It averages ninety and ninety-five, a number nobody asked about. Even true overall accuracy, ninety-four point nine five, coexists with fifteen percent genuine positives. Prevalence was hidden; claim rejected.

Visual: 92% chip crossed; (0.90+0.95)/2=0.925; accuracy 0.9495 vs PPV 0.154 bars; CROSS rail

## B13 (trap, 17.8s, deck EXTENSION (deck F19))
Harder, unanswered. Lower the cut-off: sensitivity rises, specificity falls, and the whole curve reshapes. When prevalence is tiny, which movement dominates, and what evidence would settle it? Predict before calculating.

Visual: Threshold slider on score distributions; curve ghost reshapes; ? token unanswered EXTENSION

## B14 (takeaway, 14.8s, deck F15, F26, F30)
Carry this: never quote sensitivity as though a positive inherited it. State prevalence, count the positive column, read where you sit on the curve. The test stayed fixed; the population moved the meaning.

Visual: Curve marker settles; takeaway lines; gold rule grows

## B15 (credits, 5.0s, deck F79)
(silent)

Visual: Credits: logo plate y=+1.35, FlippedStat by the Department of Statistics and Data Science, The Chinese University of Hong Kong
