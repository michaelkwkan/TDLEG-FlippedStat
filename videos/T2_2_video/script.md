# Script — T2_2_video: The Import Is a Claim (Topic 2.2, rebuild-full, pilot v5 standard)

One insight: importing is a claim to be checked — in the synthetic survey, six problem cells among 360 (blank/unknown sleep, -99 commutes) change usable n and drag the commute mean from 45.45 to 40.63 if codes are kept; kinetic table/code checks (rows, types, codes, labels/ranges) catch what fluency hides. Deck-faithful; simulated generic chat/import/code interface; illustrative claim labelled; verbatim deck code/output lines; no website link; no gated answers (air-quality variant posed unanswered, solution not computed).

## B00 (title, 4.0s, deck F2 (fs22-1))

[No narration. Ambient bed.]

*Visual:* Title scene FlippedStat, The Import Is a Claim, Topic 2.2, soft pill logo plate y=-1.15

## B01 (hook, 20.9s, deck F44 (fs22-prompt), F60 (fs22-39))

Spot the trap. Asked vaguely, a chatbot replies smoothly: sixty students, average commute forty point six three minutes, sleep six point nine one hours. One figure is sound. The other quietly swallowed two codes. Which would you quote, and what evidence would settle it?

*Visual:* Generic chat window; weak prompt typed; illustrative fluent claim streams; magnifier hunts 40.63

## B02 (predict, 14.5s, deck F1 (fs22-predict-counts), F37 (fs22-predict-checklist), F59 (fs22-predict-cross))

Pause and commit. Would you recount the rows, inspect each column's type, or trust digits because software accepted them? Choose your first move, and say what it could reveal.

*Visual:* Predict card; three drawn choice icons (grid, type tags, digits) hop; ? token travels

## B03 (build, 26.3s, deck F2 (fs22-1), F3 (fs22-2), F50 (fs22-code-py))

Rewind to the file itself, and ask for diagnostics before summaries. Sixty-one lines arrive, yet the top line only names six variables, leaving sixty student rows and three hundred sixty cells. A quick count confirms sixty distinct identifiers, none repeated. The rectangle matches its promise; nothing yet says every cell deserves trust.

*Visual:* Simulated import/code window; naive read_csv typed; 61 lines, header lifts, 60x6 cell grid ripples; unique-id tick

## B04 (build, 26.8s, deck F4-F8 (fs22-3..fs22-7), F24 (fs22-21))

Now scan inside. Three sleep entries are empty, one literally says unknown, and two commute entries carry minus ninety-nine. Six cells need decisions before any summary. Sleep therefore rests on fifty-six records, commute on fifty-eight, and only fifty-four rows supply both measurements. One row count cannot describe all three questions.

*Visual:* Table grid kinetic scan; six problem cells flare in place; usable-n pills 56/58/54

## B05 (build, 24.1s, deck F14-F19 (fs22-12..fs22-17), F27-F28 (fs22-24, fs22-25))

Stored types expose the personalities. That stray word turns sleep into text, loudly blocking a mean until somebody investigates. Commute stays integer, so its codes pass as journeys. Even identifier and study-year digits would average to thirty point five and one point eight five, quantities nobody actually measured.

*Visual:* Column cards morph: sleep flips to text, commute integer hides -99 chips, id/year means crossed

## B06 (build, 28.3s, deck F21-F22 (fs22-19, fs22-20), F47-F54 (code/output), F55 (fs22-reading-output))

The remedy is explicit declaration, not hopeful defaults. In Python, name unknown under sleep and minus ninety-nine under commute. In R, declare the text codes, then recode the sentinel. Rerun, and diagnostics change: four sleep gaps, two commute gaps, usable counts fifty-six and fifty-eight. Only now do summaries earn attention.

*Visual:* Code window types deck Python na_values and R na.strings/recode lines; verbatim diagnostics stream; seals

## B07 (formalise, 22.7s, deck F29 (fs22-26), F31-F32 (fs22-28, fs22-29))

Why did the fluent figure fall so far? Genuine commutes run from five to ninety-one minutes, centred at forty-five point four five. Two impostors at minus ninety-nine pull that centre down by four point eight one. The shift formula predicts it from their count, their distance, and the enlarged denominator.

*Visual:* Commute strip dots 5-91 drop in; two -99 crosses fly in; mean marker slides 45.45 to 40.63; shift formula

## B08 (build, 26.3s, deck F60-F63 (fs22-39..fs22-41b))

Verify before quoting. Count gives fifty-eight commutes, not sixty. Recomputing twenty-six thirty-six over fifty-eight restores forty-five point four five. Another tool agrees after identical declarations. Principle: codes never travelled. Scope: invented students cannot describe real travellers. Reject the fluent commute; keep the checked one.

*Visual:* C.R.O.S.S. verification rail; count/recompute 2636/58; twin tools agree; principle/scope pills; 40.63 stamped rejected, 45.45 on n=58 kept

## B09 (trap, 26.9s, deck F9 (fs22-8), F33 (fs22-30), F40-F41 (fs22-35, fs22-36))

Two shortcuts still tempt. Replacing four absent sleeps with zero preserves sixty rows but invents measurements, dropping sleep to six point four five. Meanwhile faculty labels partition all sixty students exactly once, and repaired ranges look plausible. A clean import needs counts, types, codes, labels, and ranges to agree together.

*Visual:* Zero tiles drop into sleep, mean slides 6.91 to 6.45 crossed; faculty partition segments assemble to 60; range pills

## B10 (trap, 22.0s, deck F43 (fs22-38) posed only)

Your turn, unanswered. A synthetic Sha Tin station logs twenty-four hourly readings; twenty are recorded, averaging thirty, while four carry minus nine nine nine. Predict the damage from keeping them, then from zero-filling. Which check exposes each choice before anyone quotes a mean?

*Visual:* Air-quality variant posed unanswered; 24 tiles, four -999, ? tokens; no solution shown or computed

## B11 (takeaway, 10.2s, deck F5 (fs22-4), F41 (fs22-36))

An import is a hypothesis. Count the rectangle, interrogate types and codes, then quote every mean beside its usable n.

*Visual:* Takeaway serif centre stage, seal icon, mean-beside-n signpost, no link

## B12 (credits, 5.0s, deck F41 (fs22-36))

[No narration. Ambient bed.]

*Visual:* Credits logo plate y=+1.35 plus FlippedStat by Department of Statistics and Data Science CUHK
