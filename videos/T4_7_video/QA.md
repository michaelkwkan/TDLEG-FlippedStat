# QA — T4_7_video

## Automated checks (final build)
- [x] duration 3:00-8:00 (incl 2s outro): 266.8s
- [x] verify/compute.py passed: ran in this build
- [x] source lock present: 4.7
- [x] captions cover narration, end<=duration: 49 cues
- [x] caption lines <=42 chars: 
- [x] narration fills beats (speech vs total, informational): speech 248s / 267s; no silence budget (Kan override 22:43)
- [x] hook <=20s: 4.0
- [x] predict beat present: 
- [x] word count: 483
- [x] GATE natural pauses only: longest gap <=2.5s outside predict/outro, ambient carries pauses: longest gap 1.1s at (155.48, 156.58); silence 16.7% informational
- [x] GATE anti-teleprompter linter zero >=4-word deck matches: 0 hits
- [x] GATE no flow/bullets static beats: {'flow_calls': 0, 'bullets_calls': 0, 'arrow_objects': 0, 'fadein': 0, 'transform': 0, 'animate_move': 24, 'rate_func_easing': 45}
- [x] GATE narration wpm (speech) 130-145: 136

## Manual review
Frame-inspected preview + final qa_frames (all beats, 70% and end-of-beat
extracts for B03/B06/B08/B09/B12): title 4s logo plate y=-1.15 and credits
5s logo y=+1.35 render undistorted; serif signposting headers clear of
stage; no text collisions after fixes (B03 fills-in label, B08 route-token
spacing, B10 rail/fix separation). Synthetic + illustrative labels on
screen; simulated generic chat/console only, verbatim console lines from
deck outputs; no proprietary UI/logos, no website link. One insight
(reconstruct executed defaults + n-ledger); B11 overlap-missing EXTENSION
posed unanswered; gated exercise answers not used. Crosswalk accounts for
all 103 deck frames (covered + OMITTED rows). Description checked against
values.json. Ambient stem 16.9 LU below narration (gate 16-20).
Status: QA_PASSED_PENDING_RELEASE — no publication authorised/performed.
Register/PROGRESS not edited (parent to update).

## Independent QA (2026-12-13) — PASS
- Hash/ffprobe: final.mp4 sha256 d5133dcf87dfe50f72719fca176239ffcf45dbd33e753c92c4f938a6c5a19a74 matches claim/manifest; 266.833s, 1280x720 h264 30fps, AAC 48kHz mono, 6,510,345 bytes. Deck SOURCE_LOCK hashes (content.tex/main.pdf/main-selfstudy.pdf/metadata.json) all re-verified against fs_slides/topics/W04/T4_7; values.json sha256 3e25119a… matches manifest.
- Recompute: verify/compute.py reran PASS (raw n=60, 40.63/32.54/30.75; correct n=58, 45.45/20.18/32.5; ledger 60/56/58/54; deletion 6.91 n=56 vs 6.93 n=54; sorting -99,-99,5,6,9 → 5,6,9,12,17). Cross-checked vs deck outputs/audit_defaults_{python,r}.txt verbatim ledger/summary lines; description numbers agree.
- Crosswalk/gated: deck content.tex = 103 frames; crosswalk covers 73 frames + 30 OMITTED = 103, no gaps/overlap. Exercises F81-F85 and gated answers F86-F91 OMITTED, not used in narration/scene/description; B11 overlap-missing EXTENSION posed unanswered. No jamovi/URL/proprietary UI in scene/script/description; synthetic + illustrative + simulated-generic labels on screen (B01/B06/B09/B10).
- Captions: 49 cues, max line 42 chars, last end 261.75s <= duration; caption text exactly equals beats narration (483 whitespace words; 502 alphabetic tokens explains gate word count). Beats sum 266.8s, starts contiguous; hook at 4.0s, predict B02 present.
- Gates/audio: independent 4-gram linter vs deck content.tex = 0 hits. Static heuristics flow/bullets/Arrow/FadeIn/Transform = 0, .animate = 24 (rate_func literal 21; gate easing count 45 is broader — S3 informational). Narration loudnorm -17.27 LUFS, sound stem -34.20 LUFS, ambient 16.9 LU below (gate 16-20). Longest narration gap 1.10s at 155.48-156.58 (<=2.5); final mix silencedetect (-35dB, >=0.8s) shows only head/tail, ambient carries pauses. WPM 502 tokens / 222.2s speech = 135.6 ≈ 136 (130-145).
- Frames: all 14 qa_frames (B00-B13, 1280x720) contact-sheet inspected — title/credits logo plates undistorted, headers clear, no text collisions/clipping; values on screen match values.json (B05 raw→correct, B06 56/58/54 bars, B07 sorted heads + 34x4 tie, B08 expected n=58, B10 crossed 6.93/54 claim + C.R.O.S.S.). B09 console caught mid-typing in still — expected animation state, not a defect.
- Severity: S1 none, S2 none, S3 informational notes above only.
- Verdict: PASS (QA_PASSED_PENDING_RELEASE; no publication authorised/performed). Scenes/register/PROGRESS not edited.
