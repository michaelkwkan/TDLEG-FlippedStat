# QA — T5_3_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 290.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.3
- [x] captions cover narration, end<=duration: 50 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 268s / 290s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 524
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.17s at (155.54, 156.71); silence 18.2% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 39, 'rate_func_easing': 67}
- [x] GATE narration wpm (speech) 130-145: 137

## Manual review
Producer frame review 2026-12-13 (preview contact sheet, final
qa_frames B00-B15, end-of-beat frames B03/B04/B06/B11/B14, fix-build
frames B03/B06/B10): title B00 4s logo plate y=-1.15 and credits
B15 5s logo plate y=+1.35 render undistorted; three identical 30%
bars, predict coin tokens, symmetry die / seeded cumulative curve
32/50 to 527/1000 settling to fair 0.5 / belief calendar, synthetic
calibration bars 0.30 vs 28/100 then 54/200 with consistency seal
and crossed proof, unit-bar axioms, loaded-die fill vs four-0.3
overflow to 1.2 with dice containment cells, Dutch-book tickets
pay 1.2 receive 1 loss 0.2, seven coin sequences vs TTT with
1-1/8=7/8, synthetic reliability 0.94/0.06 with warrant questions,
unequal dice-total bars, simulated generic chat/console with
verbatim output lines, C.R.O.S.S. rail with crossed illustrative
333% claim, unanswered EXTENSION B13 and takeaway all legible.
Preview defects fixed before final delivery: persistent B01 bar
outlines across beats (fade-all transitions), B06 overflow clipped
at frame edge (narrower unit bar) and dice cells arriving too late
(faster segment acts, recalibrated TIME_SCALES), B03 fair-0.5 label
collision, B10 token/axis-label crowding, header/signpost overlaps
(B04/B11/B12). Serif signposting throughout; decluttered slate
stage; bottom caption zone kept clear. Content checked against
deck 5.3 v1.4 read in full (83 content frames): synthetic/
illustrative labels as in deck, gated exercise/self-study answers
(F66-F70) not used, no website link, no jamovi, no publication.
Silent render 291.1s vs planned 290.1s; every beat animation fills
its beat (actual 16.8-24.5s vs beats 17.1-25.0s, title/credits
3.9/4.0 and 4.9/5.0). Captions 50 cues, token sequence exactly
equals beats narration (542 gate tokens). Crosswalk accounts
F1-F83 (59 used, 24 OMITTED, no overlap/missing). Ambient stem
17.0 LU below narration (gate_audit.json).
Independent QA still required before QA_PASSED_PENDING_RELEASE.

## Independent QA — 2026-12-13

**Verdict: FAIL (one S2; no S1). Not QA_PASSED_PENDING_RELEASE until
the S2 is fixed and the rebuilt final is re-QA'd.** Producer section
above preserved unchanged; producer claims were not trusted.

### S2 defect (must fix)
- **B12 illustrative label missing on screen.** Deck F56 states the
  audited AI output is illustrative/invented and not a real transcript;
  brief.md requires synthetic/illustrative labels "on screen and in
  narration", and script.md B12 visual promises "Illustrative invented
  claim". Narration/captions do say "invented fluent claim", but the
  rendered B12 frame (mid/end inspected) shows only signpost
  "C.R.O.S.S. AUDIT", the crossed quoted claim, rail and fix tokens —
  no illustrative/invented label anywhere on screen (scene source has
  the word only in comments). A muted viewer/screenshot can read the
  quote as a real AI transcript, contrary to the deck. Fix: add an
  on-screen "ILLUSTRATIVE · INVENTED CLAIM" signpost/label in B12,
  rerender, update manifest/hash, re-QA B12.

### Evidence checked independently
- **Files/gates:** final.mp4 sha256
  `5d7b777287a2ea1869aba7ab752495a38bb1e95d3e744a70fe50ec1d1ba7be68`
  matches producer/manifest; ffprobe 1280x720, 30fps, H.264 + AAC mono
  48kHz, 290.133s. values.json sha256 matches manifest. SOURCE_LOCK
  deck hashes (content.tex/main.pdf/main-selfstudy.pdf/metadata.json)
  recomputed and match files under
  `fs_slides/topics/W05/T5_3/`. Beats sum 290.1s, contiguous.
- **Deck/crosswalk:** entire deck 5.3 v1.4 read (83 frames in
  content.tex, plus prompts/code/outputs/expected-values). Crosswalk
  accounts F1-F83 exactly: 59 used + 24 OMITTED, no overlap/missing
  (recomputed). One-insight spine (same number, three warrants;
  axioms as shared grammar; complement as remaining piece) is coherent
  and slide-consistent; workflow/C.R.O.S.S. beats serve that spine.
  B13 EXTENSION (varying 10/30/50% forecasts, deck F53 direction) is
  posed with "observed ?"/"dry complement ?" and no grouping method or
  complement values — genuinely unanswered. No gated leakage: exercises
  and self-study solutions F61-F70 omitted; gated values (spinner
  3/8-5/8, four-coin 15/16, 0.45/0.55/0.65 quotes, 150-day 66/0.44
  record, reciprocal 2.50) absent from narration/scene/description.
  No website link, no jamovi, no proprietary UI/logos.
- **Numbers recomputed from raw deck data (not verify/compute.py):**
  seeded coin run (seed 20261210) regenerated — all 14 cumulative
  points match fig_coin_cumulative.csv, 32/50=0.64, 527/1000=0.527;
  forecast CSV 200 rows, forecast constant 30, rainy 54, dry 146,
  missing 0; 28/100=0.28, 54/200=0.27, 146/200=0.73, 1-0.30=0.70,
  1/0.30=3.33; loaded die 5x0.1+0.5=1.0, four 0.3 = 1.2; Dutch book
  pay 1.2, receive 1, loss 0.2; three coins 7 with head vs TTT,
  1-1/8=7/8=0.875; reliability 1-0.94=0.06; dice totals counts
  1,2,3,4,5,6,5,4,3,2,1 over 36, total>=10 is 6/36 containing
  total=12 at 1/36. All match values.json/narration/screen.
- **Workflow/defaults:** B11 generic console lines (rows/missing/
  rainy/dry/proportions sum/complement) are verbatim in both deck
  outputs calibration_axioms_r.txt and _python.txt. Tool defaults
  verified by running: R mean(c(1,NA,0)) = NA (0.5 with na.rm=TRUE);
  pandas Series.mean() skips NaN by default (skipna). Excel token
  "Excel avg 0.27" agrees with deck =AVERAGE(B2:B201)=0.27.
  Synthetic/simulated labels present B02 (seeded, on screen), B04,
  B09, B11 (screen + narration); B12 is the exception above.
- **Frames:** extracted and inspected mid- and end-of-beat frames for
  every beat B00-B15, plus B03 three acts, B04 early, B06 loaded and
  overflow phases, B11 early, B12 claim, title, credits, thumbnail.
  Title/credits logo plates undistorted on light plate; thumbnail logo
  strip undistorted. Unit-bar overflow B06 fully in frame (fourth 0.3
  segment crosses the "1" marker, labelled 1.2 invalid); complement
  visuals B05 (A 0.30 / A-complement 0.70), B08, B09 correct and
  legible; signposting serif, symbols (≥, ∅, ⇒, ≠, Aᶜ) render.
  No clipping; end-of-beat frames clean apart from S3 items below.
- **Captions/audio/linter:** WebVTT 50 cues, 4.000-285.050s, max line
  42 chars; caption token sequence exactly equals beats narration
  (542 hyphen-split tokens). Independent 4-gram linter: 0 hits vs
  content.tex, and 0 vs content.tex+prompts/outputs/code. Loudness
  measured: narration -17.21 LUFS, sound stem -34.19 LUFS, i.e.
  17.0 LU below (16-20 gate). Silencedetect on narration stem:
  longest gap outside predict/outro 1.17s (155.54-156.71); predict
  pause 2.03s. Wpm basis: 542 tokens / 237.39s speech (290.1 minus
  52.71s detected silence) = 137 wpm; whitespace count 524 gives
  132 wpm on the same basis — both inside 130-145.

### S3 notes (non-blocking)
- B04 end frame: crossed "proof" chip sits tight against/overlapping
  the top of the "observed 54/200 = 0.27" label; still readable.
- B02 shows 20 schematic H/T tokens (13H/7T) beside the exact
  "32 heads of 50" label; B03 curve uses equal index spacing and
  smoothing with no axis ticks (deck figure is log-n) — schematic,
  endpoints labelled correctly.
- B11 bottom tokens (R/pandas/Excel) are small and low, partly in the
  caption zone; B12 narration paraphrases C.R.O.S.S. steps while the
  on-screen rail labels (Count/Recompute/Other tools/Principles/
  Scope) are correct. Crosswalk B11 frame range F34-F53 is broader
  than the ingredients/console/defaults actually shown. Coin
  simulation is labelled "seeded" on screen but not called synthetic
  in narration.

### S2 fix applied — 2026-12-13 (awaiting targeted re-QA; FAIL above stands)
- Visual-only fix in `scenes/t5_3_video.py` B12: added on-screen
  "ILLUSTRATIVE · INVENTED CLAIM" (gold serif, signposting style,
  size 22, centred at y=2.86 directly above the crossed claim chip),
  fading in simultaneously with the claim in the same 0.65s animation,
  so beat timing is unchanged (B12 actual 23.86s / 24.2s beat).
  No narration, beats, or captions changed.
- Rebuilt preview (`build_video.py T5_3_video --skip-tts`, 854x480,
  sha256 `d18769d69ab764005d2ea48f2f0f95f9424b903883f832439d4ba808270f5dc3`)
  and final (`--quality final --skip-tts`, 1280x720 30fps H.264/AAC
  mono 48kHz, 290.133s, sha256
  `3f7b8e13cbaa7c7efd04c5e63580f2f0b71a10fe63080131436b411443fd2a2f`,
  manifest updated to match). All automated checks and hard gates
  pass in both builds (linter 0 hits, longest gap 1.17s, wpm 137,
  sound stem 17.0 LU below narration).
- Captions unchanged: 50 cues, 4.000-285.050s, max line 42 chars,
  en.vtt sha256
  `08a3851fbaae040220a8e2a1463808e4c4631a7eff1aa1edd32878ee7702a613`
  (identical to pre-fix).
- Inspected full-res B12 mid (234.5s) and end (245.8s) frames plus
  B00-B15 contact sheet from the rebuilt final: label legible in both
  frames, no collision with header/claim/rail, no clipping, well
  clear of the caption zone; other beats unchanged in layout.
- Not QA_PASSED_PENDING_RELEASE: targeted independent re-QA of B12
  on this rebuilt final still required. No register/PROGRESS edit,
  no publication.

### Targeted independent re-QA of S2 fix — 2026-12-13

**Verdict: PASS (no S1/S2).** Prior FAIL and fix note above preserved
unchanged. This re-QA covers the rebuilt final only; it does not
authorise publication/release, and no scene/register/PROGRESS edit
was made by the re-QA.

- **Hash/manifest/ffprobe:** `render/final.mp4` sha256 recomputed
  `3f7b8e13cbaa7c7efd04c5e63580f2f0b71a10fe63080131436b411443fd2a2f`,
  matching the fix note and `render/manifest.json` `output_sha256`;
  ffprobe 1280x720, 30fps, H.264 + AAC mono 48kHz, 290.133s
  (audio 290.100s). `values.json` sha256
  `843612e381582252b0e539c309e8b52f66b81788837043c72186eb624fe3abc6`
  matches manifest; SOURCE_LOCK/manifest deck hashes recomputed
  against `fs_slides/topics/W05/T5_3/` (content.tex, main.pdf,
  main-selfstudy.pdf, metadata.json) and all match.
- **B12 label (the S2):** full-res frames extracted from the rebuilt
  final at 230.0s (claim arrival), 234.5s (mid) and 245.8s (end,
  beat 222.4-246.6s) all show "ILLUSTRATIVE · INVENTED CLAIM" in
  gold serif directly above the crossed claim chip, legible at
  1280x720, with clear separation from the "Reciprocal is not
  complement" header above and the chip/rail below; no collision,
  no clipping at frame edges, and it sits in the top zone, well
  clear of the bottom caption zone. Label and claim fade in
  together (scene source B12, same 0.65s animation), so the claim
  is never on screen unlabelled. S2 resolved.
- **Other beats / regressions:** fresh B00-B15 contact sheet
  (75%-of-beat frames) inspected: title/credits logo plates
  undistorted, synthetic/simulated/seeded labels present
  (B02/B04/B09/B11), B06 overflow in frame, B13 EXTENSION still
  unanswered ("observed ?" / "dry complement ?"), no new
  collision/clipping/caption-zone intrusion. Only the previously
  recorded S3 notes remain (e.g. B04 crossed "proof" chip tight
  against the observed label, B11 bottom tokens small/low);
  nothing new at S1/S2.
- **Narration/beats/captions unchanged:** beats contiguous, sum
  290.1s; captions 50 cues, 4.000-285.050s, max line 42 chars,
  en.vtt sha256
  `08a3851fbaae040220a8e2a1463808e4c4631a7eff1aa1edd32878ee7702a613`
  (as recorded pre-fix); caption token sequence exactly equals
  beats narration (542 hyphen-split tokens, 524 whitespace words).
- **Audio/gates/linter:** fresh `tools_gate_audit.py` run
  reproduces stored `render/gate_audit.json`:
  all gates true, longest gap outside predict/title/credits/outro
  1.17s at 155.54-156.71s (<=2.5s), wpm 137 (130-145), narration
  -17.21 LUFS vs sound stem -34.19 LUFS (17.0 LU below, 16-20
  gate), static heuristics flow/bullets 0. Independent 4-gram
  linter vs deck content.tex plus code/data files: 0 hits.
  Build log `build_s2fix_final.log` QA list all True; B12 actual
  23.86s / 24.2s beat, timing unchanged.
