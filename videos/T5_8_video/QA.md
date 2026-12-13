# QA — T5_8_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 290.7s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.8
- [x] captions cover narration, end<=duration: 54 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 266s / 291s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 527
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.42s at (158.19, 159.61); silence 20.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 41, 'rate_func_easing': 71}
- [x] GATE narration wpm (speech) 130-145: 143

## Manual review
Producer frame inspection 2026-12-13 (preview contact sheet + end-of-beat
frames B01/B03/B04/B05/B06/B08/B09/B10/B11/B12/B14, final contact sheet):
title/credits logo plates correct, undistorted; serif/MathTex equation
zone clear of header; partition/joint/posterior bar labels legible after
fix (labels added after segment become; B06 others-label lightened;
B05 seal moved clear of equation text); no label collisions in end
states (70%-beat QA frames catch mid-morph crossfades only); synthetic/
illustrative signposts present B01/B07/B08/B09/B11; workflow simulated
generic, verbatim console values; thumbnail replaced with B05 end-state
frame + logo strip (auto 58% frame caught B09 mid-build). Deck defects
logged in brief.md (F11 duplicated phrase, F14 garbled reference), deck
not edited. Independent QA follows; no QA_PASSED claim by producer.

## Independent QA 2026-12-13 — PASS (no S1/S2; S3 notes only)
- Source/deck: read DECISIONS.md, brief/script/beats/crosswalk/values and deck
  5.8 v1.4 in full (85 content frames F1–F85 + titlepage; data/code/outputs/
  prompts). SOURCE_LOCK all 5 SHA-256 match on disk (content.tex 20dfc6cc…);
  manifest output_sha256 099c8a7a… and values_sha256 3dee14b4… match files.
  ffprobe final.mp4: 290.733s, 1280×720, 30fps H.264/AAC 48kHz mono, 6,973,925 B.
- Recompute (independent + verify/compute.py exit 0): factory priors
  .50/.30/.20 × likes .02/.04/.07 = joints .010/.012/.014, P(D)=.036,
  posteriors .278/.333/.389, counts 500/300/200→10/12/14 of 36, odds
  0.40×3.5=1.40, others 61.1%, transposed 0.07, fake 0.93; spam
  .30/.70×.80/.10=.24/.07, total .31, posterior .774, 240/310; HK
  .55/.30/.15×.04/.12/.20=.022/.036/.030, P(late)=.088, posteriors
  .250/.409/.341, counts 550/300/150→22/36/30 of 88; wrong-normalised
  .111/.333/.556; sensitivity .044/.036/.030, total .110, .400/.327/.273.
  All match values.json, figure CSVs and verbatim R/Python outputs
  (3 rows, 0 missing, prior sum 1.000). Deck F11/F14 wording defects already
  in DECK_ISSUES.md; video avoids both; no deck maths defect.
- Consistency/one insight: renormalising joints throughout; crosswalk
  16 beat rows + F0–F85 (57 covered, 29 omitted incl. F42 five-clause/HOLD
  untouched, gated F62–F71 never used/revealed, boxes/weather excluded).
  B13 missing-fourth-source is a correct EXTENSION, posed unanswered with
  no numbers. Synthetic/illustrative labels on screen + narration
  (B01/B07/B08/B09/B11); no website link; no publication.
- Frames: extracted mid+end frame for every beat B00–B15 plus thumbnail/
  contact sheet. Title/credits logo plates undistorted on light plate;
  partition/joint/posterior bar shares proportional and labelled; MathTex
  P(M_i|D), P(D|M_3)=0.07 vs P(M_3|D)=0.389 correct; signposting clear;
  no end-state collisions or clipping (mid-morph label crossfades only);
  B05 dots count 10/12/14=36, thumbnail = B05 end + logo strip.
- Captions/audio/gates: 54 cues, max line 42 chars, last cue ends 285.65s,
  normalised caption text = narration. Independent linter 0 hits ≥4 words
  vs deck. Longest gap outside predict/title/credits 1.42s (≤2.5s);
  ambient −34.19 LUFS vs narration −17.42 LUFS = 16.8 LU below (16–20);
  wpm 143 by gate tokenisation (552 tokens; 136 by whitespace count, both
  in 130–145); static heuristics flow/bullets/arrows/FadeIn/Transform = 0.
- S3 notes (non-blocking): B10 on-screen console shows a verbatim subset
  (rows/missing/prior sum/posteriors) and Excel chips =B2*C2, =D2/$D$5;
  brief.md overstates this as also showing joints/counts lines and the
  =SUM(D2:D4) chip — shown values are verbatim-correct, joints/counts are
  requested in the chat pane and audited in B09/B11, so no false claim is
  made on screen. QA word count 527 (whitespace) vs gate 552 (hyphen-split
  tokens) is a tokenisation difference only.
Verdict: PASS. No register/progress/publication/link changes made by QA.
