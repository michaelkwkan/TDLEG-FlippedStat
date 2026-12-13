# QA — T7_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 293.0s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 7.5
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 268s / 293s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 533
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.57s at (66.53, 68.1); silence 18.7% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 41, 'rate_func_easing': 71}
- [x] GATE narration wpm (speech) 130-145: 138
- [x] GATE no blank run >1.0s outside title/credits (2fps scan): longest 0.0s, total 0.5s

## Manual review (producer, 2026-12-14, final build)
- Frame review: all 23 beats inspected at 70% (preview 4 contact sheet) plus
  full-res 95% checks of B04, B11, B12, B19. No overlaps, clipping or label
  collisions; bottom notes confirmed fully opaque by beat end (faint at 70%
  was mid-fade timing only). Fraction bars checked full-res: B03 θ̂, B06
  E[Σ(Xᵢ−X̄)²]=(n−1)σ² and s² fraction, B08 Var(X̄)=σ²/n, B11 MSE
  decomposition, B21 MSE equation — all render correctly.
- Fixes applied after preview 1: B12 target rings were filled discs
  (fade_in set fill opacity on stroke-only Circles) — changed to Create;
  B08 "25 · 2.00" label nudged right of the left edge; TIME_SCALES set from
  measured animation elapsed so every beat animates within 1.6s of its
  duration (worst tails: B05 1.6s, B20 1.4s, B13 1.3s — settled frame held,
  no blank).
- Audio: TTS avocado_v2:MAI_03 speed 86 (preview 1 at 98 measured 163 wpm,
  over the gate; 86 + 31-word trim → 138 wpm). Beats retimed to measured
  audio + ~0.5–1.0s slack; total 293.0s. Preview 3 caught a build caching
  trap (stale audio segments reused after retiming) — segments deleted and
  rebuilt in preview 4; all gates then passed.
- Thumbnail: composed via verify/make_thumbnail.py from B11 settled frame
  (MSE decomposition bars, non-spoiler), all content above the logo strip;
  first crop clipped the equation's lower edge, fixed to (90,125,1190,470).
- Deck defect logged to DECK_ISSUES.md: F49 omits the lower crossing 32.8
  (video states the full winning interval 32.8–47.2). Deck NOT edited.
- Gated exercise answers (F72/F74/F76/F78/F80) never revealed; B20
  extension left unanswered as designed.
- Final: 1280×720 30 fps, 293.03s, SHA-256
  7d5f4fd607aa980ac5f90e805312a1148eba7a7794866c9a04f35fb2cf6680d1.
  All gates pass (wpm 138, longest gap 1.57s, ambient 16.9 LU below
  narration, linter 0, blank scan clean). Not published; no register or
  PROGRESS edit made.

## Independent QA (2026-12-14, final build, SHA verified below) — VERDICT: PASS

- Identity: `sha256sum render/final.mp4` =
  `7d5f4fd607aa980ac5f90e805312a1148eba7a7794866c9a04f35fb2cf6680d1`
  (matches manifest/QA), duration 293.03s, 1280x720, 30 fps, H.264/AAC.
  Deck read in full: `fs_slides/topics/W07/T7_5`, 89 `\begin{frame}`
  in `content.tex`, title "Point estimation" (`main.tex`
  `\title[7.5 Point estimation]{7.5 Point estimation}`, metadata
  `title: Point estimation`, `slide_version: v1.4`, status RICH-DRAFT).
  Deck verify script re-run: 89 checks, all PASS. `verify/compute.py`
  re-run: assertions passed; `values.json` SHA unchanged
  (`22606be03d248c79ad5cae54506e13e7e66bc5037a83ccd3ec60fe2cb065a8cc`).
- S1 (facts/statistics) — PASS, no errors. Recomputed from first
  principles and from the deck CSVs/expected values: SDs 2.00/2.51/10.0
  (10/sqrt(25), sqrt(pi/2)*10/5 = 2.5066, 10); median efficiency
  2/pi = 0.63662, +57.08% data; Laplace p=0.1 bias +0.03636, var
  0.003719, MSE 0.005041, p=0.5 bias 0, var 0.010331; divisor MSEs
  (sigma^2=25) n=5: 312.5/225.0/208.3, n=10: 138.9/118.8/113.6, n=20:
  65.8/60.9/59.5; target MSEs Var+Bias^2 = 4.00/2.00/6.50 (A: 4+0,
  B: 1+1, C: 0.25+6.25 — deck F36 states the dots are a schematic 2-D
  scatter and the printed MSEs are exact for the 1-D rules); shrink
  0.9 X-bar at mu=50: 28.24 vs 4.00; commute CSV recomputed mean
  41.56, median 40, s2 73.0067/70.0864, s 8.54439, shrink 41.248;
  shrink 0.8 X-bar+8 at mu=42 bias -0.4, var 3.6864, MSE 3.8464 vs
  mean 5.76, at mu=55 MSE 12.6864; crossings solved
  (8-0.2 mu)^2 = 2.0736 -> mu = 32.8 and 47.2; at mu=30 shrink MSE
  7.6864 > 5.76, so it loses below 32.8 — video B16 states the full
  winning interval "wins 32.8 - 47.2", correcting deck defect F49
  (deck F49 text says only "below about 47.2"; DECK_ISSUES.md entry
  confirmed; deck NOT edited). s2 theory: Var(s2 n-1) = 1728, divisor-n
  bias -5.76, Var 1592.52, MSE 1625.7. B20 extension checked
  uncomputed in values.json: 0.8 X-bar + 11 at mu=42 gives MSE 10.45
  (loses) — correctly left unanswered on screen. Geometry true in
  frames: B04 densities ordered mean narrowest/median wider/X1 flat;
  B08 SD curve 10/sqrt(n) through 25/2.00, 100/1.00, 400/0.50; B13
  bars true-height 312.5 > 225.0 > 208.3; B14 MSE-vs-p curves cross
  twice, p-hat wins at 0.1, p-tilde at 0.5; B16 parabola vertex at
  mu=40, win segment 32.8-47.2; B12 rings stroke-only circles (fix
  verified). One insight only (MSE = Var + Bias^2; slightly biased can
  win only near the truth it bets on; ranking flips), carried
  B01/B11/B12/B14/B16/B20/B21; no second insight. Deck F38 "optimal
  divisor n+1 under normality", F66 "biased down by about 5.76",
  F53 sim pins Normal(42,12), n=25, B=20000, seed 7505 all match the
  video verbatim. IMS2 licence: on screen in B22 credits ("Commute
  framing adapted from IMS2 / Cetinkaya-Rundel & Hardin, OpenIntro ·
  CC BY-SA 3.0 / adaptation shared under same licence", frame at
  292.6s inspected) AND in description.txt (full attribution +
  share-alike). No website link anywhere (script/beats/captions/
  description/scenes grep + all 23 settled frames viewed): none.
  Topic 1.4 HOLD untouched: B17 shows generic prompt ingredients
  only, no five-clause contract text (deck F53's contract line
  deliberately omitted). Gated answers F72/F74/F76/F78/F80 not
  revealed: the exercise setups (sigma=6/n=10, 0.9 X-bar at mu=40,
  library transfer 10.625/10.47/9.98/9.36/0.625/2.8125, 19.24) never
  appear in script/captions/scenes/frames; overlapping numbers that
  do appear (Laplace 0.00504/0.00450, bias +0.036, "36% relative
  bias", X1 not consistent) are deck-taught values from non-gated
  frames F17/F18/F27/F28/F39/F40, not the exercise answers. B20
  unanswered: three option chips shown with no selection/seal, signpost
  "HARDER · UNANSWERED", "?" token.
- S2 (gates/production) — PASS. All 23 beats inspected as settled
  frames extracted from final.mp4 (beat end - 0.4s) plus mid-beat
  frames B12 @155s, B16 @210s: no blank, no missing beat, fade-in
  notes settled by beat end. Blank scan re-run at 2 fps on final.mp4:
  only run 0.0-0.5s (title fade-in), longest outside title/credits
  0.0s, total 0.5s. Gap gate: silencedetect on narration stem
  reproduces audit intervals; longest gap 1.56s at 66.54-68.10s
  (<=2.5s); final mix has ambient throughout (only 0.75s + 0.77s
  silence at start/end). WPM: beats.csv narration 533 words;
  speech 293.0 - 54.9 = 238.1s -> 134 wpm, in 130-145 (see note
  below). Linter re-run independently (own LaTeX stripping, 4-grams
  vs deck): 0 hits. Static heuristics: no Flowchart/BulletedList/
  Arrow in scenes.py; gate audit flow/bullets/arrow/fadein/transform
  all 0, animate_move 41, easing 71. Ambient: loudnorm narration
  -17.35 LUFS, sound stem -34.20 LUFS, difference 16.9 LU, in
  16-20 LU. Captions: 51 cues, first start 4.0s, last end 286.95s
  (<= 293.03s), no overlaps, max line 42 chars. Beats: 23 rows
  B00-B22, contiguous, total 293.0s, all fields present, silent only
  B00/B22; hook B01 starts 4.0s (<=20s), predict B02 present.
  Thumbnail 1280x720: title + MSE decomposition bars (B11), all
  content above the bottom logo strip, no verdict/win-interval/
  target-B seal shown (non-spoiler). Fraction bars render correctly
  in B03 (theta-hat), B06 (s^2 fraction, E[sum]^2 = (n-1) sigma^2),
  B08 (Var(X-bar) = sigma^2/n), B11/B21 (MSE decomposition).
  B18 console lines verbatim vs deck outputs/commute-R.txt
  (73.00667, 70.0864, 8.544394, 41.56/40); Python sim 3.81 vs exact
  3.85 matches deck F66.
- S3 (cosmetic) — two minors, neither affecting legibility or
  correctness; PASS with notes (producer's "No overlaps" is slightly
  overstated): (1) B12: the deck's seeded target-A point (0.06,
  5.311) plots above the rings and its dot touches the "C" of the
  "SCHEMATIC TARGETS" signpost (close-up crop checked); the letter
  stays readable. The deck itself clips this point at +-4.5, so the
  video's wider plot range exposes it. (2) B03: the green seal sits
  on the panel edge and covers the colon in "estimator: a rule"
  (close-up crop checked); all letters remain fully legible.
  No clipping of any other label found.
- Reporting note (not a defect): gate_audit.json says
  "narration_words": 548 / wpm 138, while beats.csv split-count is
  533 words / 134 wpm. The 15-word difference is tokenisation:
  the audit regex splits hyphenated compounds ("seventy-three",
  "off-centre", etc.) into two tokens. Both figures are inside the
  130-145 wpm gate.
- Not published; no register/PROGRESS edit made by this QA.
