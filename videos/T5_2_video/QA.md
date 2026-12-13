# QA — T5_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 276.6s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.2
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 256s / 277s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 497
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.19s at (162.29, 163.48); silence 18.6% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 37, 'rate_func_easing': 57}
- [x] GATE narration wpm (speech) 130-145: 140

## Manual review
- Frame review (preview + final qa_frames B00-B14, contact sheets and
  beat-end frames inspected): title B00 logo plate y=-1.15 and credits
  B14 logo plate y=+1.35 render undistorted on light plate; serif
  signposting + header on every beat, bottom caption zone clear.
- Preview defects fixed before final: Venn fill opacity washed solid by
  fade-in (entrance now shift-in, counts legible on translucent regions),
  S label clipping/overlap in B03 (moved inside sample-space box),
  B11 header/signpost overlap (header shortened), B09 token text too
  small (labels shortened), per-beat TIME_SCALES retimed to measured
  TTS (silent 277.7s vs planned 276.6s).
- Content: one insight (overlap is one region in both margins;
  partitions cannot share people); deck examples only, synthetic
  labelled; simulated generic workflow with verbatim deck output lines;
  illustrative AI claim labelled as in deck; B12 third-event EXTENSION
  posed unanswered; no gated answers, no website link, no publication.
- Crosswalk: 50 frames covered across B00-B14; 42 OMITTED rows
  (ordered-pairs arc, 2^n counting, De Morgan proof chase, Hong Kong
  check + gated solution F40-F41, exercises/gated answers, prompt
  card/appendix). Description checked against values.json (commute
  44/34/18/24, margins 78/52, at least one 96, not both 86; dice union
  10/36=27.8%; one-die union 2/3; clubs 25; quadrats 30).
- Final: 1280x720 30fps H.264/AAC, 276.60s, sha256
  28423e96a4d5fb63860c61bcede574ff949cb6095a00bd12d9e22fff7cf7bf47;
  gates: duration 180-300, longest gap 1.19s (<=2.5), linter 0,
  wpm 140 (gate count), ambient 16.9 LU below narration (16-20).


## Independent QA (2026-12-13) — FAIL (S2 present; do not release)

Reviewer did not trust producer QA. Read DECISIONS.md standards,
brief/script/beats/crosswalk/SOURCE_LOCK/values/verify, and the entire
source deck 5.2 at fs_slides/topics/W05/T5_2/content.tex (92 frames,
1162 lines) plus its code/outputs; extracted and inspected early/mid/end
frames for every beat B00-B14 (45 frames, contact sheets + full-res
beat-end frames incl. title/credits/thumbnail).

### Verified evidence (independent)
- Final: sha256 28423e96a4d5fb63860c61bcede574ff949cb6095a00bd12d9e22fff7cf7bf47
  matches producer/manifest; ffprobe 276.600s, 1280x720, 30fps H.264,
  AAC mono 48kHz, 6,948,076 bytes. Manifest/gate_audit consistent
  (duration, values_sha256 e00ce2d8... re-hashed, deck hashes in
  SOURCE_LOCK/manifest all re-hashed and match on-disk deck files).
- Numbers recomputed independently (not via producer values): commute
  CSV Counter (1,0)=44,(1,1)=34,(0,1)=18,(0,0)=24; margins 78/52,
  sum 130, union 96, not-both 86, neither 24. Clubs 13/5/7/15, union
  25, not-both 35, not-coding 22, claim errors 30/10/30. Quadrats
  13/9/8/20, union 30, not-both 41. Dice A (total>=10) 6 pairs,
  B doubles 6, overlap (5,5),(6,6), union 10, 10/36=27.78%->27.8%.
  One die union {2,4,5,6}, P=4/6=2/3. All match deck F13-F14, F20-F23,
  F27-F28, F37-F39, F59-F60, F66-F68 and values.json. verify/compute.py
  re-run passes and leaves values.json hash unchanged.
- Slide consistency / one insight / worth animating: PASS. Single
  insight (overlap one region in both margins; union subtract once;
  not-both 86 != neither 24) throughout; Venn sorting, ghost-duplicate
  merge, dice grid, shading/transfer and workflow genuinely earn motion.
  No new theorem/dataset/claim beyond deck. B12 third-event (walking)
  is a correctly flagged EXTENSION from deck F19 (three events),
  posed unanswered with no solution/counts leaked.
- Gated leakage: none in substance. B02 asks at-least-one/not-both/
  neither and B04/B07 answer 96/86/24, which coincide with gated
  F40-F41, but 96/24 are in non-gated worked example F37 and 86 in
  non-gated F59/outputs; exercises/self-study solutions F69-F80 and
  prompt-card appendix not used. Crosswalk covers 50 frames, 42
  OMITTED rows (42+50=92); omitted arcs correctly excluded.
- Synthetic/illustrative labelling: commute/clubs/quadrats synthetic
  (B01/B04/B08 signposts, B09 narration for commute+clubs, description
  all three); B11 claim signposted ILLUSTRATIVE CLAIM and narration
  "illustrative claim", matching deck F66 invented-for-slide. Fair/
  equally-likely dice scope stated B09. No website link/publication.
- Workflow: simulated generic chat/console, no proprietary UI/logos;
  console lines "both: 34  MTR only: 44", "bus only: 18  neither: 24",
  "regions sum to: 120" are verbatim R output lines (deck
  outputs/region_counts_r.txt); useNA="no"/dropna=True defaults and
  COUNTIFS=34 match deck F60. Prompt lines are paraphrase, not
  presented as verbatim. C.R.O.S.S. rail in B11.
- Captions: 47 cues, max line 42 chars, 04.000-271.550s inside beats;
  normalised caption text identical to narration (527 hyphen-split
  words). Cues are evenly split per beat rather than word-aligned (S3).
- Audio: narration LUFS -17.27, sound stem -34.20, difference 16.93 LU
  (16-20 gate) by independent loudnorm; mixed -18.25 LUFS. Independent
  silencedetect (-40dB) longest interior gap 1.18s (162.32-163.48),
  consistent with producer 1.19s, <=2.5s gate; title/credits silence
  only at ends. WPM basis: 527 hyphen-split words / 225.2s non-silent
  = 140 wpm; on whitespace words 497 it is 132 wpm — either basis in
  130-145. Anti-teleprompter: independent 4-gram linter of narration
  vs full deck text (8,577 words) and vs prompts/code/outputs: 0 hits.
- Title/credits/logo: B00/B14 logo lockup undistorted on light plate,
  correct department credit text; signposting header+signpost every
  beat; symbols union/intersection/>=/!= render correctly.

### Defects
- S2 (blocking) B09 (~163-182s): the true statement "coloured area
  != count" is struck through (cross_out in scene), visually negating
  the very claim narration asserts; and after the ellipses stretch,
  the "34" label sits mostly outside the B ellipse / left of the
  overlap lens, i.e. in the M-only region, while "18" hugs the B edge.
  Region membership — the video's one insight — is drawn wrong.
  Fix: remove strikethrough (or cross "coloured area = count") and
  reposition/resize so 34 remains inside the overlap after stretching.
- S2 (blocking) B03 (~44-65s): coloured student dots do not sort into
  their regions: cyan (M) dot lies outside the M circle, gold (B) dot
  lies outside the B circle, a grey neither dot overlaps the
  "S · 120 students" text, and the "both" label straddles the circle
  boundary half in M-only. Fix dot coordinates/label centre so every
  dot/label is unambiguously in its named region.
- S3 B07: De Morgan complements typeset with literal caret
  "(M ∩ B)^c = M^c ∪ B^c" instead of superscript complement.
- S3 pacing/transients: header slide-ins traverse and briefly overlap
  the signpost (e.g. B01, B04, B09 early frames); stage is near-empty
  for the first ~2.5s of most beats and key visuals complete only near
  beat end (visual lag behind narration, e.g. B08/B10/B11 mid-beat).
- S3 B10 bottom tokens (useNA/dropna/COUNTIFS) sit in the caption zone
  with small text; B11 on-screen claim omits the "30 not coding" part
  (narration and 22-fix cover it); workflow never names R/Python/Excel
  on screen (tokens + "spreadsheet COUNTIFS" narration imply them).
- S3 thumbnail: white logo strip clips the bottom lines "at least one
  club · 25" / "either species · 30".
- S3 documentation: crosswalk source_excerpt column repeats one generic
  sentence for every beat rather than frame-specific excerpts; B09
  narration names commute+club synthetic but not quadrats (B08
  signpost + description do label quadrats synthetic).

### Verdict
FAIL — no S1, but two S2 visual/content defects (B09, B03) must be
fixed and re-QA'd (new hash/gates) before QA_PASSED_PENDING_RELEASE.
All mathematics, deck consistency, captions, audio gates and linter
pass independently. No scenes/register/PROGRESS edited by reviewer;
no publication or link made.

## Fix note (2026-12-13, producer; targeted re-QA pending)

Visual-only fix for the two S2 defects above (FAIL section preserved
unchanged); no narration, beats, captions or timing changes.

- B09: removed the strikethrough from the true statement "coloured
  area ≠ count" (now green, pulsed for the same 0.75s the cross-out
  took). "34" and "18" now move with the ellipse stretch to the
  post-stretch lens centre (-2.81, 0.55) and B-only centre
  (-1.84, 0.55), so both stay wholly inside their regions.
- B03: student dots repositioned so every dot (radius 0.09) lies
  wholly in its named region (cyan M-only, green both, gold B-only,
  grey neither clear of the "S · 120 students" label); "both" label
  reduced to size 20 so it fits wholly inside the overlap lens.
- S3 (low-risk): B07 De Morgan complements now typeset with
  superscript ᶜ instead of literal "^c"; B08 bottom lines raised to
  y=-2.32 so the thumbnail logo strip no longer clips them.
- Rebuilt preview + final with build_video.py --skip-tts; all
  automated checks and gates pass (duration 276.6s, longest gap
  1.19s, linter 0 hits, wpm 140, ambient 16.9 LU below narration).
  Final 1280x720 30fps H.264/AAC, 6,952,065 bytes, sha256
  702d12eb3bba516efcbb522d5d60367898650c7fa0a3e0cfbf8a447b1fe7f806.
  Captions (en.vtt), narration.wav, beats.csv and script.md hashes
  unchanged from the FAIL build. Full-res B03 (63.5s) / B09 (180.8s)
  frames, B07 frame, thumbnail and contact sheet inspected: dots,
  labels and counts all in-region, no strikethrough, thumbnail
  lines clear of the logo strip.
- Register/PROGRESS not edited; no publication or link. Awaiting
  targeted independent re-QA before any status change.

## Targeted independent re-QA (2026-12-13) — PASS (no S1/S2)

Reviewer re-checked only the S2 fix scope plus regressions, without
trusting producer claims. Prior FAIL and fix-note sections above are
preserved unchanged.

### Verified evidence (independent)
- Final: sha256 702d12eb3bba516efcbb522d5d60367898650c7fa0a3e0cfbf8a447b1fe7f806
  matches the fix note and render/manifest.json output_sha256;
  ffprobe 276.600s, 1280x720, 30fps H.264, AAC mono 48kHz,
  6,952,065 bytes. Manifest values_sha256 e00ce2d8... and all four
  deck hashes (content.tex/main.pdf/main-selfstudy.pdf/metadata.json)
  re-hashed on disk and match SOURCE_LOCK.json/manifest.
  gate_audit.json gates all true and consistent with measurements
  below.
- B03 S2 FIXED: full-res frames at 44/47/50/53/56/59/61/62.5/63.5/
  64.5s (transitions + end state). At end state both cyan dots lie
  wholly inside M-only, both green dots wholly inside the overlap
  lens, both gold dots wholly inside B-only, and both grey neither
  dots sit outside the circles clear of the "S · 120 students" text.
  The "both" label (size 20) lies wholly inside the lens, touching
  neither arc; "M only"/"B only"/"neither" labels are in-region.
  No collisions, clipping or caption-zone intrusion.
- B09 S2 FIXED: full-res frames at 164/167/170/173/176/178/179.5/
  180.8/181.5s (pre-stretch, stretch transition, end state). After
  the stretch, "34" sits wholly inside the overlap lens and "18"
  wholly inside B-only (clear of both ellipse edges); "44" remains
  in M-only and "neither 24" below. "coloured area ≠ count" is
  green and NOT struck through at any sampled time (scene pulses it
  for 0.75s; cross_out is now used only on the false B11 claim).
  No collisions/clipping/caption intrusion in end state.
- S3 fixes confirmed: B07 (132/136/140/142.5s) De Morgan lines now
  read "(M ∩ B)ᶜ = Mᶜ ∪ Bᶜ" and "(M ∪ B)ᶜ = Mᶜ ∩ Bᶜ" with
  superscript complement, no literal "^c", counts 44/34/18 in-region.
  Thumbnail (1280x720, sha256 c9cb6689...): "at least one club · 25"
  and "either species · 30" are fully clear above the white logo
  strip; region counts 13/5/7/15 and 13/9/8/20 in-region.
- Regression spot-check: beat-end frames B00/B01/B04/B05/B06/B10/
  B11/B12/B13/B14 (2/22/83/102/122/208/231/250/270/274s) show no new
  collisions, clipping or content changes; title/credits logo plates
  undistorted.
- Narration/beats/captions unchanged: beats.csv (sha256 859f207b...)
  and script.md (bf404584...) timestamps predate the fix build, as do
  all audio/B01-B13.mp3 stems; captions/en.vtt sha256 22964dbb...,
  47 cues, max line 42 chars, 04.000-271.550s, normalised caption
  text identical to beats.csv narration (527 hyphen-split words,
  497 whitespace words). narration.wav/mixed.wav were re-rendered in
  the fix build, so a hash comparison against the FAIL build is not
  available from the FAIL record; however independent loudness/gap
  measurements reproduce the FAIL build's values exactly (below),
  corroborating the same narration.
- Audio/gates (independent): narration -17.27 LUFS, sound stem
  -34.20 LUFS, difference 16.93 LU (16-20 gate); mixed -18.25 LUFS.
  Silencedetect (-40dB) longest interior gap 1.18s (122.52-123.70s;
  1.16s at 162.32-163.48s), <=2.5s gate. WPM 140 on the gate basis
  (527 words / 225.2s speech), 132 on whitespace words — either
  basis inside 130-145. Anti-teleprompter: independent 4-gram linter
  of narration vs deck 5.2 tex/txt/code/outputs (13,780 words):
  0 hits.

### Remaining defects (S3 only, non-blocking)
- Prior S3 items not in fix scope remain: header slide-in transients,
  near-empty stage early in beats / visual lag, B10 bottom tokens in
  the caption zone, evenly-split (not word-aligned) caption cues,
  crosswalk source_excerpt repetition. B09 synthetic/fair-dice tokens
  briefly pass over the "coloured area ≠ count" line while dropping
  (~176s) before settling clear of it.

### Verdict
PASS — both S2 defects (B09 strikethrough/34-18 placement, B03
dots/"both" label) are fixed and verified at full resolution
including transitions and end states; B07 superscript and thumbnail
S3 fixes confirmed; no S1/S2 defects and no regressions found.
Eligible for QA_PASSED_PENDING_RELEASE. No scenes/register/PROGRESS
edited by reviewer; no publication or link made.
