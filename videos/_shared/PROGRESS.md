# FlippedStat Video Production — PROGRESS

Last updated: 2026-12-11 18:49 HKT
Manual: Video Production Manual v2.2 (MANUAL_v2.2.md in this folder)
Production root: ~/workspace/flippedstat/videos/

## Kan approval recorded (2026-12-11 18:49 HKT)
Kan explicitly approved: (1) Manim Community pinned in workspace-only venv; (2) pilot trio 7.3 CLT, 7.6 CI coverage, 5.10 Audit lab two conditionals; (3) English TTS preview/timing narration only, not for public release; (4) no music / no faces, sample-video teaching format (Visually Explained die video as format model only); (5) after pilots, continue into curriculum batches autonomously per Manual §1C without pausing for review.
Boundaries still standing: no public publication/release, no altering approved slide statistical content, no uncleared third-party assets/music, Topic 1.4 HOLD produces nothing, no gated-answer leakage, TTS preview-only until Kan decides voice.

## Toolchain
- Python 3.12.3; ffmpeg 8.1.2; Manim Community 0.19.0 installed 2026-12-11 into .venv (workspace only, no system packages); pinned in requirements.txt (pip freeze).
- Fonts: DejaVu Sans / Liberation Sans / Noto Sans CJK present on system.
- TTS: /opt/hatch/bin/tts (Muse spoken-audio), English, preview/timing only; per-video audio/SOURCE.md.

## Register
- Decks counted from filesystem: 211 (W01-W14, E1-E5, C2-C4). manifest/topics.csv is older (stops at E4) and was not trusted for the count.
- Statuses at setup: PLANNED 207 / BRIEFED (pilots) 3 / HOLD 1 (Topic 1.4).
- Batches: pilot first, then curriculum order in batches of 12 (batch_1...), HOLD skipped.

## In progress now
Phase P pilot: T7_3_clt, T7_6_coverage, T5_10_two_conditionals.
Next micro-step: source locks, briefs/scripts/beats/crosswalks, verify/compute.py, fs_manim library, preview renders, TTS, captions, QA.

## Blocked
- Public release: blocked by design until Kan voice/release decision (videos queue as QA_PASSED_PENDING_RELEASE).
- Topic 1.4: HOLD.

## Open questions for Kan
Collected in reports/pilot_report.md (numbered, one-line answerable). Production does not stop for them (§1C).

## Resume instructions
Read MANUAL_v2.2.md §1/1A/1C, this file, VIDEO_REGISTER.csv; pick next unblocked deck in curriculum order; source-lock before scripting; never publish; update register+this file after every status change.

## Update 2026-12-11 ~19:28 HKT — pilots complete
- Kan decisions 19:01 recorded in DECISIONS.md: 720p final delivery, EXEMPT status (27 decks, reasons in register), TTS intended final voice (release still pending), branding logo extracted/applied (outro+thumbnail).
- Pilots T7_3_clt (228.9s), T7_6_coverage (239.2s), T5_10_two_conditionals (237.8s): QA_PASSED_PENDING_RELEASE. Finals in videos/<id>/render/final.mp4; hashes + QA evidence in reports/pilot_report.md.
- Register: 211 = 3 QA_PASSED_PENDING_RELEASE / 180 PLANNED / 27 EXEMPT / 1 HOLD (1.4).
- Independent QA: no S1; S2 fixes applied/re-rendered. Open: deck approval status (RICH-DRAFT), TTS licence for public release, Copilot audit, human watch-through.
- Next micro-step (autonomous continuation): batch_1 in curriculum order from VIDEO_REGISTER.csv (skip EXEMPT/HOLD), same pipeline: source-lock -> brief/script/beats/crosswalk -> verify -> scenes (fs_manim) -> preview frame-check -> final 720p -> QA -> register/PROGRESS update. Build: .venv/bin/python build_video.py <video_id> --quality final (add scene mapping in SCENES dict for new videos).

## Update 2026-12-11 ~19:30 HKT — batch_1 started
- Batch_1 (10 decks, curriculum order, EXEMPT/HOLD skipped): 1.2, 1.3, 1.5, 1.6, 1.7, 1.9, 2.1, 2.2, 2.3, 2.4. Five parallel producers (2 decks each), identical pilot pipeline, independent QA review to follow before QA_PASSED_PENDING_RELEASE.
- build_video.py now auto-discovers the single scenes/*.py per video (pilots unchanged); fs_manim gained bullets/flow/bars helpers.
- Next: collect producer reports -> independent QA (S1/S2 fix + re-render) -> register/PROGRESS update -> reports/batch_1.md -> batch_2 if context allows.

## Update 2026-12-11 20:12 HKT — Kan pilot review: "All ok"
Pilots accepted as-is; TTS voice avocado_v2:MAI_03 = series voice; 720p ~4-4.7MB accepted; EXEMPT list accepted (no exceptions); logo outro/thumbnail accepted; RICH-DRAFT status does not block production. NOT a public-release instruction — release route/sign-off pending Kan; queue QA_PASSED_PENDING_RELEASE, continue batches autonomously (batch_1 in production).

## Update 2026-12-11 ~20:55 HKT — batch_1 complete
- 10/10 batch_1 videos QA_PASSED_PENDING_RELEASE (1.2,1.3,1.5,1.6,1.7,1.9,2.1,2.2,2.3,2.4); independent QA: no S1, S2 fixes applied + re-rendered (see reports/batch_1.md).
- Register: 211 = 13 QA_PASSED_PENDING_RELEASE / 170 PLANNED / 27 EXEMPT / 1 HOLD (1.4).
- Next micro-step: batch_2 = 2.5, 2.6, 2.7 (awareness-only, Ordinance prevails), 2.8, 3.1-3.8, same pipeline. Build auto-discovers scenes/*.py; TTS voice avocado_v2:MAI_03; final 720p.
- Batch_2 started 2026-12-11 ~20:56 HKT: 12 decks (2.5,2.6,2.7,2.8,3.1-3.8), six parallel producers, independent QA to follow. Resume: collect reports -> QA fix/re-render -> register -> reports/batch_2.md -> batch_3.

## Update 2026-12-11 22:18 HKT — PAUSED: Kan audit directive, T1_2 REJECTED
- Batch_2 production PAUSED immediately; running producers stopped; all files/renders preserved (batch_2 finals exist for 2.5,2.6,2.7,2.8,3.5,3.6; partial work for 3.1-3.4,3.7,3.8). No new videos until redo exemplar proves corrected pipeline.
- T1_2_video: QA_FAILED_SCRIPTED_REDO. Rejected v1 archived videos/T1_2_video_rejected_v1/. Redo Path 2 "Why the Sample Mean Misses", Archetype B M1/M5, toy population {2,4,6,8}, kinetic token sampling/fusion/histogram stacking.
- Other 12 formerly QA_PASSED: RELEASE_BLOCKED_PENDING_REAUDIT. Batch_2: PAUSED_PENDING_REAUDIT.
- Register counts after marking: see VIDEO_REGISTER.csv (QA_FAILED_SCRIPTED_REDO 1 / RELEASE_BLOCKED_PENDING_REAUDIT 12 / PAUSED_PENDING_REAUDIT 12 / PLANNED 158 / EXEMPT 27 / HOLD 1 = 211).
- Next: gates automated in build (linter+silence), redo exemplar + independent QA, reaudit other 12 -> reports/REAUDIT_2026-12-11.md, report to Kan. Do NOT resume batch_2/rebuild others before Kan review.

## Update 2026-12-11 ~22:45 HKT — redo exemplar PASS, reaudit complete, awaiting Kan
- T1_2 redo exemplar: independent QA PASS (249.0s, silence 29.6% measured, linter 0, wpm 142, no static beats, kinetic tokens). Status EXEMPLAR_QA_PASSED_PENDING_KAN_REVIEW.
- Reaudit other 12: 0 PASS / 5 REBUILD-LIGHT (T1_3,T2_1,T5_10,T7_3,T7_6) / 7 REBUILD-FULL (T1_5,T1_6,T1_7,T1_9,T2_2,T2_3,T2_4). reports/REAUDIT_2026-12-11.md.
- Register: EXEMPLAR_QA_PASSED_PENDING_KAN_REVIEW 1 / RELEASE_BLOCKED_PENDING_REAUDIT 12 / PAUSED_PENDING_REAUDIT 12 (batch_2) / PLANNED 158 / EXEMPT 27 / HOLD 1.
- STOPPED here per directive: no rebuilds, no batch_2 resume until Kan reviews exemplar + reaudit.

## Update 2026-12-11 22:43 HKT — Kan override: remove all unnatural silences
- Silence-budget rules superseded (Manual §8.2 + redo ≥15%/motion pauses). New gate: no non-speech gap >2.0s outside predict beat/outro; silence% informational. Other redo gates unchanged.
- T1_2 exemplar being rebuilt/retimed to narration (explicit wait_t pauses removed, beat durations tightened, B06 draws sped up, hook narration trimmed). Other 12 not rebuilt, batch_2 remains paused, pending Kan review of revised exemplar.
- Revised T1_2 exemplar built 2026-12-11 ~22:53 HKT: 208.8s 720p final, silence 16.9% informational, longest gap outside predict/outro 0.81s (gate ≤2.0s), wpm 141, linter 0. Status EXEMPLAR_REVISED_PENDING_KAN_REVIEW. Independent QA running; other 12 + batch_2 still paused.
- 2026-12-11 23:00 HKT: Kan extra comment — pilot elevated to Visually Explained tier (urn/claw, Monte Carlo rain, synthesized Foley/ambient, dark slate style, mystery-first hook, per-beat TTS rates) before delivery. Rebuilding T1_2 pilot; do not finalise previous revised exemplar as pilot.
- Pilot v3 built 2026-12-11 ~23:17 HKT: 232.9s 720p30 final (3:53), silence 16.9% informational, longest narration-stem gap 0.86s, wpm 145, linter 0, MC rain counts 170/166/315/161/188 (seed 276). Kenney CC0 download 403-blocked, synthesized Foley fallback; resource decisions in reports/RESOURCE_DECISIONS_2026-12-11.md. Independent QA running; other 12 + batch_2 paused.
- Pilot v3 final after independent-QA S2 layout fixes: 232.9s, 8.92MB, sha256 29c4c22ce3744c56a4684ba699aa9a4c8f47afc3f012500b436687f3bcda50ef, silence 17.1% informational, longest narration-stem gap 1.22s (tail), wpm 144, linter 0, -17.3 LUFS / -1.41 dBTP. Awaiting Kan review; other 12 + batch_2 paused.

## Update 2026-12-12 00:12-00:20 HKT — pilot v4 defect revision + series directives
- Kan: pilot v3 not yet approved; defect list (declutter, collisions, serif typography, conversational pacing + audible ambient, expanded variance, game hook, ending) with manual-override authority. Pilot v4 in production: title scene + credits scene, NO website link anywhere student-facing, natural reveal pauses (gap gate <=2.5s), ambient ducking.
- Series directives recorded in DECISIONS.md: workflow videos (AI chatbot/R/Python/Excel/Google Sheets) where decks support them; deck -> 0..n auxiliary videos each worth animating; quality over speed/quantity, not Expo-driven. Register audit/workflow standard after v4 report; other videos + batch_2 remain paused until Kan approves pilot standard.
- Pilot v4 rendered 2026-12-12: 268.0s (4:28), 1280x720, title+credits scenes, no website link, gates pass (gap 2.44s, 137 wpm, linter 0, ambient stem 16.9 LU below narration, final -18.3 LUFS / -1.44 dBTP). Register: PILOT_V4_PENDING_KAN_REVIEW. Independent QA running. Workflow register audit draft + standard draft in reports/ (183 decks: 159 concept-primary, 23 AI-chatbot workflow, 1 Excel; recommended first workflow exemplar 1.9, then 1.6). Nothing produced beyond pilot; batch_2/other videos remain paused.
- Pilot v5 rendered 2026-12-12 (Gemini rough edges + signposting + boundary/extension rules); independent QA running. Kan authorised autonomous production of ALL worth-animating videos after v5 QA pass (no publication). Sequence: workflow exemplar 1.9 -> rebuild 12 -> batch_2 -> auxiliaries.
- Pilot v5 independent QA PASS 2026-12-12. Final SHA 7d011e1b0c2f6b042925cda48d995db7dd7db4632b884581a2066f12e9b6394c. Next under Kan authorisation: workflow exemplar 1.9, then rebuild 12, batch_2, auxiliaries. No publication.

## Update 2026-12-12 ~03:04 HKT — autonomous production resumed (Kan authorisation)
- Pilot v5 QA PASS locked as standard. Coordinator resumed: workflow exemplar T1_9 in production + rebuild-light T1_3, T2_1, T7_3 in parallel. build_video.py logo overlay generalised to first/last beat.
- Sequence: 1.9 exemplar -> rebuild 12 (1.9 supersedes old) -> batch_2 (2.5-2.8, 3.1-3.8) -> curriculum auxiliaries deck->0..n. Independent QA per video before QA_PASSED_PENDING_RELEASE. No publication, no website link, 1.4 HOLD.
- Register at resume: PLANNED 158 / EXEMPT 27 / RELEASE_BLOCKED 12 / PAUSED 12 / PILOT_V5_QA_PASSED 1 / HOLD 1 = 211.
- 2026-12-12 ~03:34 HKT restart drain interrupted 4 producers mid-build; work preserved (new scenes/beats all 4; previews T1_9/T1_3 rendered). Resume producers re-dispatched to finish finals + gates; no QA pass claimed yet.
- T1_3 rebuild final rendered 273.6s, gates pass (producer), independent QA dispatched. Pipeline: build_video.py patched (newest/stem-matched silent render, Tex cache seeding; stale-cache + no-latex hazards found by producer, warned to other producers).
- T1_3 independent QA PASS (S3 only) 2026-12-12; register -> QA_PASSED_PENDING_RELEASE. T1_9/T2_1/T7_3 still in production.
- T2_1 rebuild final 270.4s gates pass (producer); independent QA dispatched. T1_3 QA_PASSED_PENDING_RELEASE. In production: T1_9, T7_3, T5_10, T7_6.
- T2_1 independent QA FAIL 1xS2 (B01/B02 label overlap), no S1; fix+rerender dispatched, targeted re-QA after.
- T1_9 workflow exemplar final 271.2s gates pass (producer); independent QA dispatched.
- T1_9 independent QA FAIL 2xS2 visual collisions (B07 labels, B05 pill clip), content/gates pass; fix+rerender dispatched.
- T2_1 S2 fix rerendered 270.4s sha98bd4ad5; targeted re-QA dispatched.
- T7_3 rebuild final 237.0s gates pass (producer; QA_PASSED claim not accepted until independent QA); independent QA dispatched.
- T2_1 targeted re-QA PASS; register -> QA_PASSED_PENDING_RELEASE (2 total with T1_3).
- T7_3 independent QA PASS-with-2xS2-cosmetic; fix dispatched before register QA_PASSED (S2-fix policy).
- T7_6 rebuild final 225.5s gates pass (producer); independent QA dispatched. MathTex seeder verify/seed_tex_cache.py in T7_6 (latex absent) - reuse pattern.
- T7_6 independent QA FAIL 3xS2 layout, content/gates exact; fix dispatched.
- T1_9 S2 fix rerendered sha098452f9; targeted re-QA dispatched.
- T1_9 workflow exemplar re-QA PASS; register QA_PASSED_PENDING_RELEASE (3 total). Workflow standard proven.
- T7_6 S2 fix rerendered sha5f03a7ed; targeted re-QA dispatched.
- T7_6 re-QA PASS; register QA_PASSED_PENDING_RELEASE (4 total).
- T7_3 S2 fix rerendered sha05cb2cf6; targeted re-QA dispatched.
- T7_3 re-QA PASS; register QA_PASSED_PENDING_RELEASE (5 total). Rebuild-light complete except T5_10 in production.
- Restart drain interrupted T5_10/T1_6/T1_5 producers; resume dispatched from preserved state.
- T5_10 resume final 257.8s gates pass (producer); independent QA dispatched.
- T5_10 independent QA PASS; register QA_PASSED_PENDING_RELEASE (6 total). Rebuild-light complete.
- T1_7 R/Python workflow final 279.3s gates pass (producer); independent QA dispatched.
- T1_7 independent QA PASS; register QA_PASSED_PENDING_RELEASE (7 total).
- T1_6 Excel workflow final 241.1s gates pass (producer); independent QA dispatched.
- T1_6 independent QA PASS; register QA_PASSED_PENDING_RELEASE (8 total).
- T1_5 final 240.9s gates pass (producer); independent QA dispatched.
- T1_5 independent QA PASS; register QA_PASSED_PENDING_RELEASE (9 total).
- T2_3 final 280.0s gates pass (producer); independent QA dispatched.
- T2_3 independent QA PASS; register QA_PASSED_PENDING_RELEASE (10 total).
- T2_4 final 230.0s gates pass (producer); independent QA dispatched.
- T2_4 independent QA PASS (S2 doc/label non-blocking noted); register QA_PASSED_PENDING_RELEASE (11 total).
- Restart drain interrupted T2_2 producer; resume dispatched.
- T2_5 final 261.7s gates pass (producer); independent QA dispatched.
- T2_5 independent QA PASS; register QA_PASSED_PENDING_RELEASE (12 total incl batch_2 first).
- T2_2 final 258.0s gates pass (producer); independent QA dispatched (last rebuild-12).
- T2_2 independent QA PASS; REBUILD-12 COMPLETE (all 12 QA_PASSED_PENDING_RELEASE + pilot v5). Register QA_PASSED 13 total incl T2_5 batch_2.
- T2_6 final 275.5s gates pass (producer); independent QA dispatched.
- T2_6 independent QA FAIL 2xS1 (B05 SE/MOE equation, B02 linter hit masked by gate-tool \% bug). Gate tool fixed (escaped percent), fleet linter re-audit: all 14 QA-passed/pilot 0 hits, only T2_6 1 hit. Fix dispatched.
- T2_7 final 247.5s gates pass (producer, awareness-only); independent QA dispatched.
- T2_7 independent QA PASS; register QA_PASSED_PENDING_RELEASE (14 total).
- GitHub backup started 2026-12-12: shared/manifest commit 0bee0e9e, T1_2 part00 2f43232b; remaining 15-video assets pushing per-file (413 limit), commits in reports/GITHUB_BACKUP_COMMITS.log.
- GitHub backup PAUSED per Kan method choice pending: connector UTF-8 only; b64-part pushes stopped mid-way (see reports/GITHUB_BACKUP_COMMITS.log). Staging+manifest ready in github_backup_stage/. Binary route pending SSH deploy key (VM public key to Kan) or Kan alternative. Text assets partially pushed.
- GitHub text backup complete 2026-12-12: videos/ in TDLEG-FlippedStat has all 15 QA-passed text asset sets + _shared + manifest; bulk commit ea7dd47d verified read-back. Binaries pending deploy key (partial b64 for T1_2-T2_3 already in repo).
- T2_6 S1 fix rerendered sha c8a56d62 linter0; targeted re-QA dispatched.
- T2_6 re-QA PASS; register QA_PASSED_PENDING_RELEASE (15 total); text backup pushed fc38f21a, binary in manifest pending deploy key.
- T2_8 final 283.8s gates pass (producer); independent QA dispatched.
- T2_8 independent QA PASS; register QA_PASSED_PENDING_RELEASE (16). Text backup push approval expired (not performed); staged ready /tmp/t28.bin, retry only on Kan approval.
- T3_2 final 251.5s gates pass (producer); independent QA dispatched.
- T3_2 independent QA FAIL S2 B09 overlap/wrong signpost n; fix dispatched.
- T3_2 S2 fix rerendered sha e4476455; targeted re-QA dispatched.
- T3_2 re-QA PASS; register QA_PASSED_PENDING_RELEASE (17). Text backup T2_8+T3_2 staged pending Kan approval (prior card expired).
- T3_1 final 260.2s gates pass (producer); independent QA dispatched.
- T3_1 independent QA PASS; register QA_PASSED_PENDING_RELEASE (18). Text backup pending approval staged.
- T3_4 final 271.5s gates pass (producer; deck3.4 Position/boxplot, 3.5 is spread); independent QA dispatched.
- T3_4 independent QA PASS; register QA_PASSED_PENDING_RELEASE (19). Text backup pending approval staged.
- T3_3 final 260.7s gates pass (producer); independent QA dispatched.
- T3_3 independent QA FAIL S2 B04/B09 collisions; fix dispatched.
- T3_5 final 262.2s gates pass (producer; deck3.5 Measures spread); independent QA dispatched.
- T3_5 independent QA PASS; register QA_PASSED_PENDING_RELEASE (20). Text backup pending approval staged.
- T3_6 final 274.5s gates pass (producer); independent QA dispatched.
- T3_6 independent QA FAIL S2 B06/B08 collisions; fix dispatched.
- T3_7 final 287.5s gates pass (producer); independent QA dispatched.
- T3_7 independent QA PASS; register QA_PASSED_PENDING_RELEASE (21). Text backup pending approval staged.
- T3_3 S2 fix rerendered sha d08f9730; targeted re-QA dispatched.
- T3_3 re-QA PASS; register QA_PASSED_PENDING_RELEASE (22). Text backup pending approval staged.
- T3_6 S2 fix rerendered sha11865e94; targeted re-QA dispatched.
- T3_6 re-QA PASS; register QA_PASSED_PENDING_RELEASE (23). Text backup pending approval staged.
