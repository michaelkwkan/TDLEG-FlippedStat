# Script — T6_7_video (Topic 6.7) — pilot-v5

Title: **Close Is Not Correct**

## B00 (title, deck F1)
(no narration)
Visual: Title: Close Is Not Correct, Topic 6.7 Copilot lab rare-event risk by simulation, soft pill logo plate y=-1.15

## B01 (hook, deck F16, F17, F18)
An invented assistant answer declares victory. One thousand simulations, estimate point nought one nine, exactly, safely under a two percent threshold. No seed, no code: matching theory, apparently, is proof enough.
Visual: Illustrative + invented signposts; answer chips B=1000 phat=0.019, exactly, estimate below invented 2% line (true risk unknown); question token

## B02 (predict, deck F2, F3, F4)
One batch, one thousand items, each triggering rarely: chance point nought nought one. Four or more events in that batch: million-to-one curiosity, several percent, or better than even? Commit.
Visual: Synthetic signpost; item dots accumulate, event tokens light; predict chips million-to-one / few percent / better than even

## B03 (build, deck F3, F4)
Synthetic model, stated plainly. Count events X among one thousand independent items, each probability point nought nought one. Expected count: exactly one per batch. Rare per item, accumulated across items.
Visual: Synthetic signpost; dot grid one batch, highlighted events, equation X Binomial(1000,0.001) mean 1

## B04 (build, deck F6)
Compute the referee before simulating. Zero through three events: subtract their probabilities from one. Remainder: point nought one eight nine three, roughly one batch in fifty-three.
Visual: True-height probability bars k=0..3 plus tail bar, areas sum to 1; equation P(X>=4)=1-sum with fraction-free terms

## B05 (build, deck F7, F25)
A Poisson shortcut with mean one gives point nought one eight nine nine, only point nought nought nought nought six one high. Approximation error, though: never confuse it with simulation wobble.
Visual: Exact vs Poisson markers on zoomed axis, gap bracket 0.000061; two error chips kept apart

## B06 (build, deck F5, F24)
Design precision beforehand: seed six seven nought seven, one hundred thousand batches. Relative standard error near two point three percent. One thousand batches would wobble twenty-three percent relatively.
Visual: Seed + B seal chips; relative-SE gauge shrinks B=1000 23% to B=100000 2.3%

## B07 (build, deck F14)
Wrong code leaves fingerprints. Threshold at three: point nought eight nought two. Strictly above four: point nought nought three six four. Each output betrays its bug, if you computed referees first.
Visual: Fingerprint rows light in sequence: >=3 0.08021, >4 0.00364, intended >=4 0.01893 seal

## B08 (build, deck F15)
Dangerous row: one hundred items, probability point nought one. Same expected count, answer point nought one eight three seven, deceptively close. Admiring output misses it; reading code catches it instantly.
Visual: Two model chips mean=1 both, answers 0.01893 vs 0.01837 nearly overlapping; magnifier on n=100 p=0.01 code line crossed

## B09 (workflow, deck F10, F30, F31, F47)
Prompt like an auditor. Pin batch size, probability, threshold, seed, replication count; demand hits, estimate, standard error; ask whether execution actually happened. Anything unpinned can drift silently.
Visual: Generic simulated chat window, live typing prompt ingredients n p threshold seed B hits phat SE executed?

## B10 (workflow, deck F11, F12, F13, F33, F35, F46)
Then inspect returned code, number by number: one thousand, point nought nought one, at-least-four. In R, replication count comes first; Python puts batch size first. Mirror-image defaults, silent swaps.
Visual: Generic console code lines, three numbers highlight in turn; R rbinom(B,size,prob) vs Python binomial(n,p,size) chips

## B11 (build, deck F20, F22, F37)
Run it yourself. Seed six seven nought seven: one thousand eight hundred and fifty-one hits from one hundred thousand batches. Estimate point nought one eight five one, interval comfortably containing the referee.
Visual: Recorded execution signpost; hit counter climbs to 1851; interval bar 0.01767-0.01935 stretches, exact 0.01893 marker inside; equation phat SE

## B12 (build, deck F21)
Audit every bar, not merely its tail. Bars for zero through eight events total every batch; four-plus bars sum exactly to those hits. Expected counts sit beside simulated ones.
Visual: True-height count bars k=0..8 grow in sequence, tail k>=4 coral sums 1851, exact expected diamonds; area sums to B

## B13 (build, deck F23, F24)
Measure the gap with standard errors as your ruler. Estimate minus referee: minus point nought nought nought four two, about nought point nine eight standard errors low. About one rerun in three strays farther.
Visual: Gap bracket between phat and exact on SE ruler; equation fraction bar -0.00042/0.00043=-0.98

## B14 (workflow, deck F36, F37, F44, F45, F46)
Same seed in R: one thousand nine hundred and six hits instead. Different generators, different streams, same conclusion within one standard error. Demand identical digits and you misunderstand seeds completely.
Visual: Recorded execution signpost; verbatim console lines Python 1851 / R 1906; generator chips PCG64 vs Mersenne-Twister; both markers near exact

## B15 (build, deck F26, F27, F28)
Disagreement? Investigate in order: reproducibility first, code second, noise last. Beyond roughly three standard errors, recompute everything independently. Never hunt seeds until agreement appears; that manufactures evidence.
Visual: Numbered tokens 1 reproducibility 2 code 3 noise light in order; seed chips hunt crossed; beyond ~3 SE investigate, not proof of a bug

## B16 (audit, deck F48, F49, F50, F51)
Audit scope last. Double each item probability and referee jumps beyond fourteen percent; dependence breaks binomial entirely. Synthetic model, invented threshold: nothing here certifies any real process.
Visual: CROSS rail; wrong-p chip 0.002 -> 0.14270 bar grows; synthetic signpost, threshold crossed

## B17 (extension, deck EXTENSION)
Harder, unanswered. Same batch, same probability, but event becomes at least five. Is exact answer nearer point nought nought three six, point nought one nine, or point nought eight nought? Defend it.
Visual: Harder unanswered signpost; threshold token 4->5, three option chips 0.0036 / 0.019 / 0.080, question token

## B18 (takeaway, deck F52, F53, F69)
Report estimate, standard error, seed, replication count, tool, version. Close is not correct: fingerprints audit code, standard errors judge gaps, scope limits claims. That is simulation with evidence.
Visual: Report chips seed B tool version with seals; equation phat +-1.96 SE fraction bar; fingerprint + ruler icons

## B19 (credits, deck F69)
(no narration)
Visual: Credits: logo plate y=1.35 + FlippedStat + Department of Statistics and Data Science, The Chinese University of Hong Kong

