# QA — T5_4_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 270.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.4
- [x] captions cover narration, end<=duration: 43 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 240s / 270s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 465
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.84s at (204.26, 206.1); silence 22.5% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 44, 'rate_func_easing': 75}
- [x] GATE narration wpm (speech) 130-145: 134

## Manual review
Producer QA (independent QA follows). Deck 5.4 Counting v1.4 read in full
(81 content frames + titlepage; prompts/code/outputs/data read), source-locked
in SOURCE_LOCK.json. Crosswalk covers/omits every frame with reasons;
EXTENSION flagged (visuals; B12 four-person variant unanswered).
- [x] Exactly ONE insight: each unordered selection is counted exactly k!
  times among ordered lists (720 lists collapse 6-to-1 into 120 committees);
  divide out the listings inside each selection. Worth-animating: deck's own
  720-committee/0.4% trap (F55), shuffle/collapse motion a static slide
  cannot show, ordered-vs-unordered is the deck spine.
- [x] Duration 270.1s (180-300 gate), 1280x720 30fps H.264/AAC final;
  preview.mp4 854x480 downscaled from the same final encode.
- [x] Gates: wpm_speech 134 (130-145), longest gap 1.84s outside
  predict/title/credits (<=2.5s), anti-teleprompter linter 0 hits,
  flow/bullets/Arrow/FadeIn all 0, animate_move 44, easing 75.
- [x] TTS fresh English, voice avocado_v2:MAI_03 speed 84 (audio/SOURCE.md);
  speed 93 gave wpm 156 and was regenerated. Beats retimed to measured mp3s
  (+1.5s, predict +3.0s); animation actuals within ~0.4s of beat durations.
- [x] Sound: synthesized ambient/Foley stem (fs_manim/sound.py), 16.7 LU
  below narration (gate 16-20); narration -17.49 LUFS, final mixed
  -18.54 LUFS / -1.36 dBTP (measured on previous identical-audio encode).
- [x] Numbers only from verify/compute.py -> values.json: permutations/
  combinations enumerated and grouped (each of 120 committees exactly 6
  ordered triples), STATISTICS 10!/(3!3!2!)=50,400 + AAB check, society
  synthetic CSV enumerated 220/120/100, P=5/11=0.4545, ordered 1320,
  asserted vs verbatim R/Python outputs. No deck maths defect found.
- [x] Deck defects logged, deck NOT edited: F28/F29 garbled cross-references
  ("on the slide ``Stages Multiply''6/7"; intended F30/F31 by context).
  Coordinator to log in DECK_ISSUES.md.
- [x] Frame inspection: contact_sheet_end.png (95% of each beat; title/
  credits at 50%) + qa_frames/ (70%) checked. Fixes across builds:
  signpost/header collisions shortened, long-text tokens replaced by chips,
  MathTex P(n,k)/k! highlight made stroke-only (filled box obscured the
  fraction in two builds; verified fixed in B06_check.png). No collisions,
  clipping or occlusion in final end frames; logo soft pill on title and
  credits beats; serif type, MathTex binom/P(n,k)/k! symbols; signpost
  labels every beat; no bullets/flowchart/teleprompter; no website link.
- [x] Workflow: simulated generic chat/console only (no proprietary UI),
  typed prompt ingredients, verbatim output values 220/120/100/0.4545,
  ordered 1320 contrast, C.R.O.S.S. rail audit. Synthetic + illustrative
  labels on screen and in narration.
- [x] Captions hand-checked: 43 cues, <=42 chars/line, words match
  narration except one hyphen wrap (three-person); last cue ends 265.05s.
- [x] Gated answers: none revealed (F60-F71 omitted in crosswalk); B12
  harder variant posed unanswered. No publication/upload; register and
  PROGRESS untouched (coordinator).

## Independent QA (2026-12-13) — PASS (S3 only, no S1/S2)
- Source: DECISIONS.md, brief, script, beats, crosswalk, SOURCE_LOCK,
  values, manifest, gate_audit, captions, description, audio/SOURCE read;
  deck 5.4 v1.4 content.tex read in full (81 frames) plus prompts/, code/,
  outputs/, data/ (CSVs, expected values). All five SOURCE_LOCK hashes
  re-verified on disk; deck defects F28/F29 garbled cross-references
  confirmed in source and already in DECK_ISSUES.md; deck not edited.
- Artefact: final.mp4 sha256 6be966ae...b8e75 matches manifest;
  ffprobe 270.133s, 1280x720, 30fps H.264 + AAC 48kHz mono, 6,897,623 B;
  preview 854x480 same duration; values.json hash matches manifest.
  No website link anywhere; no publication.
- Maths recomputed independently by enumeration: P(10,3)=720,
  C(10,3)=120, every committee bundle exactly 6 (720/6=120), ABC six
  orderings as shown; illustrative claim 3/720=0.417%~0.4%, symmetry
  serve 3/10=30%; STATISTICS S3/T3/I2/A/C, 10!=3,628,800, divisor 72,
  50,400, AAB=3; society synthetic CSV 12 rows/2 seniors enumerated
  220/120/100, P=5/11=0.4545, ordered 1320=6x220, matching verbatim
  R/Python outputs and on-screen console (incl. COMBIN(12,3)=220, deck
  F52). Deck spot numbers (meals/PINs/codes/codons/P(8,3)/symmetry/
  binomial/subsets) all correct.
- One insight (ordered bundles of k! collapse to each unordered
  selection; name the object first) carried B01-B13; STATISTICS and
  society/workflow are the same divide-out move, slide-consistent.
  B12 four-person variant is a flagged EXTENSION, posed unanswered
  (bundle uniformity verified internally, answer not shown/stated);
  gated F60-F71 omitted, no answers leaked. Illustrative (B01/B08),
  synthetic (B09-B11) and simulated-generic-tool (B10) labels on screen
  and in narration; C.R.O.S.S. audit matches deck F57/F58.
- Audio/captions/linter independent: narration stem silencedetect
  -35dB/0.3s silence 60.9s (22.5%), speech 209.2s, 468 words
  (hyphen-split; 465 whitespace) = 134 wpm; longest gap outside
  title/predict/credits 1.84s (<=2.5s); predict pause 3.26s at beat end
  is the sanctioned predict wait. Loudnorm: narration -17.49 LUFS,
  sound stem -34.20 LUFS = 16.7 LU below (gate 16-20), mixed -18.47.
  Captions 43 cues, max line 42 chars, 4.00-265.05s, normalised words
  identical to narration. Anti-teleprompter linter re-run against
  content.tex: 0 hits >=4 words. Scene grep: no FadeIn/Transform/Arrow/
  flow/bullets calls, kinetic .animate/rate_func throughout.
- Frames: fresh extraction from final.mp4 at 55% and 93% of every beat
  B00-B14 plus thumbnail inspected. Title/credits logo pill undistorted
  on light plate, credits wording correct; signpost label + header every
  beat; B03 slots 10/9/8=720, B04 six chips, B05 bundles of six dots
  merging to rings 720/6=120, B06 MathTex binom=P(n,k)/k!=n!/(k!(n-k)!)
  with 720/3!=120, B07 tiles/divisor, B08 struck 0.4% vs 3/10=30%,
  B09 complement bar 120+100, B10 generic chat/console verbatim values,
  B11 C.R.O.S.S. rail, B12 four empty slots unanswered, B13 takeaway.
  No clipping; transient token/tile overlaps during shuffle/swap motion
  only.
- S3 (non-blocking): (1) B04 end frame the committee ring arc passes
  through the "Ana"/"Cara" glyphs ({ Ana, Ben, Cara } wider than ring);
  fully readable, membership unambiguous. (2) B06 highlight boxes the
  whole P(n,k)/k! fraction rather than k! alone as brief worded; label
  "ordered lists / listings each" makes the division explicit.
  (3) Producer QA mixed loudness (-18.54 LUFS/-1.36 dBTP, previous
  encode) superseded by independent mixed -18.47 LUFS / -1.90 dBTP.
- Register/PROGRESS untouched by QA (coordinator): register still
  PLANNED, PROGRESS producer line stands. PASS -> QA_PASSED_PENDING_RELEASE
  queue; publication/backup per standing policy is coordinator's call.
