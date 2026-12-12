# QA — T7_3_clt

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 237.0s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 7.3
- [x] captions cover narration, end<=duration: 40 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 215s / 237s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 428
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.53s at (82.09, 83.62); silence 19.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 8, 'animate_move': 77, 'rate_func_easing': 170}
- [x] GATE narration wpm (speech) 130-145: 138

## Manual review
(preview + final qa_frames B00-B11, late-beat spot frames)
- [x] One insight, deck-faithful: averaging iid copies melts skew toward a
  bell centred at mu with SD sigma/sqrt(n); bias and raw data unchanged.
  Exact gamma densities (exponential mu=sigma=10 synthetic model), seeded
  rain of 600 n=5 means, histogram/curve morph n=5->30->100 at fixed centre.
- [x] Signposting scheme explicit on screen every act: "synthetic model ·
  one job", "population · one job at a time", "n = 5/30/100 · independent
  draws · reset each sample", "n = 30 · exact versus bell",
  "biased frame · n = 400" (left-aligned, fully in frame).
- [x] Declutter: title fades out; stage cleared between acts; fused quintet
  tokens and rain removed before morph; no stray tokens/label fragments in
  final frames (preview defects fixed: recursive zero-fill-safe fades,
  ReplacementTransform for MathTex labels/bracket/scheme, n_lab repositioned,
  population area fill, bars rise after rain, legend/indiv/std-form spacing).
- [x] Typography: Latin Modern Roman serif + MathTex mu/sigma/x-bar
  (X-bar dot-sim N(mu, sigma^2/n), standardised form, sigma/sqrt(n) bracket
  with synchronized highlights in B06). Slate/pastel, colour + label/position.
- [x] Title scene (FlippedStat, title, Topic 7.3, logo plate) and credits
  scene (logo plate, FlippedStat by Department of Statistics and Data
  Science, CUHK). NO website link anywhere (grep scenes/beats/description/
  captions clean). No publication; release pending Kan.
- [x] Harder variant posed unsolved (skewness 2/sqrt(n) -> 0.1, n = ?);
  answer not computed in values.json; gated exercise answers unused.
- [x] Beat animation fills beats: actuals within 0.7s of every beat
  duration (TIME_SCALES retimed after TTS speed +8 and beat retiming;
  preview gate fails gap 3.2s / wpm 126 / B03 truncation all fixed).
- Residual S3: rain dots transiently cross the scheme label while falling
  (B04); MathTex labels double-expose briefly mid-morph (B05); caption cue
  sync beat-proportional; audio judged by metrics, not listening;
  TTS public-release licence pending Kan's release decision.

## Independent QA (2026-12-12, not producer) — PASS with S2 residuals, pending release
- S1: none. All content/numeric/gate claims reproduced independently.
- File: ffprobe 237.033s, 1280x720, 30fps h264 + AAC 48kHz mono,
  5,939,157 bytes; SHA-256 156a6a2c27a940fac1da9146d0d1781e08062c156c
  533c80c147cae650838ee4 = manifest/QA claim. values.json SHA ca293ad2…
  = manifest. Deck 7.3 v1.4 (W07/T7_3) content/main/main-selfstudy/
  metadata hashes all = SOURCE_LOCK.json (no drift, no HOLD).
- Recompute (own numpy/scipy, seed 7303, B=20,000/n, iid Exp(mu=10),
  reset each sample): sim mean/SD/skew exactly values.json —
  n=5 9.981/4.4657/0.8837, n=30 10.0036/1.8327/0.3485,
  n=100 9.9994/1.0006/0.2093; rain/exemplar first means 6.005/5.194/
  18.683/6.104. Theory SD 10/sqrt(n)=4.472/1.826/1.000, skew
  2/sqrt(n)=0.894/0.365/0.200 — narration/on-screen 4.47/1.83/1.00 and
  0.89/0.37/0.20 correct; centre mu=10 fixed. Tail n=30 P(x-bar>15):
  exact gamma 0.007337 (0.73%) vs CLT 0.003085 (0.31%), ratio 2.378
  (on-screen ~2.4x) = deck F12 table. Bias: SE=20/sqrt(400)=1,
  (52-45)/1=7 SE = deck F46. Deck sim table (F21) differs slightly
  (own stream); video narrates theory values, so no inconsistency.
- Gates: own 4-gram linter vs deck content.tex = 0 hits; scene flow/
  BulletedList/Arrow/FadeIn 0, Transform 8, .animate 77; no URL in
  scenes/beats/script/description/captions. Captions 40 cues, max line
  42 chars, last end 231.95s, word sequence exactly = beats narration.
  Audio loudnorm: narration -17.18 LUFS, sound stem -34.21 (17.0 LU
  below), final -18.23 LUFS TP -1.26 dBTP — all as claimed. Own
  silencedetect (-45dB): longest gap outside title/predict/credits
  1.50s at 82.12-83.61s (claim 1.53s; threshold difference only);
  2.25s gap spans predict->B03 boundary, excluded by gate definition.
  WPM 138 consistent (436 gate words / speech time). Chapters match
  beat starts. Thumbnail 1280x720 present.
- Frames: fresh extraction mid+late for all beats B00-B11 inspected.
  Signposting present every act ("synthetic model · one job",
  "population · one job at a time", "n = 5/30/100 · independent draws ·
  reset each sample", "n = 30 · exact versus bell", "biased frame ·
  n = 400"; B06 assumptions label instead). Crosswalk frame refs
  verified against deck frame order (F2/F9 densities, F12-14 pricing/
  no-magic, F21 sim, F23/F25 skew, F45-48 bias, F51 data-not-normal,
  F68 credits; 76 frames total); EXTENSIONs flagged, omissions listed,
  gated F56-F64 unused, harder variant (skew->0.1) posed unsolved and
  not computed in values.json.
- S2 (cosmetic, fix if re-rendering; producer "stage cleared/no stray"
  claim is overstated): (1) B02 whole beat retains a faint ghost of the
  B01 population curve + 0-30 axis under the three silhouettes, crossing
  the "still lopsided" label zone. (2) B05 held final frame: "centre
  never moves" overlaps the mu +/- sigma/sqrt(100) bracket label
  (both readable, glyphs touch). Mid-morph B05 label double-exposure
  also visible at beat midpoint (producer-noted).
- S3: B04 end frame keeps exemplar tokens 6.1/18.7 over the histogram
  (6.1 occludes bars); rain dots transiently cross scheme labels
  (B01/B03); B06 equation renders X-bar ~ N(mu, sigma^2/n) with plain
  sim (narration "behaves roughly like" covers it; deck shorthand is
  dot-sim); B07 tail shading very faint beyond 15; harder-variant
  answer coincidentally equals bias n=400 shown earlier — not stated
  or derivable from that beat, no leak; caption sync beat-proportional;
  audio judged by metrics, not listening; TTS licence/release = Kan.

## S2 defect fix log (2026-12-12, producer) — independent verdict preserved
- Verdict unchanged: Independent QA PASS with S2 residuals, pending release
  (section above is the historical record for SHA 156a6a2c…ee4; the two S2
  items below are now fixed and re-rendered, not independently re-QA'd).
- (1) B02 ghost FIXED: B01 population curve/axis/mu (previously dimmed to
  0.25/0.35/0.35 for the whole predict beat) now fade out fully and are
  removed with bundle/question/dots/pop_area (combined 1.7s = previous
  0.9+0.8 timing); B03 recreates axis/curve/mu/pop_area fresh and fades
  them in (anims built before zeroing, so MathTex tick-label fills restore).
  Evidence: final.mp4 frames at 30.62s and 33.0s show only the three
  silhouettes + labels + scheme, no ghost curve/axis/mu crossing the
  "still lopsided" zone; 36.5s frame confirms B03 stage restored with
  axis tick labels, curve, area and mu line.
- (2) B05 overlap FIXED: "centre never moves" moved [-4.2, 2.45] ->
  [-4.55, 2.90], clear of the mu +/- sigma/sqrt(100) bracket label
  (x=-1.97, y=2.23), the scheme label and the n=100 SD/skew label.
  Evidence: held frame at 110.5s, labels fully separated, no glyph contact.
- No narration/beats/TTS change: audio/B01-B10.mp3 SHA-256 all unchanged
  (verified against pre-build hashes); rebuild reused existing TTS.
- Re-render: `.venv/bin/python build_video.py T7_3_clt --quality final`
  from ~/workspace/flippedstat/videos, exit 0; silent render 236.9s vs
  planned 237.0s; verify/compute.py passed in build.
- New file: render/final.mp4 237.033s, 1280x720, 30fps h264 + AAC 48kHz
  mono, 5,943,821 bytes; SHA-256
  05cb2cf6b161af23642ac39edc17cf1c3576a8ec86cd90343eebc136f1941d32
  (= render/manifest.json output_sha256; values_sha256 ca293ad2… unchanged).
- Gates (build QA list all True; render/gate_audit.json): duration 237.0s,
  longest gap outside predict/outro 1.53s at 82.09-83.62s, linter 0 hits,
  flow/bullets/Arrow/FadeIn 0, Transform 8, animate 77, easing 170,
  wpm 138, narration -17.18 LUFS, sound stem 17.0 LU below narration,
  captions 40 cues, lines <=42 chars. S3 residuals above unchanged.

## Independent re-QA of S2 fix (2026-12-12, not producer) — PASS, pending release
- Scope: targeted re-check of the two prior S2 items only, plus hash/
  ffprobe/gates and title/credits; prior sections above preserved as the
  historical record for SHA 156a6a2c…ee4. No scenes/register/PROGRESS edited.
- File verified: render/final.mp4 SHA-256
  05cb2cf6b161af23642ac39edc17cf1c3576a8ec86cd90343eebc136f1941d32
  = manifest output_sha256; 5,943,821 bytes; ffprobe 237.033s,
  1280x720, 30fps h264 + AAC 48kHz mono. values.json SHA ca293ad2…
  unchanged = manifest values_sha256.
- Gates (render/gate_audit.json, all true): duration 237.0s; longest gap
  outside predict/outro 1.53s at 82.09–83.62s; linter 0 hits;
  flow/bullets/Arrow/FadeIn 0, Transform 8, animate 77, easing 170;
  wpm 138; narration −17.18 LUFS, sound stem 17.0 LU below. Own checks:
  captions 40 cues, max line 42 chars, last end 00:03:51.950; no URL in
  scenes/beats/script/description/captions; scene flow/BulletedList/
  Arrow/FadeIn 0, .animate 77.
- B02 ghost FIXED: fresh frames at 25.0/28.5/30.62/33.0s show only the
  scheme label, "Pause. Guess first.", the three silhouettes with
  still lopsided / in between / bell-like labels and the ? token — no
  residual B01 population curve, 0–30 axis or mu line crossing the
  "still lopsided" zone at any sampled point in the beat.
- B03 restore clean: 36.5s frame shows axis 0–30 with tick labels,
  population curve + area fill and mu dashed line at 10 restored;
  45.0/55.0s frames show exponential population, mu = 10, sigma = 10
  bracket and long-right-tail label fully legible, no new collisions
  (rain dots transiently crossing the scheme label at 45.0s is the
  pre-existing S3 noted above, unchanged).
- B05 overlap FIXED: held frame at 110.5s shows "centre never moves"
  fully separated from the mu ± sigma/sqrt(100) bracket label, the
  scheme label and the n = 100 SD/skew label — no glyph contact.
  103.0s n = 100 frame likewise clean. Mid-morph label double-exposure
  at 90.0/97.0s remains as previously noted (producer residual / prior
  S2 note), transient during the n = 30 morph; not a new collision and
  not the held-frame defect that was fixed.
- Title (2.0s) and credits (234.5s, full card in qa_frames/B11):
  FlippedStat, title, Topic 7.3 · Central Limit Theorem, logo plate;
  credits logo plate + FlippedStat by Department of Statistics and Data
  Science, The Chinese University of Hong Kong. No website link, no
  collisions or clipping.
- Verdict: PASS. Both S2 items confirmed fixed in the new render; no new
  collisions introduced in the re-checked beats. Remaining residuals are
  the pre-existing S3 items above; TTS licence / public release still
  pending Kan's decision.
