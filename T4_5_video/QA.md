# QA — T4_5_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 272.9s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.5
- [x] captions cover narration, end<=duration: 51 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 252s / 273s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 511
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.22s at (247.68, 248.9); silence 17.5% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 53, 'rate_func_easing': 91}
- [x] GATE narration wpm (speech) 130-145: 144

## Manual review
Frame review (contact_sheet.png at 70% of each beat +
contact_sheet_end.png at 93%, preview then final): title logo plate
y=-1.15 and credits plate y=+1.35 undistorted; signposts, headers and
labels decluttered after preview fixes (shortened signposts, dual-axis
knobs clear of header, B09 value labels left-aligned clear of bars,
token text fits circles, B05 extreme-only point labels, token drops
start below chart rows). No collisions/clipping in final end frames;
bottom caption zone clear. Synthetic/illustrative labels on screen
(B01/B04/B06/B08/B09 signposts, B11 illustrative claim, B10 simulated
generic windows, no proprietary UI/logos). One kinetic insight
throughout; B12 origin-sliding variant EXTENSION, unanswered; gated
exercise answers not used. Ambient stem 17.0 LU below narration
(gate 16-20). No website link. QA_PASSED_PENDING_RELEASE; no
publication authorised in this run.

## Independent QA (2026-12-13 HKT) — FAIL
Verifier did not edit scenes/register/PROGRESS. Fresh frames extracted from
render/final.mp4 (70% of each beat + end-0.4s per beat), not producer
contact sheets.

Verified claims:
- Hash/encoding: final.mp4 sha256
  e06521bf304664da7a2fc6286bd37f30f70382ee5870553222b16e1a04474b32 matches
  manifest/claim; ffprobe 272.933s, H.264 High yuv420p 1280x720 30fps
  (8188 frames), AAC-LC 48kHz mono, 6,376,721 bytes. Deck 4.5 source-lock
  hashes (content.tex/main.pdf/main-selfstudy.pdf/metadata.json) all match
  deck on disk; values.json sha matches manifest (unchanged after recompute).
- Recompute: verify/compute.py PASS plus independent arithmetic — true ratio
  85/82=1.037, visible (85-81)/(82-81)=4.0, gap 3 points (3.7% relative);
  groups n=15 each, means 63.7/66.7/59.8, SD (n-1) 5.8/10.6/5.1, medians
  63/67/61, B range 43-85; P/Q mean=median=62, SD 3.16 vs 16.32; dual
  +46% vs +8% (8.000000000000007 float artefact), beta 11.5, alpha -475,
  rescaled B 100/123/111.5/157.5/146, index 146 vs 108; luminance
  0.156 vs 0.200; alt shares 26/23/19/18/14 of n=200; faculty 10.0%
  (4/40), 8.6% (3/35), 100% (1/1), one-person 2.5/2.9/100 points, Wald
  plug-in SE 4.7/4.7/0.0. All match values.json/on-screen/script.
- Gates/audio: duration 272.9 in 180-300; silencedetect (-35dB) longest gap
  outside title/predict/outro 1.22s at 247.68-248.90 (<=2.5), silence 17.5%;
  narration -17.25 LUFS, sound stem -34.20 LUFS, ambient 16.95~17.0 LU below
  (16-20); final mix -18.27 LUFS, TP -1.26. WPM 144 on hyphen-split tokens
  (540 tokens; 511 whitespace words = 136 wpm), in 130-145 either way.
  No flow/bullets/Arrow/FadeIn/Transform calls in scene; easing present.
  No jamovi/URL.
- Captions: 51 cues, 4.000-267.850s, monotonic non-overlapping, max line
  42 chars, word tokens equal narration (hyphen line-breaks only).
- Crosswalk/gated: all 95 deck frames accounted exactly once (beat rows +
  OMITTED F67-F72 exercises, F74-F81 gated answers, F82-F83/F87-F95 prompt
  appendix; F84-F86 authentic case folded into B03 Celsius point).
  B12 origin-sliding variant is EXTENSION, posed unanswered, no solution
  shown. No gated distinctive values (1.53/3.75/12.5/6.2/9.5) in
  script/captions/description/scene.
- Anti-teleprompter 4-gram: independent tokenisation vs deck content.tex
  gives 0 hits at 4, 5 and 6 grams. Claim linter0 verified.
- Frames: title/credits logo plates undistorted; synthetic/illustrative/
  simulated-generic labels on screen (B01/B04/B08/B10/B11); bottom caption
  zone clear; no frame-edge clipping in settled frames.

Defects:
- S1: none (no wrong numbers, no gated leakage, no encoding failure).
- S2 (FAIL): B11 settled frame crosses only two of the four illustrative
  claims ("pass rate 4x", "Medicine all fail"); "B clearly best" and
  "crossing proves interaction" remain uncrossed, although beats.csv
  promises "four claims crossed in turn", narration says every claim
  collapses, and deck F65 states no claim survives. As rendered, the two
  uncrossed claims can read as accepted in the settled frame. Cross all
  four (scene crosses claims[0] and claims[2] only).
- S3: B02 "100% failed" text spills outside its pink token (edge glyphs on
  dark background, low contrast), contrary to producer "token text fits
  circles"; still readable. B07 "greyscale test passed" is a design-check
  result, not a palette-compliance claim, but sits close to the deck's
  no-compliance-claim boundary — wording could be softened.

Verdict: FAIL (S2 B11 uncrossed claims). All numeric/audio/caption/gated/
hash gates pass; fix is visual only, then re-render and re-QA B11/B02.
QA_PASSED_PENDING_RELEASE does not hold for this final; no publication
authorised.

## Fix applied (2026-12-13 HKT, producer) — pending independent re-QA
Independent QA FAIL above preserved unchanged. Minimal visual fix only,
no narration/script/beats/captions change (builds run with --skip-tts;
narration.wav, captions/en.vtt, beats.csv and script.md hashes unchanged):
- S2/B11: scene now crosses all four illustrative claims in turn
  ("pass rate 4x", "B clearly best", "Medicine all fail",
  "crossing proves interaction"), each cross 0.45s so 4 x 0.45 keeps the
  previous 2 x 0.9 beat timing (B11 actual 20.06s / 20.8s final).
- S3/B02: "100% failed" token text shrunk (size 15 -> 11, token radius
  unchanged) so it sits fully inside the pink token.
Preview then final rebuilt via build_video.py T4_5_video --skip-tts;
all automated checks/gates True in both (duration 272.9s, longest gap
1.22s, linter 0 hits, no flow/bullets, wpm 144). Settled end frames
inspected in preview and final: B02 text inside token, B11 all four
claims crossed. Final render/final.mp4 sha256
272b903cc9681d9792dbc47365ea4ce72ecba8501a3de17aa2e4fa9536fa313b
(272.933s, 1280x720 30fps H.264, AAC 48kHz mono, 6,378,618 bytes);
preview.mp4 sha256
94b3d63786031f4e9b56283bf6fccec4f8d9516a6b57d15b16ab1c4dfc11b0b3.
Register/PROGRESS not edited. QA_PASSED_PENDING_RELEASE not re-asserted
here; independent re-QA of B02/B11 still required, no publication
authorised.

## Independent re-QA (2026-12-13 HKT) — PASS (targeted S2/S3 fix)
Verifier did not edit scenes/register/PROGRESS. Prior Independent QA FAIL
and producer fix note above preserved unchanged. Fresh frames extracted
from render/final.mp4, not producer contact sheets.

- Hash/encoding: final.mp4 sha256
  272b903cc9681d9792dbc47365ea4ce72ecba8501a3de17aa2e4fa9536fa313b
  matches producer claim and render/manifest.json output_sha256;
  preview.mp4 sha256
  94b3d63786031f4e9b56283bf6fccec4f8d9516a6b57d15b16ab1c4dfc11b0b3
  also matches. ffprobe: 272.933s, 6,378,618 bytes, H.264 High yuv420p
  1280x720 30fps (8188 frames), AAC-LC 48kHz mono — same duration/
  encoding as the FAIL build.
- Gates: render/gate_audit.json all gates True (duration_180_300,
  no_unnatural_gap, linter_zero, no_flow_bullets); duration 272.9s,
  longest gap 1.22s at 247.68-248.90s, wpm 144, linter 0 hits,
  sound stem 17.0 LU below narration, static heuristics
  flow/bullets/Arrow/FadeIn/Transform all 0. Build log QA list all True.
  No jamovi/URL in scene/script/captions/description.
- Narration/captions unchanged: beats.csv and script.md predate the fix;
  narration.wav sha256
  a3518569b89b0afcf876d7afa24ee3eb584def81b393f3475e5b62fa0a731eb3,
  captions/en.vtt sha256
  c8385acb867f3b7a3530c7ae1c591bbeffcbe3b4f9b8f674bdc554ebddc6af6f.
  Captions rechecked: 51 cues, 4.000-267.850s, monotonic
  non-overlapping, max line 42 chars, 540 word tokens exactly equal to
  beats narration tokens. Gate audio metrics (gap/wpm/LUFS) identical
  to the FAIL build, consistent with --skip-tts visual-only fix.
- B11 (S2 fix): fresh frame at 224.26s (70%) shows crosses being drawn
  in turn; settled frame at 230.10s (end-0.4s) shows all four
  illustrative claims crossed — "pass rate 4x", "B clearly best",
  "Medicine all fail", "crossing proves interaction" — with
  ILLUSTRATIVE CLAIM signpost, C.R.O.S.S. rail and fix tokens
  (1.037, SD 10.6, n=1 suppressed, index 146 vs 108, synthetic) clear,
  no clipping/collision, caption zone clear. The two previously
  uncrossed claims no longer read as accepted.
- B02 (S3 fix): fresh frames at 34.92s (70%) and 40.10s (end-0.4s)
  show "100% failed" fully inside its pink token with clear margin;
  A 63.7 / B 66.7 / C 59.8 and n=1?/10?/100? tokens likewise fit,
  no spill or clipping.

Verdict: PASS. S2 B11 defect fixed, S3 B02 token spill fixed; no new
defect in targeted scope. Remaining S3 note (B07 "greyscale test
passed" wording) is non-blocking as previously assessed.
QA_PASSED_PENDING_RELEASE for this final; no publication authorised.
