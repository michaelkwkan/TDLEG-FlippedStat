# QA — T1_9_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 271.2s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 1.9
- [x] captions cover narration, end<=duration: 43 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 250s / 271s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 486
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.35s at (208.27, 209.62); silence 20.4% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 45, 'rate_func_easing': 105}
- [x] GATE narration wpm (speech) 130-145: 135

## Manual review
Producer manual review (resume, 2026-12-12): inspected preview contact sheet/qa_frames, fixed defects, re-rendered final, inspected final contact sheet (render/contact_sheet.png, 14 beat frames at 70%).
- Fixed: narration MP3s overflowed beats (would truncate; true wpm ~126) — deleted stale MP3s, TTS speed 83-87, beats retimed to measured TTS + ~1s pause (271.2s total, 135 wpm).
- Fixed: B03/B04 stacked chat bubbles overlapped — scrolling window, max 3 bubbles visible; tighter bubble line spacing.
- Fixed: C.R.O.S.S. rail name labels collided with circles — letters only + current-step name left of highlighted circle; B08 rail highlight now moves O -> S (principles) mid-beat.
- Fixed: magnifier/seal rendered as solid discs (set_opacity filled them) — slate-filled hollow icons with drawn tick; pill text overflow (pills auto-widen, clinic tag shortened); B06 blank tiles hidden/overlapping — narrower tiles, blanks move to clear slots; B09/B11 elements lifted out of caption zone.
- Fixed: frozen tails (B05/B07/B09/B10/B11 animation far shorter than narration) — added motion (ring pulses, hops, typed claim, row hops, blank hops) and per-beat TIME_SCALES; final beat actuals within 0.2-1.2s of beat durations (log render/build_final_resume3.log; silent 272.2s vs planned 271.2s, build time-stretches to planned).
- Pipeline: no latex binary on this VM — seeded render/media_final/Tex SVGs from preview cache (MathTex strings unchanged); single module dir under media_final/videos (no stale silent render; silent duration verified 271.07s pre-build); serif is DejaVu Serif (Latin Modern absent, was Pango fallback).
- Verified on final frames: title + credits logo plates present, generic chat labelled "simulated", illustrative/synthetic labels on hook and clinic claim, verbatim diagnostics (20/3/2/18, sum 1083, mean 60.17, median 61, below-60 8/18, WRONG 54.15), no website link anywhere (grep clean), clinic variant posed unanswered (no solution computed/shown), decluttered serif signposting throughout.
- Remaining minor: B07 fingerprint ring slightly touches the "blanks silently became zeroes" label; B04/B10 70% frames catch late elements still entering (by design). Independent QA + human watch-through still pending; not published.


## Independent QA (2026-12-12, not producer) — FAIL (fixable S2 visual collisions; content/gates pass)

Method: ffprobe + sha256 of render/final.mp4; own frame extraction at 70% and 95% of every beat B00-B13 plus B03/B08 early frames; recomputation from deck W01/T1_9 data/w01_quiz_synthetic.csv vs values.json and deck outputs/expected values; SOURCE_LOCK hash re-check; caption parse; ffmpeg loudnorm on narration/sound/mixed/final; narration RMS gap scan; 4-gram narration vs deck content.tex (LaTeX-stripped); crosswalk vs deck frame titles; grep for links/clinic solution.

Verified pass:
- Media: 271.233s, 1280x720, 30fps h264 + AAC 48kHz mono, sha256 51c97708c6dcd386fde6242de695ec28de31af29883cf598707ac6efe3b777d4 (matches claim/manifest).
- Numbers recomputed independently: 20 rows, 3 cols, 2 missing scores (ids 7, 14), 0 missing hours, n=18, sum 1083, mean 60.1667 -> 60.17, median 61, sd(n-1) 10.4614, below 60 = 8/18, at-or-above = 10, blanks-as-zero 1083/20 = 54.15. values.json scores list identical to CSV recorded scores; deck R/Python outputs and expected-values file agree. All 11 SOURCE_LOCK hashes match current deck files.
- Insight/structure: prompt contract (5 clauses, B03) + concrete request (B04) -> streamed diagnostics (B05) -> C.R.O.S.S. Count/Recompute/Other-tools/Principles/Sources-scope (B06-B09) catches blanks-as-zero, invented 60 pass mark (H5/clause 4) and "most" over-reach (8 below vs 10 at-or-above); log (B10); clinic variant posed unanswered (B11); takeaway (B12). Simulated generic chat labelled "generic chat · simulated" on B01/B03/B04/B05; illustrative/synthetic labels on B01 claim and B11 clinic; no proprietary chat UI.
- Clinic leakage: none. values.json/script/beats/scenes/captions contain only claim inputs (12 patients, 2 blank, claimed 109.17, threshold 120); solution values (131 / 1310 / 21.83) absent everywhere checked; crosswalk marks solution frames F28-F31 not covered.
- Crosswalk: 97 deck-frame rows + 2 EXT rows; all 97 titles match content.tex frame titles in order (0 mismatches); EXT rows (simulated chat visualisation; clinic posed unanswered) justified, deck-faithful, no new claim. Gated/answer frames omitted by design.
- Captions: 43 cues, monotonic, 4.000-266.150s (within 271.23s), max line 42 chars, caption words identical to beats narration (486 = 486).
- Audio/gates: narration -17.35 LUFS, sound stem -34.20 LUFS (16.85 LU below, claim 16.9), final -18.37 LUFS, true peak -1.45 dBTP; longest narration gap outside predict/title/credits ~1.3s by independent RMS scan (gate_audit 1.35s at 208.27-209.62); 486 words, gate wpm 135 in 130-145 band; final-mix silencedetect (-45dB) shows ambient carries pauses (only head/tail silence). Anti-teleprompter: 0 shared 4-grams narration vs deck content.tex (independent recount; gate_audit also 0).
- Frames: chat text readable at 720p (mono bubbles, max 3 visible, scrolling window works B03); serif signposting throughout (DejaVu Serif; mono only inside chat), C.R.O.S.S. rail letters + current-step name clear, decluttered layouts, title (B00) and credits (B13) logo plates clean and legible, no website link anywhere on frames or in script/beats/description/captions/scenes (grep clean, no jamovi).

Findings:
- S1: none. No wrong numbers, no gated-answer or clinic-solution leakage, no link, labels present.
- S2 (must fix before exemplar sign-off): B07 denominator labels collide with the fractions — "recorded scores only" strikes through the denominator 18 and "blanks silently became zeroes" strikes through the denominator 20 (text-on-text at both 70% and 95% frames; producer note mentioned only the fingerprint ring touching the label). The fingerprint ring also crosses the "54.15" digits and the label below. Fix: move labels clear of denominators, shrink/reposition ring.
- S2: B05 "keep this fingerprint" pill is clipped at the right frame edge (95% frame; pill extends past 1280px). Fix: shift pill left / widen safe margin. (B03 pill "4 · nothing invented" and B11 "synthetic · illustrative" pill sit within ~5px of the right edge — same margin issue, S3 there as not clipped.)
- S3: B06/B11 "blank" label is wider than its tile and spills over both tile borders (readable, but untidy; repeated 4x). B05 chat bubbles overlap each other's borders (diagnostics outline over results bubble; WRONG bubble over results bubble bottom) though all text stays clear. B03 green check circle overlaps the "5 · human checks" pill. B09 magnifier ring transiently sits over "of 60" in the crossed-out claim (70% frame). B08 dot plot: dots overlap each other in the 53-70 cluster and the 60 dot sits on the dashed line — counts (8 pink / 10 green) still verifiable and labelled. B10 REJECTED stamp overlaps log-box border (intentional stamp look, no text covered).

Verdict: FAIL as workflow exemplar until the two S2 collisions (B07 labels/ring, B05 clipped pill) are fixed and re-rendered; everything else — content, numbers, gates, captions, audio, crosswalk, labels, no-link, clinic-unanswered — passes independent verification. S3 items are polish, fix opportunistically in the same re-render. Human watch-through and TTS public-release licence confirmation still pending (per audio/SOURCE.md); not published.

## S2 fix (2026-12-12, producer) — awaiting independent re-QA; verdict above unchanged
- Scope: placement/size only in scenes/t1_9_video.py; no narration, content, timing or TTS change (existing beat MP3s reused by build).
- B07 S2 fixed: fractions scale 1.5 -> 1.35 and restacked (good y=1.82, "recorded scores only" y=0.82, bad y=-0.28, "blanks silently became zeroes" y=-1.28, pill y=-2.15) so both labels clear denominators 18/20; fingerprint circle (r=0.8 at x=-0.35) replaced by ellipse 1.85x1.0 centred on 54.15 at (-1.4,-0.28), pulse 1.14 -> 1.06, so it encloses the digits without crossing them or either label.
- B05 S2 fixed: "keep this fingerprint" pill size 22 -> 21, centre x=5.15 -> 4.95 (right edge ~6.88, inside frame); "diagnostics first" pill aligned likewise.
- S3 opportunistic: B03 clause pills size 21 -> 20, centre x=5.15 -> 5.0 (widest right edge ~6.81); B11 "synthetic · illustrative" pill width 4.4 -> 4.05 (right edge ~6.88); B06/B11 "blank" tile labels size 24/22 -> 19 so text fits inside tiles.
- Re-rendered: `.venv/bin/python build_video.py T1_9_video --quality final` from ~/workspace/flippedstat/videos (log render/build_final_s2fix.log), exit 0. New render/final.mp4 sha256 098452f97be49840323c825bd30a0624c1fe6e75df1c04595ae476c0ac3add03 (manifest output_sha256 matches; supersedes 51c97708... above), 271.2s, 1280x720, 30fps h264 + AAC 48kHz mono.
- Gates (render/gate_audit.json, unchanged audio): all pass — duration_180_300, no_unnatural_gap_le2s (longest gap 1.35s), linter_zero (0 hits), no_flow_bullets (flow/bullets/arrow/fadein/transform 0, animate_move 45, easing 105), wpm 135, narration -17.35 LUFS, sound stem 16.9 LU below.
- Visual evidence: render/qa_frames/B05.png + B07.png (70%) and own 95% extractions (B05 at 117.0s, B07 at 156.39s) inspected — B07 labels clear of 18/20, ellipse clear of 54.15 and labels at both frames; B05 pill fully inside right edge at 95% (not yet entered at 70%, by design). B03/B06/B11 qa_frames inspected for S3 margins/blank labels. render/contact_sheet.png regenerated from the 14 new qa_frames (5x3, 2130x720).
- Status: producer fix complete; independent re-QA of the new sha still required before exemplar sign-off. Human watch-through and TTS public-release licence confirmation still pending; not published.

## Independent re-QA (2026-12-12, targeted S2-fix check, not producer) — PASS

Method: sha256 + ffprobe of render/final.mp4; render/gate_audit.json + render/manifest.json re-read; own ffmpeg frame extractions from final.mp4 (not producer qa_frames) at B05 70% (110.5s) / 95% (117.0s), B07 70% (150.84s) / 95% (156.39s), plus spot frames B03/B06/B11 at 70% and 95%, title B00 at 70% (2.8s), credits B13 at 70% (269.7s). Prior FAIL and producer S2-fix sections above preserved unchanged; this verdict supersedes the FAIL for the new sha only.

Verified:
- Media/hash: render/final.mp4 sha256 098452f97be49840323c825bd30a0624c1fe6e75df1c04595ae476c0ac3add03, matching the claimed 098452f9… and manifest output_sha256; ffprobe 271.200s, 1280x720, 30fps h264 + AAC 48kHz mono.
- Gates (render/gate_audit.json): all true — duration_180_300 (271.2s), no_unnatural_gap_le2s (longest gap 1.35s at 208.27-209.62), linter_zero (0 hits), no_flow_bullets (flow/bullets/arrow/fadein/transform 0, animate_move 45, rate_func_easing 105); wpm_speech 135 (130-145 band), narration -17.35 LUFS, sound stem 16.9 LU below narration.
- B07 S2 fixed at both 70% and 95%: "recorded scores only" sits clear below denominator 18 and "blanks silently became zeroes" clear below denominator 20 (no text-on-text); the fingerprint ellipse encloses 54.15 without crossing the digits or either label; at 95% the "two zeroes smuggled in" pill and H1 stamp are clear of all text and each other.
- B05 S2 fixed: at 70% "diagnostics first" pill fully inside the right edge ("keep this fingerprint" not yet entered, by design); at 95% "keep this fingerprint" pill fully inside the frame with a visible right margin — no clipping. Chat text (20/3/2/18, sum 1083, mean 60.17, median 61, below-60 8/18, WRONG 54.15) readable and unobscured; bubble borders still overlap each other as in the prior S3 note, no text covered.
- Spot checks, no new collisions: B03 clause pills (incl. "4 · nothing invented", "5 · human checks") now inside the right edge at 70%/95% (pre-existing S3 green check circle still overlaps the "5 · human checks" pill border, text readable — not a regression); B06/B11 "blank" labels now fit inside their tiles at 70%/95%; B11 "synthetic · illustrative" pill inside the right edge, clinic claim unanswered, no solution shown; title (B00) and credits (B13) logo plates clean and legible, no website link.

Verdict: PASS. Both prior S2 defects (B07 labels/ring, B05 clipped pill) are fixed in sha 098452f9…, gates pass, and no new collisions were found in the targeted/spot frames. Remaining items are the pre-existing S3 polish notes above plus human watch-through and TTS public-release licence confirmation; not published.
