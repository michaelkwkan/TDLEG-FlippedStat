# Script — T2_6_video: The Square-Root Exchange Rate (Topic 2.6, rebuild v5)

One insight only: margin of error shrinks like 1/sqrt(n), so quadrupling n halves it, and it prices sampling scatter only. Synthetic/hypothetical labels preserved; no gated answers; no website link.

## B00 (title, 4.0s, deck fs26-predict-1, fs26-1)

[No narration. Ambient bed.]

*Visual:* Title: The Square-Root Exchange Rate, Topic 2.6 Proportions and margin of error, soft pill logo plate y=-1.15

## B01 (hook, 18.5s, deck fs26-predict-1, fs26-1)

A Marist poll asked one thousand and eighteen adults. Sixty-six percent favoured retesting drivers at sixty-five, give or take three percentage points. Quadruple that sample. Does the give-or-take halve, quarter, or refuse to budge?

*Visual:* Marist p-hat 0.66 token, interval bar grows +/-3 points, n=1,018 tokens quadruple, ? token

## B02 (predict, 13.4s, deck fs26-predict-1)

Pause and commit: down to a half, a quarter, or unchanged? Pick one, and keep hold of your reason before a single token moves.

*Visual:* Predict card; three option tokens halve / quarter / stay, ? token arcs between them

## B03 (build, 24.5s, deck fs26-3, fs26-5, fs26-6, fs26-7, fs26-8)

Start with counting. In an invented commute survey, two hundred fifty-two of six hundred students travel over forty-five minutes, giving p-hat equals nought point four two. Equivalently, average zeros and ones: nine ones among twenty synthetic units give nought point four five.

*Visual:* Synthetic signpost; 252 vs 348 count bars grow, p-hat=0.42 token; synthetic 0/1 strip tokens drop, nine ones counted

## B04 (build, 25.8s, deck fs26-10, fs26-13, fs26-14, fs26-15)

Now replay that survey many times in a hypothetical world where the true share is nought point four two. Estimates cluster around it, typically missing by about two points. The middle ninety-five percent stretch from nought point three eight one to nought point four five nine. Real polls never reveal that centre.

*Visual:* Synthetic/hypothetical signpost; estimate dots rain around p=0.42, normal curve drawn, central 95% band 0.381-0.459 grows

## B05 (formalise, 27.6s, deck fs26-13, fs26-16, fs26-17, fs26-19, fs26-33, fs26-34)

We estimate that typical miss by feeding p-hat through the standard-error recipe, then multiply by one point nine six. That Wald recipe, a normal approximation, gives roughly four points here. Both counts clear ten, only a rough guardrail, and about ninety-five percent of repeats capture p. This one interval carries no promise.

*Visual:* Synthetic signpost; SE formula builds term by term, x1.96 stretches interval bar 0.381-0.459, count check tokens 252/348

## B06 (build, 24.8s, deck fs26-4, fs26-24, fs26-25, fs26-27, fs26-30)

Check Marist the same way. Its standard error is about nought point nought one four eight, so the margin is nought point nought two nine one, near three points. Sixty-six percent was rounded, so nobody knows the exact count. One over root n is merely a worst-case Wald ceiling for simple random sampling.

*Visual:* Marist interval 0.631-0.689 grows on number line; rounded 66% token, exact count ? ; 1/sqrt(n)=0.031 ceiling bar above margin

## B07 (build, 23.1s, deck fs26-31, fs26-32)

Here is the exchange rate. Worst case, margin equals nought point nine eight over root n: nine point eight points at one hundred, four point nine at four hundred, two point four five at sixteen hundred. Every halving demands four times as many respondents. Precision gets expensive fast.

*Visual:* Worst-case MOE curve 0.98/sqrt(n) drawn; travelling point stops at n=100/400/1600, interval bar halves each stop

## B08 (formalise, 22.8s, deck fs26-10, fs26-12, fs26-27, fs26-29, fs26-30)

Why the square root? Variance divides by n, so quadrupling n quarters the variance. Taking square roots turns that quarter into one half for standard error and margin. The product p times one minus p peaks at one half, which is why close calls are least precise.

*Visual:* Var(p-hat)=p(1-p)/n builds; variance bar quarters as n quadruples, SD/MOE bar halves; p(1-p) hill peaks at p=0.5

## B09 (build, 23.8s, deck fs26-42, fs26-43, fs26-44, fs26-48, fs26-49, fs26-50, fs26-51)

Margins also judge claims. Two thirds sits inside the Marist interval, so exceeding two thirds remains unproven; this glance is no formal test. Contrast an invented transport survey: seven hundred forty-four of twelve hundred, interval wholly above one half, provided sampling, response and wording behaved.

*Visual:* Marist interval with two-thirds threshold inside; synthetic transport interval 0.593-0.647 wholly above 0.50 threshold

## B10 (trap, 22.9s, deck fs26-45, fs26-46, fs26-47)

But width is not truth. In a synthetic biased design, truth is one half, yet intervals centre at nought point five eight with half-width under one point. Narrow, confident, wrong. Self-selected polls earn no meaningful margin, however impressive root n looks.

*Visual:* Synthetic/hypothetical signpost; random interval centred on p=0.50 vs biased narrow interval at 0.58, same width, opt-in tokens crossed

## B11 (trap, 23.1s, deck fs26-36)

Your unanswered variant uses invented factory data: eighteen defective cases among five hundred, claim below five percent. Which sidedness belongs here, which named method deserves trust, and does any verdict survive both choices? Predict first, then interrogate the deck.

*Visual:* Synthetic signpost; 18/500 tokens, threshold 0.05 line, ? token arcs, no bound or verdict shown

## B12 (takeaway, 16.2s, deck fs26-16, fs26-32, fs26-45, fs26-46)

Keep this sentence. Quadruple the sample to halve the margin, because uncertainty shrinks with root n. And remember, that margin prices sampling scatter alone, never bias.

*Visual:* Takeaway serif centre stage; interval bar halves as n tokens quadruple

## B13 (credits, 5.0s, deck fs26-credits)

[No narration. Ambient bed.]

*Visual:* Credits logo plate y=+1.35 plus FlippedStat by Department of Statistics and Data Science CUHK
