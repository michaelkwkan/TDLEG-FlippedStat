# Script — T7_4_video (The Denominator Is Random)

## B00 (title, deck F1)
[silent]
Visual: Title: The Denominator Is Random, Topic 7.4 t chi-square and F distributions, soft pill logo plate y=-1.15

## B01 (hook, deck F66, F67, F68)
An illustrative answer sounds confident. Sixteen observations, so use one point nine six. Chi-square, symmetric, so add and subtract. Both ignore one thing: estimated spread behaves randomly.
Visual: Illustrative unverified signpost; chips n=16 crit 1.96 and symmetric chi-square recipe, both questioned

## B02 (predict, deck F1, F2)
Predict first. Only four observations estimate sigma. Beyond two standardised units, normal theory gives four point six percent. With estimated spread, should that share grow, shrink, or stay put? Commit now.
Visual: Predict signpost; four observation tokens, normal tail marker 0.046, grow shrink stay chips

## B03 (build, deck F2, F3, F4)
Three quantities need three reference curves. A standardised mean gets t. Accumulated squared deviations get chi-square. Comparing two spreads gets F. Freedom counts record independent information.
Visual: Three job panels t mean, chi-square squares, F ratio with MathTex symbols; df token

## B04 (build, deck F5, F6, F7)
Build t as normal noise divided by a wobbling denominator. Whenever sample spread underestimates sigma, division inflates magnitude. That inflation, repeated across samples, stretches both tails beyond normal.
Visual: Fraction-bar equation T equals Z over sqrt(V/nu); denominator token wobbles, s below sigma chip, magnitude inflates

## B05 (build, deck F8, F9)
Shade beyond plus or minus two. Normal: four point six percent. Ten degrees: seven point three. Three degrees: thirteen point nine. One degree: twenty-nine point five. Less information, heavier tails.
Visual: True density curves t1 t3 t10 normal dashed; tail shades bounded by t3 and normal curves beyond plus minus 2, labels 0.295 0.139 0.073 0.046

## B06 (build, deck F18, F19, F20)
Why n minus one? Residuals around their own mean must cancel. Fix all except final residual, and arithmetic forces that last value. One constraint spent; freedom counts n minus one.
Visual: Synthetic signpost; sixteen true peak-wait residual bars sum to zero, final bar locks, equation sum residuals equals 0 nu equals n-1

## B07 (build, deck F21, F22)
Extra freedom calms denominator. Ninety-seven point five percentile falls from twelve point seven one toward one point nine six. Even thirty degrees leaves two point zero four, four percent high.
Visual: True-height quantile bars nu 1 5 10 30 normal 12.71 2.57 2.23 2.04 1.96; denominator tends to 1 note

## B08 (build, deck F10, F11, F12)
Take standard normal variables, square, add. Squares never go negative, so chi-square lives right of zero and leans rightward. Its centre walks outward as degrees accumulate; symmetry language misleads.
Visual: True chi-square density curves nu 2 5 10, mean markers 2 5 10, support from zero, plus-minus crossed

## B09 (build, deck F13, F14, F15, F23)
F compares two variance estimates, each scaled by freedom. Order matters: numerator first, denominator second. Centre sits near one, slightly above, because random denominators skew ratios upward.
Visual: True F density curves F5,10 and F10,30, ratio 1 dashed line, mean labels 1.25 and 1.07, order chips

## B10 (build, deck F16, F17)
Symmetry does not guarantee a mean. Cauchy tails decay too slowly; its average never settles. Symmetric t three, t five and t ten have mean zero. Variance shrinks: three, then one point six seven, then one point two five.
Visual: t1 Cauchy chip mean crossed; true-height variance bars t3 3.00 t5 1.67 t10 1.25

## B11 (build, deck F26, F27, F28, F29, F30, F31)
Treat each cutoff as a chosen quantile. Central ninety-five percent leaves two point five percent per tail. State cumulative or upper-tail convention, otherwise ninety-five can become five. Skewed families need lopsided endpoints.
Visual: t10 curve true tail shades 2.5 percent beyond plus minus 2.23; chi-square central range segment 3.25 to 20.48 lopsided around 10

## B12 (build, deck F37, F38, F39, F40)
Synthetic peak waits: sixteen, mean four point eight, spread one point six. Against four minutes, t equals two. Cutoff two point one three one; p point zero six four. Compatible, not proven equal.
Visual: Synthetic signpost; fraction-bar t calculation, interval segment 3.95 to 5.65 with reference 4.0 and mean 4.8 markers

## B13 (build, deck F38, F41, F42)
Synthetic waits, spread questions. Sigma interval runs one point one eight to two point four eight, lopsided around one point six. Peak variance quadruples off-peak; honest two-sided p: point zero one one.
Visual: Synthetic signpost; sigma interval true positions 1.18 1.60 2.48; variance bars 2.56 versus 0.64 true heights, F equals 4.00

## B14 (workflow, deck F43, F45, F46, F47)
Prompt with pins, not wishes. Name synthetic file, variables, diagnostics first, freedom counts, tail direction, quantile convention. Software cannot infer design choices; unpinned choices are where wrong answers enter.
Visual: Workflow synthetic signpost; generic simulated chat window live typing prompt ingredients, no contract text

## B15 (workflow, deck F48, F52, F55, F57, F59, F60)
Run code and inspect diagnostics: thirty-two rows, none missing. Python output matches hand values. Beware numpy spread default: one point five four nine, unless divisor correction is requested.
Visual: Generic simulated console verbatim Python output lines; ddof trap chips 1.549 versus 1.600, R agreement seal

## B16 (audit, deck F60, F61, F62, F65)
Defaults can flip verdicts. One-sided cutoff one point seven five three gives p point zero three two, looks significant. Question demanded two tails, so cutoff restores point zero six four.
Visual: One-sided trap chips 1.753 and 0.032 crossed; two-sided 2.131 and 0.064 sealed; Excel function names

## B17 (audit, deck F66, F67, F68, F69, F75)
Audit opening shortcuts. Count freedom: fifteen, not infinity. Recompute cutoff: two point one three. Check shape: chi-square interval sits lopsided, and symmetric recipes can propose impossible negative values. Question normality, independence, skew.
Visual: CROSS rail; audit chips df 15 crit 2.13; true chi-square range versus symmetric trap segment, negative value crossed; scope chips

## B18 (extension, deck EXTENSION)
Harder, unanswered. Swap peak and off-peak variances, so F becomes nought point two five instead of four. Does two-sided p stay equal, halve, or double? Defend via reciprocal symmetry.
Visual: Harder unanswered signpost; F token 4.00 swaps to 0.25, option chips equal halve double, question token

## B19 (takeaway, deck F3, F65, F75)
Carry denominator randomness always. Choose curve by quantity, attach freedom count, declare tail and convention, then verify in another tool. Estimated spread is never a fixed constant.
Visual: Takeaway fraction-bar t equation; chips quantity df tail convention second tool with seals; gold rule

## B20 (credits, deck F79)
[silent]
Visual: Credits: logo plate y=1.35, FlippedStat, Department of Statistics and Data Science, The Chinese University of Hong Kong; IMS2 CC BY-SA 3.0 attribution and share-alike lines
