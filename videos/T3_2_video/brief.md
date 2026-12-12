# Brief — T3_2_video (Topic 3.2 Distribution shapes, deck v1.4.1) — v5 rebuild

Title: **Which Shape Is True?** Archetype B (concept build). M-codes M2, M5, M3.

Insight: After this video, a student will understand that a histogram's shape
belongs jointly to the values and the binning choices: bin width can hide or
invent features, so only features surviving two widths, read by area on a
density scale, deserve reporting. Skew/outlier material supports this: shape
words describe survivors, and one far value must be inspected, not obeyed.
Why animation: the same 56 synthetic sleep values must rain into bins, bars
must split and morph between widths 1.0/0.5, merge into an unequal tail, then
dissolve back into a dotplot; static panels cannot show which features survive.

Candidate insights (misconception/motion/centrality/feasibility):
1. Shape = values + binning; survivors only, area not height (8/8) — CHOSEN
2. Mean vs median under skew is a rule of thumb, not a theorem (8/8) — trap beat
3. Unequal bins: height lies, area tells the truth (7/8) — supporting beat
4. Modality/skew/heavy-tail vocabulary (6/8) — supporting beat

Hook: same 56 synthetic sleep values, peaks 0.446 (width 1.0) vs 0.571
(width 0.5); which silhouette deserves trust?
Misconceptions: one histogram shows the true shape; bar height always shows
how common values are, even with unequal bins.
Values: values.json via verify/compute.py from deck CSVs (sleep_synthetic,
counterexample_synthetic, clinic_waits_grouped_synthetic), asserted against
deck counts/peaks. Synthetic/schematic labels preserved on screen + narration.
Omitted by design (crosswalk): stem-and-leaf, quiz/leaf examples, loan50,
Laplace/normal tail probabilities, Prompt/Code/Result workflow, C.R.O.S.S.
detail, exercises/gated answers, prompt card, appendix, AI-error case framing.
Workflow angle is a possible future auxiliary video, not this one.
Target: 251.5s planned, retimed to measured TTS (180–300 gate).
Closing: takeaway sentence only; no website link (Kan 2026-12-12).
Gated check: none revealed; clinic variant posed unsolved, not computed.
