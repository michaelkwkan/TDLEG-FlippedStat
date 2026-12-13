# QA — T5_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 270.2s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.5
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 249s / 270s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 500
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.11s at (145.01, 146.12); silence 19.6% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 33, 'rate_func_easing': 73}
- [x] GATE narration wpm (speech) 130-145: 138

## Manual review
Producer QA (pilot v5) — independent QA follows; not a release decision.
Deck on disk: Topic 5.5 Addition law (main.tex/metadata.json, v1.4 RICH-DRAFT),
entire content.tex read (76 frames incl. titlepage, gated solutions, appendix);
source-locked hashes in SOURCE_LOCK.json. Deck maths audited in verify/compute.py
(cards/die enumerated; subjects/triage/MTR/email checked; clubs recomputed from
data/clubs_synthetic.csv, regions 18/15/13/10/7/5/5/27, matched to
fig_club_regions.csv and outputs/clubs_union_{python,r}.txt verbatim): no deck
defect found, deck not edited. Gated exercise answers not used/revealed.
- [x] Exactly ONE insight: adding "or" counts overlap twice; correction counts
  every region exactly once (disjoint = zero correction; three-event +3-3+1).
- [x] Final 270.23s (180-300 gate), 1280x720 30fps H.264/AAC, 6,347,812 bytes,
  SHA-256 119dde74ce7e8bbd58971828cde66c9d2fcc7add9ec4daa8ef188f35c0ba0c2e;
  preview 854x480 270.20s SHA b7f75ec73f710fa1c62ffa174c92257329482b9a1f6a845d3de1302273cccb31.
- [x] Gates: linter 0 hits; wpm_speech 138 (130-145); longest gap outside
  predict/title/credits 1.11s (<=2.5); flow/bullets/Arrow/FadeIn calls 0;
  duration/captions/hook/predict checks pass (gate_audit.json, manifest.json).
- [x] Narration fresh English TTS avocado_v2:MAI_03 speed 93 all beats,
  retimed to measured mp3+0.8s (predict +2.0s); 501 words.
- [x] Sound synthesized in code only (fs_manim/sound.py): narration -17.24 LUFS,
  sound stem -34.20 LUFS = 17.0 LU below (16-20 target), ducked; final
  -18.28 LUFS, true peak -1.27 dBTP (metrics, not listening).
- [x] Captions captions/en.vtt 47 cues, lines <=42 chars, hand-checked vs script.md.
- [x] Visual: contact_sheet.png + qa_frames B00-B15 inspected at preview and
  final; fixed opaque-Venn fade defect (GrowFromCenter), beat TIME_SCALES sync
  (silent 275.7s vs planned 270.2s, ~2% global retime), signpost inset, B11
  typed-line overflow. Title/credits soft-pill official logo first/last beat;
  serif/MathTex (union/intersection symbols), signposting labels, equation
  term highlights, fade-before-enter acts, no bullets/flowchart/teleprompter.
- [x] Workflow B11 simulated generic chat/console, live typing, verbatim deck
  output lines, R/Python -99 missing-code defaults; C.R.O.S.S. B12 illustrative
  claim labelled; synthetic labels B05/B07/B08/B10/B11 narration+signposts.
- [x] Crosswalk: every deck frame COVERED (46) or OMITTED with reason (30);
  B13 four-club tally flagged EXTENSION, posed unanswered, not computed.
- [x] No website link (grep clean), no publication/upload, Topic 1.4 HOLD
  untouched, VIDEO_REGISTER.csv/PROGRESS.md not edited by producer.
S3 notes: caption sync beat-proportional; audio judged by metrics not listening;
TTS public-release licence pending Kan release decision; signposts sit near
left edge (in frame, checked on final contact sheet).

## Independent QA — 2026-12-13 (subagent, producer QA not trusted)

**Verdict: FAIL — S2 defects present (no S1).** PASS requires no S1/S2.
Fixes below require re-render (hash will change) + re-QA of affected beats.
No scene/register/PROGRESS edits, no publication/link made by this QA.

### Evidence verified independently
- Artefact: render/final.mp4 SHA-256
  119dde74ce7e8bbd58971828cde66c9d2fcc7add9ec4daa8ef188f35c0ba0c2e
  (matches producer claim), 6,347,812 bytes; ffprobe 1280x720, 30fps,
  H.264/AAC mono 48kHz, duration 270.233s (audio 270.200s), in 180-300 gate.
  Manifest output/values hashes match files; manifest deck hashes =
  SOURCE_LOCK.json; all 10 SOURCE_LOCK deck files re-hashed on disk, all match
  (content/main/main.pdf/main-selfstudy/metadata/code x2/outputs x2/CSV).
- Deck: DECISIONS.md read; entire deck 5.5 content.tex read via SOURCE_LOCK
  (75 labelled frames + titlepage = 76; gated solutions read only to check
  leakage, not used). Crosswalk: 46 COVERED + 30 OMITTED = 76, every frame
  accounted; B13 flagged EXTENSION.
- Maths recomputed from scratch (not verify/compute.py): cards enumerated
  26/12/6/32, 8/13≈0.62, regions only-red 20/both 6/only-face 6/neither 20;
  subjects 90+70-40=120 (0.60), neither 80 (0.40), regions 50/40/30/80;
  die even∩{1}=∅, 3/6+1/6=4/6, product 1/12≠0 (not independent);
  triage 0.50+0.30+0.20=1.00, routine-or-urgent 0.80; clubs CSV (100 rows,
  cells only 0/1, no -99 present) singles 40/35/30, pairs 15/12/10, triple 5,
  inclusion-exclusion 105-37+5=73 = direct row count 73, none 27,
  regions A-only/B-only/C-only/AB-only/AC-only/BC-only/ABC/none =
  18/15/13/10/7/5/5/27 (sum 100, inside 73; region-derived singles/pairs
  reconcile: A 18+10+7+5=40 etc., |A∩B|=10+5=15 etc.); tally triple
  +3-3+1=1, pair-only +2-1=1, single-only +1; bounds [0.40,1], 0.73 inside,
  1.05 outside, naive overcount 32=37-5; Excel route
  (SUM singles-SUM pairs+triple)/100=0.73 arithmetically (not shown on screen).
  values.json matches all recomputed values. No deck maths defect found.
- One insight holds (overlap counted twice → correction counts each region
  once; disjoint = zero correction B06, partition B07, three-event tally B09,
  bounds/C.R.O.S.S. audit B10/B12, workflow two routes B11 all serve it).
  Slide-consistent; no new dataset/theorem. B13 four-club EXTENSION posed
  unanswered (singles/pairs/triples/quadruple "?" slots, signs not revealed).
  No gated-answer leakage (scene/script/captions/description grepped for
  exercise topics/values: no hits). Synthetic labels: narration+signposts
  B05/B07/B08, narration B10/B11, chat line B11; B12 claim labelled
  "illustrative invented claim" on screen + "invented" in narration.
  No website link, no proprietary UI/logos (generic chat/console), no jamovi.
- Workflow B11: console lines are verbatim subset of deck
  outputs/clubs_union_python.txt (rows 100, missing 0, union 73 both routes,
  P=0.73); chat lines paraphrase prompt ingredients (file/0-1/-99/diagnostics/
  two routes) consistent with improved prompt; R na.strings / Python
  na_values chips correct per deck fs55-49. C.R.O.S.S. B12 letters/labels
  match deck (count/recompute/other tools/principles/scope), fixes 0.73/0.27.
- Captions: 47 cues, max line 42 chars, 04.000-265.150s (before credits);
  caption word sequence exactly equals beats.csv narration word sequence
  (501 normalised tokens; 500 whitespace words — C.R.O.S.S. tokenisation).
  Independent 4-gram linter (narration vs LaTeX-stripped content.tex): 0 hits.
- Audio (own loudnorm/silencedetect on stems + final): narration -17.24 LUFS,
  sound stem -34.20 LUFS (16.96≈17.0 LU below, in 16-20), final -18.28 LUFS,
  true peak -1.27 dBTP; longest narration gap outside title/predict/credits
  1.07-1.11s (method-dependent, ≤2.5 gate; predict gap ≈2.3s); speech
  ≈217.1s → ≈138 wpm (130-145 gate). Metrics only, not listening.
- Frames: own mid/end extracts for every beat B00-B15 from final.mp4 plus
  producer qa_frames/contact sheet/thumbnail/outro inspected. Title/credits
  official logo undistorted on soft pill, credits wording correct; signposts
  in frame (no clipping), headers clear of signposts, caption zone clear,
  MathTex ∪/∩ correct, equation term highlights colour-matched to Venn
  (B04 P(A)/P(B)/-P(A∩B) pulses; B03 -6, B05 -40, B06 -0 shrink, B07 bracket
  0.80). B09 ABC token centre inside all three circles; tally chips
  +3/-3/+1/=1 correct.

### Defects
- **S2 (B10 label occlusion + ambiguity):** in the final bounds state
  (e.g. t≈185s) the crossed "1.05" chip (centre 5.9,-1.35, 1.5x0.62) covers
  the "none / 27" bar label (5.6,-1.3) — the none count is unreadable exactly
  when bounds are shown. Bar labels also omit "only": "A 18 / AB 10" vs deck
  "A only 18 / AB only 10" (fs55-29/31), conflicting with A=40 and
  |A∩B|=15 taught earlier; only the EIGHT REGIONS signpost disambiguates.
  Fix: move 1.05 chip clear of the label; relabel A only/B only/C only/
  AB only/AC only/BC only (or add explicit "only-regions" header).
- **S2 (B13 Venn membership):** four circles (centres (±1.35,0.95/-0.75),
  r=1.5) have no common intersection — centre (0,0.1) is 1.60 from each
  circle centre, i.e. outside all four; the gold "ABCD" token masks the gap
  and sits where a student in all four clubs cannot be. In a region-counting
  video this misdraws the very membership B13 asks about. Fix: true
  four-set diagram (ellipses or closer circles with genuine common region)
  or remove/reposition token so it does not claim a non-existent region.
- S3: B05/B10 bar heights have non-zero offsets (B10: 5→0.60 vs 27→2.15;
  B05: 30→1.14 vs 80→2.45), so heights are not proportional to counts
  (labels correct). Make proportional if re-rendering.
- S3: B08 bars sit side-by-side below a "100 students" line (not stacked
  past a ceiling as beats/script visual claims); B03 "duplicate copy slides
  away" is actually tally chip x2→x1. Documentation/visual-metaphor mismatch,
  numbers unaffected.
- S3: B03 region labels and B06 die tokens 2/6 straddle circle boundaries;
  B09 full inclusion-exclusion formula never displayed (only P(A∪B∪C) +
  tally chips, narration carries it); B12 sub-labels truncated
  (principles/scope); Excel third route (deck fs55-49) omitted on screen.
- S3: caption timing beat-proportional, not word-level; crosswalk
  source_excerpt column is identical boilerplate per row (frames/values still
  traceable via beats/value_keys); TTS public-release licence pending Kan
  decision; audio judged by metrics, not listening.

## S2 fix — 2026-12-13 (producer fix; independent FAIL above preserved)

Visual-only fix in scenes/t5_5_video.py; narration/beats/captions text,
timing and audio unchanged (beats.csv/script.md untouched, --skip-tts).
Targeted independent re-QA of B10/B13 still to follow; this is not a PASS.

- B10: bar labels relabelled "A only 18 / B only 15 / C only 13 /
  AB only 10 / AC only 7 / BC only 5 / ABC 5 / none 27" (deck only-region
  wording). Crossed "1.05" chip moved from (5.9,-1.35) w=1.5 to
  (6.46,-1.82) w=1.02, beyond/above the "1" bounds-rail token and clear of
  the "none / 27" label; verified readable in the final bounds state
  (full-res frame t=185.0s, preview t=185.0s, contact sheet).
- B13: four circles replaced by a true four-set Venn of congruent ellipses
  (semi-axes 2.1 x 1.25, centres (±0.55, 0.65/-0.45), major axes radial
  135/45/-135/-45 degrees), colour-matched A/B/C/D labels in the single-only
  lobes. Grid check: all 15 non-empty membership regions exist; the ABCD
  token disc (r=0.52, and pulsed x1.16) lies wholly inside all four
  ellipses (worst normalised ellipse value 0.35 unpulsed, <1), so the
  all-four region genuinely exists and the token does not mask a gap.
  EXTENSION challenge unchanged: singles/pairs/triples/quadruple "?" slots,
  no signs or answer revealed. Ellipses, labels and token sway together
  (same timing); verified full-res frame t=245.0s + contact sheet.
- Rebuild: stale-cache care — scene __pycache__ and both qualities'
  partial_movie_files deleted before rebuilding, so every animation
  re-rendered from the edited scene. Preview then final via
  build_video.py T5_5_video --quality {preview,final} --skip-tts
  (logs render/build_{preview,final}_fix.log; one final attempt was killed
  by a service restart at B00 and rerun to completion).
- Gates (final build, all pass): duration 270.2s, verify/compute.py,
  source lock 5.5, captions 47 cues lines <=42, hook 4.0s, predict beat,
  longest gap 1.11s at (145.01,146.12) <=2.5, anti-teleprompter linter
  0 hits, flow/bullets/Arrow/FadeIn 0, wpm_speech 138 (130-145).
  gate_audit.json gates all true; manifest output hash matches final.mp4.
- Artefacts: render/final.mp4 1280x720 30fps H.264/AAC, 270.200s,
  6,387,309 bytes, SHA-256
  51acccca5f30b1d66c5770d39b4a112f8a652083aa2156d0b5ceaf6857e3a292;
  render/preview.mp4 854x480, 270.200s, 5,069,085 bytes, SHA-256
  c06bb6a16f592cbc71f99f6df5165090dd31e7e024dd1ea73928cde497a7292e.
  render/contact_sheet.png regenerated from final qa_frames (B00-B15)
  and inspected with B10/B13 full-res frames.
- S3 items from independent QA not addressed (minimal S2 fix scope).
  No VIDEO_REGISTER.csv/PROGRESS.md edit, no publication/upload/link.

## Targeted independent re-QA — 2026-12-13 (S2 fix; prior FAIL preserved above)

**Verdict: PASS — no S1/S2 defects remain.** Prior S2s fixed; S3 notes below
do not block. This QA made no scene/register/PROGRESS edits and no
publication/upload/link; release remains Kan's decision.

### Evidence verified independently
- Artefact: render/final.mp4 SHA-256
  51acccca5f30b1d66c5770d39b4a112f8a652083aa2156d0b5ceaf6857e3a292
  (matches fix claim + manifest output_sha256), 6,387,309 bytes; ffprobe
  1280x720, 30fps, H.264/AAC mono 48kHz, duration 270.200s (180-300 gate).
  Manifest deck hashes = SOURCE_LOCK.json; all 10 deck files re-hashed on
  disk, all match; values.json hash matches manifest. DECISIONS.md read
  (720p, no website link, EXTENSION unanswered variant allowed, release
  pending Kan).
- Gates (gate_audit.json, spot-recomputed): duration 270.2s, captions 47
  cues, hook 4.0s, predict present, longest gap 1.11s at (145.01,146.12)
  <=2.5, wpm_speech 138 (130-145), flow/bullets/Arrow/FadeIn 0. Own
  anti-teleprompter linter (narration vs LaTeX-stripped deck content.tex,
  >=4-word matches): 0 hits.
- B10 final bounds state (own extracts t=183/185/186s from final.mp4):
  labels read "A only 18 / B only 15 / C only 13 / AB only 10 / AC only 7 /
  BC only 5 / ABC 5 / none 27" (sum inside 73, none 27); crossed "1.05"
  chip at (6.46,-1.82) w=1.02 sits beyond/above the "1" rail token, clear
  of "none / 27" — both fully readable, no occlusion. Bounds rail
  0.40 / 0.73 / 1 correct. S3: chip + cross line end ~3px from right frame
  edge (in frame, readable; tight margin only).
- B13 geometry recomputed from scene parameters (ellipses semi-axes
  2.1x1.25, centres (+-0.55, 0.65/-0.45), major axes 135/45/-135/-45 deg):
  0.01 grid finds all 15 non-empty membership regions; ABCD token disc
  (centre (0,0.1), r=0.52, pulsed r=0.60, incl. +-0.05 sway) worst
  normalised ellipse value 0.42 unpulsed / 0.49 pulsed (<1), so the token
  lies wholly inside all four ellipses — genuine common region, no masked
  gap. A/B/C/D labels each inside only their own ellipse (own value 0.675,
  others >=2.44). Own extracts t=240/245s confirm visually. EXTENSION
  still unanswered: singles/pairs/triples/quadruple "?" slots, narration
  asks counts/signs without revealing them; no gated-answer leakage.
- Regressions: beats.csv/script.md untouched by fix (mtimes predate fix
  render); captions 47 cues 04.000-265.150s, max line 42 chars, caption
  token sequence exactly equals beats narration (501 tokens). Audio own
  loudnorm: narration -17.24 LUFS, sound stem -34.20 LUFS (17.0 LU below,
  16-20 target), final -18.28 LUFS, true peak -1.23 dBTP — unchanged from
  prior QA (metrics, not listening). Contact sheet B00-B15 inspected: no
  new occlusion/clipping; no website link, no jamovi (grep clean).
- Residual S3s from prior FAIL unchanged (bar-height offsets B05/B10, B08
  side-by-side vs stacked claim, B03 label straddles, B09 formula not fully
  displayed, B12 truncated sub-labels, caption beat-proportional timing,
  TTS licence pending Kan) — minimal-fix scope, none S1/S2.
