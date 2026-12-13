# Narration source
Service: Muse spoken-audio, /opt/hatch/bin/tts, English, voice
avocado_v2:MAI_03, speed 87 (per-beat mp3s, fresh for this video, measured
and retimed; speed 93 first measured 149 wpm speech, above the 130-145
gate, so all beats were regenerated at speed 87).
Status: TTS is Kan's preferred narration route (decision 2026-12-11 19:01
HKT); public release still pending Kan's release decision; licence terms
for public TTS release to be confirmed before release
(QA_PASSED_PENDING_RELEASE). No publication authorised in this run.
Sound design: synthesized in code (fs_manim/sound.py), no third-party samples.

Fix 2026-12-13 (independent QA S2): B13 narration regenerated fresh with the same service/voice/speed (avocado_v2:MAI_03, speed 87) after adding the pinned same-1,000-machines scenario and the 'about half' option; measured 27.13s, beat retimed to 27.9s. Other beats unchanged.
