# QA — T3_8_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 279.5s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.8
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 262s / 280s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 490
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 0.88s at (172.4, 173.29); silence 16.8% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 52, 'rate_func_easing': 96}
- [x] GATE narration wpm (speech) 130-145: 130

## Manual review
Producer frame review 2026-12-12: contact sheet (70% frames) + end-of-beat
frames inspected; fixed truncated console title, B03/B07/B09/B13 label
collisions/clipping, B08 token overlap, B04 rounding/n label overlap, and
beat timing tails (all beats <= planned; silent 280.6s vs planned 279.5s,
frame-rounding, final 279.53s). Title B00 4s logo plate y=-1.15 and credits
B14 5s logo plate y=+1.35 verified with official lockup undistorted.
Generic simulated interfaces only; illustrative/synthetic signposts legible;
bottom caption zone clear. Ambient stem 16.9 LU below narration.
Independent QA still required before QA_PASSED_PENDING_RELEASE.

## Independent QA 2026-12-13 — FAIL
Verifier: independent subagent; fresh frames extracted from final.mp4 at
beat-end-0.4s plus contact sheet; scenes/register/PROGRESS not edited.

Verified claims:
- final.mp4 sha256 6cf97338d528085bd9aef9e61e68d7545e4645ddb221020195d84a27a1f16d8d
  matches manifest; ffprobe 279.533s, 1280x720, 30fps h264 + 48kHz mono AAC.
- Deck 3.8 source lock hashes all match current deck (content.tex
  19e463e0…, main.pdf 76442e94…, main-selfstudy.pdf 5ef1cae3…,
  metadata.json 841f977c…).
- verify/compute.py rerun PASS: sleep n=56 mean 6.9071, SD(n-1)=0.8307,
  SD(n)=0.8233, mean-filled 0.8021, Q3 7.425/7.450/7.475; commute kept
  mean 40.63 vs verified 45.45; hist sleep 7/19/25/4/1, commute
  6/16/21/13/2. Values on screen/narration agree.
- Gate audit rerun (tools_gate_audit.py): duration 279.5, linter 0
  >=4-word hits (independently recomputed vs deck content.tex: 0),
  longest gap 0.88s at 172.40-173.29 outside predict/title/credits
  (-35dB narration stem), wpm_speech 130, flow/bullets/Arrow/FadeIn/
  Transform 0, animate 50, rate_func/easing 96, long strings 0.
- Audio: narration -17.31 LUFS, sound stem -34.19 LUFS (16.9 LU below),
  final -18.33 LUFS; ambient present throughout final (no mid silence
  >0.3s at -45dB in mixed track).
- Captions: 46 cues, max line 42 chars, 00:04.000-04:34.450 within
  duration, caption word sequence identical to beats narration.
- Crosswalk: all 93 unique deck frame labels accounted for (64 covered
  by B00-B14, 29 OMITTED, no overlap, no phantom labels, titles match
  content.tex). Gated: predict B02 + save-before-peeking B03 precede
  reveal B05; exercises/answers omitted; B12 posed unanswered. One
  insight (disagreement is diagnosable counts-first) held; generic
  simulated interfaces labelled simulated/illustrative/synthetic.

Findings:
- S2 B05 clipping: "checked by running" runs off the right edge
  (final letter clipped) in fresh final frame; producer claim of fixed
  clipping not borne out. Move seal label left / shrink.
- S2 B06 orphan label: divisor token arcs 55->56 to the right, but
  "requested divisor" stays detached at left under empty space while
  end state shows 56 + "0.823 · divisor changed"; label should move/
  fade or relabel. (Axis marker itself correctly ends at 0.823.)
- S3 B08 Q3 token numerals (7.425/7.450/7.475) overflow their circles
  and tokens float with no drop-lines to the axis; slide-by-rule is
  readable but imprecise. B12 "rule?" likewise overflows its token.
- S3 B09 illustrative "most 60-80" (deck: commute misreading) is placed
  under the sleep histogram with no commute bars shown; context could
  mislead. Label "commute" or move.
- S3 wpm is borderline: 503 regex words / speech = 129.75 -> 130
  (script whitespace count 490); passes only under gate counting.
- S3 B10 end frame retains only reported 40.63; verified 45.45 marker/
  label is replaced, so the contrast is transient.

Verdict: FAIL — fix S2 B05 clipping and B06 orphan label (and ideally
S3 token overflow), re-render, re-verify hash/gates/frames. Do not mark
QA_PASSED_PENDING_RELEASE yet. No register/PROGRESS edit made.

## S2 fix 2026-12-13 (producer; independent FAIL above preserved)
Minimal scene-only fix, no narration/beats change:
- B05: seal column moved x=5.35 -> 4.85 (seal, "checked by running",
  "counts first") and seal label size 25 -> 23; label now fully inside
  the right edge with clear margin in the final end-of-beat frame
  (t=108.8s, beat-end-0.4s).
- B06: "requested divisor" now fades out in parallel with the 55->56
  arc (same run_time, beat timing unchanged) and "divisor used" fades
  in under the 56 token in parallel with its existing fade; final
  end-of-beat frame (t=130.5s) shows 56 + "divisor used" and
  "0.823 · divisor changed" with no orphaned label at left and no
  overlap.
- Rebuilt with build_video.py --skip-tts: preview exit 0
  (sha256 0d8b2e5880b36f759e94853cd68ae28f4d11205596cf39813ca8ac26a9834ac5),
  final exit 0 on retry (first final attempt was SIGTERM-killed after
  the silent render, before assembly; rerun completed).
  final.mp4 sha256
  b57f130b9bb30cb466c6d3694947e6b949170830f35187511b1751973081d578
  matches manifest (quality final); ffprobe 279.533s, 1280x720, 30fps
  h264 + 48kHz mono AAC. Beat actuals B05 25.03/25.2s, B06 21.57/21.7s.
- Gates: build QA all True (duration, verify/compute PASS, source lock,
  captions 46 cues <=42 chars, hook, predict, word count, longest gap
  0.88s at 172.4-173.29, linter 0 hits, flow/bullets/Arrow/FadeIn/
  Transform 0, animate_move 52, rate_func/easing 96, wpm 130);
  tools_gate_audit.py rerun: all gates True, narration -17.31 LUFS,
  sound stem -34.19 LUFS (16.9 LU below).
- S3 findings above untouched. Register/PROGRESS not edited by this fix.
  Awaiting independent re-QA; not marked QA_PASSED_PENDING_RELEASE.

## Independent re-QA 2026-12-13 (S2 fix) — PASS
Verifier: independent subagent, targeted re-QA only; prior FAIL above
preserved; scenes/register/PROGRESS not edited.

- Hash/ffprobe: render/final.mp4 sha256
  b57f130b9bb30cb466c6d3694947e6b949170830f35187511b1751973081d578
  matches manifest output_sha256 (quality final); ffprobe 279.533s,
  1280x720, 30fps h264 + 48kHz mono AAC, 7,156,051 bytes.
- Gates: gate_audit.json all True (duration_180_300,
  no_unnatural_gap_le2s, linter_zero, no_flow_bullets); longest gap
  0.88s at 172.40-173.29, wpm_speech 130, linter 0 hits,
  flow/bullets/Arrow/FadeIn/Transform 0, animate_move 52,
  rate_func/easing 96, narration -17.31 LUFS, sound stem -34.19 LUFS
  (16.9 LU below). Build log QA list all True. verify/compute.py
  rerun PASS (sleep n=56 mean 6.9071, SD 0.8307/0.8233/0.8021,
  Q3 7.425/7.450/7.475, commute 40.63 vs 45.45).
- B05 frame (fresh extract t=108.8s, beat-end-0.4s): "checked by
  running" fully inside right edge with clear margin, no clipping;
  seal, "counts first" and console values (n=56, mean 6.9071,
  sd(n-1)=0.8307, sd(n)=0.8233) legible, no overlap. S2 clipping fixed.
- B06 frame (fresh extract t=130.5s, beat-end-0.4s): 56 token with
  "divisor used" directly beneath it, "0.823 · divisor changed" and
  axis marker at 0.823; no orphaned "requested divisor" at left, no
  overlap. S2 orphan label fixed.
- Narration unchanged: beats.csv and audio/B01-B13.mp3 predate the
  fix build (no TTS regeneration); beat timings unchanged
  (B05 84.0+25.2s, B06 109.2+21.7s; actuals 25.03/21.57s in log).
- Captions: 46 cues, 00:04.000-04:34.450 within duration, max line
  42 chars, monotonic; caption word sequence identical to beats
  narration modulo hyphen line-breaks (twenty-/five, twenty-/one).

Verdict: PASS — both S2 findings fixed, no regression in
hash/gates/narration/captions. Prior S3 notes remain as recorded
(non-blocking). No register/PROGRESS edit made by this re-QA.
