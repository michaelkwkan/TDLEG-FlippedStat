# Script — T7_3_clt: When Averages Turn Bell-Shaped (pilot v5 rebuild)

One insight only: skew melts as n grows, centre stays at mu, spread shrinks
as sigma/sqrt(n) — and averaging does not fix bias or the raw data.
Deck scheme: iid exponential service times, mu = sigma = 10 minutes
(synthetic model); independent samples reset each time. Simulation seeded
7303, B = 20,000 per n (deck F21); rain shows 600 seeded n = 5 means.
No website link. Harder variant posed unsolved; no gated answers.

Words: 428; planned duration 237s.

## B00 (title, 4.0s, deck F1-F2)

[No narration. Ambient bed.]

*Visual:* Title: FlippedStat, When Averages Turn Bell-Shaped, Topic 7.3, logo plate y=-1.15, serif on slate, fades out

## B01 (hook, 19.2s, deck F1-F2)

Most help-desk jobs end quickly. A few drag on and on. In this synthetic model, one job averages ten minutes, yet the shape leans hard right. Bundle five jobs, average them, repeat. What silhouette emerges?

*Visual:* Skewed population curve draws, job dots drop, five bundle bracket, question

## B02 (predict, 10.6s, deck F1)

Commit to a guess before seeing data. Still lopsided? Already bell-like? Or caught between those extremes?

*Visual:* Three morphing silhouettes, question token arcs, pause

## B03 (build, 22.8s, deck F2,F9)

Start with single jobs. This curve is their population in the model: exponential, centred at mu equals ten, with sigma also ten. Crowded near zero, it stretches into a long right tail. That tail drags the balance point upward, away from typical quick jobs.

*Visual:* Population axis, exact n=1 curve, mu line, sigma bracket, individual dots rain

## B04 (build, 26.9s, deck F2,F9,F21)

Now draw five independent jobs, average them, then reset and repeat. Watch each quintet collapse into one dot. A rare marathon job still lifts its group, but four companions dilute its pull. Hundreds of dots pile into a hump: still right-leaning, already far narrower. Its spread is about four point five minutes, down from ten.

*Visual:* Quintets fuse to mean dots, 600 seeded means rain into histogram, exact n=5 curve overlays

## B05 (build, 27.5s, deck F9-F10,F21,F23,F25)

Raise the bundle to thirty, then one hundred. The hump keeps gliding toward symmetry, and squeezes around the same gold line at ten. Spread falls to roughly one point eight, then one. Skewness fades from two, through nought point three seven, to nought point two. Nothing recentres; averaging only tames variability and asymmetry.

*Visual:* Histogram bars and exact curve morph n=5 to 30 to 100, centre fixed, spread bracket shrinks, skew labels

## B06 (formalise, 29.9s, deck F3-F5)

That morphing hump is the theorem in action. With independent copies from one population, finite variance, and growing bundle size, standardised averages approach a standard normal law. Practically, x-bar behaves roughly like a normal variable centred at mu, with variance sigma squared divided by n. Hence the spread equals sigma over root n.

*Visual:* Equation builds with synchronized highlights: x-bar, mu centre, sigma/root-n bracket on mini bell

## B07 (trap, 25.9s, deck F12-F14)

Thirty is not a magic threshold, though. At n equals thirty, the centre already matches the bell closely, yet beyond fifteen minutes the exact chance is nought point seven three percent, versus nought point three one from the bell. Rare-event odds can remain more than twice as large, long after the middle looks convincing.

*Visual:* Exact n=30 curve vs dashed normal, far tail beyond 15 shaded and magnified labels

## B08 (trap, 33.5s, deck F45-F48,F51)

Averaging also cannot rescue a biased sampling frame. Suppose commuters overall average forty-five, but your reachable group averages fifty-two, with sigma twenty. Four hundred draws shrink the standard error to one minute, producing a beautifully narrow hump seven standard errors from the target. More data then means sharper confidence around the wrong place. Individual journeys, meanwhile, stay just as spread out.

*Visual:* Target curve at 45 vs frame curve at 52, SE bracket, bias arrow 7 SE, individual spread strip unchanged

## B09 (trap, 15.5s, deck F20,F23,F25 (posed, not answered))

Your turn, unanswered. Starting from skewness two, what bundle size would bring the average's skewness down to nought point one? Predict first; notice the square-root price before calculating.

*Visual:* Harder variant: skewness dial, question tokens over empty n slot, unsolved

## B10 (takeaway, 16.2s, deck F4,F10,F51)

Keep the picture: averages lose skew, narrow like sigma over root n, and stay centred at mu, provided sampling itself is honest. The raw data never magically become bell-shaped.

*Visual:* Takeaway serif, mini morph replay, no link

## B11 (credits, 5.0s, deck F68)

[No narration. Ambient bed.]

*Visual:* Credits: logo plate y=+1.35, FlippedStat by Department of Statistics and Data Science CUHK, no website link
