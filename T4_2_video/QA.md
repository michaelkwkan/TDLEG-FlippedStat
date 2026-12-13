# QA — T4_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 295.3s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.2
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 273s / 295s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 521
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.42s at (169.98, 171.4); silence 18.5% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 41, 'rate_func_easing': 79}
- [x] GATE narration wpm (speech) 130-145: 133

## Manual review
Frame-by-frame contact-sheet inspection (preview + final qa_frames):
- B00 title 4s, logo plate y=-1.15 undistorted; B13 credits 5s, logo y=+1.35.
- Preview defects fixed before final: B01 r-tokens clipped/too small (raised, enlarged),
  B03 quadrant token text overflow (replaced with labels), B04 vocab words colliding
  with header (shortened header, respaced), B11 claim clipped at right edge (resized/shifted).
- Final frames: no occlusions or clipped text; signposts (SYNTHETIC / PREDICT FIRST /
  SIMULATED GENERIC / ILLUSTRATIVE SUMMARY / UNANSWERED) legible; serif type throughout;
  group identity carried by shape+colour; B08/B10 mid-animation frames show labels/points
  in transit by design (kinetic), settling inside frame.
- Values spot-checked against deck: trio 0.85/0.85/0.82->-0.09, pooled r=0.4878,
  groups -0.0634/0.6994/0.6294, quadrants 12/13/11/9, hand 9/sqrt(100)=0.90,
  parabola r=0.0000, monotone 0.9746/1.0000, rescale 0.9661 shown as 0.97.
- Gates (final): duration 292.3s (180-300), wpm_speech 134 (130-145), longest gap
  1.42s (<=2.5), linter 0 hits, ambient 17.1 LU below narration (16-20), no flow/bullets.
- Crosswalk covers all 78 deck frames (beat rows + OMITTED exercises/appendix);
  EXTENSION visuals flagged; gated answers not used; B11 posed unanswered.
- No website link, no publication. Register/PROGRESS not edited (parent-owned).
Verdict: QA_PASSED_PENDING_RELEASE.

## Independent QA 2026-12-13 — FAIL (S1 content direction; S2 audit/crosswalk/visual)
Method: hash/ffprobe, independent recomputation from values.json + deck 4.2
content.tex/outputs (78 frames), contact sheet + qa_frames + own beat-end
extractions (24.6/73.3/95.9/119.9/148.7/197.4/223.7/235/245.9/268.7/
286.8/291.8s), caption/beat/audio analysis. Scenes/register/PROGRESS untouched.

Verified PASS:
- Hashes: final.mp4 68b23258…35024b and values.json ca7966de…b0385 match
  manifest; deck content.tex/main.pdf/main-selfstudy.pdf/metadata.json match
  SOURCE_LOCK (fbd5a89a…/1efeacbb…/83eaaa87…/646e57cb…).
- ffprobe: 292.333s (audio 292.300s), 1280×720, 30fps, h264+aac mono 48kHz;
  beats sum 292.3s, hook title 4.0s. Duration gate 180–300 PASS.
- Recompute: study n=45 means 4.8156/63.3778, r=0.4878, r²=0.2379,
  Spearman 0.4005, groups A/B/C −0.0634/0.6994/0.6294 (15 each),
  quadrants 12/13/11/9 (same-sign 25, opposite 20), r w/o extremes 0.3759;
  hand products 4,1,0,0,4 sum 9, r=9/√(10×10)=0.90; parabola n=21 r=0,
  Spearman 0; monotone r=0.9746, Spearman 1.0000; rescale r=0.9661→0.97;
  trio 0.8536/0.8519/0.8159→0.85/0.85/0.82, outlier alone −0.0912→−0.09;
  panels −0.98/0.45/0.96. All match deck outputs verbatim values.
- Captions: 48 cues, 4.000–287.250s, max line 42 chars, normalised text
  identical to narration (530 words; 521 by whitespace split). Sync is
  beat-proportional, not word-aligned (S3).
- Audio/gates: narration −17.14 LUFS, sound stem −34.20 LUFS, difference
  17.1 LU (16–20 PASS); mixed −18.10 LUFS. Gate silence 54.6s, speech
  237.7s, wpm 530/3.962=134 (130–145 PASS). Independent −40dB RMS scan
  reproduces longest in-content gap 169.98–171.40s = 1.42s (≤2.5 PASS;
  longer 1.45–1.47s gaps only straddle predict beat). Per-beat mp3 total
  270.19s. No flow/bullets/FadeIn/Transform/Arrow in scene (flow hit is a
  comment); kinetic easing present.
- Anti-teleprompter: independent 4-gram check, narration vs cleaned deck
  content.tex: 0 hits. PASS. No website link in script/captions/description.
- Gated: exercises/answers 1–2 omitted; B11 health/water horseshoe posed
  unanswered, no solution given. No gated answer content found in narration,
  captions, description or frames.

Defects:
- S1 (blocking, content): B10 units direction is wrong. Narration "Express
  marks in tens and the cloud rears up tenfold" + on-screen "y in tens:
  slope ×10" + points stretching up. Expressing y in tens divides values
  and slope by 10 (cloud flattens); slope ×10 corresponds to y in tenths /
  y×10. r=0.97 invariance itself is correct. This faithfully reproduces the
  deck frame "A Rescaling Example and Two Traps" wording, so deck and video
  both need correction (parent/Kan decision; slide-consistency cannot
  override a wrong direction). Fix narration, on-screen label and stretch
  direction together, or relabel as y×10/tenths.
- S2: B09 audit leaves "strong and linear" uncrossed while crossing 49%
  and causes; deck C.R.O.S.S.-concluded frame says "strong" overstates a
  weak-to-moderate wide cloud. As rendered, the strength word looks
  accepted; narration never explicitly rejects it. Cross/qualify it.
- S2: crosswalk accounting is inaccurate despite covering all 78 deck
  frames by title (81 refs, 73 unique slugs; duplicates/truncation
  collisions in appendix). B12 is mapped to gated Answer Exercise 3/4
  although takeaway uses neither; B09 uses C.R.O.S.S.-concluded content
  (observational/self-reported/groups mixed/modest claim) while that frame
  is listed OMITTED; B13 credits mapped to Prompt Card Part 1 (not shown);
  Credits/Data Sources omitted-row reason wrongly says prompt appendix.
  Correct the mapping so gated/omitted status is auditable.
- S2: B10 final frame points escape the axes and enter the title zone
  (top point above title baseline); B01 r-tokens occlude the x labels of
  panels 1–2 at beat end. Reposition tokens/axes so labels and points stay
  inside their plot areas.
- S3: B06 console "rows 45 missing 0 0" is not verbatim (deck output:
  "missing hours 0 missing score 0") and the two zeroes are unlabelled,
  despite brief claiming verbatim lines. B06/B09 check/strike marks overlap
  card borders (readable). Thumbnail is the B07 reveal (r=0.00), spoiling
  the B02 predict-first guess. Description credits loan/county IMS2
  examples that never appear (only health/water does). Caption sync
  beat-proportional; audio judged by metrics, not listening; TTS
  public-release licence still unconfirmed (audio/SOURCE.md).

Verdict: FAIL — do not sign off until S1 B10 direction (deck+video) and S2
items are fixed and re-QA'd. All other gates/numbers/captions/audio pass.
No publication; register/PROGRESS not edited.

## Fix applied 2026-12-13 (S1 + S2; FAIL above preserved for re-QA)
- S1 B10 direction corrected in video only, choosing the natural unit:
  marks/y in tens divides values and slope by 10, so the cloud flattens.
  Narration now "Marks in tens: cloud flattens, slope divided by ten, yet
  tightness never budges; r stays nought point nine seven. Slope answers
  tens of marks per hour..."; on-screen "y in tens: slope ÷ 10"; points
  compress toward the x-axis inside the plot area (schematic flattening,
  no escape into title zone), then restore. r = 0.97 invariance unchanged.
  DECK DEFECT LOGGED (deck NOT edited; content.tex sha256 still
  fbd5a89a…d2dc6d = SOURCE_LOCK): deck frame "A Rescaling Example and Two
  Traps" says expressing y in tens makes the cloud "ten times steeper" —
  wrong direction (slope ×10 would be y in tenths). Deck correction is
  pending parent/Kan; also logged in SLIDE_VIDEO_CROSSWALK.csv B10 row.
- S2 B09: "strong" now crossed on screen (only that word; "and linear"
  retained, matching the deck's supported weak-to-moderate positive linear
  claim) and narration explicitly rejects it ("weak-to-moderate not
  strong"). B01 panels raised/shrunk and r tokens lowered: x labels of all
  three panels clear at beat end (final frame 24.6s inspected).
- S2 crosswalk accounting corrected: 82 refs = 81 deck refs covering all
  78 deck frames uniquely + 1 series-credits placeholder; the only
  duplicate deck refs are 3 intentional reuses (trio frames B01/B08,
  curved/horseshoes B08/B11). Slug collisions/truncations disambiguated
  (generated R/Python continued 1-of-2/2-of-2, appendix improved-prompt
  parts 1-3, follow-ups 1-and-2/3-and-4, plus untruncated weak-prompt /
  checked-by-running / which-question slugs). B09 now maps the
  C.R.O.S.S.-concluded frame it uses (removed from OMITTED); B12 no longer
  maps gated Answer Exercise 3/4 (both now OMITTED rows; takeaway uses
  neither); B13 is series credits with no deck frame (Prompt Card Part 1
  now an OMITTED row); Credits/Data Sources omitted reason corrected
  (credits listing not reproduced, not a prompt appendix).
- Narration change: stale B09/B10 TTS and segments deleted, regenerated
  (B09 26.10s, B10 23.12s), beats retimed B09 26.3→27.3s, B10 22.3→24.3s,
  starts shifted; planned total 292.3→295.3s. TIME_SCALES B09 1.79→1.70,
  B10 1.46→1.55.
- Rebuilt preview + final with build_video.py T4_2_video (logs
  render/build_fix_preview2.log, render/build_fix_final.log; an earlier
  preview pass caught a "strongand" spacing defect, fixed and rebuilt).
  Final: 295.33s, 1280×720, 30fps, h264+aac; all automated checks and
  hard gates pass — duration 180-300, wpm_speech 133 (130-145), longest
  gap 1.42s at (169.98, 171.4) ≤2.5, linter 0 hits, no flow/bullets,
  ambient 17.1 LU below narration, 47 caption cues (new B09/B10 wording),
  verify/compute.py passed. Final frames inspected: B01 24.6s, B09 224s
  ("strong" crossed, spacing correct), B10 241s (flattened inside axes,
  "y in tens: slope ÷ 10", r = 0.97).
- final.mp4 sha256 147ec01efeaa9ec4536dec73aa564bf892b2b0c1d92a04706457e11fb2c2623a
  (manifest matches); preview.mp4 sha256
  05c655b6db52cb7361a333ec025fe7735259fecd35f7b9006940e0f5be52278c.
- S3 items from the FAIL review were out of scope and not changed.
  Register/PROGRESS not edited; deck not edited; no publication.
  Status: S1/S2 fixes applied, awaiting independent re-QA (deck-side
  rescaling correction still pending parent/Kan).

## Independent re-QA 2026-12-13 — PASS (S1/S2 fix; prior FAIL preserved above)
Method: hash/ffprobe, gate_audit + build log, independent recomputation from
values.json, own frame extractions at 24.6s (B01), 224s (B09),
232/238/241/245/248.5s (B10), narration/caption comparison, crosswalk
re-parse against deck 4.2 content.tex frame titles. Scenes/register/PROGRESS
untouched; deck untouched.

- Hash/ffprobe: final.mp4 sha256
  147ec01efeaa9ec4536dec73aa564bf892b2b0c1d92a04706457e11fb2c2623a
  matches manifest and the fix note; preview.mp4 05c655b6…e52278c;
  values.json ca7966de…b0385 matches manifest. ffprobe: 295.333s video /
  295.300s audio, 1280×720, 30fps, h264 + aac mono 48kHz. Beats sum
  295.3s with contiguous starts (B09 197.9+27.3, B10 225.2+24.3).
  Deck content.tex/main.pdf/main-selfstudy.pdf/metadata.json still match
  SOURCE_LOCK (fbd5a89a…/1efeacbb…/83eaaa87…/646e57cb…).
- Gates: build log QA list all True; gate_audit duration 295.3 (180–300),
  wpm_speech 133 (130–145; independently 532 hyphen-split words /
  240.6s speech = 132.7), longest gap 1.42s at 169.98–171.40 (≤2.5),
  linter 0 hits, no flow/bullets/FadeIn/Transform/Arrow, ambient 17.1 LU
  below narration. verify/compute.py re-run: PASS.
- S1 B10 maths/narration: independent recomputation on rescale points —
  r = 0.9661 → 0.97 both before and after y→y/10; OLS slope 0.80 →
  0.08, exactly ÷10. Narration, captions and on-screen label now agree:
  "Marks in tens: cloud flattens, slope divided by ten… r stays nought
  point nine seven. Slope answers tens of marks per hour." /
  "y in tens: slope ÷ 10". Old "rears up/tenfold/slope ×10" wording is
  absent from script and captions. Frames: 238s original cloud inside
  axes, 241/245s flattened inside axes with r = 0.97 and ÷10 label, no
  escape into the title zone (248.5s shows the restore transit).
  Flattening is schematic (0.45 vertical factor in scene, as crosswalk
  states), direction correct. Deck frame "A Rescaling Example and Two
  Traps" still says y in tens makes the cloud "ten times steeper" —
  deck defect correctly logged in crosswalk B10 row, deck correction
  still pending parent/Kan; video no longer reproduces the error.
- S2 B09: 224s frame shows only "strong" crossed, "and linear" retained
  with correct spacing (no "strongand"); 49% and causes lines crossed;
  r² = 0.24 variance-share and observational/self-reported/groups-mixed
  lines legible, no occlusion. Narration explicitly rejects the strength
  word: "weak-to-moderate not strong". Recompute: r = 0.4878,
  r² = 0.2379 → 0.24, groups −0.0634/0.6994/0.6294 — consistent.
- S2 B01 occlusion: 24.6s frame — x labels of all three panels fully
  clear of the r tokens (0.85/0.85/0.82 below the axes); trio recomputed
  0.8536/0.8519/0.8159, outlier-removed −0.0912 → −0.09. No clipped or
  occluded text in inspected frames.
- Captions/narration: 47 cues, 4.000–290.250s, max line 42 chars,
  normalised caption text identical to beats narration including new
  B09/B10 wording; B09/B10 audio 26.10s/23.12s fit their 27.3s/24.3s
  beats. Sync remains beat-proportional (prior S3, unchanged).
- Crosswalk: re-parsed 82 refs = 81 deck refs + 1 series-credits
  placeholder; 78 unique deck frames covered (the two duplicate-titled
  "Generated R/Python Code (continued)" pairs disambiguated 1-of-2/
  2-of-2); only duplicates are the 3 intentional reuses (trio B01/B08,
  horseshoes B08/B11). B09 now maps the C.R.O.S.S.-concluded frame it
  uses; B12 maps only responding-to-a-curved-form with Answer Exercise
  3/4 as OMITTED rows; B13 is series-credits-no-deck-frame with Prompt
  Card Part 1 OMITTED; Credits/Data Sources omitted reason corrected.
  20 OMITTED rows; gated answers remain excluded and auditable.

Verdict: PASS — S1 rescaling direction and all S2 items (B09 "strong",
crosswalk accounting, B01/B10 occlusion) are fixed in the video at
sha256 147ec01e…2623a, 295.3s, all gates green. Remaining open items are
outside this verdict: deck-side rescaling correction pending parent/Kan,
prior S3 notes unchanged, TTS public-release licence/release decision
still Kan's. No publication; register/PROGRESS not edited.

## Deck correction applied 2026-12-14 (Kan-approved; video unchanged)
- Deck frame "A Rescaling Example and Two Traps" corrected in fs_slides/topics/W04/T4_2/content.tex lines 257-259 to the DECK_ISSUES.md proposed wording verbatim: "If we express $y$ in tens instead of units, the cloud looks ten times flatter on the same axes and the slope is divided by ten, yet the correlation is still $r=0.97$." (Verified: r = 0.9661 -> 0.97, OLS slope 0.80 -> 0.08 for the six points.)
- Both PDFs recompiled (teaching 83 pp, self-study 87 pp; no LaTeX errors; 3 pre-existing <=1.8pt overfull vbox warnings on code/output frames, none on the corrected frame). Frame visually QA'd p.18 in both builds: corrected wording present, no overflow/clipping; "ten times steeper" absent from deck and both PDFs.
- SOURCE_LOCK.json re-locked to new hashes (content.tex 8566fcbb...472b63, main.pdf 87676290...a7ece9, main-selfstudy.pdf 30cec316...419a27; metadata.json unchanged); crosswalk B10 row updated to DECK CORRECTED; DECK_ISSUES.md entry and VIDEO_REGISTER.csv blockers note updated. No video re-render: video B10 already carried the correct flattening direction and re-QA passed 2026-12-13. Deck-side rescaling correction is no longer pending.
