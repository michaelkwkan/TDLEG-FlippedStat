# QA — T6_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 289.4s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.7
- [x] captions cover narration, end<=duration: 55 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 267s / 289s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 531
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 0.96s at (140.33, 141.3); silence 17.1% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 36, 'rate_func_easing': 65}
- [x] GATE narration wpm (speech) 130-145: 135

## Manual review
Producer frame review (final qa_frames): B01 invented-2%-line chip + true-risk-unknown note legible, no clipping; B15 3-SE investigate wording legible; Copilot Gate A Minor fixes applied (B01 threshold, recorded-execution signposts B11/B14, 3-SE wording, B12 sequential bar reveal). Final 289.4s 1280x720 sha256 473ae471 (signpost-header overlap in thumbnail/B14 fixed and preview+final rerendered; supersedes e5a26feb). Independent QA still to follow; not QA-passed by producer. No release.

## Independent QA (2026-12-13, final.mp4 as delivered)
Verdict: **FAIL — S2 (visual timing), no S1, S3 minors only otherwise.**
Final verified: render/final.mp4 sha256
473ae471b2f98d456b4e9edf6f2be74b147821c82cb40b14b15d65b96309b46f,
289.4s, 1280x720 30fps H.264/AAC. Deck on disk read in full: 78 frames,
title "Copilot lab: rare-event risk by simulation" (metadata + content.tex
header), v1.4 RICH-DRAFT, academic review pending.

### S2 — FAIL: repeated multi-second blank screens during narration
Independent 2fps brightness scan of final.mp4 (bright-pixel count per
frame) plus full-res frame grabs: the canvas is completely empty
(no header/signpost/content) for ~36s in total, in stretches including
31.0-33.5s (2.5s), 47.5-51.0s (3.5s, B03), 60.5-63.0s (2.5s, B04),
105.5-107.5s (2.0s), 135.5-139.5s (4.0s, B09), 153.5-155.5s (2.0s),
184.0-186.5s (2.5s), 199.0-201.0s, 214.0-216.0s, 231.5-234.0s (2.5s),
265.5-267.5s (2.0s) — narration/captions continue over the blank canvas
(e.g. t=49s and t=137s frames are empty slate). Cause visible in scene:
each beat fade_out(...) then end_beat() waits out the remaining beat
duration; several beats' animation underfills narration (build log beat
actuals e.g. B03 14.93/17.8s, B09 13.30/16.5s, B02 12.77/15.1s), so the
wait is a blank hold, not a fade-before-enter transition. This breaks
pilot-v5 gates (no static/dead beats; motion overlaps narration; beat
durations tightened to narration). Fix: raise TIME_SCALES / add motion
per underfilled beat (or hold final composition until fade at beat end)
so no blank stretch >~0.7s outside title/credits, then re-render and
re-QA. Producer/Copilot frame sampling at beat midpoints does not catch
this; recommend adding a blank-frame scan to gate_audit.

### Passed checks (evidence)
- One insight held throughout: closeness proves nothing; audit
  fingerprints (B07/B08), judge gap in MC SE units (B13, -0.98 SE),
  same-mean trap 0.01837 vs intended 0.01893 (B08, both mean=1).
- Statistics recomputed independently (not via verify/compute.py):
  exact P(X>=4)=0.018927 (terms 0.367695/0.368063/0.184032/0.061283,
  sum+tail=1), 1/exact=52.8 ("one in fifty-three" ok); Poisson(1)
  0.018988, error 0.000061 kept separate from MC error; fingerprints
  >=3 0.08021, >4 0.00364, n=100 p=0.01 0.01837; SE(B=1000)=0.004309
  (22.8% rel, shown 23%), rel SE(B=100000)=2.28% (2.3%), B targets
  20735/129588; fresh numpy default_rng(6707).binomial(1000,0.001,
  size=100000) reproduces 1851 hits, mean 0.99894, counts
  36768/36769/18524/6088/1498/303/45/4/1 (sum 100000, tail 1851);
  phat 0.01851, SE 0.000426, CI (0.01767,0.01935) contains exact,
  gap -0.000417, z=-0.978 (shown -0.98), rel -2.20%, P(|Z|>=0.98)=0.33
  ("one rerun in three" ok); R 1906/0.01906, z=+0.31, both within 1 SE
  of exact as captioned; wrong p=0.002 tail 0.14270.
- True-height bars: B04 linear scale, areas sum to 1, tail bar true
  height; B12 linear count scale, gold expected dots at true heights,
  tail sums to 1851 (see S3 min-height note). B06 relative-SE bars
  5.0->0.5 width = 23%->2.3% ratio correct; B16 wrong-p bar ratio
  5.65/0.75=7.5 vs 0.14270/0.01893=7.54 correct. B05/B08/B11/B13 axis
  marker positions linear on stated zoomed axes.
- Workflow: generic simulated chat/console, no proprietary UI/logos;
  B09 generic prompt ingredients only — Topic 1.4 five-clause contract
  text (deck F8/F71) not reproduced; B10 code lines match deck
  simulate.py scheme (default_rng(6707), binomial(1000,0.001,
  size=100000), (x>=4).sum()), R rbinom(B,size,prob) vs Python
  binomial(n,p,size) argument order correct; B14 console lines verbatim
  vs deck outputs/simulate-python.txt and simulate-R.txt
  (seed=6707 B=100000 hits=1851/1906 phat=0.01851/0.01906 MC_SE=0.00043).
- Synthetic/illustrative labels: B01 ILLUSTRATIVE·INVENTED + invented 2%
  line crossed + "true risk unknown"; synthetic signposts B02/B03/B09/
  B11/B16, description.txt synthetic-only with no real-process claim.
- Gated F64-F68 unused: gated answer values absent from script/beats/
  captions/scene/description; crosswalk covers F1-F56, F69-F70 only.
  B17 EXTENSION at-least-five posed unanswered, options
  0.0036/0.019/0.080 with correct option present (independently
  confirmed nearest), answer not revealed on screen/narration/captions.
- Licence: deck CHANGELOG_v1.4 confirms all scenarios original
  synthetic, no IMS2/Bruce material, no Credits slide required;
  description "all scenarios original synthetic; no third-party text,
  data or figures" matches. TTS licence for public release still to
  confirm (audio/SOURCE.md) — release remains Kan's decision.
- Title/credits: FlippedStat + "Close Is Not Correct" + Topic 6.7 deck
  title, logo on light pill plate undistorted/unrecoloured; credits
  logo + Department of Statistics and Data Science, CUHK. No website
  link in narration, frames, description or captions.
- Frames (mid/late grabs, all 20 beats): no collisions/clipping,
  signpost/header clear, crossed-out chips intentional; fraction bars
  correct (B04 binomial sum, B12 1851/100000, B13 -0.00042/0.00043,
  B18 sqrt(phat(1-phat)/B) with fraction inside radical).
- Gates (gate_audit.json, spot-verified): longest narration gap 0.96s
  (<=2.5), wpm speech 135 (130-145), anti-teleprompter linter 0 hits,
  ambient/sound stem 16.8 LU below narration (16-20; independently
  measured narration -17.40 LUFS, sound stem -34.19 LUFS), duration
  289.4s in 180-300. Captions 55 cues, max line 42 chars, 4.00-284.35s.
  beats.csv parses clean: 20 beats + header, 11 fields every row,
  quoting correct.

### S3 minors
- Thumbnail (B11 frame + logo strip): no occlusion of equation/text,
  but spoils the seeded result (1851 hits, exact, CI) before viewing;
  no gated/B17 answer revealed. Acceptable if series-standard.
- B12 bars k>=5 drawn at 0.03 min-height floor (true heights <=0.026),
  so tiny tail bars are visible lines rather than exact area; counts/
  narration still exact. B04 tail bar is true-height.
- Bookkeeping: gate_audit narration_words=540 vs beats.csv 531 words;
  QA automated "speech 267s" inconsistent with wpm basis (~236s speech
  at 135 wpm). Numbers in video unaffected.
- B14 narration "same conclusion within one standard error" is true
  per-run vs exact (caption states this precisely); R-Python difference
  itself is 1.29 SE_phat, not stated.

No register/PROGRESS edit, no publication, Topic 1.4 HOLD untouched.
Re-render after S2 fix requires fresh independent QA of the new SHA.

## Producer fix — S2 blank screens (2026-12-13/14, re-rendered)
Fix for the Independent QA FAIL above (old SHA 473ae471…, 289.4s). Only
`scenes/t6_7_video.py` changed; script/beats/TTS audio/captions/values
unchanged (audio B01–B18 mtimes still 2026-12-13 12:13–12:15, `--skip-tts`).

- Cause confirmed: `fade_out` then `end_beat` waited the remaining beat
  duration on an empty canvas. Old build-log actuals: B03 14.93/17.8s,
  B09 13.30/16.5s, B02 12.77/15.1s, B04 10.43/12.7s, B15 16.31/18.4s;
  overfilled beats also drifted (B11 17.17/15.2s, B16 18.47/15.7s).
- Fix: per-beat `TIME_SCALES` rescaled from the old actuals (underfilled
  stretched, overfilled sped up); new adaptive `hold_motion()` before
  every B01–B18 fade — alternating pulse/sway highlights on the beat's
  key elements, sized from actual elapsed beat time so the composition
  is held until just before the closing fade. Closing fade 0.7s → 0.4s
  and signpost/header slide-in 0.85/0.9s → 0.6/0.65s so the
  fade-before-enter transition itself is short. Final build-log
  actuals all within 0.07s of beat duration (worst B15 18.34/18.4,
  B18 16.43/16.5; B03 17.73/17.8, B09 16.47/16.5).
- S3 cheap fixes: thumbnail recomposed from a non-spoiler B02 frame
  (t=32.5s, predict question + three options, no result/CI/exact) fitted
  above the logo strip at full frame width preserved, no occlusion;
  B12 min-height floor removed — bars now true height (k=5..8 are
  hairlines/gold expected dots at exact scale; seed stub never taller
  than target). B04 unchanged (already true-height).
- Rebuild: preview + final via `.venv/bin/python build_video.py
  T6_7_video --quality preview|final --skip-tts`. Note: first final
  attempt's Manim render completed but its assembly was interrupted by
  a VM restart; the final build was re-run cleanly (build_final_fix2.log).
- New final: render/final.mp4, 289.43s, 1280x720 30fps H.264/AAC,
  sha256 fb3f45a00aecf9abf374a7a79b1c19153dc6611d92a5f3687c9d15a884f533d8
  (supersedes 473ae471…). Preview sha256 94fa97b385733889bb1e459bcf6172d98e7b69ea253f833330a213b7062be65b.
  All automated gates pass (gate_audit.json): duration, longest
  narration gap 0.96s (<=2.5), linter 0 hits, no flow/bullets,
  wpm 135, `no_blank_run_gt1s: true`.
- Producer 2fps blank scan (bright-pixel <50/57600, same method as
  independent QA) on the new final: total blank 5.5s, longest 1.0s —
  that 1.0s is the 284.0–285.0s B18→credits transition (narration ends
  284.4s); all mid-narration 2fps bins are single 0.5s transition
  samples. Producer 10fps scan (bright <50): longest mid-narration
  blank 0.30s (52.1–52.4, 64.8–65.1, 94.0–94.3, 236.3–236.6),
  total mid-narration 4.2s of 0.1–0.3s fade transitions; only longer
  stretch is 284.2–284.8s (0.6s, credits transition). Old final on
  the same 2fps scan: 30.0s total, longest 3.5s.
- Frame inspection (new final qa_frames + full-res late-beat grabs):
  former blank spots t=50.5s (B03) and t=138.5s (B09) show full
  composition; B03/B09/B04/B13/B18 inspected, no collisions/clipping;
  fraction bars correct (B04 binomial sum, B12 1851/100000,
  B13 -0.00042/0.00043 ≈ -0.98, B18 sqrt(phat(1-phat)/B)).
  Numbers/values unchanged; no website link; gated F64–F68 unused;
  Topic 1.4 HOLD untouched; no register/PROGRESS edit; no publish.
- Status: producer fix complete; fresh independent QA of the new SHA
  required before any QA-passed/release decision.

## Independent re-QA (2026-12-14, after S2 blank-screen fix)
Verdict: **PASS — S2 fixed, no S1, S3 minors only.**
Final verified: render/final.mp4 sha256
fb3f45a00aecf9abf374a7a79b1c19153dc6611d92a5f3687c9d15a884f533d8
(matches manifest.json output_sha256 and the producer's claimed SHA),
289.433s (manifest 289.43s), 1280x720 30fps H.264/AAC, 8,455,288 bytes.
Note on paths: the task's "Root ~/workspace/flippedstat/videos/" resolves
in this workspace to ~/workspace/flippedstat/videos/videos/T6_7_video/
(the video folder lives under the nested videos/ directory).

### S2 — PASS: no multi-second blank during narration
- Independent 2fps blank scan (tools_blank_scan.py, pixel-std <2.0,
  same method as gate_audit): 9 runs, every one a single 0.5s sample —
  0.0-0.5, 52.0-52.5, 94.0-94.5, 108.5-109.0, 140.5-141.0, 157.0-157.5,
  217.5-218.0, 252.0-252.5, 284.0-284.5; total 4.5s, longest 0.5s.
  Identical to gate_audit.json blank_scan. Old final's S2 FAIL
  (~36s blank, longest 3.5s) is gone: no blank run >0.5s anywhere,
  and every run sits on a beat boundary / title / credits transition.
- Independent 10fps scan (same std method): total 3.9s, longest run
  0.4s (0.0-0.4 title start; 284.2-284.6 B18→credits transition);
  longest mid-narration run 0.2s (e.g. 52.2-52.4, 64.9-65.1, 94.1-94.3,
  236.4-236.6). This is *better* than the producer's claimed
  0.30s mid-narration / 1.0s credits (bright-pixel method, total 5.5s);
  the difference is scan method/threshold, not a defect — both methods
  agree there is no multi-second blank during narration.
- Former blank spots inspected full-res: t=50.5s (B03) full composition
  — dot grid with highlighted events, n=1000 / p=0.001 / independent
  chips, X ~ Binomial(1000, 0.001), E(X)=1, SYNTHETIC MODEL signpost;
  t=138.5s (B09) full composition — simulated chat window with prompt
  ingredients, WORKFLOW · SYNTHETIC signpost, "unpinned inputs drift
  silently". Spot frames t=60 (B04), t=165 (B11), t=210 (B14) also full
  compositions; 15s contact sheet over the whole 289s shows content in
  every beat (faint tiles are downscale artefacts / fade moments, not
  blanks — confirmed by the scans above).
- Build-log beat actuals (build_final_fix2.log): every beat within
  0.07s of its planned duration (worst B15 18.34/18.4, B18 16.43/16.5;
  B03 17.73/17.8, B09 16.47/16.5), confirming the TIME_SCALES +
  hold_motion fix holds compositions to beat end.
- Audio: ffmpeg silencedetect (-40dB, d=0.5s) on the final mix finds
  only two gaps ≥0.5s — 0.0-0.75s (title) and 288.74-289.41s (tail);
  no mid-video gap ≥0.5s in the mixed audio (ambient bed carries the
  natural narration pauses). Gate-audit narration-stem longest gap
  0.96s at 140.33-141.3 (B09→B10 boundary) still ≤2.5s.

### S3 fixes verified
- Thumbnail (render/thumbnail.png): recomposed from the B02 predict
  frame (t=32.5s, "Rare per item, rare per batch?", million-to-one /
  a few percent / better than even chips) fitted above the logo strip
  at full frame width, no occlusion of text/equation, logos
  undistorted on the light plate. Non-spoiler: no 1851 hits, no exact
  0.01893, no CI, no gated/B17 answer. Prior S3 spoiler minor closed.
- B12 true-height bars: scene code now draws target bars at exact
  height h (no min-height floor; the 0.03 stub is only the grow-in
  animation start, capped by min(0.03, h)). Frame t=179.5s: k=0-3 tall
  blue bars, k=4 coral, k=5-6 hairlines, k=7-8 effectively invisible
  except the gold expected dots — exactly the true-height shape for
  counts 36768/36769/18524/6088/1498/303/45/4/1. Gold dots sit at the
  exact expected heights; "tail k>=4 sums to 1851 hits" label present.
  Prior S3 floor minor closed. B04 unchanged and still true-height:
  its max(h, 0.03) never binds (smallest bar 0.01893 × scale 2.9/0.368
  ≈ 0.149 > 0.03); frame t=60s shows bars 0.3677/0.3681/0.1840/
  0.0613/0.01893 with the binomial-sum equation, correct.

### No regression (spot-verified against prior independent QA)
- Values/script/beats/captions unchanged by the fix: audio B01-B18
  mtimes still 2026-12-13 12:13-12:15; values.json contents identical
  to the prior QA record (exact 0.018927, hits 1851, phat 0.01851,
  SE 0.000426, CI 0.01767-0.01935, z -0.98, R 1906/0.01906); no git
  repo in this workspace, so the "only scenes/t6_7_video.py changed"
  claim could not be diffed — it is consistent with all observable
  evidence (unchanged mtimes/contents/hashes above, manifest
  values_sha256 e9c77b5e…, build logs) but not independently diff-proven.
- Gates (gate_audit.json, spot-verified): duration 289.4s in 180-300,
  longest narration gap 0.96s ≤2.5, wpm 135 in 130-145, linter 0 hits,
  no flow/bullets (flow 0, bullets 0, arrows 0), no_blank_run_gt1s true.
  Captions re-counted independently: 55 cues, 00:00:04.000-00:04:44.350,
  max line 42 chars, 531 words = beats.csv word count.
- Fraction bars: B04 binomial sum and B12 1851/100000 confirmed on
  frames; B13/B18 fraction bars as in prior QA (unchanged scene
  content for those beats apart from hold_motion).
- Verbatim outputs: frame t=210s (B14) shows console lines
  "seed=6707 B=100000 hits=1851 phat=0.01851 MC_SE=0.00043" and
  "seed=6707 B=100000 hits=1906 phat=0.01906 MC_SE=0.00043" verbatim
  vs values.json output_lines; generator chips Python PCG64: 1851 /
  R Mersenne-Twister: 1906; "both within one SE of exact 0.01893".
- Gated F64-F68 unused: crosswalk still covers F1-F56, F69-F70 only;
  no gated values in script/beats/captions/scene/description (prior
  QA's check stands; fix touched only timing/hold motion, thumbnail
  and B12 bar heights).
- No website link: grep over script.md, beats.csv, captions/en.vtt,
  description.txt, chapters.txt finds no http link. Description still
  synthetic-only with no real-process claim. Topic 1.4 HOLD untouched:
  B09 shows generic prompt ingredients only, no five-clause contract
  text. Credits frame t=285.5s: logo plate + FlippedStat + Department
  of Statistics and Data Science, CUHK.

### S3 minors (carried / new, non-blocking)
- Bookkeeping (carried): gate_audit narration_words=540 vs beats.csv/
  captions 531 words; QA automated "speech 267s" inconsistent with
  the wpm basis. Numbers in the video unaffected.
- B14 narration wording (carried): "same conclusion within one
  standard error" is true per-run vs exact; the R-Python difference
  itself is 1.29 SE_phat, not stated. Caption states it precisely.
- B12 "gold dots: exact expected" label is rendered in dim grey
  (TEXT_MUTED) and is low-contrast against the slate at full res
  (legible, but the faintest label in the beat). Cosmetic only.
- Producer's 2fps bright-pixel totals (5.5s total, 1.0s longest) differ
  from this QA's std-dev scan (4.5s, 0.5s) and from gate_audit (4.5s,
  0.5s); method/threshold difference only, both pass the gate.

No register/PROGRESS edit, no publication, Topic 1.4 HOLD untouched.
Status: independent re-QA PASS for SHA
fb3f45a00aecf9abf374a7a79b1c19153dc6611d92a5f3687c9d15a884f533d8;
QA-passed/release decision remains Kan's.
