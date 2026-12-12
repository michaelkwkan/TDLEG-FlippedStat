# Kan Production Audit & Redo Directive — 2026-12-11 22:18 HKT (S1/S2, release blocked)

[Saved by production coordinator from parent-agent transmission of Kan's directive; parent may also save Kan's original verbatim text — do not overwrite that version.]

The audited "Video-1" matches T1_2_video (Topic 1.2 What statistics is; Topic 1.1 is EXEMPT and has no video) — timestamps/script confirm: sleep groups 6-8 vs 3-11, 12 sleep values, centre→spread→count boxes, n=120 survey, mu/x-bar 6.75, {2,4,6,8} samples, 18 quiz scores ending. Verdict REJECTED QA_FAILED, complete rebuild required. Defects: crammed 6 concepts vs one insight; static-slide beats (box-arrow flowcharts, text checklists); narration reciting on-screen/slide text; M1 accumulation as pop-ins not kinetic particle motion; insufficient breathing silence.

IMMEDIATE ACTIONS, in order:
1. PAUSE batch_2 production now. Preserve all work/files; do not delete renders. No new videos until pipeline correction is proven on the redo exemplar. Record pause + directive in PROGRESS.md/DECISIONS.md.
2. Mark T1_2_video QA_FAILED / SCRIPTED_REDO in VIDEO_REGISTER.csv and PROGRESS.md. Mark all other 12 QA_PASSED videos RELEASE_BLOCKED_PENDING_REAUDIT — do not claim they pass the new gates until re-audited. Nothing published anyway.
3. Save Kan's directive verbatim to reports/REDO_DIRECTIVE_2026-12-11.md (check first, don't overwrite).
4. REDO T1_2 as exemplar, Path 2 "Why the Sample Mean Misses" (Archetype B, M1/M5): single insight — unbiased estimator E[x-bar]=mu yet individual sample means usually miss mu due to sampling variability. Cut sleep comparison, reporting-rule boxes, n=120 survey, 18-score quiz. Start with toy population {2,4,6,8}, kinetic sampling: tokens extracted from population positions, move/collide at midpoint with easing, fuse into x-bar token, drop/stack into histogram bins one by one. Values only from verify/compute.py → values.json. Brief per Appendix B with candidate scores; beats.csv; crosswalk marking omitted frames "not covered (video focus)".
5. New hard gates for redo AND all future/re-audited videos, self-certified in QA.md with evidence (scripts/outputs, not assertions):
   - Exactly ONE central insight.
   - Duration 3:00-5:00 for this redo.
   - Silence ≥15% of runtime measured on final audio track (ffmpeg silencedetect or equivalent), narration 130-145 wpm during motion, 0.8-1.5s pauses at motion/collision/drop moments.
   - Anti-teleprompter linter: zero narration instances with ≥4 consecutive words matching deck slide text (implement linter script against content.tex, run it, report; necessary technical terms are single/short phrases — paraphrase around them).
   - Static ban: zero box-and-arrow flowcharts / text checklists as beats; every beat passes one-line test (would fail as static slide).
   - Motion integrity: accumulations use physical particle translation with easing; no pop-in histogram bars/dot fades as the main reveal.
   - On-screen text ≤~12 words, narration interprets consequence, never reads titles/bullets.
   - Closing: one-sentence takeaway + exact website subtopic URL for Topic 1.2 (find real URL, verify, do not invent).
   - Low-res preview first (480p) for timing, frame-check contact sheet, then final 720p (Kan approved low-res; directive's 1080p mention superseded by 19:01 low-res decision — note in DECISIONS).
6. After redo exemplar passes all gates + independent QA, RE-AUDIT the other 12 videos against same gates and produce reports/REAUDIT_2026-12-11.md classifying each PASS / REBUILD with defect evidence. Do not start rebuilding others or resume batch_2 until exemplar + reaudit report done — report back for Kan review.
7. Update fs_manim/build pipeline so gates automated where possible (silence measure, script linter, duration) in build_video.py QA step.
