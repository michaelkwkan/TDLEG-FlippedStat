# Script — T3_5_video (Topic 3.5 Measures of spread) — Deviations Cancel. Square Them. (v5)

Narration: English TTS avocado_v2:MAI_03 speed 86 (B06/B10 speed 80 for pacing), Kan's preferred narration route; public release pending Kan. No website link.

Words: 485; planned duration 262.2s.

## B00 (title, 4.0s, deck fs35-predict-intro, fs35-1)
[silent title/credits]

## B01 (hook, 27.7s, deck fs35-predict-intro, fs35-1, fs35-2)
Two synthetic tutorial groups share one average: sixty-five marks. Group one huddles from sixty-two to sixty-eight. Group two sprawls from forty-five to eighty-five. Same centre, wildly different predictability. Joining one, your mark is almost pinned down; joining the other, almost anything could happen. What extra number exposes that difference?

## B02 (predict, 22.7s, deck fs35-predict-variance, fs35-5)
Pause and commit. Eight values: one, two, three, three, five, six, seven, nine. Their signed gaps from the mean sum to exactly zero. So guess how distant a typical value sits: nearer one, two point seven, or five?

## B03 (build, 29.1s, deck fs35-3, fs35-4)
Start simply. Range measures end to end: six marks for group one, forty for group two. The I Q R, by median of halves, measures the middle half: four against thirty. Range trusts only two extremes; the middle half ignores both outer quarters, so it resists surprises. Yet neither uses every score's distance from sixty-five.

## B04 (build, 25.0s, deck fs35-5, fs35-6, fs35-10)
Spread should hear every value. Our eight average four point five. Their signed gaps run from minus three point five up to plus four point five. Add them, and left cancels right precisely: zero. That is no coincidence; it happens for every dataset, every time. Averaging signed gaps can never describe spread.

## B05 (build, 25.3s, deck fs35-7, fs35-10)
Remove each sign by squaring. Absolute values would work too, but squares connect to the mean and punish distance harder. Watch every gap become an area: twelve point two five, six point two five, smaller pieces, then twenty point two five from the farthest value. Together, they accumulate to fifty-two.

## B06 (formalise, 29.4s, deck fs35-8, fs35-9, fs35-11)
Now share that total, and watch the divisor. For a sample, divide fifty-two by seven: s squared is seven point four three, so s equals two point seven three, back in the original units. Divide by eight instead and sigma is two point five five. That second answer describes a whole population, not a sample.

## B07 (formalise, 27.9s, deck fs35-16, fs35-17, fs35-18)
Why seven, not eight? X-bar was fitted to these very values and sits closest to them, so gaps around it understate distance from a true mean. One constraint was spent estimating that centre; seven gaps can move freely. The correction lifts s by six point nine percent here, but only zero point five percent at n equals one hundred.

## B08 (trap, 27.9s, deck fs35-30, fs35-31, fs35-32)
Here, software quietly changes the question. NumPy's default divides by eight and returns two point five five. Calling that the sample s is simply wrong, however cleanly the code ran. Set d d o f equals one; R, pandas and Excel's sample function already divide by n minus one. Always name your divisor.

## B09 (trap, 17.7s, deck fs35-predict-range, fs35-3, fs35-4)
Your turn, and this stays unanswered. One group-one student jumps from sixty-eight to ninety-eight marks. Which shifts further, range or I Q R, and by how much? Predict with median of halves before checking anything.

## B10 (takeaway, 20.5s, deck fs35-6, fs35-8, fs35-11, fs35-32)
Keep this sentence. Signed gaps always cancel, so square them, accumulate them, then divide by n minus one for a sample. That square root, s, reports typical distance around the centre, and its divisor is part of the answer.

## B11 (credits, 5.0s, deck fs35-credits)
[silent title/credits]
