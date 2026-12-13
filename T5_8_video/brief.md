# Brief — T5_8_video (Topic 5.8 Total probability and Bayes' theorem, deck v1.4) — pilot-v5 standard

Title: **Fourteen of Thirty-Six**. Archetype: concept + workflow
(deck Prompt/Code/Result/C.R.O.S.S. lab, F40–F61).
Insight (ONE): Bayes' theorem is renormalising joint contributions —
posterior share = prior × likelihood divided by the sum over the whole
partition — so neither the biggest prior nor the worst rate alone wins;
the smallest machine supplies 14 of 36 defectives (38.9%), and the bus
supplies 36 of 88 late arrivals (40.9%).
Why animation / worth-animating: misconception 2 (transposed conditional
7% claim, F24/F32; base-rate neglect normalising rates alone, F60),
motion 2 (prior slices shrink by defect rate into joint slivers that
renormalise; 10/12/14 defective dots gather into 36; prior bars morph to
posterior bars; sensitivity flip), centrality 2 (partition → joints →
renormalise is the deck spine, F4–F15, F35–F39), feasibility 2.
Static-slide test: a slide states 0.014/0.036 but cannot show the joint
slivers being rescaled to fill the whole, nor counts gathering — motion
carries the insight.
Hook: illustrative AI summary from deck F32 ("7% defect rate, so 7%
chance from M3"), labelled illustrative on screen and in narration;
authentic-case mechanism point (93% complement fake, F75–F76) folded
into B07.
Workflow: earns its place — deck lab pins partition, conditioning
direction and checks. Simulated generic chat + console (no proprietary
UI/logos), live typing, verbatim output values from deck
outputs/bayes_hk_{r,python}.txt (3 rows, 0 missing, prior sum 1.000,
joints 0.022/0.036/0.030, posteriors 0.250/0.409/0.341, counts
22/36/30), Excel =B2*C2 / =SUM(D2:D4) / =D2/$D$5 chips (F59),
R/Python alignment + missing-value defaults named (F55). Five-clause
contract frame F42 NOT reproduced (Topic 1.4 HOLD untouched).
Values: values.json via verify/compute.py — factory/spam/HK recomputed
from shipped synthetic CSVs, asserted vs figure CSVs and verbatim
R/Python outputs; sensitivity (F57) and wrong-normalised (F60) values
recomputed; synthetic/illustrative labels on screen and in narration.
Deck maths audit: all checked values correct (factory joints
0.010/0.012/0.014, P(D)=0.036, posteriors 0.278/0.333/0.389, odds
0.40×3.5=1.40, counts 10/12/14 of 36; spam 0.24/0.31=0.774, 240/310;
HK joints 0.022/0.036/0.030, P(late)=0.088, posteriors
0.250/0.409/0.341, counts 22/36/30 of 88; wrong 0.111/0.333/0.556;
sensitivity 0.400/0.327/0.273). No maths defect found.
Deck defects logged, deck NOT edited (coordinator: please log in
DECK_ISSUES.md): F11 proof reads "the law of total probability from the
law of total probability rewrites the denominator" (duplicated phrase);
F14 "the suspicion that the joint contributions on the
joint-contribution comparison first raised" is garbled (dangling
reference to F9). Video wording avoids both.
Target 180–300s, retimed to measured TTS. No website link. No publication.
Gated check: exercise/self-study answers (F62–F71) not used or revealed
(boxes example excluded); B13 missing-hypothesis variant EXTENSION
posed unanswered, not computed.
