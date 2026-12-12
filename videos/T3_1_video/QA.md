# QA — T3_1_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 260.2s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 3.1
- [x] captions cover narration, end<=duration: 47 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 236s / 260s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 490
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.4s at (141.6, 142.99); silence 19.4% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 33, 'rate_func_easing': 77}
- [x] GATE narration wpm (speech) 130-145: 143

## Manual review
### v5 rebuild — manual review (preview + final frames, incl. beat-end frames)
- [x] Exactly ONE insight (denominator/rate-base mechanism): frozen numerator
  3,496 against bases 3,858/8,505/10,000 (90.6/41.1/35.0%), conditioning
  direction, standardised shares, synthetic screening pool, synthetic district
  rates/pooling and illustrative percentage-point change as transfers of the
  same mechanism. Survey/commuter/mosaic/bank/goals/recycling/workflow/
  C.R.O.S.S./exercises omitted (crosswalk OMITTED rows, all 98 deck labels
  accounted for).
- [x] B00 title 4s logo plate y=-1.15; B14 credits 5s logo plate y=+1.35;
  markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO present; no website link
  anywhere (narration, screen, description, captions).
- [x] Kinetic beats throughout: headline cell arcs between cards, denominator
  bars/outlines grow around a frozen numerator, count bars morph to 100%
  heights, true/false positives stream into the pool, pooled diamond travels
  toward larger district, change bar rises and falls back. No flowchart/
  checklist beats (flow/bullets/Arrow/FadeIn counts 0 in gate audit).
- [x] Decluttered slate stage, DejaVu Serif signposting, P(individual | rent)
  notation, synthetic/illustrative labels on screen and in narration
  (B07/B08/B09/B11); bottom caption zone clear in qa_frames incl. beat ends.
- [x] Values only from verify/compute.py -> values.json (loans cells/margins,
  90.6/41.1/35.0, joint shares 9.4/19.8/13.5, screening 90/100 vs 90/180,
  rates 2.43/3.75 pooled 2.83 vs simple average 3.09, change +3pp/+25%/-20%);
  EXTENSION visuals flagged in crosswalk, no new numbers/claims. Loans table
  IMS2 CC BY-SA 3.0 credit in description/ASSETS; association-not-cause kept.
- [x] No gated answers: B12 housing-share gap posed unanswered, not computed
  in verify/compute.py or shown; exercise/self-study answers never used.
- [x] Preview defects found and fixed: filled rings obscuring cell/equations/
  % token (stroke-only rings), B02/B09 label overlaps, B11 pill overlap,
  narration overflow truncating five beats (beats retimed to TTS), B08
  anti-teleprompter linter hit (reworded + TTS regenerated), 3.11s gap
  (retiming), B10 pooled/simple-average label overlap (staggered),
  B12 base-pill overlap, B05 ring/equals overlap.
- S3 remaining: B05 conditioning ring left edge grazes the "i" of
  "individual" (readable, meaning carried by narration); caption timing is
  beat-proportional, not word-timed.
- NOT checked: human full watch-through with audio, phone playback, screen
  reader, TTS licence for public release. Status: producer-complete, awaiting
  independent QA; no publication authorised.

## Independent QA — 2026-12-12 (separate reviewer, final.mp4 as delivered)

**Verdict: PASS** (no S1/S2; S3 notes below). No scenes/register/PROGRESS edited.

- Identity/hash: `render/final.mp4` SHA-256
  `0faa6d2d31f5ccd32b143c1fc010f67706f8825a964c1183f46861998bffde5b`
  matches manifest `output_sha256` and claimed `0faa6d2d` prefix.
  ffprobe: 260.233s (claimed 260.2), 1280x720 h264 30fps, AAC 48kHz mono,
  6,371,027 bytes. Deck 3.1 source-lock hashes re-verified against
  `fs_slides/topics/W03/T3_1/` (content.tex/main.pdf/main-selfstudy.pdf/
  metadata.json all match SOURCE_LOCK.json); no HOLD.
- Recompute (independent, from raw counts): 3496/3858=90.6%,
  3496/8505=41.1%, 3496/10000=35.0%; joint shares 950/4789=19.8%,
  362/3858=9.4%, 183/1353=13.5%; screening 90/100=90% vs 90/180=50%,
  prevalence 10%; rates 45/18500=2.43, 30/8000=3.75, pooled 75/26500=2.83
  vs simple average 3.09 per 1,000; change 12->15 = +3pp/+25%, back -20%.
  All match values.json, narration, screen and deck fs31 frames.
- One insight (denominator/rate-base) held throughout: conditioning
  direction, standardised shares, synthetic screening pool, synthetic
  district rates/pooling, illustrative pp-vs-relative are transfers of the
  same mechanism. Synthetic/illustrative labels on screen + narration
  (B07-B09, B11); "association, not a cause" (B06); prevalence caveat (B08);
  IMS2 CC BY-SA 3.0 credit in description/ASSETS; no website link anywhere.
- Crosswalk: all 98 deck `label=fs31-*` frames accounted for (used or
  OMITTED rows), no extras/missing — verified programmatically.
- Gated: B12 housing-share gap posed unanswered; candidate answers
  (6.3pp / ~46.7% / ~31.8%) absent from script/beats/scenes/values/
  description (caption "6.3" hits are timestamps only). Exercise/self-study
  answers not used.
- Captions: 47 cues, 4.00-255.15s within duration, max line 42 chars,
  caption word sequence exactly equals beats narration (500 words
  hyphen-split). Timing is beat-proportional, not word-timed (S3, known).
- Audio/gates: narration stem -17.29 LUFS, sound-design stem -34.19 LUFS
  (ffmpeg loudnorm) = ambient 16.9 LU below narration, as claimed; final
  mix -18.32 LUFS, true peak -1.27 dBTP. Final-mix silence only at head/tail
  (ambient carries pauses). Narration silencedetect (-45dB): longest gap
  outside predict/title/credits ~1.37s (producer 1.4s at 141.6-142.99 under
  their threshold), well under 2.5s gate; 2.7s predict-end pause intentional.
  WPM 143 by producer silence method, ~134 at -45dB threshold — both inside
  130-145. Anti-teleprompter 4-gram check (narration vs stripped deck tex):
  0 hits, as claimed. Scene static heuristics: flow/bullets/Arrow/FadeIn/
  Transform calls 0.
- Frames: independently extracted beat-end frames from final.mp4
  (t=2..259s) and inspected — title/credits logo plates clean and
  undistorted, bottom caption zone clear, all values/labels legible, no
  clipping or collisions affecting meaning. S3 only: B05 conditioning ring
  grazes "i" of "individual" (producer-noted); B01/B12 "?" token slightly
  overlaps pill edge; B09 "45" token sits on bar label line. All readable.
- S3 documentation: producer QA "word count 490" (whitespace split) vs gate
  audit 500 (hyphen split) — both defensible, inconsistent; QA "speech
  236s" does not reconcile with gate silence 50.5s (implies ~210s speech)
  nor -45dB estimate (~223s) — stale line, gate conclusion unaffected.
  Supplied `render/qa_frames/*_end.png` mostly predate final render
  (09:19-10:30 vs final 12:43, except B05_end) — stale evidence; verdict
  rests on frames extracted directly from final.mp4 instead.
- NOT checked: human full watch-through with audio, phone playback,
  screen reader, TTS licence/public-release decision (pending Kan).
