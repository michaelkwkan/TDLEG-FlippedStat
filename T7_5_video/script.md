# Script — T7_5_video (A Little Bias Can Win)

## B00 (title, deck F1)
[silent]
Visual: Title: A Little Bias Can Win, Topic 7.5 Point estimation, soft pill logo plate y=-1.15

## B01 (hook, deck F69, F70)
An illustrative answer sounds confident. Divisor n is the maximum likelihood choice, so it must be unbiased, the best. The median always beats the mean. Both are wrong.
Visual: Illustrative unverified signpost; chips divisor-n MLE unbiased+best and median always beats mean, both crossed

## B02 (predict, deck F2)
Predict first. Twenty-five observations estimate a mean. Average, median, or just the first observation? What would flip your ranking? Commit now.
Visual: Predict signpost; tokens mean, median, first observation; commit chips

## B03 (build, deck F5, F6)
The estimator is the rule; the estimate is the number it gives. The rule stays random until the sample arrives. Bias belongs to the rule, not the number.
Visual: Rule panel MathTex theta-hat formula vs number panel 41.56 chip; seal on rule

## B04 (build, deck F8, F9)
Sigma ten, twenty-five observations: the mean varies by two, the median by two point five, the first observation by ten.
Visual: True sampling density curves mean median X1, SD labels 2.00 2.51 10.0, centre dashed true mu

## B05 (build, deck F11, F12)
Bias is the systematic miss: expected value minus truth. But centred is not close: the first observation is unbiased, yet useless.
Visual: MathTex Bias equation; centre-right chip sealed; X1 token unbiased yet useless

## B06 (build, deck F14, F15)
Why n minus one? Squared gaps around the sample average average n minus one times sigma squared. Dividing by n minus one centres the estimate.
Visual: MathTex expectation of squared deviations and s-squared fraction; divisor chips n-1 sealed, n shrinks

## B07 (build, deck F16, F17, F18)
Now a biased rule: one phantom success, one phantom failure, in twenty trials. It drags every estimate toward one half. At one tenth it costs plus nought point nought three six.
Visual: Laplace table chips p=0.1 bias +0.036 var 0.00372, p=0.5 bias 0 var 0.01033; pull tokens toward 0.5

## B08 (build, deck F23, F24, F25)
Variance is the wobble. For the mean it is sigma squared over n. With sigma ten: two at twenty-five, one at one hundred, nought point five at four hundred.
Visual: True SD curve 10 over root n, markers 25/2.00 100/1.00 400/0.50; quadrupling chip

## B09 (build, deck F26, F27, F28)
Under normality the median needs fifty-seven percent more observations than the mean. Consistency needs variance that dies: the mean qualifies, the first observation does not.
Visual: Efficiency 0.64 chip, 57 percent more data chip; X-bar consistent seal, X1 variance never dies crossed

## B10 (build, deck F29, F30, F31)
Twenty-five sensors, one temperature. Independent errors average out: the standard deviation falls to two. But a shared offset of plus three never averages away.
Visual: Synthetic signpost; 25 sensor dots average, SD 10 to 2 chip, +3 offset chip stays

## B11 (build, deck F32, F33, F34)
Mean squared error puts one price on both faults: expected squared distance to the truth. It splits cleanly: variance plus squared bias.
Visual: MathTex MSE decomposition; variance block plus bias-squared block stack into MSE bar; cross term zero

## B12 (build, deck F10, F35, F36)
Three targets, three prices. A is unbiased but wobbly: four. B is slightly off-centre but steady: two. C clusters tightly, but off target: six point five.
Visual: Schematic rings plus seeded target dots A B C; MSE labels 4.00 2.00 6.50; B sealed

## B13 (build, deck F37, F38)
Unbiased loses here. At n equals five, n minus one scores three hundred twelve point five; n plus one, two hundred eight point three.
Visual: True-height MSE bars n=5: 312.5 225.0 208.3; n=10 and n=20 rows; optimal n+1 note

## B14 (build, deck F39, F40, F41)
No estimator wins everywhere. Smoothing pays off near one half, loses at one tenth. Shrinking the mean toward zero costs twenty-eight point two four at mu fifty.
Visual: True MSE vs p curves phat and Laplace; shrink chip 0.9 X-bar at mu 50: 28.24 vs 4.00

## B15 (build, deck F43, F44, F45)
Synthetic MTR commutes: twenty-five students, mean forty-one point five six, median forty. The median targets something else; shrinkage toward forty reports forty-one point two five.
Visual: Synthetic signpost; 25 commute dots, mean 41.56 and median 40 dashed lines; shrinkage chip

## B16 (build, deck F46, F47, F48, F49)
At forty-two, shrinkage wins, three point eight five to five point seven six. At fifty-five it loses, twelve point six nine. It wins only close to the guess.
Visual: True MSE vs mu curves; win region 32.8 to 47.2 segment; dots mu 42 3.85 and mu 55 12.69

## B17 (workflow, deck F50, F51, F52, F53)
Prompt with pins. Name file and variables, write every estimator out as a formula, state model, repetitions, seed. Forbid best without yardstick and range.
Visual: Workflow synthetic signpost; generic simulated chat window live typing prompt ingredients, no contract text

## B18 (workflow, deck F58, F59, F64, F65, F66)
R prints s squared seventy-three point nought one, divisor n minus one; seventy point nought nine, divisor n. Python agrees: three point eight one, exact three point eight five.
Visual: Generic simulated console verbatim R output lines; ddof trap chips 73.01 versus 70.09; Python sim seal

## B19 (audit, deck F68, F69, F70)
Audit the confident answer. Count the divisor: divisor n sits low by five point seven six here. Recompute, check other tools, and demand yardstick and range before best.
Visual: CROSS rail; MLE unbiased claim crossed; median always claim crossed; Excel VAR.S VAR.P chips

## B20 (extension, deck EXTENSION)
Harder, unanswered. Move the prior guess to fifty-five, so shrinkage becomes nought point eight x bar plus eleven. At mu equals forty-two, does it win, lose, or tie?
Visual: Harder unanswered signpost; prior 40 swaps to 55; option chips win lose tie, question token

## B21 (takeaway, deck F42, F81)
Judge every rule on aim, wobble and price, state the yardstick and theta range, then verify in a second tool.
Visual: Takeaway MSE equation; chips bias variance MSE yardstick second tool with seals; gold rule

## B22 (credits, deck F84)
[silent]
Visual: Credits: logo plate y=1.35, FlippedStat, Department of Statistics and Data Science, The Chinese University of Hong Kong; IMS2 CC BY-SA 3.0 attribution and share-alike lines
