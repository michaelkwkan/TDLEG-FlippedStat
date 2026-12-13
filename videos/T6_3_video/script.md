# Script — T6_3_video (One Rate, Two Jobs)

## B00 (title, 4.0s, deck F2)
(silent)

Visual: Title: One Rate, Two Jobs, Topic 6.3 Poisson distribution and rare events, soft pill logo plate y=-1.15

## B01 (hook, 18.5s, deck F59, F60, F61)
An invented assistant answer sounds certain. It sets lambda to point zero one, subtracts up to six, and declares busy hours almost impossible. Two slips hide there: a rate confused with a chance, and an endpoint shifted by one.

Visual: Illustrative + invented signposts; chips lambda=0.01 and 1-P(X<=6) approx 0; hour window, question token

## B02 (predict, 18.1s, deck F1, F2)
Illustrative clinic switchboard: arrivals average three point two hourly. One operator copes below six. Guess the share of overwhelmed hours: under two percent, near ten percent, or beyond twenty-five? Commit before bars appear.

Visual: Predict signpost; call dots drop into hour window; option chips under 2 / near 10 / over 25 percent

## B03 (build, 15.9s, deck F4, F5)
Poisson counts need a steady pace, arrivals that do not trigger each other, and no simultaneous pile-ups. Lambda also carries its window: three point two hourly differs utterly from three point two daily.

Visual: Three condition locks close; window chips 3.2 per hour versus 3.2 per day contrast

## B04 (build, 16.2s, deck F4)
Here is the pricing rule for each count k. Exponential decay, lambda raised to k, divided by k factorial. Lambda may exceed one because it measures expected arrivals, never a probability.

Visual: MathTex fraction P(X=k)=e^-lambda lambda^k/k! with term chips; lambda>1 allowed seal

## B05 (build, 15.8s, deck F9, F10, F11)
Draw every hourly count. Silence gets point zero four zero eight; two or fewer collect point three seven nine nine. Red bars from six onward total point one zero five four, near ten percent of hours.

Visual: Poisson(3.2) bars k=0..11 grow; red tail k>=6; chips P(X=0), P(X<=2), tail 0.1054

## B06 (build, 17.6s, deck F6, F7, F8)
Lambda performs two jobs simultaneously. Centre equals lambda; variance equals lambda too, so spread is root three point two, about one point seven nine calls. Raising lambda shifts bars rightward and widens them.

Visual: Bars morph lambda=2 to lambda=4; equation E(X)=Var(X)=lambda; SD chip sqrt(3.2)=1.79

## B07 (build, 19.0s, deck F12)
Shrink observation to thirty minutes and expected arrivals halve alongside: lambda becomes one point six. Silence rises to point two zero one nine; four-plus still claims point zero seven eight eight. Rescale first, calculate second.

Visual: Hour window bar shrinks to half; lambda chip 3.2 becomes 1.6; chips P(X=0)=0.2019, P(X>=4)=0.0788

## B08 (build, 17.2s, deck F18, F19, F20, F21, F22)
Chop sixty minutes into many tiny slots, each rarely occupied. Binomial counting then approaches Poisson. With mean fixed at two, one minus two over n, all to n, climbs toward e to minus two.

Visual: Hour bar subdivides 8 to 24 to 60 slots; limit chips n=20/200/2000 values climb to e^-2=0.1353

## B09 (build, 18.1s, deck F17, F23, F24, F25, F26)
Two hundred items, defect chance point zero one: exact tail point zero five one seven, Poisson point zero five two seven. Raise p to point two five and error swells near point zero two six. Small p governs quality.

Visual: Gold MathTex event chip "event: P(X>=5)" appears before the bars and stays up all beat; paired exact vs Poisson bars for three scenarios; error chips 0.001 and 0.026; p labels

## B10 (build, 17.8s, deck F29, F30, F31)
Synthetic daily counts average six point one, yet variance reaches twenty-six point nine. Quiet days overflow expectation, extreme days overflow too, middle days thin out. One fixed rate cannot stretch both ends.

Visual: Observed vs expected grouped bars five bins; both ends highlighted; var/mean=4.42 chip

## B11 (build, 16.4s, deck F32, F33, F35)
Let rate itself wander. Half the days run at one, half at seven: overall centre four, variance thirteen. Extra variance is rate variance. Inflating lambda would drag centre upward, fixing nothing.

Visual: Two-rate day tokens lambda=1 and lambda=7; equation Var=mu+tau^2=4+9=13; inflate-lambda chip crossed

## B12 (build, 24.7s, deck F40, F43, F46, F49, F50, F51, F52)
Generic tools, synthetic clinic file. Diagnostics precede probabilities: sixty-three rows, three missing codes, sixty valid hours. Lambda-hat three point two three three three; variance ratio point eight nine five; dispersion stays quiet. Survival at five returns point one zero nine two.

Visual: Simulated generic chat ingredients; generic console verbatim output lines; sf(5) endpoint seal, ddof=1 chip

## B13 (trap, 18.9s, deck F59, F60, F61)
Audit that confident answer. Lambda means expected count per window, not per-trial chance. Subtracting through six answers seven-or-more; correct tail remains point one zero five four. Rush-hour clustering would still break steadiness.

Visual: CROSS rail; lambda=0.01 crossed to 3.2/hour; 1-P(X<=6)=P(X>=7) crossed; correct 0.1054 seal; rush-hour chip

## B14 (trap, 18.3s, deck EXTENSION (deck F2, F12 scheme))
Harder, unanswered. Watch that same switchboard across two consecutive hours, threshold doubled to twelve. Does overwhelmed share stay near ten percent, shrink, or grow? Predict using lambda's two jobs before calculating.

Visual: Two hour windows side by side; threshold 12 chip; question token; HARDER UNANSWERED signpost

## B15 (takeaway, 16.0s, deck F7, F8, F74)
Carry one fingerprint: lambda names expected count, fixes centre and variance together, and must travel with its window. When variance refuses equality, suspect a wandering rate, not bigger lambda.

Visual: Clinic bars return, tail red; equation E(X)=Var(X)=lambda; gold rule grows

## B16 (credits, 5.0s, deck F77)
(silent)

Visual: Credits: logo plate y=+1.35, FlippedStat by the Department of Statistics and Data Science, The Chinese University of Hong Kong
