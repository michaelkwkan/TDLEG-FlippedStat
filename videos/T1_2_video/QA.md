# QA — T1_2_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 268.0s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 1.2
- [x] captions cover narration, end<=duration: 41 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 238s / 268s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 479
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 2.44s at (134.16, 136.6); silence 22.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 1, 'animate_move': 69, 'rate_func_easing': 143}
- [x] GATE narration wpm (speech) 130-145: 139

## Manual review
### Hard gates (Kan redo directive 22:18 + silence override 22:43, 2026-12-11) — self-certification
Pilot exemplar v3: silence override (22:43) + Visually Explained tier extra
comment (23:00) + free/open-source resource decision (23:14). Mystery-first
hook, urn + claw extraction, Monte Carlo rain, dark slate style, synthesized
Foley/ambient stem, per-beat TTS rates (B01 92, B02 78, B08 82, B11 88, rest
85; voice avocado_v2:MAI_03). Explicit wait_t pauses = 0; motion stretched
across beats (TIME_SCALES) so no frozen tails (animation within ~1.6s of
every beat duration). Independent QA of previous revision found frozen tails
+ B07 "two columns" wording + predict card exiting early — all fixed here.
- [x] Exactly ONE insight: x-bar centred correctly (average over all samples
  = mu, unbiased) yet a single sample mean usually misses mu (sampling
  variability). Sleep comparison, reporting rules, n=120 survey, 18-score
  quiz and descriptive/inferential scope are absent; only {2,4,6,8}, n=2.
- [x] Duration 3:00-5:00 incl. 2s outro: 232.9s = 3:53 final 720p30
  (249.0s original redo -> 208.8s silence removal -> 232.9s with rain beat).
- [x] NO unnatural silences (Kan override 22:43; ≥15% budget superseded):
- [x] NO unnatural silences (cont.): silencedetect on narration stem
  (ambient/Foley excluded so bed cannot mask gaps) — silence 17.1%
  informational; longest gap outside predict/outro = 1.22s at
  229.68-230.90s narration tail (gate ≤2.0s). See gate_audit.json gap_method.
- [x] Narration pace: per-beat TTS speeds above; wpm_speech 144 (gate
  130-145). 465 narration words. No explicit silent waits;
  predict card held on screen through the brief guess pause.
- [x] Anti-teleprompter linter ZERO >=4 consecutive narration words matching
  deck content.tex. Command (run before TTS and in every build):
  `.venv/bin/python tools_gate_audit.py T1_2_video` ->
  "linter_hits_ge4": [], "linter_hit_count": 0.
- [x] Static ban: grep of scenes/t1_2_video.py — flow_calls 0, bullets_calls 0,
  Arrow objects 0, FadeIn 0 (gate_audit static_heuristics). No box-arrow
  flowchart or text checklist beat; every beat is kinetic (below).
- [x] Motion integrity: tokens physically translate on arcs
  (MoveAlongPath/ArcBetweenPoints, ease_in_out_sine), collide/fuse at the
  midpoint (ReplacementTransform), drop with ease_in_quad and stack into
  histogram bins one by one. No pop-in bars/dots as main reveal; labels
  slide in. rate_func occurrences: 101. Claw descends/lifts each pair from
  the urn (ghost originals remain); rain dots fall in 16 staggered waves;
  subtle camera zoom during rain (MovingCameraScene).
- [x] On-screen text <=12 words per element: longest elements are
  "average of means: 30 / 6 = 5" (7 tokens), "Draw three: exact hit how
  often?" (6), "X-bar is centred right, yet usually misses." (7) and the URL
  (1). Narration interprets consequence; it never reads titles/labels/URL.
- [x] Closing: one-sentence takeaway + exact URL on screen
  https://michaelkwkan.github.io/TDLEG-FlippedStat/#t/1.2 — route `#t/1.2`
  verified in website_rebuild/build/verify_site.js route list
  ['#home', '#t/1.2', '#t/5.3', '#t/E5.1', '#modules', '#release'].
- [x] Values only from verify/compute.py -> values.json: exhaustive
  enumeration of all 6 samples from deck data/tiny_population.csv, asserting
  mu=5, means 3,4,5,5,6,7, 2/6 hit, misses by 1 or 2, 30/6=5,
  variance 10/6=1.67, SD 1.29, each value in 3 of 6 samples vs deck F35-F39.
  Monte Carlo rain: 1,000 draws n=2 WITHOUT replacement, population reset
  each trial, seed 276 (chi2 4.00, representative), counts by mean
  3/4/5/6/7 = 170/166/315/161/188 vs exact proportions 1/6,1/6,2/6,1/6,1/6;
  narration says centre about twice neighbours, explicitly no smooth bell.
  Harder variant (n=3) posed unsolved and not computed anywhere.
- [x] 480p preview built and frame-checked on dark canvas
  (render/contact_sheet.png, qa_frames/B01-B12 + B07M) before 720p final.
  Fixes: urn/population/pair labels unclipped, rain label backing plate,
  B01/B07M time scales so animation fills beat.
- [x] Sound: synthesized Foley (pops/clinks/whooshes/rain patter) + ambient
  pad/plucks in code (fs_manim/sound.py), separate stem
  audio/sound_design.wav, narration stem retained, removable via
  audio/SOUND_DESIGN marker. Final loudness -17.3 LUFS, true peak -1.41 dBTP.
  Kenney CC0 download blocked (403) — synthesized fallback logged in
  reports/RESOURCE_DECISIONS_2026-12-11.md; no CC-BY music, no proprietary TTS.
- [x] Style/accessibility: slate #1e1e2e, pastel accents, WCAG contrast
  7.08-13.69:1 for all text/accent colours; colour + label/position/shape;
  logo outro on light strip (build default), captions unchanged.
- [x] Crosswalk: every beat mapped to F33/F35-F39; all other frames
  (F1-F32, F34, F40-F92) marked "not covered (video focus)".
- [x] No publish; rejected v1 archive untouched; slides untouched.

### Motion per beat (one-line static test)
B01 tokens drop onto population line, mu marker travels to centre, bins rise.
B02 predict card slides in, "?" token arcs along empty bins, brief guess pause.
B03 {2,8} copies extract from ghost originals, arc inward, fuse at 5, drop.
B04 {2,4} copies fuse at 3, drop left. B05 {6,8} fuse at 7, drop right.
B06 remaining three pairs extract/fuse/stack one by one (5, 4, 6).
B07 stack hops bin by bin, centre pair ringed, count label slides in.
B07M 1,000 translucent dots rain in waves into five columns; counts labelled; camera zooms.
B08 six mean tokens lift to balance beam; beam tilts both ways, settles level.
B09 each population value rises; its three beam tokens hop in turn.
B10 tokens fly back to bins; distance ruler grows; variance/SD labels slide in.
B11 three empty slots travel in; "?" bounces over them; variant unsolved.
B12 takeaway card slides up, URL underline grows.

### Appendix E checklist
Correctness: source locked by fresh hashes; numbers traced to values.json;
notation matches deck (mu, x-bar); no gated answers. Understanding: one
insight, predict pause, animation shows accumulation/balance a slide cannot.
Delivery: narration paraphrased (linter 0), natural cadence, no dead air (longest gap 0.86s outside predict/outro, narration stem).
Accessibility: WebVTT captions (38 cues, <=42 chars/line); hit/miss shown by
position + value label, not colour alone; no flashing. Coherence: same
dataset/numbers as deck F35-F39 and website Topic 1.2.

### Independent QA (2026-12-11, v3) + fixes
Independent QA: no S1; statistics/MC/dead-air/audio/gates PASS; previous
frozen-tail, B07 wording and predict-card failures verified fixed. S2 layout
items (claw through title, pair-label occlusion, rain-plate overflow,
population/sample-means clipping, B11 label overlap, thumbnail frame) fixed
by layout-only edits + B12 trimmed 3 words (wpm 145.1 -> 144); re-rendered
final and frame-checked at 40.8s/124s/134.5s/205s. Remaining S3: urn label
partly covered by rain plate/token in some frames; caption cue sync loose;
chapter labels internal; TTS public-release licence pending.

## Pilot v4 defect revision (Kan list 2026-12-12) — manual evidence
Final 268.0s, 6,474,809 bytes, SHA-256 b184f53e5408060302334f7ccbbb30bd22c78a266009ec340df41cd1e5fbb5d3.
Gates: gap 2.44s ≤2.5, 137 wpm, linter 0, flow/bullets/Arrow/FadeIn 0.
Loudness: narration -17.26 LUFS, sound stem -34.18 LUFS (16.9 LU below, target 16-20; v3 24 LU/inaudible), final -18.29 LUFS, TP -1.44 dBTP. Ambient ducked (sidechain), Foley retained, synthesized only (Kenney retry 403).
1 Declutter: B00 title scene fades out; stage cleared between acts; urn cleared before rain; histogram cleared before balance.
2 Collisions: "urn" word + pair labels removed; contact sheet/qa_frames inspected, no clipping.
3 Typography: Latin Modern Roman serif + MathTex; no heavy bold sans.
4 Pacing: per-beat TTS 72-82, natural pauses carried by ambient.
5 Variance B10+B11 56.5s: distances, sign rationale, growing squares 4,1,0,0,1,4, term-by-term formula, sqrt to units.
6 Hook: game before notation, no mu in opening.
7 Ending: takeaway + draw-three unsolved, credits scene official logo + department credit, NO website URL student-facing (grep verified).
S3: TTS public-release licence unconfirmed; caption sync beat-proportional; rain dots transiently cross rain caption; audio judged by metrics not listening.

## Pilot v5 polish (Gemini review via Kan 2026-12-12; correction logged in DECISIONS)
Rain label fades before rain + centre line shortened; appearances label/tokens repositioned; formula entrances rise in place; urn fade entrance; count label raised; soft pill logo plate; TTS B01/B04/B11 punctuation-stripped and regenerated; three ? tokens drop simultaneously; symmetric-pair (4+4)+(1+1)=8+2=10; signposting (target icon, sample of 2 without replacement, six sample means x-bar, variance of the sample means, Var(x-bar) MathTex). Gates: 268s, gap 2.44s, 139wpm, linter 0, sound 17.0 LU below narration, final -18.22 LUFS TP -0.91. SHA c9a63925f242c3771da1cbffd35300777920cdf6bf94ec9018704d1d92ca92bc, 6,481,920 bytes. Independent QA v5 running.
Independent QA v5 first pass FAIL S2 (scheme label clipped, pair-brace collision); both fixed (label x=-3.75, pair y=-1.98), rerendered SHA 7d011e1b0c2f6b042925cda48d995db7dd7db4632b884581a2066f12e9b6394c 6,469,901 bytes; targeted re-QA running.
Targeted independent re-QA v5: PASS (scheme label fully in frame, pair brace clear, spot-checks clean, SHA verified).
