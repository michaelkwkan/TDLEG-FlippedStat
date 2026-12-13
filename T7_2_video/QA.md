# QA — T7_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 296.4s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 7.2
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 273s / 296s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 520
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.12s at (169.77, 170.89); silence 19.5% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 37, 'rate_func_easing': 62}
- [x] GATE narration wpm (speech) 130-145: 135
- [x] GATE no blank run >1.0s outside title/credits (2fps scan): longest 0.1s, total 1.0s

## Manual review (producer, 2026-12-14 HKT)

- Final build inspected full-res: contact sheet (18 beats) + settled frames
  B03 (58s), B05, B06 fractions, B07 (137s), B09, B13, B14, B16 (290s),
  B17 credits, and the recomposed thumbnail. No overlaps, clipping, or
  unreadable fractions remain in settled frames.
- Preview round 1 fixes (verified in preview): B02 mean tokens staggered
  on two levels; B08 "n=400 · 1" label moved left; B09 brackets moved
  below the axis; B10 p-hat shown as a token; B13 console shrunk
  (size 19 → 16 → 15) and windows enlarged so "4.005" fits; B16
  label/chip separated.
- Post-final fixes (verified in this final): B09 — the "45" tick removed
  (centre line already marks 45), brackets no longer cross any tick
  label; B05 — the five variance blocks now animate to a row of five
  distinct squares (x = −3.5, −2.5, −1.5, −0.5, 0.5) instead of
  collapsing onto one position; the "÷ n²" label moved to x = 1.5 so it
  no longer overlaps the fifth block, and the σ²/n box is clear.
- Blank-scan gate (added 2026-12-14 after the T6_7 independent QA FAIL):
  the first post-fix preview failed it — fade-out + end-of-beat wait +
  sequential signpost/header entrance left 1.0–2.5s empty screens at
  every beat boundary (blank total 20.5s). Fixed with an overlapping
  transition (`beat_open` in the scene): the previous beat fades out
  while the new signpost fades in and the header slides in, in a single
  play_t; beats now end on a held settled frame instead of an empty
  stage. Final blank scan: longest run outside title/credits 0.1s,
  total 1.0s (0.5s at t=0 and 0.5s in the outro, both excluded).
  Note: B14 rail tokens now fade in together (was sequential).
- B03 note: the beat-midpoint qa frame catches the seventh bar (mean 8)
  before its "1"/"8" labels fade in; the settled frame at 58s shows all
  seven bars with counts 1,2,3,4,3,2,1 and labels 2–8. The central bar's
  pulse briefly dips below the axis mid-animation; the settled frame is
  true-height. B07's SE equation is mid-fade at the sampled midpoint and
  fully visible in the settled frame at 137s.
- Thumbnail: recomposed from the settled B16 takeaway frame at 290s
  (σ → σ/√n, "individuals · σ = 20", "averages · SE = 4", "honest design
  required"), scaled to 1075×605 and centred on the slate canvas wholly
  above the 115px (16%) logo strip; logo plate undistorted, non-spoiler.
  SHA-256 `2b00102941c57a203a7516f2f25972502a84b4fafad741a677d5321078d46f74`.
- Structure verified by CSV parser: `beats.csv` 18 rows × 11 fields;
  `SLIDE_VIDEO_CROSSWALK.csv` 20 rows × 7 fields; captions 51 cues,
  longest line 42 chars.
- Gates summary (final): duration 296.4s; narration 135 wpm, 538 words;
  longest gap outside predict/outro 1.12s; linter 0 hits; narration
  −17.29 LUFS, sound stem −34.2 LUFS (16.9 LU below narration, target
  16–20); silent render 296.2s vs planned 296.4s.
- S3 observation: the B05 variance stack now reads as five blocks, as
  the narration describes ("n variance blocks, σ² each").
- No deck defect was found; no `DECK_ISSUES.md` entry. Gated exercise
  answers were not used or revealed. This is the producer's own review,
  not an independent QA pass.

## Independent QA (2026-12-14 HKT) — VERDICT: PASS

Audited file: `render/final.mp4`, SHA-256
`bd089aa40fa3ae667e93826ba637737f9fd200bd8a70d8b719f2df395a4ed8ff`,
duration 296.4s, 1280x720, 30fps, H.264/AAC. Deck read in full on disk
(`fs_slides/topics/W07/T7_2`, 93 frames): title **Sampling
distributions**, Topic 7.2, v1.4, RICH-DRAFT, academic_review pending.
All 19 SOURCE_LOCK.json SHA-256 values re-verified against the deck on
disk — exact match. `values.json` SHA-256
`dc9ed7398586f18bcaa232b07301aec3cbe1511af28e44cd9727318a3da57ec5`
matches `render/manifest.json`.

### S1 — statistics / content: PASS, no errors
- Numbers recomputed independently from deck schemes, shipped figure
  CSVs and the synthetic CSV (not by re-running the producer script):
  exact pairs {2,4,6,8} n=2 with replacement, counts 1,2,3,4,3,2,1,
  mean of means 5, Var 2.5 = 5/2; sim histogram counts sum 10,000,
  mean of means 44.999, SD 4.005 vs theory 45/4; 53 as mean z=2, as
  individual 0.4, +/-2 SE = +/-8; ecology SE = 6/sqrt(36) = 1, gap 1.4
  SE; SE table 20/10/4/2/1/0.2 at n=1/4/25/100/400/10000, extra 75 then
  300; proportions 0.05 at p=0.5, 0.04 at p=0.2 (n=100); water
  0.0077/0.0162, inflation sqrt(800/250) = 1.79; workflow 60 rows,
  2 missing, valid 58, xbar 44.998, s 20.254 (ddof=0: 20.079),
  est. SE 2.659. All match `values.json`, the deck frames and the
  on-screen values.
- One insight throughout (SE is the SD of the statistic, sigma/sqrt(n)
  under independence; precision halves only when n quadruples; repeats
  smooth but never narrow; SE never repairs bias/dependence). Distinct
  from T1_2 (x-bar centred yet usually misses mu, n=2 WITHOUT
  replacement, Var 10/6) and T7_3 CLT (shape becoming normal, skew
  melting); T7_2 states WITH REPLACEMENT on screen. B09 bells labelled
  SCHEMATIC/APPROXIMATION, shape deferred to 7.3 per deck F35.
- Crosswalk verified: 20 data rows x 7 fields; every beat maps to the
  cited deck frames; B15 sigma-x2/n-x4 EXTENSION posed unanswered on
  screen and in narration (no answer given anywhere). Gated answers
  (F71-F79, F82; incl. p=0.16 SE 0.0130/0.0259, 0.049, 0.935/0.467)
  absent from script, captions, description and on-screen frames;
  verbatim SE(phat) line withheld as stated. Five-clause contract
  (Topic 1.4 HOLD) not reproduced anywhere in scenes/script/captions/
  description — no "Use only the attached file" text, no website link
  anywhere (grep). B13 workflow uses generic simulated chat/console,
  no proprietary UI/logos; console lines verbatim vs deck outputs.

### S2 — production / legibility: PASS
- Gate audit re-run independently (`tools_gate_audit.py` on the final
  file): every field reproduces the producer's `gate_audit.json`
  exactly — duration 296.4s; longest gap outside predict/outro 1.12s
  at (169.77, 170.89), gate <=2.5s; wpm 135 (538 words, speech
  238.5s), gate 130-145; linter 0 hits; flow/bullets/arrow/FadeIn/
  Transform 0, animate_move 37, easing 62; narration -17.29 LUFS,
  sound stem -34.2 LUFS, 16.9 LU below narration (target 16-20);
  blank scan 2fps: total 1.0s, longest outside title/credits 0.1s,
  runs only [0.0, 0.5] and [296.0, 296.5]. All five gates true.
- Fresh frames extracted from `final.mp4` and inspected at 20
  timestamps (2, 15, 35, 59/60, 70, 79, 102, 119, 137, 152, 168, 183,
  205, 222, 247, 260, 273, 289, 293, 294.5, 295.5s): no collisions,
  clipping or unreadable text in settled frames. B03 settled bars true
  heights 1,2,3,4,3,2,1 with labels 2-8, Var = 2.5 = 5/2 fraction
  correct. B05 five distinct variance blocks, "÷ n²" clear of the
  fifth block, Var = nσ²/n² = σ²/n and SE = σ/√n fractions correct.
  B06 z = (53-45)/4 = 2 vs (53-45)/20 = 0.4. B07 SE = 6/√36 = 1 plant,
  1.4 SE gap. B08 curve points 25/4, 100/2, 400/1, cost bars +75/+300.
  B09 narrow peak ~2x wide peak (true heights), brackets below axis,
  no tick crossed. B10 SE(phat) formula and 4/5-pt markers correct.
  B11 ×1.79, SE 0.77-1.62 pts. B13 console fits all 8 verbatim lines
  incl. "4.005", ddof chip 20.254 vs 20.079. B14 ±20 crossed to ±8,
  double crossed to quadruple n=100. B16 takeaway σ → σ/√n, σ=20 vs
  SE=4 brackets. B02 tokens 38.3/40.0/43.7/44.7/45.5 match deck F3.
- IMS licence: credits scene at settled 294.5s fully legible —
  "Water scenario adapted from IMS Ch.13 Ex.15 · CC BY-SA 3.0 /
  Adaptation shared under CC BY-SA 3.0" — and the same attribution +
  share-alike in `description.txt`.
- Thumbnail SHA-256
  `2b00102941c57a203a7516f2f25972502a84b4fafad741a677d5321078d46f74`
  (1280x720, matches producer claim): recomposed B16 takeaway, all
  content wholly above the bottom ~115px logo strip, logo plate
  undistorted; shows the takeaway formula, not the hook audit outcome
  or the B15 answer.
- Structure: `beats.csv` 18 rows x 11 fields, durations sum 296.4s,
  starts continuous; captions 51 cues, last end 00:04:50.850 ≤ 296.4s,
  longest line 42 chars; caption text token-identical to beats
  narration (540 words both). Per-beat TTS mp3s present (B00/B17
  silent, as scripted), each ~0.8s under planned duration (uniform
  transition padding); narration.wav / mixed.wav / final.mp4 all
  296.4s. No register/PROGRESS edit made by this QA; no publish.

### S3 — observations (not failures)
- B03: script/beats say "mu line", but the scene code draws no μ line
  for B03 (B02/B04/B09 do have one). Centre is still unambiguous
  (tallest bar at 5, narration "average lands exactly on five").
  Script wording only.
- QA.md producer checklist says "word count: 520" vs gate audit 538
  words (independent token count 540; the 2-word difference is
  x-bar/p-hat hyphenation). WPM 135 either way, inside 130-145.
  Checklist "hook <=20s: 4.0" cites the B00 title duration; the actual
  hook B01 is 15.0s, still ≤20s.
- Limitation: spoken-word transcription was not performed — no
  faster-whisper model is installed on this VM and only ~288 MB RAM
  was free. Audio was verified via the per-beat TTS sources, matching
  durations, caption/narration token identity, and the reproduced
  silencedetect/LUFS gates instead.
