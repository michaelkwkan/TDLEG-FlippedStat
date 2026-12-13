# Script — T6_5_video (Standardising Is Not Normalising)

## B00 (title, 4.0s, deck F4)
(silent)

Visual: Title: Standardising Is Not Normalising, Topic 6.5 The normal distribution, soft pill logo plate y=-1.15

## B01 (hook, 16.6s, deck F63)
An invented assistant answer claims sixty heads is barely unusual: mean fifty, spread fifty, tail forty-two percent. One swapped ingredient inflates everything. Watch where that fifty belongs.

Visual: Illustrative + invented signposts; AI claim chips mean 50 / SD 50 / tail 0.42; bell squeezed wide, question mark

## B02 (predict, 16.9s, deck F1, F2, F3)
Illustrative exam model first. Mean sixty-five, spread eight, your mark seventy-eight. Roughly what share sits underneath: eighty, ninety, or ninety-five percent? Lock a guess before curves appear.

Visual: Illustrative signpost; score token 78 above mean 65 marker; predict chips 80% / 90% / 95%

## B03 (build, 18.1s, deck F4, F5, F6)
A bell is pinned by centre and width. Slide mu, everything travels; widen sigma, shoulders spread while total shaded mass stays one. Peak height nought point three nine eight nine is crowding, never probability alone.

Visual: Bell curve slides with mu then squeezes/stretches with sigma, unit-area seal; phi(0)=0.3989 height arrow crossed as probability

## B04 (build, 17.8s, deck F7, F8, F9, F10)
Standardising relabels distance. Seventy-eight minus sixty-five, divided by eight, gives z equals one point six two five. Right-hand shaded slice: five point two one percent. Underneath: ninety-four point seven nine.

Visual: Marks axis morphs to z axis; fraction-bar equation z=(78-65)/8=1.625 term-highlighted; tail shade fills, area 0.0521, below 0.9479

## B05 (build, 17.7s, deck F11, F15, F16)
Widen a symmetric window around centre. One sigma traps sixty-eight point two seven percent; two, ninety-five point four five; three, ninety-nine point seven three. Mirror symmetry flips left tails into right tails.

Visual: Central bands expand +-1/2/3 sigma with exact percentages; left tail shade mirrors to right, Phi(-z)=1-Phi(z)

## B06 (build, 18.1s, deck F17, F18, F19, F61)
Run the machine backwards for cutoffs. Keeping ninety percent underneath needs z one point two eight one six, hence seventy-five point two five marks. Bottom decile instead gives fifty-four point seven five: direction matters.

Visual: Shade fills to 90% then boundary slides to 75.25; quantile equation x90=65+8(1.2816); bottom-decile 54.75 chip crossed

## B07 (build, 17.8s, deck F20, F21, F22, F23, F24)
Same shading travels. Illustrative bolts miss a two-sigma specification four point five five percent, roughly one in twenty-two. Illustrative returns lose money thirty point eight five percent, yet heavy real tails make that answer shakier.

Visual: Illustrative signpost; bolt spec window 9.90-10.10 with both tails shaded 0.0455; returns bell left tail 0.3085 with heavy-tail ghost

## B08 (build, 19.3s, deck F25, F26)
Invented tests, incompatible rulers. Mei: z one point two, eighty-eight point four nine percentile. Jun: z nought point nine, eighty-one point five nine. Standardising compares positions, provided each bell deserves trust.

Visual: Synthetic + invented signpost; two bells on different scales morph onto one z scale; percentile chips 0.8849 vs 0.8159

## B09 (build, 15.1s, deck F29, F30, F31, F32)
Counts arrive as bars; curves flow continuously. Sixty heads owns fifty-nine point five through sixty point five, so shading begins at its left edge, capturing half that boundary bar.

Visual: Binomial(100,0.5) bars grow, N(50,5^2) curve draws over; bar 60 interval [59.5,60.5] bracketed, tail shade from 59.5

## B10 (build, 17.6s, deck F33, F34, F35, F36)
Exact binomial tail: nought point zero two eight four. Corrected curve: nought point zero two eight seven. Start at sixty, answer drops to nought point zero two two eight. Skewed cases still mislead badly.

Visual: Three value bars exact 0.0284 / corrected 0.0287 / uncorrected 0.0228; skewed Binomial(40,0.1) chip exact 0.0805 vs approx 0.0938 warning

## B11 (build, 20.7s, deck F37, F38, F41, F44, F47, F50, F52, F54, F57, F58)
Pin software down. Synthetic file: thirteen rows, one missing code, twelve valid. Diagnostics first: mean sixty-four point six seven, spread fifteen point eight five; numpy default gives fifteen point one seven. Name tail direction always.

Visual: Simulated generic chat ingredients (file, -99, tail, quantile); generic console verbatim output lines; pnorm lower vs norm.sf upper chips; Excel FALSE=density crossed

## B12 (trap, 19.9s, deck F54, F55, F56, F90, F91)
Confront model with shipped scores. Centres nearly match; spread almost doubles. Middle band: forty-one point seven percent, not sixty-eight point three. Above seventy-eight: sixteen point seven, not five point two. Matching centre hid mismatched shape.

Visual: Synthetic signpost; model bell vs 12 score dots; centre markers align, spread gauges 8 vs 15.85; middle/above percentage chips contrast

## B13 (build, 18.6s, deck F68, F69, F70, F71, F72, F73)
QQ plotting exposes mismatch. Left end compresses, middle sags, right end stretches; top mark ninety-eight sits at z two point one zero versus one point seven three expected. Straight means compatible, never proven.

Visual: QQ diagonal draws, 12 points land in order bending; top point 98 highlighted z=2.10 vs theo 1.73; straight=compatible seal, proven crossed

## B14 (trap, 19.2s, deck F62, F63, F64, F65, F66, F67)
Audit the opening claim. Binomial variance is twenty-five, spread five, never fifty. Corrected tail nought point zero two eight seven hugs exact nought point zero two eight four. Approximation improves; exactness never arrives.

Visual: CROSS rail; SD=50 chip crossed, Var=25 SD=5 equation; corrected vs exact chips sealed; exact-for-large-n claim crossed

## B15 (trap, 16.6s, deck EXTENSION (deck F6, F10 scheme))
Harder, unanswered. Keep centre sixty-five, double sigma to sixteen, keep mark seventy-eight. Does upper tail grow, shrink, or stay put, and roughly by what factor? Predict before touching software.

Visual: Bell stretches sigma 8 to 16 around 65, mark 78 fixed, tail shade question; grow/shrink/stay chips, HARDER UNANSWERED

## B16 (takeaway, 16.1s, deck F8, F19, F56, F73)
Carry one picture: standardising moves the ruler, shading gives probability, reversing gives cutoff. None creates bell shape. Check spread, tails, QQ bend before believing elegant decimals.

Visual: Bell with tail shade and cutoff marker settle; gold rule grows; takeaway lines

## B17 (credits, 5.0s, deck F87)
(silent)

Visual: Credits: logo plate y=+1.35, FlippedStat by the Department of Statistics and Data Science, The Chinese University of Hong Kong; IMS2 Ch.13 CC BY-SA 3.0 attribution + adaptation shared under same licence (B08 two-tests)
