# QA — T3_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 287.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.7
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 263s / 288s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 502
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.61s at (134.59, 136.2); silence 20.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 40, 'rate_func_easing': 83}
- [x] GATE narration wpm (speech) 130-145: 138

## Manual review
Producer frame review 2026-12-12 (preview contact sheet + final contact
sheet + late frames B09/B10/B12): title/credits logo plates undistorted,
synthetic/constructed/schematic signposts legible, no text collisions after
declutter fixes (B04/B07/B10 grid labels, B05 mechanism tokens, B12 token
text), histogram spike, bounds intervals and SD/SE bars readable, bottom
caption zone clear. B06/B08 end with ~3s reveal holds under narration/ambient.
One insight only; EXTENSION visuals flagged in crosswalk; gated answers not
used; B11 variant posed unanswered. Independent QA still required before
QA_PASSED_PENDING_RELEASE; no publication authorised.

## Independent QA — 2026-12-12 (subagent, read-only except this append)

Verdict: **PASS** (S3 polish notes only; all numeric/audio/gated gates pass).
No scenes/register/PROGRESS edited. No publication authorised.

Verified claims:
- Hash: render/final.mp4 sha256 bfbec18c6d4d32aef81646b2f4268acf5f0de1426e93b652c7f25700b3acce56
  matches manifest/claim prefix bfbec18c; values.json 86ebfd98... matches manifest.
  Deck 3.7 SOURCE_LOCK all 4 hashes match live deck files (content.tex 26c7724d...,
  main.pdf 3c8d369e..., main-selfstudy.pdf 5f515e38..., metadata.json 08d26407...).
- ffprobe: 287.533s (claim 287.5), 1280x720, h264 30fps, AAC 48kHz mono, 7,911,153 bytes.
  Beats B00-B13 sum 287.5s; hook B01 starts 4.0s; predict B02 present, unanswered;
  B11 same-report variant posed unanswered. No website link/jamovi found.
- Recompute (independent + verify/compute.py exit 0, values.json not rewritten):
  survey 60 rows, sleep missing 4 (3 blank + 1 unknown), commute -99 x2,
  analysed n 56/58/54 (disjoint incomplete rows, overlap bound 54 attained),
  sleep mean 6.9071->6.91, total 386.8, s 0.8307->0.831, hist [7,19,25,4,1] +4 invented
  in [6,7) = 23; bounds [4,10]h: 6.7133/7.1133 -> 6.71/7.11, not a CI;
  constructed (80x7.0+20x5.5)/100=6.7, bias +0.3; clinic (96x8.0+24x[-5,15])/120
  = 5.4..9.4; mean-fill SS 37.96 fixed, divisor 55->59, s 0.8021, factor sqrt(55/59)=0.966;
  finance 1.20xsqrt(39/49)=1.07%, naive SE shrink 20.2% (~20% as narrated).
  Synthetic/constructed/schematic labels present on screen and in narration.
- Crosswalk: 14 beat rows deck_frames exactly match beats.csv; 21 rows total
  (14 beats + 7 OMITTED); all 98 cited frames exist in deck content.tex except
  fs37-credits (series credits, acceptable); every one of the deck's 91 frames is
  accounted for (used or OMITTED: correlation, overlap proof, imputation, PCR,
  C.R.O.S.S., exercises/casebook). EXTENSION visuals flagged per beat.
  Gated: exercise_summary gated means absent as standalone tokens from
  script/beats/captions/scenes/values (one substring hit is inside the taught
  6.9071... mean, not leakage); verify/compute.py does not read gated files.
  No gated answer leakage found.
- Captions: 47 cues, 4.000-282.450s (<=287.53), monotonic non-overlapping,
  max line 42 chars, normalised caption text exactly equals beats narration
  (522 hyphen-split words; 502 whitespace words — both counts explained, not an error).
- 4-gram linter: independent narration-vs-content.tex normalised 4-gram check = 0 hits,
  confirming claim. Static heuristics: flow/bullets/Arrow/FadeIn/Transform = 0,
  .animate. = 40, easing tokens = 83 (40 rate_func + 19 smooth + 24 ease_*).
- Audio: narration -17.02 LUFS, sound_design -34.20 LUFS, difference 17.18 LU
  (claim ambient 17.2); mixed -18.01, final -18.07 LUFS, TP -0.88 dB.
  Longest gap outside predict/outro 1.61s at 134.59-136.20 (gate_audit) <=2.5 gate.
  WPM: 522 words / ((287.5-60.0 silence)/60) = 137.7 -> 138 (claim 138, in 130-145).
- Frames: contact sheet + qa_frames B00-B13 + extracted final frames near beat ends
  (62.2/84.9/158.4/206.7/236.2/282.0s) reviewed. Apparent missing/faded labels in
  qa_frames (B03 n=54, B04 everyone 6.7, B07 9.4, B09 0.802, B10 naive SE note) are
  mid-animation captures; beat-end frames show all labels fully legible, logo plates
  undistorted, bottom caption zone clear, no collisions.

Findings:
- S1: none (no wrong mathematics, no gated leakage, no HOLD breach).
- S2: none.
- S3: B12 assumption token text "6.71-7.11" is wider than its gold circle and spills
  slightly onto the dark background on both sides; fully readable, no occlusion —
  polish only, fix opportunistically on any future re-render.
- S3: QA automated line "speech 263s / 288s" is inconsistent with gate silence 60.0s
  (implies 227.5s non-silence); wpm gate itself recomputes correctly. Correct that
  line on next documentation pass.
