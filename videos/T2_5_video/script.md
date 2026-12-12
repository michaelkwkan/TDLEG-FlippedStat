# Script — T2_5_video: Precisely Wrong (Topic 2.5 Bias, rebuild v5)

One insight only: measurement bias shifts the centre, so repetition through the same flawed process tightens scatter around the wrong value and RMSE flattens at the bias floor. Synthetic labels preserved; no gated answers; no website link.

## B00 (title, 4.0s, deck fs25-10, fs25-11)

[No narration. Ambient bed.]

*Visual:* Title: Precisely Wrong, Topic 2.5 Bias, soft pill logo plate y=-1.15

## B01 (hook, 16.6s, deck fs25-10, fs25-11)

A roadside sensor in this invented example keeps reporting twenty-nine when the air truly sits at twenty. Collect ten thousand readings from it. Does the average finally crawl back to twenty, or does it settle somewhere else?

*Visual:* Synthetic signpost; sensor gauge, true 20 token vs recorded 29 token, reading tokens stream in

## B02 (predict, 15.6s, deck fs25-predict-bias-types, fs25-11)

Pause and commit. More readings: does repetition repair a shifted instrument, or merely repeat its shift more precisely? Choose before any token moves.

*Visual:* Predict card; wrench icon vs stacking tokens, ? token arcs between them

## B03 (build, 21.2s, deck fs25-10, fs25-11)

Here is the synthetic rule. Each recorded value equals one point two multiplied by the true concentration, plus five. Ten becomes seventeen, twenty becomes twenty-nine, and thirty becomes forty-one. Every level is pushed upward, though not by an identical amount.

*Visual:* Synthetic calibration lines; true tokens 10/20/30 travel up shift segments to 17/29/41

## B04 (build, 20.8s, deck fs25-11)

Now average those three recorded values. Seventeen, twenty-nine and forty-one give twenty-nine. Their true counterparts average twenty, so this little mean sits nine units too high. Nothing cancelled, because every input carried an upward push.

*Visual:* Recorded tokens arc to mean marker 29; true mean marker 20; +9 gap bracket grows

## B05 (build, 21.8s, deck fs25-15)

Repeat a flawed measurement and estimates gather around their own displaced centre. Scatter describes how widely individual results spread. Bias describes where that whole cluster is centred. Extra observations can tighten the cluster while leaving its centre stubbornly displaced.

*Visual:* Schematic target theta; estimate dots rain into shifted cluster, cluster contracts around displaced centre

## B06 (formalise, 21.2s, deck fs25-03, fs25-04)

Name the target theta and an estimate theta-hat. Bias equals the expected value of theta-hat, averaged across repetitions of the entire process, minus theta. Positive bias means the process is centred above its target; zero would mean centred correctly.

*Visual:* Bias equation builds term by term with synchronised highlighting; centre marker above theta

## B07 (build, 20.5s, deck fs25-11)

Return to the sensor at a true level of twenty. Ten thousand readings would average near twenty-nine, because random wobble shrinks while the calibration shift remains. The honest repair is recalibration against a trusted reference, not a mountain of identical readings.

*Visual:* Reading tokens stream through sensor gate and shift up; average settles at 29; wrench repair shrinks shift

## B08 (formalise, 20.7s, deck fs25-mse, fs25-18)

Total squared error has two budgets. Its mean squared error splits into variance plus a squared-bias part. Larger samples can buy down the variance budget. Under an unchanged process, it cannot touch the squared-bias budget, however impressive the sample becomes.

*Visual:* MSE equation builds; stacked error bar, variance segment shrinks as n grows, bias-squared segment fixed

## B09 (build, 21.8s, deck fs25-19, fs25-20)

Watch a separate synthetic proportion example. Its bias is three percentage points. Root mean square error starts near zero point zero five eight with one hundred observations, then flattens toward zero point zero three zero, even at one million. That floor is the bias itself.

*Visual:* Synthetic RMSE curve vs log n drawn; point travels and flattens at dashed 0.03 floor

## B10 (build, 18.7s, deck fs25-19, fs25-20)

An unbiased rival behaves differently. By ten thousand observations its root mean square error reaches zero point zero zero five and keeps falling toward zero. Precision alone cannot tell these stories apart; the centre's location does.

*Visual:* Unbiased curve falls through 0.005 at n=10000 toward zero; biased floor ghost remains

## B11 (trap, 20.3s, deck fs25-20, fs25-05, fs25-14)

Here is the trap. A tight cluster, a huge sample and many decimal places can all describe a precisely wrong answer. Before celebrating precision, ask which stage shifted the centre, then repair that stage rather than feeding it more cases.

*Visual:* Cluster tightens away from theta; decimal tokens pile up; leak-stage marker pulses

## B12 (trap, 20.2s, deck fs25-predict-exercises)

Your unanswered variant: an estimator carries bias zero point zero four. As sample size rises from four hundred to ten thousand, can root mean square error drop below zero point zero four? Predict from the floor, then test yourself in the deck.

*Visual:* Variant posed unanswered; floor line 0.04, n tokens multiply 400 to 10000, ? token arcs

## B13 (takeaway, 13.3s, deck fs25-04, fs25-11, fs25-18)

Keep this sentence. Repetition shrinks scatter; only repairing the process moves a biased centre. For a shifted instrument, recalibrate before you accumulate.

*Visual:* Takeaway serif centre stage; wrench nudges displaced centre back toward theta

## B14 (credits, 5.0s, deck fs25-credits2)

[No narration. Ambient bed.]

*Visual:* Credits logo plate y=+1.35 plus FlippedStat by Department of Statistics and Data Science CUHK
