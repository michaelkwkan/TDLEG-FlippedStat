# QA — T6_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 271.1s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 6.2
- [x] captions cover narration, end<=duration: 48 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 245s / 271s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 502
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.42s at (159.29, 160.71); silence 20.4% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 39, 'rate_func_easing': 73}
- [x] GATE narration wpm (speech) 130-145: 140

## Manual review
Producer frame review 2026-12-13: all 17 qa_frames inspected (contact
sheet). Title/credits logo plates present and undistorted; no collisions
or clipping; signposts clear of headers; equations legible serif/MathTex;
bars/seats/pattern counter correct; workflow windows generic, verbatim
values legible; B03/B13 strike-throughs intentional (broken lock / failed
claims) and still readable. Timing retimed after preview: beat actuals
within 0.5s of planned, no blank tails; B10 highlight fades sped up so
range chips/equation land inside the beat. Independent QA to follow
(parent-dispatched); not self-certified QA_PASSED.

## Independent QA 2026-12-13 (parent-dispatched, S1/S2/S3)

Verdict: **FAIL — 1x S2, no S1.** Do not mark QA_PASSED until B10 is fixed
and re-rendered/re-checked. No register/progress/publication/link changes made.

### S2 defect
- **B10 highlight boxes misstate the tail bars** (final.mp4 ~168-176s,
  qa_frames/B10.png). The coral highlight rectangles for k=5..10 use
  `height=max(PMF[i]*9,0.2)+0.3` (scenes/t6_2_video.py B10), so k=7,8,9,10
  get near-identical plateau heights although their pmf values decay
  0.009002 -> 0.001447 -> 0.000138 -> 0.000006; the cyan k=0..2 boxes are
  likewise inflated by +0.3 units. The true bars remain faintly visible
  inside, and the numeric labels P(X<=2)=0.3828 / P(X>=5)=0.1503 are
  correct, but the dominant coloured rectangles read as bars and visually
  overstate/flatten the upper tail — the exact endpoint/range quantity the
  beat teaches. Fix: highlight outline at true bar height (no minimum-height
  floor, at most a small uniform pad), or a bracket/underline spanning the
  range; re-render and re-check B10 frames. Producer note "bars/seats/
  pattern counter correct" does not hold for B10 highlights (B09/B11/B15
  bars are correct).

### S3 notes (fix opportunistically, not blocking alone)
- Credits fade: logo overlay stays at full opacity until 270.7s while the
  light plate fades earlier, leaving dark department text on slate for
  ~0.5s at the very end (frame 270.7s). Align logo/plate fades.
- QA.md/gate word count differs: 502 (beats/captions, verified) vs 503 in
  gate_audit.json; wpm 140 either way.
- Crosswalk B03 cites F17 (Predict: Probabilities) which does not support
  the conditions/stopping-rule beat; F11/F13/F14 are the supporting frames.
  Crosswalk source_excerpt column is boilerplate, not excerpts.
- B12 console lines are condensed merges of the verbatim output (values
  exact); brief wording "verbatim output values" is accurate, lines are not
  verbatim. No 2s outro is appended in final.mp4 (271.13s = beats incl.
  credits) despite QA wording "incl 2s outro"; outro.png itself is clean.

### Verified correct (independent recomputation)
- Hash/manifest: final.mp4 sha256 60b3a77d...de96 matches manifest;
  271.13s, 1280x720, 30fps H.264 + AAC mono 48kHz. All 10 SOURCE_LOCK deck
  hashes match current deck files; values.json hash matches manifest.
- Deck 6.2 read in full (86 frames, content.tex hash-locked). Slide
  consistency holds; one insight (patterns x pattern price, indicator sum
  for centre/spread) throughout; workflow beat is the same endpoint factor.
- Maths recomputed from scratch: Bin(10,0.3) pmf
  [0.028248,0.121061,0.233474,0.266828,0.200121,0.102919,0.036757,0.009002,
  0.001447,0.000138,0.000006] sums to 1; pattern price 0.3^3*0.7^7=
  0.0022236, C(10,3)=120, product 0.2668 (tallest bar); P(X<=2)=0.3828;
  P(X>=5)=0.1503; E(I)=0.3, Var(I)=0.21; E(X)=3 (linearity, no independence
  needed, stated correctly B05); Var(X)=2.1 only under independence
  (stated B06/B13), SD=1.449; p=0.5 peak 0.2461 at 5, SD 1.581 widest.
  Audit traps correct: 0.3^3=0.027 drops patterns+failures; 2.1 is Var
  (squared units), not SD. Conditions/stopping-rule/clustered-households
  all deck-consistent.
- Workflow Bin(12,0.4) assumed p: 12 rows, 0 missing, 5 observed (CSV
  checked); pmf(5)=0.2270, cdf(3)=0.2253, sf(4)=P(X>=5)=0.5618,
  sf(5)=P(X>=6)=0.3348 trap, q90=7, mean 4.80, var 2.88, SD 1.6971 — all
  match verbatim Python/R outputs and expected-values file. Generic
  simulated chat/console, no proprietary UI/logos, synthetic + assumed-p
  labelled on screen and in narration.
- Labels/gating: illustrative+invented (B01), synthetic (B02/B09/B12),
  predict before formula, HARDER-UNANSWERED B14 EXTENSION (n=20 doubling,
  posed only, no answer values in script/scene/captions/description);
  gated exercise/transfer answer frames F72-F77 not used or revealed
  (searched script/scene/captions for gated values/datasets: none);
  five-clause/1.4 material not reproduced; no website link, no jamovi.
- Frames: all 17 qa_frames plus 21 extracted final.mp4 frames inspected.
  Title/credits logo plates undistorted on light plate (except S3 fade);
  signposts clear of headers in settled frames; binom-coefficient and
  sqrt/sum MathTex render correctly, no fraction-bar defects; pattern
  seats/counter (120), indicator tokens, locks, CROSS rail, strike-throughs
  (B03/B13 intentional, readable) all correct; no clipping/collisions in
  settled frames (transient slide-in/morph overlaps only). Thumbnail bars
  correct with logo strip.
- Captions/audio/gates: 48 cues, max line 42 chars, caption words exactly
  match narration (502), last cue ends 266.05s <= duration; independent
  4-word-shingle linter vs deck text: 0 hits; longest narration gap 1.42s
  (159.29-160.71) <= 2.5s; wpm ~140 in 130-145; loudness independently
  measured narration -17.28 LUFS, sound stem -34.19 LUFS, i.e. 16.9 LU
  below; static heuristics flow/bullets/arrows/fadein/transform = 0.

### Producer fix 2026-12-13 (S2 + credits S3, awaiting targeted re-QA)
- B10: replaced filled highlight rectangles (`height=PMF*9+0.3` /
  `max(PMF*9,0.2)+0.3`) with stroke-only outlines at exact true height
  `PMF[i]*9` (no fill, no floor, no pad, bottom on axis) for k=0..2 cyan
  and k=5..10 coral, plus range brackets under the k labels spanning
  0-2 / 5-10 so endpoint inclusion reads where tail bars are near zero.
  Pulse moved from outlines to the "at most 2" chip (no data-geometry
  scaling). Chips/equation labels unchanged and legible in settled frame.
- Credits S3: scene hold extended (wait 1.6s -> 2.7s) and plate/lines
  fade shortened to final 0.4s, exactly matching ffmpeg logo-overlay
  fade-out (st=end-0.4, d=0.4); no shared build_video.py change.
- Rebuilt preview + final (--skip-tts, narration unchanged); all
  automated checks/gates pass in both builds. Final: 271.13s,
  1280x720 30fps, sha256
  9e4d00149bf590bb6715ed7839cfae495a37a69551d70629dc4d2b9a0e634373.
  B10 settled (~174s) + end frames (270.5/270.85s) inspected: tail
  decays k5>k6>k7>baseline ticks k8-10, brackets clear of labels/equation,
  logo+plate fade together. Not self-certified; targeted re-QA to follow.
  No register/PROGRESS/publication/link changes.

### Targeted independent re-QA 2026-12-13 (S2 fix + credits fade)

Verdict: **PASS — no S1, no S2.** Prior S2 B10 defect and credits-fade S3
are fixed in the re-render. No register/progress/publication/link changes
made by this re-QA.

- Hash/manifest/ffprobe: final.mp4 sha256
  9e4d00149bf590bb6715ed7839cfae495a37a69551d70629dc4d2b9a0e634373
  matches manifest output_sha256 and the dispatched claim; 271.133s,
  1280x720, 30fps H.264 + AAC mono 48kHz; values.json hash matches
  manifest; all 10 SOURCE_LOCK deck hashes re-verified against current
  deck files and manifest. verify/compute.py re-ran, assertions passed,
  values.json hash unchanged.
- B10 true-height outlines: scene code inspected — stroke-only outlines
  (fill_opacity=0, width 0.98) with height exactly PMF[i]*9, bottom on
  axis y=-1.55, no floor/pad, k=0..2 cyan and k=5..10 coral; pulse is on
  chips, not data geometry. Settled frame extracted at 174s (plus
  qa_frames/B10.png at 171.94s) inspected: outlines hug true bar tops,
  tail decays visibly k5 (0.1029) > k6 (0.0368) > k7 (0.0090) >
  baseline ticks k8-k10; no plateau rectangles remain. Residual S3 only:
  the underlying filled bars keep the pre-existing 0.05-unit (~4.5px)
  minimum stub for k=8,9,10 (same as B09, previously accepted), reading
  as baseline ticks under the true-height outline stroke, not as bars.
- Brackets/labels: range brackets under k labels span exactly 0-2 (cyan)
  and 5-10 (coral) with end ticks, clear of k labels above and of the
  equation P(X<=2)=0.3828, P(X>=5)=0.1503 below; chips "at most 2:
  0.3828" / "at least 5: 0.1503" legible, no collisions/clipping.
  Sums recomputed: P(X<=2)=0.382783, P(X>=5)=0.150269.
- End credits fade: frames at 269.8/270.4/270.7s show plate+logo+lines
  at full opacity; 270.85/270.95/271.05s show plate, logo overlay and
  credit lines dimming together through the final 0.4s (scene fade_out
  0.4s after 2.7s hold; build_video.py logo fade st=end-0.4, d=0.4).
  No dark-on-slate interval remains.
- Regressions: all 17 regenerated qa_frames inspected as contact sheet
  plus B09/B11 full-size; title/credits plates undistorted, signposts
  clear, equations/strike-throughs/workflow windows unchanged in
  appearance, no new collisions or clipping. Beat actuals in
  build_final.log within 0.7s of planned (B10 15.50/16.2s, B16 5.00/5.0s),
  total planned 271.1s.
- Narration/captions/audio unchanged in content: caption words exactly
  match beats.csv narration (503 words by regex count; gate_audit also
  503 — QA automated line still says 502, prior S3), 48 cues, max line
  42 chars, last cue ends 266.05s <= 271.13s. Independent 4-word-shingle
  linter vs deck content.tex: 0 hits. Gates all true in gate_audit.json
  (duration, gap 1.42s at 159.29-160.71 <=2.5s, linter zero, no
  flow/bullets; static heuristics flow/bullets/arrows/fadein/transform
  =0, animate_move 39, easing 73; wpm 140). Loudness independently
  re-measured: narration -17.28 LUFS, sound stem -34.20 LUFS, 16.9 LU
  below. Prior non-blocking S3 notes (crosswalk B03 citation/excerpts,
  B12 condensed lines, "incl 2s outro" wording) remain as recorded and
  do not block PASS.
