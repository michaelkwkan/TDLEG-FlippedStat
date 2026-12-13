# QA — T6_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 295.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.5
- [x] captions cover narration, end<=duration: 50 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 267s / 295s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 505
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.5s at (144.89, 146.39); silence 20.6% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 38, 'rate_func_easing': 92}
- [x] GATE narration wpm (speech) 130-145: 136

## Manual review
Producer frame review 2026-12-13: preview + final contact sheets
inspected (all 18 beats) plus full-res B05/B07/B09/B12 and thumbnail.
Fixed after preview: signpost/header overlaps (B02/B05/B11/B12),
B03/B11 strike-through legibility, B05 band labels moved clear of
shade, B07 returns redraw + ghost stroke-only (no fill), B08 token
separation, B09 tail shade from 59.5, B10 skewed chip overlap,
B13 top-point chip relocation, B14 equation clipping, beat scales
retimed. Final frames: title/credits logo plates clean, MathTex
serif equations with fraction bars legible, bell slide/squeeze with
unit-area seal, z tail shade 0.0521, empirical bands, quantile
boundary, binomial bars under curve with half-bar edge, generic
workflow panels with verbatim console lines, model-vs-data dots,
QQ bend, CROSS audit all readable, no occlusions at rest.
Sequential reveals mean 70% QA frames catch B03 equation, B08
chips, B11 trap chip and B15 third option mid-fade; all complete
by beat end. Composed thumbnail (verify/make_thumbnail.py after
final build): title + Topic 6.5 subtitle + B04 bell/tail visual
(no tail value, no spoiler) + logo strip, 1280x720, inspected.
final.mp4 sha256
595871ca0d62b0c92053d1bce8e6f74f16f915d001c09005f0a29d25351d13c2,
295.1s, 1280x720. Independent QA to follow; not QA_PASSED until
then. No register/PROGRESS/publication/link changes.

## Independent QA 2026-12-13 — NOT PASS (S1 licence; fix before release)
Verified: final.mp4 sha256 595871ca0d62b0c92053d1bce8e6f74f16f915d001c09005f0a29d25351d13c2,
ffprobe 295.13s 1280x720 h264/aac 30fps; manifest values_sha256 matches
values.json (80276ef4...); all 22 SOURCE_LOCK deck hashes match deck 6.5
(99 frames read, F1-F99); verify/compute.py passes and independent
recompute confirms z=1.625 tail 0.0521 below 0.9479 phi(0)=0.3989,
bands 68.27/95.45/99.73, Phi(1.96)=0.9750 Phi(-2.33)=0.0099, quantile
z90=1.2816 x90=75.25 bottom decile 54.75 central95 49.3-80.7, bolts
0.0455 (1 in 22), returns 0.3085, Mei 0.8849 Jun 0.8159, binomial exact
0.0284/corrected 0.0287/uncorrected 0.0228/AI 0.4207, skewed
0.0805 vs 0.0938, workflow 13/1/12 mean 64.67 s(ddof1)=15.85
numpy(ddof0)=15.17, model-vs-data 68.3/41.7, 5.2/16.7, 15.9/33.3,
s/sigma=1.98, P(>=2 above)=0.127, QQ top z=2.10 vs theo 1.73.
Shaded areas true-scale in scene code (sx*sy preserved; B09 bars/curve
p*38 vs phi/5*38, tail from 59.5; B10 bars proportional; B12 dots at
true mx(score); B13 QQ data coords). Captions 50 cues, max 42 chars,
tokens exactly match narration (531 spoken tokens), end 290.05s.
Linter independent 0 hits >=4 words. Gate: gap 1.5s, wpm 136,
ambient 16.9 LU below narration (loudnorm -17.31 vs -34.20 LUFS
re-measured). One insight held; B15 EXTENSION grow/shrink/stay with
correct option (grow, ~4x) present, factor unanswered, not in
values.json; gated F83-F86 values absent; labels illustrative/
invented/synthetic present; deck defects F16/F21/F81 already logged
in DECK_ISSUES.md, deck not edited. Thumbnail 1280x720 clean, no
spoiler value; title/credits logo plates clean; fraction bars
(B04/B12/B16) and Phi/phi/mu/sigma symbols legible.
- S1 LICENCE: deck F87 credits BOTH heights (F27, omitted) AND the
  two-tests comparison (F25-F26, used in B08) as adapted from IMS
  Ch.13 CC BY-SA 3.0. Brief claim "no adapted material reproduced"
  is wrong for B08; video credits (B17) and description.txt carry
  no IMS attribution/share-alike line (cf. T6_6 description).
  Fix: add IMS Ch.13 CC BY-SA 3.0 attribution to description (and
  credits if required) or remove/replace B08 example; correct brief.
- S3 B11 chat lines overflow the chat window right border at rest
  ("missing/model/Python" cross the frame edge, qa_frames/B11.png);
  shorten lines or widen window. Producer "no occlusions" overstated.
- S3 B05 final bands merge into one lavender mass; 95.45%/99.73%
  labels sit in the tails outside their bands. Sequential widening
  reads in motion, final still is ambiguous.
- S3 B07 bolt spec window renders as near-solid mint block hiding
  the bell centre during bolts phase; B01/B15 wide bells clip at
  frame edges; B08 Mei/Jun tokens offset from true z positions for
  separation; B15 shade visibly grows while question posed (factor
  still unanswered).
Verdict: NOT QA_PASSED until S1 licence fix (description/credits
only may not need re-render; B11/B05/B07 fixes would). No register/
PROGRESS/publication/link changes made by independent QA.

## S1 licence fix 2026-12-13 (producer; targeted re-QA to follow)
Deck F87 checked directly: two-tests comparison (F25-F26, used B08)
AND heights (F27, omitted) adapted from IMS2 (Çetinkaya-Rundel &
Hardin, OpenIntro) Ch. 13 "Normal Distribution", CC BY-SA 3.0,
adaptations shared under same licence. Fix applied both places, not
description-only: description.txt now carries full attribution +
"this video's adaptation of that item is shared under the same
licence (CC BY-SA 3.0)" + synthetic-context note, and B17 on-screen
credits add "Two tests adapted from Introduction to / Modern
Statistics (IMS2), Ch. 13, CC BY-SA 3.0 / Çetinkaya-Rundel & Hardin,
OpenIntro — / adaptation shared under the same licence" (consistent
with T6_6 on-screen adapted-design credit; credits scene existed, so
no reason to rely on description alone). Brief wrong "no adapted
material" claim corrected; crosswalk B08/B11/B17, beats/script B17
visual and SOURCE_LOCK note updated (deck hashes unchanged).
S3 B11 also fixed in same re-render: chat lines shortened
("file: synthetic, -99 missing" / "rows + missing, then model" /
"upper tail + cutoff, R/Python", size 19), all inside window at rest.
Other S3s (B05/B07/B01/B15/B08 tokens) untouched.
Rebuilt preview (854x480; runtime restart interrupted build after
render/assembly, logo overlay then completed with build_video.py's
exact filter) and final (build_video.py --quality final --skip-tts,
exit 0). All automated checks + gates pass: 295.1s, captions 50 cues
<=42 chars, longest gap 1.5s, linter 0, wpm 136, long on-screen
strings none. Inspected preview + final B11/B17 full-res, final
contact sheet (all 18 beats) and recomposed thumbnail (1280x720, no
spoiler): credits legible incl. Ç, logo plate clean, B11 no overflow.
final.mp4 sha256
fd0426ee23bc7bdc24b34cb08db7c136b536648bb4241d1a097eb9a958346bb1,
295.13s, 1280x720 h264/aac 30fps, 7,309,432 bytes; manifest
output_sha256 matches. preview.mp4 sha256
f6133d80440b43c752a2a31dd349176678dc9c0f6398ed8981e816f3311941bc,
295.13s, 854x480. Not QA_PASSED until targeted independent re-QA.
No register/PROGRESS/publication/link changes.

## Independent targeted re-QA 2026-12-13 — PASS (S1 licence + S3 B11 fixed)
Final verified directly: final.mp4 sha256
fd0426ee23bc7bdc24b34cb08db7c136b536648bb4241d1a097eb9a958346bb1,
ffprobe 295.13s, 1280x720 h264/aac 30fps, 7,309,432 bytes; manifest
output_sha256 and values_sha256 (80276ef4...) match files on disk.
Deck source on disk ~/workspace/flippedstat/fs_slides/topics/W06/T6_5/
content.tex (Topic 6.5 The normal distribution): Credits frame
(fs65-81; F87 in video frame numbering) adapts two-tests comparison
(F25-F26) and heights (F27) from \IMSlic = IMS2, Çetinkaya-Rundel &
Hardin, OpenIntro, CC BY-SA 3.0 (config/flippedstat-macros.sty),
Ch. 13 "Normal Distribution", adaptations shared under same licence,
HK contexts/numbers synthetic.
(1) B17 frame extracted from final.mp4 at 292.5s: legible on-screen
"Two tests adapted from Introduction to Modern Statistics (IMS2),
Ch. 13, CC BY-SA 3.0 / Çetinkaya-Rundel & Hardin, OpenIntro —
adaptation shared under the same licence" (Ç renders); logo plate
undistorted/unrecoloured on light pill, no occlusion.
(2) description.txt: same full attribution + share-alike for the
Mei/Jun two-tests item only; heights example omitted and not claimed
(no "height" in description); HK context/every number synthetic noted.
(3) brief.md corrected (earlier "no adapted material" explicitly
retracted, B08 = adapted, heights omitted); crosswalk B08/B17 carry
licence note; no remaining no-adapted-material claim.
(4) B11 frames at 190s/196s from final.mp4: shortened chat lines
("file: synthetic, -99 missing" / "rows + missing, then model" /
"upper tail + cutoff, R/Python") fully inside chat window, no
overflow; console lines inside window.
(5) thumbnail.png 1280x720: title + Topic 6.5 + bell/tail at 78 marks,
no tail value/spoiler, no occlusion, logo strip undistorted.
(6) No regression: contact_final.png spot-checked all 18 beats;
gate_audit.json longest gap 1.5s <=2.5s, linter 0 hits, wpm 136
(130-145); captions 50 cues, max 42 chars, last ends 290.05s;
no website link/URL in description/script/captions; B15 extension
unanswered, gated F83-F86 not used; numbers match values.json
(recomputed tail 0.0521, Mei 0.8849, Jun 0.8159); beats.csv parses
19 rows x 11 fields, crosswalk 19 x 7; fraction bars (B04 z=(78-65)/8,
B16 z=(x-mu)/sigma) and phi/Phi/mu/sigma symbols render legibly.
Carried non-blocking S3s from prior QA unchanged (B05 band merge/label
placement, B07 spec block, B01/B15 edge clip, B08 token offset, B15
shade growth) — no regression, not release blockers.
Verdict: PASS. QA_PASSED_PENDING_RELEASE eligible; no register/
PROGRESS/publication/link changes made by re-QA; Topic 1.4 HOLD untouched.
