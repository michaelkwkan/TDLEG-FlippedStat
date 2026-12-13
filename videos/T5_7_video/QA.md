# QA — T5_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 262.4s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 5.7
- [x] captions cover narration, end<=duration: 50 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 235s / 262s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 431
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.38s at (167.52, 168.9); silence 22.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 47, 'rate_func_easing': 77}
- [x] GATE narration wpm (speech) 130-145: 133

## Manual review
Producer frame review 2026-12-13 (preview contact sheet + end-of-beat
frames B00-B16, final contact sheet, final check frames B00/B10/B13/B16):
title B00 4s logo plate y=-1.15 and credits B16 5s logo plate y=+1.35
render undistorted on light plate; synthetic workshop bars 96/160 and
240/400 both 0.60, predict disjoint circles with A/B labels, MathTex
product rule P(A cap B)=P(A)P(B) with term pulses and conditional forms,
table 96/64/144/96 with equal row-rate bars, frozen-margin shuffle to
112/48/128/112 with bars splitting 0.70/0.53 and joint 0.28 vs product
0.24, die even/multiple-of-3 overlap {6} 1/6=1/2x1/3, complement flip
to fail 0.40 both rows joint 0.16, disjoint B crushed to 0 then overlap
lens 0.24 (areas not to scale), pairwise coin 1/4 vs triple empty vs
1/8, synthetic sensors 0.0004/0.9996 with shared power/software/
environment pills, synthetic halls observed 223/279/609 vs expected
346.5/375.3/389.2 markers at common 7.9%, simulated generic chat/console
with verbatim output lines and Excel/orientation/Yates pills, C.R.O.S.S.
rail with ILLUSTRATIVE INVENTED CLAIM label on screen throughout and
count-96 overlap circles, unanswered subgroup EXTENSION B14, takeaway
with MathTex recap — all legible, no clipping, caption zone clear.
Preview defects fixed before final: A/B circle labels invisible
(same-colour on fill), rate-label overlaps B04/B05, B10 equation/bar
and common-cause token occlusion, B11 expected label inside bar, B13
circle/claim overlap and fix-pill clipping, B14 bottom-token caption
intrusion, B15 recap/token overlap, tiny token text (pill drops).
Preview wpm 128 at TTS speed 93 failed 130-145 gate; narration
regenerated fresh at speed 96 and beats retimed (259.6s, wpm 133).
Silent render 265.0s vs planned 259.6s (uniform compression in
assembly); beat actuals 14.3-19.6s vs beats 15.1-20.1s narration beats.
Captions 50 cues, max line 42 chars, token sequence equals narration
except hyphenated forty-seven split across caption lines. Crosswalk
accounts F1-F95 (57 used, 38 OMITTED, no overlap/missing). Ambient stem
17.0 LU below narration (gate_audit.json). Content checked against deck
5.7 v1.4 read in full (95 frames): synthetic/illustrative labels as in
deck, halls IMS CC BY-SA 3.0 adaptation credited in description,
gated exercise/self-study answers F73-F82 not used, Topic 1.4 contract
frame F48 not reproduced (HOLD untouched), no website link, no jamovi,
no publication. Deck maths audit: no defect found; deck not edited.
Independent QA still required before QA_PASSED_PENDING_RELEASE.

## Independent QA 2026-12-13 — FAIL (1×S2, S3s below; not QA_PASSED)
Reviewer read DECISIONS.md, brief/script/beats/crosswalk/source-lock/
values/description and deck 5.7 v1.4 content.tex in full (95 frames,
F1-F95), plus data CSVs, outputs/independence_check_{r,python}.txt and
improved_prompt.txt. Producer section above preserved unchanged.
No register/progress/publication/link change made by this QA.

Verified evidence:
- final.mp4 sha256 02ccc660906dc74a06bf1bcd890c4f069c32cb5c11b154ed56e6ec55c7312348
  = manifest; ffprobe 259.6s, 1280x720, 30fps, h264/aac 48kHz mono.
  Deck hashes in SOURCE_LOCK/manifest = on-disk content.tex
  e628cc03…, main.pdf d8149930…, main-selfstudy.pdf eac0a292…,
  metadata.json 20dbdb99…; values.json sha = manifest b59cbad0….
  RICH-DRAFT/academic-review-pending recorded, not assumed cleared.
- Crosswalk accounts F1-F95 exactly: 57 used, 38 OMITTED, no
  overlap/missing; omitted titles match deck frames. F48 five-clause
  contract omitted/not reproduced (1.4 HOLD untouched); gated
  F73-F82 exercises/solutions omitted, no gated values/phrasing in
  script/scene/description/captions; no website link, no jamovi.
- Independent recompute (and verify/compute.py PASS): workshop
  96/160=144/240=240/400=0.60, joint 0.24=0.40x0.60, complement
  64/400=0.16=0.40x0.40, fail rates 0.40/0.40; dependent same margins
  112/48/128/112, rates 0.70/0.5333, joint 0.28, excess 0.04;
  die even {2,4,6}=1/2, mult3 {3,6}=1/3, overlap {6}=1/6;
  three coin events each 1/2, pairwise HH/HT/TH each 1/4, triple
  empty 0 != 1/8; sensors 0.02^2=0.0004, >=1 works 0.9996,
  exactly-one 0.0392; halls sizes 4373/4736/4912, obs 223/279/609,
  overall 1111/14021=7.92%, expected 346.5/375.3/389.2 (sum 1111),
  obs rates 5.1/5.9/12.4%; commute 270/360=180/240=0.75,
  joint/product 0.45, expected 270/90/180/60; Excel
  =B2/SUM(B2:C2)=0.75 and expected formula =270 (deck F65).
  Console lines shown are verbatim R output lines; Python product
  0.44999999999999996 is in values/deck F63, not shown on screen.
- One insight holds (rate unmoved; product/row-rates/expected counts
  as translations; disjoint opposite extreme), slide-consistent,
  slight extensions only. B14 subgroup EXTENSION posed unanswered
  with ? denominators/scope, no computation or gated leak; overall
  0.60=0.60 premise preserved. Synthetic labels B01/B04/B10/B11/B12/
  B13, ILLUSTRATIVE INVENTED CLAIM throughout B13, invented hall
  labels + association/later-inference note B11. Description credits
  IMS CC BY-SA 3.0 structure adaptation; on-screen credits are
  FlippedStat/department only (see S3 licence note).
- Fresh frames extracted from final.mp4 at mid/late/end of every
  beat B00-B16 and inspected: title/credits logo plate undistorted
  on light plate, signposting every beat, MathTex P(A∩B)=P(A)P(B),
  P(B|A)=P(B), P(A|B)=P(A) legible; table/bars, frozen-margin split
  0.70/0.53 vs dashed 0.60, die membership labels, complement bars,
  disjoint circles then 0.24 overlap lens (areas-not-to-scale),
  pairwise 1/4 vs triple ∅≠1/8, sensor bars/common-cause pills,
  hall obs bars vs exp markers, generic chat/console + Excel/
  orientation/Yates pills, C.R.O.S.S. rail, B14 panels, takeaway —
  no clipping, caption zone clear. Collisions/ambiguities = S3s.
- Captions: 50 cues, 00:00:04.000-00:04:14.550, max line 42 chars,
  token sequence = narration (449 spoken tokens; QA.md 427 is
  whitespace count). Independent gate audit re-run: duration 259.6s,
  longest gap outside predict/title/credits 1.38s at 167.52-168.90
  (<=2.5), wpm(speech) 133 (130-145), narration -17.23 LUFS,
  sound stem -34.20 LUFS = 17.0 LU below (16-20), linter 0 >=4-word
  deck matches (replicated independently), flow/bullets/arrow/
  FadeIn/Transform 0, animate 47, easing 77. Audio SOURCE.md records
  TTS service/voice/speed 96, licence/release pending Kan.

Defects:
- S2 B15 takeaway drops the positive-probability qualifier on the
  central claim: narration + on-screen "Separation without overlap
  means/is dependence" is false for the probability-zero edge case
  the deck (F29-F30) and B08 itself ("only zero escapes", P(A)=0
  token) require. Fix narration/caption/frame, e.g. "Separation
  without overlap — when both can occur — means dependence", then
  re-render/re-audit. This alone blocks PASS.
- S3 B12: brief/crosswalk claim Excel expected-count formula chip
  (deck F65) and verbatim output lines, but final shows only
  =B2/SUM(B2:C2) pill and console stops at joint 0.45 (no product/
  expected lines); orientation/Yates are named only as pills, deck
  specifics (R [row,column]/pandas axis; chisq.test correct=TRUE /
  scipy correction=True, no test run) not stated. Correct the
  brief/crosswalk or add the formula/defaults.
- S3 frames: B04 "workshop" row label overlapped by cell border;
  B06 die face 6 single-colour (gold) though in both sets (labels
  carry membership); B08 header still "Disjoint: B plunges to zero"
  over independent-overlap act and 0.24 sits at lens edge; B13 "96"
  lens not visually distinct from green circle; B10 both-fail bar
  drawn at 0.02 scale (line) labelled 0.0004, no not-to-scale note.
- S3 crosswalk: B06 claims F12 (two coin tosses) used, but only die
  F13 is shown; F49/F58-F61 only partially shown. Accounting is
  complete but "used" is inflated for those frames.
- S3 licence/release: description attributes IMS CC BY-SA 3.0 but
  does not state the video's hall adaptation is shared under the
  same licence (deck F85 wording); confirm/add before any release,
  with TTS licence. No publication authorised by this QA.

Verdict: FAIL — fix S2 (and ideally S3s), re-render, independent
re-QA required. Not QA_PASSED_PENDING_RELEASE.

## Independent re-QA 2026-12-13 — PASS (S2 fixed; no S1/S2)
Targeted re-QA of the B15 qualifier fix only, plus regression/gate
checks. Prior producer + FAIL sections above preserved unchanged.
No register/progress/publication/link change made by this QA.

Verified evidence:
- final.mp4 sha256
  5ec5eddc9f2b4215b0a33dce24ba312139e70452c1a2903712d9dacd6abf1bae
  = manifest output_sha256; ffprobe 262.4s, 1280x720, 30fps,
  h264/aac 48kHz mono, 7,133,047 bytes. Manifest/source-lock deck
  hashes = on-disk deck 5.7 (content.tex e628cc03…, main.pdf
  d8149930…, main-selfstudy.pdf eac0a292…, metadata.json 20dbdb99…);
  values.json sha = manifest b59cbad0…; verify/compute.py PASS.
- S2 fixed everywhere: narration (script/beats/crosswalk B15)
  "Separation without overlap, when both can occur, means
  dependence"; on-screen (scene + fresh frames extracted from
  final.mp4 at 254s/256.5s) "Separation without overlap, when both
  can occur, is dependence" — legible, no clipping/overlap, caption
  zone clear, MathTex P(A∩B)=P(A)P(B) intact. No unqualified
  "separation without overlap means/is dependence" remains in
  script/beats/captions/description/scene. Description already
  qualified ("for positive events independence forces overlap").
- Fresh TTS/retiming: only audio/B15.mp3 regenerated (mtime
  2026-12-13 05:56 vs B01-B14 04:14-04:16; 16.761s, speed 96 per
  beats/audio SOURCE.md voice avocado_v2:MAI_03). B15 beat retimed
  239.5-257.4s (17.9s), total 262.4s (was 259.6s); B15 internal
  silence pattern in narration stem (242.79-243.44, 247.80-248.40,
  speech ends 256.10) matches B15.mp3 gaps offset by 239.5s,
  confirming the fresh take is embedded. Credits 257.4-262.4s.
- Captions: 50 cues, 00:00:04.000-00:04:17.350, max line 42 chars,
  token sequence exactly equals narration (453 tokens incl.
  hyphen splits; 431 whitespace words); B15 qualifier present
  across caption lines ("when both can / occur, means dependence").
- Gates: duration 262.4s in range; gate_audit wpm(speech) 133
  (130-145), longest gap outside predict/title/credits 1.38s at
  167.52-168.90 (independently re-measured 1.35s, <=2.5);
  narration -17.26 LUFS, sound stem -34.20 LUFS = 16.9 LU below
  (16-20), re-measured identical; anti-teleprompter linter
  independently replicated vs deck content.tex: 0 >=4-word hits;
  flow/bullets/Arrow/FadeIn/Transform 0, animate 47 in scene.
- Regressions: contact_final.png (all beats B00-B16) + fresh B15
  frames inspected — title/credits logo plate undistorted, beats
  before B15 unchanged in timing/content, signposting, synthetic/
  illustrative labels, ILLUSTRATIVE INVENTED CLAIM (B13), B14
  unanswered EXTENSION, no jamovi, no website link. Description
  now states the hall adaptation "is shared under the same licence
  (CC BY-SA 3.0)" (prior S3 licence note resolved); TTS/public
  release still pending Kan, RICH-DRAFT/academic-review-pending
  recorded, not assumed cleared.
- Remaining S3s from prior FAIL (B12 brief/crosswalk Excel/console
  overclaim, B04/B06/B08/B10/B13 frame ambiguities, crosswalk
  "used" inflation F12/F49/F58-F61) are unchanged and non-blocking;
  no new S1/S2 found.

Verdict: PASS — QA_PASSED_PENDING_RELEASE (publication/release
still Kan's decision; this QA authorises no publication, register,
progress or link change).
