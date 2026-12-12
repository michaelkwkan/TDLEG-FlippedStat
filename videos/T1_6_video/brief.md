# Brief — T1_6_video (Topic 1.6, deck v1.4.1, rebuild-full workflow format)

Title: **Count First: Blanks Stay Blank**
Archetype: C/D workflow (spreadsheet). M-codes: M5 (linked views), M6 (process/state change).
Insight (exactly one, register refined): Excel verification starts by counting —
blanks stay blank, so AVERAGE divides by COUNT of recorded scores (18), not rows
(20); live formulas make that denominator visible and auditable.
Why animation: simulated generic spreadsheet grid + formula bar; range selected,
formulas typed live, numbered cells light, blanks stay hollow, counts reconcile
18+2=20, values recalculate live when absent/zeros are typed and on undo,
verification moment (independent SUM/COUNT check cell + trace precedents),
"" edge cell that looks blank yet counts twice.
Deck example: synthetic w01_quiz_synthetic.csv in B2:B21 (20 rows, 18 scores,
2 blanks, sum 1083, mean 60.17, median 61, min 33, max 82; absent 18/19/1 mean
unchanged; zeros 20/54.15, H1). Illustrative claim labelled on screen.
Google Sheets: brief labelled transfer frame only (B10); COUNT/COUNTBLANK/SUM/
AVERAGE syntax and results identical for this range; logged EXTENSION in crosswalk.
Harder variant: deck clinic transfer (F39) posed unanswered; solution frames
F40-F42 not covered, no answer computed in values.json.
Omitted as separate insights (reaudit: candidates 1-4 crammed): STDEV.S/P divisor,
ToolPak static snapshot, pivot weighting, hand-calculable subset, R/Python
Prompt-Code-Result, exercises/appendix (crosswalk marks all 94 frames).
Target: ~4:01 (241.1s, beats retimed to measured TTS), 720p30, title + credits,
no website link, free/open-source only, no publication.
