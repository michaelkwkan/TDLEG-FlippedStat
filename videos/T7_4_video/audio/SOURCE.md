# Narration source
Service: Muse spoken-audio, /opt/hatch/bin/tts, English, voice
avocado_v2:MAI_03, speed 100 (per-beat mp3s generated fresh for this
video, measured and retimed; raised from series 94 because number-heavy
narration at 94 measured over the 300s cap, speed 100 targets about
139 wpm speech inside the 130-145 gate).
Status: TTS is Kan's preferred narration route (decision 2026-12-11 19:01
HKT); public release still pending Kan's release decision; licence terms
for public TTS release to be confirmed before release
(QA_PASSED_PENDING_RELEASE). No publication authorised in this run.
Sound design: synthesized in code (fs_manim/sound.py), no third-party samples.
B10 re-record 2026-12-14 (QA FAIL S1 fix): speed 92, not 100 — the corrected 39-word narration at speed 100 measured 146 wpm (gate cap 145); slowing B10 alone to 92 restores ~145 wpm. All other beats remain speed 100, voice avocado_v2:MAI_03.
