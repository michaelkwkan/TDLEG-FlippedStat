# Script — T3_7_video (Topic 3.7 Missing data as a decision) — Who Does the Mean Describe? (v5)

Narration: English TTS avocado_v2:MAI_03 speed 86, Kan's preferred narration route; public release pending Kan. No website link.

Words: 502; planned duration 287.5s.

## B00 (title, 4.0s, deck fs37-predict-rows, fs37-sixty-rows-in-the-file)
[silent title/credits]

## B01 (hook, 18.9s, deck fs37-predict-rows, fs37-sixty-rows-in-the-file)
Sixty students sit in a synthetic file. Sleep is blank or unknown for four; commute carries a minus ninety-nine code for two. Software reports mean sleep, six point nine one hours. Who does that number describe?

## B02 (predict, 17.8s, deck fs37-predict-complete, fs37-predict-filling)
Pause and commit. Delete incomplete rows: does the result speak for all sixty, only for answerers, or can we not tell yet? And filling each gap with the mean — harmless tidy-up, or invented students?

## B03 (build, 22.0s, deck fs37-every-statistic-has-its-own, fs37-every-statistic-has-its-own-cont, fs37-what-the-analysed-n-means, fs37-missing-value-codes-in-the, fs37-example-three-statistics-three-denominators, fs37-how-small-can-the-overlap-2, fs37-reading-the-overlap-bound-no)
First, count who remains. Declare every code before computing: blank, unknown, minus ninety-nine. Sleep keeps fifty-six rows; commute, fifty-eight. Needing both leaves fifty-four: those six incomplete rows are different students. Each statistic carries its own denominator.

## B04 (build, 22.7s, deck fs37-complete-case-analysis-honest-but, fs37-how-complete-cases-can-mislead, fs37-reading-the-constructed-example)
Watch deletion choose its audience. Constructed example: eighty students report sleep averaging seven hours. Twenty stay silent; secretly, by construction, they average five point five. Everyone averages six point seven. Deleting overstates sleep by zero point three.

## B05 (formalise, 26.2s, deck fs37-naming-the-missingness-mechanism-what, fs37-when-are-complete-cases-unbiased, fs37-why-the-sufficient-condition-works, fs37-careful-claims-which-target-do, fs37-what-cannot-be-verified-from)
Call R equals one when a value is seen. Complete cases estimate E of Y given R equals one. Speaking for everybody needs missingness unrelated to Y itself. MCAR depends on nothing; MAR, observed variables; MNAR, Y itself. Unseen values cannot verify independence.

## B06 (build, 24.5s, deck fs37-sensitivity-bounds-say-what-the, fs37-sensitivity-bounds-the-calculation, fs37-sensitivity-bounds-how-to-read)
Instead of guessing four sleep values, price them. Observed sleep totals three hundred eighty-six point eight hours. Suppose each missing value sits from four to ten hours: all low gives six point seven one; all high, seven point one one. Assumption-driven bounds, never a confidence interval.

## B07 (build, 22.8s, deck fs37-medicine-in-sha-tin-8, fs37-clinic-bounds-report-the-assumption)
A synthetic Sha Tin clinic shows why share matters. Ninety-six of one hundred twenty patients return, averaging eight millimetres of mercury reduction. One in five is missing. If missing reductions lie between minus five and fifteen, everyone could average five point four to nine point four.

## B08 (trap, 22.4s, deck fs37-a-tempting-fix-that-invents, fs37-auditing-the-tempting-fix-n, fs37-the-spike-at-the-mean, fs37-reading-the-manufactured-spike)
Now the seductive repair. Fill four sleep gaps with six point nine one. The mean stays put, so it feels harmless. But four invented students pile into the six-to-seven-hour bin: nineteen becomes twenty-three. Sample size grows on paper; knowledge does not.

## B09 (formalise, 25.9s, deck fs37-mean-filling-shrinks-the-variance, fs37-mean-filling-shrinks-the-variance-2, fs37-example-the-shrinkage-for-sleep, fs37-false-precision-smaller-sd-bigger, fs37-false-precision-smaller-sd-bigger-cont)
Why does spread shrink? Each invented value sits at the centre, contributing zero squared deviation. Numerator stays thirty-seven point nine six; divisor climbs fifty-five to fifty-nine. Standard deviation falls, zero point eight three one to zero point eight zero two: factor root fifty-five over fifty-nine.

## B10 (trap, 29.5s, deck fs37-finance-in-hong-kong-filling, fs37-a-20-smaller-standard-error)
Finance makes the trap expensive. A synthetic Hong Kong stock trades forty days, return standard deviation one point two percent, then suspends ten days. Filling suspensions at the mean cuts risk to one point zero seven percent, naive standard error by about twenty percent. Suspension often arrives after bad news: missing returns may be anything but average.

## B11 (trap, 22.1s, deck fs37-what-cannot-be-verified-from, fs37-careful-claims-which-target-do)
Harder, and unanswered. Two synthetic files both report six point nine one hours from fifty-six of sixty rows. In one, gaps are random; in the other, the shortest sleepers refuse. Must both full-file means agree? What extra evidence could separate them?

## B12 (takeaway, 23.7s, deck fs37-recording-the-missing-data-decision, fs37-what-to-do-instead, fs37-the-honest-workflow-step-by, fs37-scoped-interpretation-estimate-n-assumption)
Keep three companions together: estimate, analysed n, assumption. Six point nine one hours; fifty-six of sixty; bounds six point seven one to seven point one one, range stated. Dropping chooses who speaks. Filling invents speakers. Honest analysis says which.

## B13 (credits, 5.0s, deck fs37-credits)
[silent title/credits]
