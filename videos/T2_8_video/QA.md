# QA — T2_8_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 283.8s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 2.8
- [x] captions cover narration, end<=duration: 46 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 261s / 284s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 488
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.43s at (192.94, 194.37); silence 18.6% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 62, 'rate_func_easing': 113}
- [x] GATE narration wpm (speech) 130-145: 130

## Manual review
Producer manual review (2026-12-12): preview contact sheet inspected, defects fixed, final re-rendered and inspected at 70% (render/contact_sheet.png) and 95% (render/contact_sheet_95.png) of every beat B00-B13.
- Archive: pre-v5 render moved to T2_8_video_rejected_v1; fresh v5 workflow build (B00 title 4s logo plate y=-1.15, B13 credits 5s logo y=+1.35, markers SOUND_DESIGN/LOGO_OVERLAY/NO_LOGO_OUTRO, fresh TTS, no stale segments).
- Fixed after preview: TIME_SCALES retimed per beat actuals (final silent 285.7s vs planned 283.8s; beat actuals within 0.8s except B10 +1.1s); B04 synthetic pill clipped at right edge (shortened/moved); B07 equations overlapped/clipped (resized), solid stamp covered -99 label (replaced with pill), mean label now changes 45.45 -> 40.63 as marker drags; B08 complete-case tiles overlapped caption text (moved); B09 bottom pills overlapped year labels (bars raised); B02 card label overflow reduced.
- Pipeline: no standalone.cls on this VM, so equations are serif text (no MathTex); DejaVu Serif signposting, mono only inside simulated generic chat.
- Verified on final frames: title/credits logo plates clean, generic chat labelled simulated, illustrative/synthetic/invented labels on hook, satisfaction mean, scenario and variant; verbatim diagnostics (60x6, blank 3 + unknown 1, -99 x2, valid 56/58/54) before summaries (6.91/7.0/0.83, 45.45/45.5/20.18); satisfaction bars 4/8/15/16/17 median category 4; missingness maps; -99 drag 45.45 -> 40.63 (4.81, 10.6%), median 45.5 -> 45.0; rubric 5/10 before any mean, 54 complete cases; year bars 29/18/6/7, 47 junior; scoped claim kept, university claim crossed, no margin-of-error rescue; -77 variant posed unanswered (answer values absent, grep clean); no website link, no jamovi (grep clean).
- Gates (render/gate_audit.json): duration 283.8s (180-300), linter 0, longest gap 1.43s (<=2.5), wpm 130 (130-145, at lower bound), narration -17.12 LUFS, sound stem 17.1 LU below (16-20), no flow/bullets/arrows.
- Remaining minor (S3): B08 complete-case line reaches right edge (readable); B11 synthetic tag still fading in at 95% frame; B02 missing-codes label touches card edges. Independent QA + human watch-through still pending; not published. Register/PROGRESS not edited by producer.


## Independent QA (2026-12-12, not producer) — PASS (S3 only)
- Hash/ffprobe: render/final.mp4 sha256 24a5b50eeead400cfa88b67e28e920cc1f71ea3e859698bf3385a9f51f6c0316 matches manifest/claim; 283.8s, 1280x720, 30fps h264 + 48kHz mono AAC, 7,990,733 bytes. All 11 SOURCE_LOCK deck hashes re-verified against deck 2.8 on disk; values.json sha matches manifest. verify/compute.py not re-run (it rewrites values.json); values recomputed independently instead.
- Gates re-run (tools_gate_audit.py): output byte-identical to render/gate_audit.json — duration 283.8 (180-300), linter 0, longest gap 1.43s at 192.94-194.37 (<=2.5, outside predict/title/credits), wpm 130 (130-145, at lower bound; gate tokenisation counts 501 words vs 488 whitespace words, so margin is tokenisation-sensitive), narration -17.12 LUFS, sound stem -34.2 LUFS = 17.1 LU below (16-20), flow/bullets/Arrow/FadeIn/Transform all 0, animate 62, easing 113, no long on-screen strings. Silence 52.8s/18.6% informational.
- Recompute from synthetic CSV (60x6): sleep missing blank3+unknown1, valid56, mean6.91/median7.0/sd0.83/min5.2/max9.0; commute -99x2, valid58, sum2636, mean45.45/median45.5/sd20.18/min5/max91, wrong mean40.63/median45.0, drag4.81/10.6%; complete cases54; satisfaction 4/8/15/16/17, median category4, 12 chose1-2, illustrative code mean3.57; year 29/18/6/7, Years1-2 47 (78.3%); faculty 13/13/10/7/6/11; rubric grouped 3/2/2/1/2=10, 5 before any mean, 2 process. All match values.json, script, beats and on-screen numbers. Missing-id positions in B06 maps match CSV ids.
- Deck/crosswalk: 90 deck frames; crosswalk 93 rows (44 consistent, 22 partially covered/omitted, 24 omitted gated/exercise/appendix, 3 EXTENSION); first 90 rows match deck frame order/titles. S3: F28 crosswalk label fs28-24-figure is invented — that deck figure frame is unlabelled. Weak prompt on screen is deck-verbatim; improved prompt is a faithful chunked paraphrase, not verbatim (brief/crosswalk do not claim verbatim for it).
- Workflow diagnostics (archetype C): simulated generic chat labelled in B01/B03/B04, no proprietary UI/logo, no Copilot branding on screen; B04 streams verbatim diagnostics (60x6, blank3+unknown1, -99x2, valid56/58/54) and rings them before summaries (6.91/7.0/0.83; 45.45/45.5/20.18) appear — counts-before-summaries order confirmed in frames and scene sequence. Illustrative (B01 reply, B05 bare mean), synthetic (B03/B04/B10/B11) and invented-scenario (B09) labels present; scoped claim kept, CUHK-wide claim crossed, margin-of-error crossed in B10.
- Gated: exercise/answer/appendix frames F68-F90 omitted; distinctive gated-answer tokens absent from script/beats/captions/scene/values/description; -77 variant (B11) posed unanswered only, answer not computed in values.json; no jamovi, no website link (grep clean).
- Captions/audio: 46 cues, 4.000-278.750s (<=283.8), max line 42 chars, caption text exactly equals beats narration (488 whitespace words). Per-beat TTS mp3s each ~1.0-1.2s shorter than planned beat (pad). Narration/sound/mixed stems all 283.8s 48kHz mono; final mean -18.9dB, max -1.1dB, no clipping. TTS voice/licence and release remain Kan decisions per audio/SOURCE.md.
- 4-gram: narration vs deck content.tex = 0 hits (independent tokenisation agrees with gate linter). On-screen strings do contain deck 4-grams, all intentional verbatim artefacts (weak prompt, diagnostic/summary lines, scoped claim, section title) — not teleprompter narration.
- Frames: independently extracted 70%+95% of B00-B13 from final.mp4 and inspected; title/credits logo plates clean, B07 mean label 45.45->40.63 as marker drags, median 45.5->45.0, bars/maps/counts correct.
- S1: none. S2: none.
- S3: (1) thumbnail.png bottom pills (drag/median) occluded by logo banner — fix thumbnail before release, no video re-render needed; (2) B08 complete-case line reaches right edge (readable, no margin); B08 12 tiles and B09 24 dots are unlabelled schematic scales (5 respondents/tile; 19/24 junior dots), counts in text are correct; (3) B09 invented-scenario pill overlaps undercoverage pill; B02 missing-codes label touches card edges; (4) B03 scrolling prompt ghost-overlaps chat header transiently at ~70%; B11 synthetic-posed tag still faint at 95%; (5) wpm exactly at 130 lower bound under gate tokenisation; crosswalk F28 invented label (above).
- Verdict: PASS for the video as rendered; thumbnail repair advised before release. Register/PROGRESS/scenes not edited by independent QA; not published.
