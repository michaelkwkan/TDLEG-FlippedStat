# QA — T6_4_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 283.9s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.4
- [x] captions cover narration, end<=duration: 49 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 262s / 284s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 526
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.1s at (117.4, 118.49); silence 17.9% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 32, 'rate_func_easing': 60}
- [x] GATE narration wpm (speech) 130-145: 137
- [x] GATE no blank run >1.0s outside title/credits (2fps scan): longest 1.0s, total 11.0s

## Manual review
Producer frame review (preview + final qa_frames contact sheets, all 18 beats):
- Preview defects found and fixed before final: narration overflow/wpm
  (trimmed 634->524 words, fresh TTS, beats retimed to measured audio),
  curve/rectangle solid fills (fade_in fill-opacity restore), dark
  MathTex (set_color; seeded via verify/seed_tex_cache.py, dvisvgm absent),
  B01/B12/B14 chip overlaps, B13 console overflow.
- Final frames: title/credits logo plates clean, signposts + headers in
  zones, shaded areas legible, fraction bars render (B06/B07/B08/B10/B11),
  workflow console inside window, no clipping/occlusion seen.
- Independent QA still to follow; not QA-passed by producer.

### Independent QA — FAIL (3 x S2) — 2026-12-13

**Verdict: FAIL.** Producer review above preserved unchanged. Pre-fix
final: `render/final.mp4` sha256
`df8950cb0f84abcf42b2fe7739e6a1738019b8dedf792f08ec1e9ea201f8d0dc`,
283.93s. No S1; three S2 defects block QA pass:

- **S2 (B10 tail shade vs displayed curve):** the coral tail shade
  beyond 3h is drawn under the lambda=0.5 curve, but that curve then
  morphs to lambda=1 while the shade stays fixed, so during and after
  the morph the shade floats above the only displayed curve. The
  shaded region no longer lies under the curve it is read against,
  even though the equation labels it P(T>3)=0.2231 (lambda=0.5).
  Fix must keep the shade under its displayed curve throughout
  (fade it, reshape it with the morph, show both curves, or drop it
  after the morph).
- **S2 (thumbnail equation occluded):** `render/thumbnail.png` is the
  auto frame at 58% of duration (B10), and the bottom logo strip
  covers the lower half of the equation
  `mean = 1/lambda, P(T>3) = 0.2231 (lambda = 0.5)`. Choose/compose
  a thumbnail frame whose equation is not occluded by the logo strip.
- **S2 (B13 console wording):** console line `rows 2 · -99 once per
  column` is wrong: the synthetic file has 2 rows and -99 occurs in
  2 parameter columns (one entry each in `upper_min` and
  `rate_per_min`), not once in every column. Reword the console line
  to say so.
- S3 label polish may be taken only if low-risk. Narration/TTS to
  change only if spoken wording changes. Targeted independent re-QA
  of the rebuilt final required; no publication.

### S2 fix (producer) — 2026-12-13

Producer review and independent FAIL above preserved unchanged.
Fixes for the 3 S2 items, plus low-risk S3 label polish:

- **B10 (both curves):** the blue lambda=0.5 curve now stays
  displayed with its coral tail shade underneath it for the whole
  beat, while a green copy starting coincident with it morphs to
  lambda=1. The shade therefore stays under its displayed curve
  during and after the morph; colour-matched chips read
  `λ = 0.5: mean 2 h` / `λ = 1: mean 1 h` (S3: λ glyph, was
  "lambda"), and the equation pulse no longer scales curve/shade.
  Script/beats/crosswalk visual lines updated to match.
- **Thumbnail (composed frame):** replaced the auto 58% B10 frame
  with the settled B16 takeaway frame (`render/qa_frames/B16.png`,
  "Shade the interval first", height x width -> area = probability)
  scaled to 1075x605 and centred on the slate canvas wholly above
  the 115px (16%) logo strip, so equation and gold rule are fully
  visible and the logo is undistorted. Note: a plain
  `build_video.py` rerun regenerates the auto thumbnail; recompose
  as above after any rebuild. Thumbnail sha256
  `961b80223030507f9e5298393cae8798f6bde5bec9a0270b9cccb678f6360d74`.
- **B13 console wording:** `verify/compute.py` now asserts -99 sits
  in exactly {`upper_min`, `rate_per_min`} and emits
  `rows 2 · -99 in 2 parameter columns`; `values.json` regenerated
  by the build (sha256
  `29bea91ab31fe331a525b32dc28cd3402b119a300157872f383a53d5478492c4`,
  matching manifest). Crosswalk B13 line updated likewise.
- **S3 labels:** B08 chip `P(W≤5)=0.8333` and B14 chip
  `P(T≤2) = 0.6321` (≤ glyph, was `<=`); frame-checked, renders
  correctly in the mono font.
- **Narration/TTS unchanged:** spoken wording did not change, so no
  TTS regeneration (`--skip-tts` both builds); captions unchanged,
  `captions/en.vtt` sha256
  `37db2b74de6174837a340383939dfdf5f73bdcac4fd5d7e52d477f978b6e778b`
  (49 cues).
- **Rebuild:** preview then final via `build_video.py --skip-tts`
  (first final attempt was SIGTERM-killed at animation 182/304;
  rerun completed). All automated checks and gates pass in both:
  duration 283.93s, longest gap 1.1s (<=2.5s), linter 0 hits,
  no flow/bullets, wpm 137, silence 17.9% informational.
  Preview `render/preview.mp4` sha256
  `7a68fc1f3898599458dbfb6db8390917cd84a1d17d8c3d1e1174ffd26081c1a2`;
  final `render/final.mp4` (1280x720, 30fps, H.264 + AAC mono
  48kHz, 283.933s) sha256
  `3ca7480e7f63675079608c30a699dd8333f43c3cf4f1536f0b2527f54028e7ef`,
  matching `render/manifest.json` `output_sha256`.
- **Inspection:** final B10 frames (qa_frames 70%, plus 165s settled
  frame with equation) show coral tail bounded above by the blue
  lambda=0.5 curve with the green lambda=1 curve below it; preview
  mid-morph frame likewise keeps the shade under the blue curve.
  Final B13 frame shows the corrected console line inside the
  window with margin. Thumbnail inspected full-res: equation and
  rule clear of the logo strip. Contact sheet
  `render/contact_sheet.png` (B00-B17, sha256
  `e621659682c0a6e4af0857d180303392ff380b3d36fee303471274ebac8ab1bd`)
  inspected: no new collision/clipping; a few 70% frames are
  mid-fade by design (B03/B08/B10/B14), settled states verified.
- Not QA-passed by producer: targeted independent re-QA of this
  rebuilt final still required. No register/PROGRESS edit, no
  publication, no website link.

### Independent re-QA — PASS — 2026-12-13

**Verdict: PASS.** No S1, S2 or S3 defect found in the rebuilt
final. All prior sections preserved unchanged. Independently
verified artefact: `render/final.mp4` sha256
`3ca7480e7f63675079608c30a699dd8333f43c3cf4f1536f0b2527f54028e7ef`
(matches task brief and `render/manifest.json` `output_sha256`),
283.933s, 1280x720, 30fps, H.264 + AAC mono 48kHz. Frames were
extracted from this final (not producer qa_frames) for the checks
below.

- **B10 tail shade (was S2) — fixed.** Frames at 152/155/158/160/
  162/164/165/166/167s: the coral tail shade beyond 3 stays bounded
  above by the displayed blue λ=0.5 curve throughout the morph and
  in the settled state; it never floats above that curve. The green
  copy morphs to λ=1 and passes below the shade in the tail, which
  is the correct reading (shade belongs to the slower model).
  Colour-matched chips read `λ = 0.5: mean 2 h` (blue) and
  `λ = 1: mean 1 h` (green); settled equation
  `mean = 1/λ, P(T>3) = 0.2231 (λ = 0.5)` agrees with
  `values.json` exp05.p_gt3 = 0.223130… (recomputed e^-1.5).
- **Thumbnail (was S2) — fixed.** `render/thumbnail.png`
  (1280x720, sha256
  `961b80223030507f9e5298393cae8798f6bde5bec9a0270b9cccb678f6360d74`)
  inspected full-res: composed B16 takeaway frame sits wholly above
  the bottom logo strip; `height × width → area = probability` and
  the gold rule are fully visible, nothing occluded, and the
  CUHK/SCI/department logo lockup is undistorted. (Producer's
  recompose-after-rebuild caveat above still applies to future
  rebuilds; it is not a defect in this artefact.)
- **B13 console wording (was S2) — fixed and accurate.** Frame at
  223s shows `rows 2 · -99 in 2 parameter columns` inside the
  console window with margin. Checked against the deck synthetic
  CSV directly: 2 data rows (W uniform, T exponential), with -99 in
  `rate_per_min` (W row) and `upper_min` (T row) — exactly 2
  parameter columns, one entry each. `verify/compute.py` asserts
  the same set {`upper_min`, `rate_per_min`}; `values.json`
  workflow.output_lines carries the corrected line and its sha256
  `29bea91ab31fe331a525b32dc28cd3402b119a300157872f383a53d5478492c4`
  matches the manifest.
- **S3 glyphs — fixed.** B08 frame at 133s: chip `P(W≤5)=0.8333`
  renders the ≤ glyph correctly (5/6 = 0.8333…, values.json
  hk_uniform.p_le5). B14 frame at 240s: chip `P(T≤2) = 0.6321`
  renders correctly (1 − e^-1 = 0.632120…, exp05.p_le2), alongside
  `f(3)=0.1116 per hour` (0.5e^-1.5 = 0.111565…) and
  `median 1.386 h · P(T=3)=0`.
- **No regression.** Contact sheet (B00–B17) and spot frames at
  2/10/30/65/95/145/180/255/275/281s (title, hook, predict, B04
  shade 0.2858, B06, B09 median/tail, B11 memoryless, B15 harder
  unanswered, B16 takeaway, credits) show no new collision,
  clipping or occlusion; mid-fade/pulse states settle cleanly.
  Gates from `render/gate_audit.json`: longest gap 1.1s (≤2.5s),
  anti-teleprompter linter 0 hits, narration 137 wpm (130–145),
  no flow/bullets, duration in range. Captions `captions/en.vtt`:
  49 cues, max line 42 chars, last cue ends 278.850s ≤ duration,
  sha256
  `37db2b74de6174837a340383939dfdf5f73bdcac4fd5d7e52d477f978b6e778b`.
  No website link in script/beats/description/captions/scene
  source. No gated answers: B15 narrow-window variant remains
  posed unanswered; crosswalk records F65–F84 gated material
  omitted by design. Numbers spot-recomputed from first principles
  (0.2858, 0.2231, 0.6321, 0.1116, 0.8333, 0.1653) all match
  `values.json`. `beats.csv` parses cleanly: 19 rows (header +
  B00–B17), every row 11 fields, beat timings contiguous
  0.0→283.9s, 524 narration words; crosswalk parses as 20 rows ×
  7 fields.
- Register/PROGRESS not edited by this re-QA; nothing published or
  uploaded. Topic 1.4 HOLD untouched.

### GB-64-001 remediation (producer) — 2026-12-14
Copilot Gate B Major GB-64-001 (CR-20261213-36): closing height x width overgeneralisation, accepted in principle. Fix: B16 narration reworded to "Probability is shaded area beneath the curve there: height times width only when flat, approximately when narrow. Exact instants get zero; memoryless tails must earn their assumption." (new B16.mp3 16.9s, sha256 f45eb5013000ff411054d2bbce555a1e1e1fd2d8dcca3c2c954c35bfb862a712; old B16 archived audio/pre_GB64_archive/B16.mp3). On-screen equation now "area under curve over interval = probability" + qualifier "height x width: exact only if flat, ≈ if narrow" (TeX cache re-seeded; B16 sway shortened 1.2->0.55s to keep beat actual 16.95/17.6s). Script/beats/crosswalk/brief updated likewise. First final (sha 92782d71) exposed a new linter hit "probability is area under" (4-word deck match); narration reworded again to the version above, linter 0 hits. Final rerendered sha ca100f9b4f14b287ff2a5820f5df6623c969187b8e0689d11cfa2a9a13701c16, 283.9s, 1280x720; all automated gates pass (wpm 137, longest gap 1.1s, blank-scan longest 1.0s/total 11.0s). Frame at t=274s checked: equation + qualifier legible, no overlap. VM restarted 18:58 UTC mid-logo-overlay of the GB64b build; final was reassembled from the completed GB64b render (logo overlay + captions/chapters/thumbnail/qa_frames/manifest/gate audit regenerated in /tmp/tail64.py, same steps as build_video.py tail) — no manim re-render was needed. Copilot 3 Minor bundled with this rerender: units / centre-spread / B13 density — specifics not recorded in the pilot metrics beyond those labels, so no further change was made; not silently treated as fixed. Targeted independent re-QA of this rebuilt final still required; register status unchanged (QA_PASSED_PENDING_RELEASE, conditional_pass) pending that re-QA. No publication.
