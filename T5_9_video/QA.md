# QA — T5_9_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 247.9s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.9
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 227s / 248s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 457
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.11s at (87.6, 88.71); silence 20.4% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 34, 'rate_func_easing': 65}
- [x] GATE narration wpm (speech) 130-145: 145

## Manual review
Producer frame review 2026-12-13: preview + final contact sheets
inspected (all 16 beats). Fixed after preview: B01 signpost/header
overlap, B06 label morph garble (now fade swap), B07 curve marker labels
0.1%/1% collision (offset), B09 token slide overlap (now placed),
overflow beat scales B05-B09/B13 retimed (final silent 248.5s vs planned
247.9s). Final frames: title/credits logo plates clean, MathTex serif
equations legible, curve + dashed Se=0.90 + markers distinct, workflow
generic panels legible, no occlusions at rest. Sequential reveals mean
70% QA frames catch B06 label fade, B11 bottom chips and B12 CROSS
letters mid-sequence; all complete by beat end. WPM 145 is at gate
ceiling (pass). Independent QA to follow; not QA_PASSED until then.

## Independent QA — 2026-12-13 (subagent, fresh recomputation)
Verdict: **PASS** (no S1/S2; S3 notes below). Not publication; no register/progress change by QA.
- Source: deck 5.9 v1.4 content.tex read in full (87 frames incl. gated/appendix); all 5 SOURCE_LOCK hashes match disk; manifest output sha256 7178bc28…b7d and values_sha256 01a8adb8…879 match; ffprobe final.mp4 247.933s, 1280x720, 30fps H.264/AAC 48kHz mono, 5,722,139 bytes.
- Maths recomputed independently: 1% TP90/FN10/FP495/TN9405, pos585, PPV 0.1538, NPV 0.9989, FP/TP 5.50; 10% 900/100/450/8550, pos1350, PPV 0.6667, NPV 0.9884, FP/TP 0.50; curve PPV 0.0177/0.1538/0.6667/0.8182 at pi 0.001/0.01/0.10/0.20 (narration 1.8/15/67/82% correct rounding); LR+ 0.90/0.05=18; fare 92/490=0.1878 (<1/5), FP398; average 0.925; accuracy (90+9405)/10000=0.9495. Curve mapping linear in pi (0-0.20) and PPV (0-1), dashed Se=0.90 correctly above 20% point; bar proportions proportional.
- Workflow: generic simulated chat/console, no proprietary UI; console values match deck verbatim Python/R outputs (4 rows, 0 missing, PPV 0.1538/0.6667, FP/TP 5.50/0.50, checks True); R NA / Python NaN / // floor chips correct per deck F59. S3: console lines abbreviated ("counts sum to n", "PPV rises", NPV omitted) though values exact; narration "both predictive values" not both shown on console.
- Consistency/labels: one insight (fixed test, prevalence curve below Se line, NPV mirror); distinct from T5_10 rows-fixed/columns-move two-table (different test/LR). Synthetic/illustrative labels B01/B10/B12 + description; fare invented, not MTR; no medical advice; no website link. B13 threshold EXTENSION (deck F19) posed unanswered with HARDER·UNANSWERED + ?; gated Your Turn/exercise solutions absent from script/captions/scene/description (distinctive gated values checked, none present).
- Captions/audio/gates: 46 cues, max line 42 chars, text = narration (hyphen line-breaks only), 4.0-242.85s within duration. Independent linter: 0 >=4-word narration/deck matches. WPM basis: 476 hyphen-split tokens / 197.3s speech (247.9-50.6 silence) = 144.8 -> 145, at ceiling, pass (457 whitespace words = 139.0). Longest gap 1.11s (87.6-88.71) <=2.5s. Loudness narration -17.46 LUFS, sound -34.19 LUFS, 16.7 LU below.
- Frames: all 16 beats inspected (qa_frames contact sheet + rest/end frames from final). Title/credits logo plates clean/undistorted, MathTex symbols correct (P(+|D), P(-|D^c), PPV/NPV, Se*pi Bayes), signposts legible, B06/B11/B12 sequential reveals complete by beat end. S3 visual notes: B07 "20%·82%" label sits on dashed Se line (dashes cross text, still legible) and 0.1% label touches its dot/axis; B09 "prevalence up" left edge slightly under NPV chip; B11 "// floors!"/"checks True" chips touch; thumbnail is a mid-fade B09 frame (ghost second chip) — replace if thumbnail matters. None blocks PASS.
