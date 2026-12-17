<section class="lesson" data-topic="6.3">

  <h2>6.3 Poisson Distribution and Rare Events</h2>

  <div class="fs15-deck">Companion slides for Topic 6.3 (Poisson Distribution and Rare Events): <a href="slides/topics/W06/T6_3/main.pdf">slides (PDF)</a> · <a href="slides/topics/W06/T6_3/main-selfstudy.pdf">self-study version with answers (PDF)</a></div>
  <p>Lesson video: <a href="https://youtu.be/yj4tYgaMJmQ" target="_blank" rel="noopener">Watch on YouTube ↗</a></p>

  <p>
    Topic 6.2 counted successes out of a fixed number of trials: so many
    passengers, so many items, so many calls resolved or not. This topic
    counts something different — events that simply arrive. Calls reach a
    switchboard, messages reach a help desk, seedlings appear in a quadrat,
    and nobody decided in advance how many chances there would be. There is
    no fixed number of trials to count from, so the binomial machinery of
    6.2 does not fit, and a new model is needed.
  </p>

  <p><strong>Study time: about 340 minutes.</strong></p>

  <p>
    The question that runs through this chapter comes along too: what does
    the new model promise, and how would we know if it broke that promise?
    For the Poisson model the promise is unusually sharp — its mean and its
    variance are the same number — and the whole topic is built around
    checking that promise against real counts. By the end of it you will
    know how to compute Poisson probabilities, when a Poisson count is a
    good stand-in for a binomial one, and what to conclude when real data
    refuse the model altogether.
  </p>

  <h3>6.3.1 Rate Parameter</h3>

  <p>
    <strong>Predict first.</strong> A clinic switchboard averages 3.2 calls
    per hour, and six or more calls in an hour is the point at which one
    operator is overwhelmed. Before any formula, predict: in what percentage
    of hours will six or more calls arrive — under 2%, about 10%, or over
    25%? Keep your answer; this section tests it.
  </p>

  <p>
    The switchboard question has no fixed number of trials. The calls
    arrive in continuous time, and in principle any count — 0, 1, 2, and so
    on — is possible during the hour. What is needed is a probability model
    for a count of events in a fixed window of time, and the Poisson
    distribution is that model, provided the events arrive at a steady
    average rate and independently of one another.
  </p>

  <div class="callout definition">
    <strong>Definition.</strong> A count \(X\) has a Poisson distribution
    with rate parameter \(\lambda \gt 0\), written \(X \sim \text{Poisson}(\lambda)\),
    when the probability of each possible count \(k\) is given by the
    Poisson probability mass function below. The parameter \(\lambda\) is
    the expected number of events in the window.
  </div>

  <p>
    The probability of observing exactly \(k\) events is:
  </p>

  <div class="fsaeq">
\[
P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!},
\qquad k=0,1,2,\ldots
\]
  </div>

  <p>
    Here \(e \approx 2.718\) is the base of the natural logarithm. Notice
    that \(\lambda\) is a mean count rather than a probability, so it may
    exceed 1: a rate of 3.2 calls per hour is perfectly ordinary, while a
    probability of 3.2 would be nonsense. The same formula counts events in
    a fixed interval of time or of space — calls per hour, typos per page,
    goals per match, seedlings per square metre of ground, admissions per
    night, claims per policy-year — because in each case the window is fixed
    in advance and the count is what varies.
  </p>

  <p>
    The model rests on three conditions, and they are assumptions to check
    against the setting, not facts to assert. The events must occur at a
    constant rate, they must occur independently of one another, and two
    events must never occur at exactly the same instant. Under those
    conditions the expected count is proportional to the length of the
    window, which is why halving the window halves \(\lambda\) later in
    this section. A rate of 3.2 calls per hour and a rate of 3.2 calls per
    day describe very different models, so \(\lambda\) must always carry
    its window with it.
  </p>

  <p>
    A useful mental picture is raindrops falling onto a paving stone.
    Imagine standing outside with a bucket and counting how many drops land
    inside during one minute. You are not counting a fixed number of
    opportunities; events arrive over time, and the Poisson model asks how
    many arrivals occur in the interval, summarising the whole process with
    the average rate \(\lambda\).
  </p>

  <p>
    The picture breaks when the rain itself changes. A sudden downpour
    halfway through the minute means the rate is no longer constant, and
    counts from the quiet part and counts from the downpour are being mixed
    together under one \(\lambda\). The remedy is not to abandon the model
    but to split the time into periods that each have their own steady rate,
    and to give each period its own \(\lambda\).
  </p>

  <p>
    One feature makes the Poisson distribution easy to recognise: its mean
    and its variance are both equal to \(\lambda\).
  </p>

  <div class="fsaeq">
\[
E[X]=\lambda
\]

\[
Var(X)=\lambda
\]

\[
SD(X)=\sqrt{\lambda}
\]
  </div>

  <p>
    That equality is the fingerprint of the Poisson model, and also its most
    testable prediction. Section 6.3.3 is entirely about data that refuse
    to satisfy it. The shape follows the same single number: at small
    \(\lambda\) the distribution is strongly right-skewed, piling up near
    zero with a long tail to the right, and as \(\lambda\) grows it becomes
    increasingly bell-shaped, centred higher and spread wider, because the
    centre and the spread both grow with \(\lambda\). Even at \(\lambda = 4\),
    counts of 8 or more still have probability about 0.05, so a Poisson
    count is never simply "about \(\lambda\), give or take nothing".
  </p>

  <div class="callout note">
    <strong>Interactive widget.</strong> Slide \(\lambda\) slowly from 0.5
    up to 10 and watch the bars change character. At which value does the
    shape stop looking like a decaying tail and start to look like a bell,
    and what is happening to the centre and the spread as \(\lambda\) grows?
    The display also overlays Binomial(30, 0.1) dots on the Poisson(3)
    bars: both have mean 3, and the two sit close together. At
    \(\lambda = 3\) the display reads \(P(X = 0) = 0.0498\) and
    \(P(X \ge 8) = 0.0119\).
  </div>

  <p>
    Always state the interval before using \(\lambda\). If a rate is quoted
    per hour and the question asks about half an hour, or about two hours,
    the rate must be rescaled in proportion to the interval.
  </p>

  <div class="fsaeq">
\[
\lambda_{\text{new}}
=
\lambda_{\text{old}}
\times
\frac{\text{new interval}}{\text{old interval}}
\]
  </div>

  <div class="callout warning">
    <strong>Common mistake.</strong> Students often use an hourly
    \(\lambda\) for a half-hour or two-hour question without adjustment.
    The interval determines the value of \(\lambda\): a rate of 3 calls per
    hour becomes \(\lambda = 6\) over a two-hour shift and \(\lambda = 1.5\)
    over half an hour. Forgetting to rescale is the commonest Poisson slip.
  </div>

  <h4>Worked Example: Help Desk, λ = 3 per Hour</h4>

  <p>
    Suppose a campus help desk receives an average of 3 calls per hour, and
    let \(X\) be the number of calls in one hour. The probability of a
    completely quiet hour is:
  </p>

  <div class="fsaeq">
\[
P(X=0)
=
\frac{e^{-3}3^0}{0!}
=
e^{-3}
=
0.0498
\]
  </div>

  <p>
    There is about a 5% chance of an hour with no calls at all. The
    probability of exactly two calls is:
  </p>

  <div class="fsaeq">
\[
P(X=2)
=
\frac{e^{-3}3^2}{2!}
=
0.2240
\]
  </div>

  <p>
    For a tail probability, the complement rule does the heavy lifting,
    because the event "8 or more calls" contains infinitely many possible
    counts. The probability of receiving at least 8 calls is:
  </p>

  <div class="fsaeq">
\[
P(X\ge8)=1-P(X\le7)=0.0119
\]
  </div>

  <p>
    Only about one hour in a hundred is that busy. Over a two-hour shift
    the rate doubles to \(\lambda = 6\), and the probability of no calls at
    all in the two hours falls to \(e^{-6} = 0.0025\).
  </p>

  <h4>Worked Example: Clinic Switchboard, λ = 3.2 per Hour</h4>

  <p>
    Now the switchboard from the opening prediction. Suppose the number of
    calls in one hour is \(X\), following a Poisson(3.2) distribution, so
    the mean rate is 3.2 calls per hour. Three probabilities settle the
    staffing question: no calls, at most two calls, and six or more calls.
    The first two come straight from the probability mass function; the
    third needs the complement rule, because the event \(\{X \ge 6\}\)
    contains infinitely many possible counts.
  </p>

  <div class="fsaeq">
\[
P(X=0)=e^{-3.2}=0.0408
\]

\[
P(X\le2)=e^{-3.2}\left(1+3.2+\frac{3.2^{2}}{2}\right)=0.3799
\]

\[
P(X\ge6)=1-P(X\le5)=1-0.8946=0.1054
\]
  </div>

  <p>
    About 10.5% of hours bring six or more calls — so the opening prediction
    of "about 10%" was the right one, and the "under 2%" and "over 25%"
    guesses were both a long way out. The standard deviation of the hourly
    count is \(\sqrt{3.2} \approx 1.79\) calls, which says that an hour with
    six calls, nearly three calls above the mean, is unusual but far from
    impossible. A chart of this distribution colours the bars for six or
    more calls differently: those bars sum to 0.1054, the complement
    calculation drawn as area, about one hour in ten overwhelming one
    operator under this model.
  </p>

  <p>
    Halving the window halves \(\lambda\). In half an hour the count follows
    a Poisson(1.6) distribution, the probability of no calls rises to
    \(P(X = 0) = e^{-1.6} = 0.2019\), and the probability of four or more
    calls in that half hour is \(P(X \ge 4) = 0.0788\). The lesson is to
    rescale \(\lambda\) whenever the window changes, and never to reuse the
    old value unchanged.
  </p>

  <h4>Where You Meet It</h4>

  <p>
    In football, goals per team per match are often roughly Poisson with
    \(\lambda\) around 1 to 2, depending on the teams involved, and that
    simple count model is the basis of many score-prediction models:
    estimate each side's \(\lambda\), and the probabilities of 0, 1, 2 or
    more goals follow from the formula above. In public health, rare-disease
    cases per district per year are the same kind of count: a large
    population, each member rarely affected, and a small mean count per
    district. In insurance, the number of claims per policy per year is the
    classic Poisson count, with \(\lambda\) read as the expected number of
    claims for one policy in one year; pricing then combines that expected
    frequency with the expected cost of a claim.
  </p>

  <h4>Hong Kong Example: Rainy-Hour Help Desk Messages</h4>

  <p>
    During a rainy hour, a campus help desk receives messages at an average
    rate of \(\lambda = 2.4\) messages per hour. If the arrivals follow a
    Poisson process, the number of messages in one hour is
    \(X \sim \text{Poisson}(2.4)\), and the probability of a quiet hour with
    no messages is:
  </p>

  <div class="fsaeq">
\[
P(X=0)=e^{-2.4}=0.0907
\]
  </div>

  <p>
    There is roughly a 9.1% chance of receiving no messages during that
    hour. The probability of five or more messages in the hour is
    \(P(X \ge 5) = 1 - P(X \le 4) = 0.0959\), so about one rainy hour in ten
    is that busy in this model. In a half-hour window the mean count halves
    to \(\lambda = 1.2\), and the probability of no messages in that half
    hour is \(e^{-1.2} = 0.3012\). The mean and the variance are both equal
    to 2.4, because that equality is a defining feature of the Poisson
    distribution. One caution belongs with the example: if a typhoon signal
    makes messages arrive in bursts, the constant-rate assumption fails and
    the Poisson tail would be too thin.
  </p>

  <h4>Checking Whether a Poisson Model Is Plausible</h4>

  <p>
    A useful real-data check comes from the Hong Kong Observatory. Daily
    cloud-to-ground lightning strokes over Hong Kong territory from 2016 to
    2025 are far too bursty for a single \(\lambda\): across 3,653 days,
    2,815 days recorded no strokes at all, the largest daily total was
    14,358 strokes on 6 June 2020, and the mean was 117.9 strokes per day.
    Lightning comes in clusters during storms, so a constant-rate model for
    daily strokes is hopeless.
  </p>

  <p>
    A steadier quantity is the number of days in each June, July and August
    with at least one lightning count. The file
    <code>hk_hko_jja_lightning_days_2016_2025.csv</code> holds those 30
    monthly counts, derived from the official daily totals. They have mean
    17.17 days, median 17 days, sample variance 18.35 and sample SD 4.28,
    so the variance-to-mean ratio is 1.07. The lowest count is 8 days (July
    2022) and the highest is 26 days (August 2018). If a Poisson model is
    reasonable, the SD should be near the Poisson benchmark:
  </p>

  <div class="fsaeq">
\[
SD=\sqrt{17.17}\approx4.14
\]
  </div>

  <p>
    The observed SD of 4.28 is very close to that benchmark, and the
    variance-to-mean ratio of 1.07 sits close to 1, so the data show the
    characteristic Poisson fingerprint. That does not prove the model
    correct, but it is the pattern to hope for before using a Poisson
    distribution — and it is the same check, mean against variance, that
    6.3.3 applies to data that fail it. One caution: a monthly count cannot
    exceed the number of days in the month, so the Poisson tail beyond 30 or
    31 is only an approximation here. This is a teaching illustration, not a
    claim that lightning follows a Poisson process at every time scale or in
    every season.
  </p>

  <h4>When One λ Is Not Enough</h4>

  <p>
    Official Census and Statistics Department live-birth counts illustrate
    an important limitation. The file
    <code>hk_live_births_monthly_115-01012A.csv</code> publishes the monthly
    number of live births in Hong Kong, and the official annual total fell
    from 60,856 in 2016 to 31,053 in 2025. Births are certainly counts, but
    the underlying rate changed substantially over the decade. A single
    \(\lambda\) across the whole period would average together two very
    different situations and give poor predictions at both ends of the
    series. Returning to the raindrop picture, it is like combining
    observations from sunny spells, light showers and heavy storms, then
    pretending the weather never changed. The habit worth keeping is simple:
    one \(\lambda\) per clearly defined set of conditions, and a fresh
    \(\lambda\) whenever the conditions change. Allowing the rate to depend
    systematically on other variables — on the season, the district, or a
    driver's risk profile — leads to generalised linear models, a topic for
    a later course.
  </p>

  <h4>R, Python and Excel</h4>

  <p>
    The following calculations reproduce the help-desk, clinic and
    rainy-hour probabilities. The R functions are <code>dpois</code> for a
    single probability and <code>ppois</code> for a cumulative probability;
    <code>lower.tail = FALSE</code> asks for the upper tail directly.
  </p>

  <pre class="r-code"># Help desk: lambda = 3 calls per hour
lambda <- 3
dpois(0, lambda)
dpois(2, lambda)
ppois(7, lambda, lower.tail = FALSE)
dpois(0, 2 * lambda)   # two-hour shift</pre>

  <pre class="r-output">[1] 0.04978707
[1] 0.2240418
[1] 0.0119045
[1] 0.002478752</pre>

  <pre class="r-code"># Clinic switchboard: lambda = 3.2 calls per hour
lambda_clinic <- 3.2
dpois(0, lambda_clinic)
ppois(2, lambda_clinic)
ppois(5, lambda_clinic, lower.tail = FALSE)
sqrt(lambda_clinic)
dpois(0, lambda_clinic / 2)   # half-hour window
ppois(3, lambda_clinic / 2, lower.tail = FALSE)</pre>

  <pre class="r-output">[1] 0.0407622
[1] 0.3799037
[1] 0.1054081
[1] 1.788854
[1] 0.2018965
[1] 0.07881349</pre>

  <pre class="r-code"># Rainy-hour help desk: lambda = 2.4 messages per hour
lambda_hk <- 2.4
dpois(0, lambda_hk)
ppois(4, lambda_hk, lower.tail = FALSE)
dpois(0, lambda_hk / 2)   # half-hour window</pre>

  <pre class="r-output">[1] 0.09071795
[1] 0.09586859
[1] 0.3011942</pre>

  <h4>Python Counterpart</h4>

<pre><code>from scipy.stats import poisson

for label, lam in [("help desk", 3), ("clinic", 3.2),
                   ("rainy-hour help desk", 2.4)]:
    print(f"--- {label} (lambda = {lam}) ---")
    print(f"P(X = 0) = {poisson.pmf(0, lam):.4f}")
print(f"clinic P(X <= 2) = {poisson.cdf(2, 3.2):.4f}  "
      f"P(X >= 6) = {poisson.sf(5, 3.2):.4f}  SD = {3.2 ** 0.5:.4f}")
print(f"clinic half-hour P(X = 0) = {poisson.pmf(0, 1.6):.4f}  "
      f"P(X >= 4) = {poisson.sf(3, 1.6):.4f}")
print(f"HK P(X >= 5) = {poisson.sf(4, 2.4):.4f}  "
      f"half-hour P(X = 0) = {poisson.pmf(0, 1.2):.4f}")</code></pre>

  <pre class="r-output">--- help desk (lambda = 3) ---
P(X = 0) = 0.0498
--- clinic (lambda = 3.2) ---
P(X = 0) = 0.0408
--- rainy-hour help desk (lambda = 2.4) ---
P(X = 0) = 0.0907
clinic P(X <= 2) = 0.3799  P(X >= 6) = 0.1054  SD = 1.7889
clinic half-hour P(X = 0) = 0.2019  P(X >= 4) = 0.0788
HK P(X >= 5) = 0.0959  half-hour P(X = 0) = 0.3012
</pre>

  <p>
    In Excel the same probabilities come from
    <code>=POISSON.DIST(0,3,FALSE)</code> for exactly 0 calls at
    \(\lambda = 3\), and <code>=1-POISSON.DIST(7,3,TRUE)</code> for 8 or
    more calls: the third argument <code>FALSE</code> gives a single
    probability, <code>TRUE</code> gives the cumulative probability up to
    and including the stated count.
  </p>

  <div class="workbench">
    <strong>WebR workbench task.</strong>
    <ol>
      <li>Run the help-desk code above.</li>
      <li>Change \(\lambda\) from 3 to 4.</li>
      <li>Calculate \(P(X = 0)\) and \(P(X \ge 8)\) for the new rate, and
      check your answers against 0.0183 and 0.0511.</li>
      <li>Explain in words how increasing \(\lambda\) changes both the
      centre and the spread of the distribution.</li>
      <li>Verify every probability using Excel or Python.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>Ask Copilot to draft it for you.</strong> Ask Copilot to draft
    Python code using <code>scipy.stats.poisson</code> that prints a table
    of \(P(X = k)\) for \(k = 0, 1, \ldots, 10\) when \(\lambda = 3\), plus
    \(P(X \ge 8)\), with Excel equivalents as comments using
    <code>POISSON.DIST</code>. Before running anything, read the draft and
    check two things: is \(P(X \ge 8)\) computed as
    <code>poisson.sf(7, 3)</code> or as <code>1 - poisson.cdf(7, 3)</code> —
    both are correct, and both use 7, not 8 — and does Excel use
    <code>=POISSON.DIST(k,3,FALSE)</code> for the probability of exactly
    \(k\) events? Run the draft and compare every value with the R output
    above, number by number.
  </div>

  <div class="practice">
    <h4>Quick Check</h4>

    <p><strong>Q1.</strong> For a Poisson distribution, the variance equals:</p>

    <ul>
      <li>λ²</li>
      <li>√λ</li>
      <li>λ</li>
      <li>1</li>
    </ul>

    <p><strong>Try 1.</strong> Typos occur at a rate of 0.5 per page. What is the probability
    that a four-page essay contains no typos?</p>

    <p><strong>Exercise 1.</strong> Messages arrive according to a Poisson process with rate
    \(\lambda = 2.5\) messages per hour. Find the probability \(P(X = 0)\) of no messages
    in one hour and the probability \(P(X \ge 5)\) of five or more messages in one hour,
    and state the value of \(\lambda\) for a 20-minute window.</p>

    <div class="answers">
      <p><strong>Q1:</strong> λ</p>

      <p>
        <strong>Try 1:</strong> Four pages give λ = 4 × 0.5 = 2.
      </p>

      <div class="fsaeq">
\[
P(X=0)=e^{-2}=0.1353
\]
      </div>

      <p>
        <strong>Exercise 1:</strong> The probability of no messages in one
        hour is \(P(X = 0) = e^{-2.5} = 0.0821\). The probability of five or
        more messages in one hour is \(P(X \ge 5) = 1 - P(X \le 4) = 0.1088\).
        Twenty minutes is a third of an hour, so the rate parameter for that
        window is \(\lambda = 2.5 / 3 = 0.833\).
      </p>
    </div>
  </div>

  <div class="callout extension">
    <p><strong>Extension — Where the mean and variance come from.</strong> Prerequisite: summing an infinite series, and comfort with factorials. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

    <p>
      The fingerprint \(E[X] = Var(X) = \lambda\) is not an assumption; it
      follows from the probability mass function. For the mean, the term
      for \(k = 0\) vanishes, and every remaining term satisfies
      \(k / k! = 1 / (k - 1)!\), so the sum collapses:
    </p>

    <div class="fsaeq">
\[
E[X]=\sum_{k=0}^{\infty}k\,\frac{e^{-\lambda}\lambda^{k}}{k!}
=\lambda e^{-\lambda}\sum_{k=1}^{\infty}\frac{\lambda^{k-1}}{(k-1)!}
=\lambda e^{-\lambda}e^{\lambda}=\lambda
\]
    </div>

    <p>
      The variance needs one more step. The same kind of cancellation gives
      the factorial moment \(E[X(X - 1)] = \lambda^{2}\), and the variance
      identity \(Var(X) = E[X(X - 1)] + E[X] - (E[X])^{2}\) then gives:
    </p>

    <div class="fsaeq">
\[
Var(X)=\lambda^{2}+\lambda-\lambda^{2}=\lambda
\]
    </div>

    <p>
      The full derivation is on the slides. What matters here is the moral:
      one parameter fixes the centre and the spread together, which is why a
      single check — variance against mean — can put the whole model on
      trial in 6.3.3.
    </p>
  </div>

  <p>
    The Poisson model counts events directly, with one rate doing all the
    work. The next section shows that it also emerges uninvited from a
    Binomial model with many trials and a tiny success probability — and the
    mean-equals-variance fingerprint returns in 6.3.3 as the check that
    decides whether the model deserves to be used at all. The count itself
    returns in 6.4.2, where the waiting time between events becomes the new
    random variable.
  </p>

  <h3>6.3.2 Poisson Approximation to the Binomial</h3>

  <p>
    <strong>Predict first.</strong> A production line makes 200 items in
    each batch, and each item is defective with probability 0.01. Predict
    the probability of 5 or more defectives, and predict whether a Poisson
    model with \(\lambda = np = 2\) will give nearly the same answer or a
    visibly different one. Keep your answer; the comparison below tests it.
  </p>

  <p>
    Topic 6.2 gave us the binomial for a fixed number of trials. A binomial
    with a huge \(n\) and a tiny \(p\) — a thousand passengers, each with a
    one-in-a-thousand chance of a lost bag — is awkward to compute term by
    term, and this section shows that the Poisson distribution you have just
    met is an excellent shortcut for exactly that situation.
  </p>

  <div class="callout definition">
    <strong>Law of rare events.</strong> When \(n\) is large, \(p\) is
    small, and the product \(\lambda = np\) stays moderate, the
    Binomial(\(n, p\)) distribution is well approximated by the
    Poisson(\(\lambda\)) distribution.
  </div>

  <div class="fsaeq">
\[
X\sim Binomial(n,p)
\]

\[
\lambda=np
\]

\[
Binomial(n,p)\approx Poisson(\lambda=np)
\]
  </div>

  <p>
    Two common rules of thumb say when the shortcut is safe: either
    \(n \ge 20\) with \(p \le 0.05\), or \(n \ge 100\) with \(np \le 10\).
    Treat them as guardrails rather than laws — what matters is that \(p\)
    is small enough for the binomial variance \(np(1 - p)\) to be barely
    distinguishable from its mean \(np\).
  </p>

  <p>
    The approximation works because the binomial mean is \(np\) and the
    binomial variance is \(np(1 - p)\), and when \(p\) is very small the
    factor \((1 - p)\) is almost 1:
  </p>

  <div class="fsaeq">
\[
E[X]=np
\]

\[
Var(X)=np(1-p)\approx np
\]
  </div>

  <p>
    The binomial therefore begins to resemble a Poisson distribution with
    \(\lambda = np\) — the Poisson fingerprint, mean equal to variance,
    emerging from the binomial itself. The same idea explains the link back
    to the clinic: slice one hour into many tiny intervals, and if each tiny
    interval rarely contains a call, then the binomial count of occupied
    intervals tends to a Poisson count as the slicing becomes finer.
  </p>

  <div class="callout extension">
    <p><strong>Extension — The night-lights picture.</strong> Prerequisite: the law of rare events and the binomial variance \(np(1-p)\) above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

    <p>
      The Poisson approximation is like seeing a city's night lights from a
      plane: you cannot count the individual windows, which play the role of
      the \(n\) trials, but the overall brightness, which plays the role of
      \(\lambda\), tells you what you need to know about how many lights are
      on. Close up, the picture breaks: with few trials or a larger \(p\),
      the individual windows matter, each success removes a noticeable share
      of the remaining chances, and the approximation blurs. That is why the
      rules of thumb insist on a small \(p\), not merely a large \(n\).
    </p>
  </div>

  <h4>How Good Is It? Exact Versus Poisson</h4>

  <p>
    The approximation is at its best when \(p\) is genuinely small. With
    \(n = 200\) and \(p = 0.01\), so \(\lambda = 2\), the exact binomial
    \(P(X \ge 5)\) is 0.0517 against a Poisson 0.0527 — an error of about
    0.001, negligible for any decision the probability might inform, and the
    opening prediction of "nearly the same answer" was right. With
    \(n = 50\) and \(p = 0.10\), so \(\lambda = 5\), the exact value is
    0.5688 against a Poisson 0.5595. But with \(n = 20\) and \(p = 0.25\),
    still \(\lambda = 5\), the exact value is 0.5852 against the same
    Poisson 0.5595 — an error of about 0.026, large enough to matter. The
    quality of the approximation is governed by how small \(p\) is, and not
    merely by how large \(n\) is. The diagnostic is visible in the
    variances: when \(p = 0.25\) the Poisson variance is \(1 / (1 - p) =
    1.33\) times too large, and the corresponding standard deviation is
    1.15 times too large, while when \(p = 0.01\) the variance ratio is
    only 1.01 and the standard deviation ratio only 1.005. A chart of the
    three pairs of bars tells the same story: in the first pair the bars
    are indistinguishable (0.0517 versus 0.0527), and in the third pair the
    gap is 0.026. Whenever the exact binomial probability is computable,
    compute it and compare it with the approximation instead of trusting
    the rule of thumb blindly.
  </p>

  <div class="callout note">
    <strong>Interactive widget.</strong> Compare each pair of bars,
    binomial against Poisson, one count at a time. Where is the biggest
    difference between the two distributions, and is it large enough to
    change any probability you would actually report?
  </div>

  <h4>Worked Example: Lost Bags</h4>

  <p>
    Suppose 1,000 passengers each have a 0.001 probability of losing a bag.
    The expected number of lost bags is:
  </p>

  <div class="fsaeq">
\[
\lambda=np=(1000)(0.001)=1
\]
  </div>

  <p>
    Compare the probability of at least three lost bags. The exact binomial
    value is 0.0802 and the Poisson approximation is 0.0803 — the difference
    is negligible for most practical purposes. A chart of the two
    distributions side by side shows the bars nearly identical, which is the
    law of rare events in action. One caution belongs with every such
    comparison: the approximation error is only one source of error in the
    final answer, and it is usually not the largest. If \(p\) had been
    estimated from a small pilot batch, the uncertainty in that estimate
    would move the answer by much more than the approximation error does, so
    always ask which source of error dominates before spending effort on
    refining the smallest one.
  </p>

  <h4>Where You Meet It</h4>

  <p>
    Manufacturing quality control often uses this approximation. If 10,000
    microchips each have probability 0.0003 of being defective, the expected
    count is \(\lambda = (10000)(0.0003) = 3\), so instead of evaluating a
    large binomial distribution directly, the count is described by a
    Poisson(3) distribution. Another classic historical example is the
    distribution of horse-kick deaths in Prussian army corps, one of the
    best-known early illustrations of the law of rare events. Keep the
    situation in mind, because the coding lab at the end of this week is
    built on exactly it: a very large number of trials, a very small
    probability, and a judgement about whether an observed count is
    surprising.
  </p>

  <div class="callout note">
    <strong>Ask Copilot, then audit it.</strong> An AI tool was asked about
    the clinic setting and answered: "With \(p = 0.01\) the count is
    Poisson with \(\lambda = 0.01\), so \(P(X \ge 6) = 1 - P(X \le 6)
    \approx 0\). Six calls essentially never happen." That answer is wrong
    twice over. First, \(\lambda\) is a mean count per window, never the
    per-trial probability \(p\): the clinic mean is 3.2 calls per hour.
    Second, \(1 - P(X \le 6)\) equals \(P(X \ge 7)\), not \(P(X \ge 6)\);
    the correct tail is \(P(X \ge 6) = 1 - P(X \le 5) = 0.1054\), as in
    6.3.1. A spreadsheet check with <code>POISSON.DIST</code> must
    reproduce 0.1054, and the defensible claim is only that, under a
    Poisson(3.2) model, about 10.5% of hours have six or more calls — not a
    promise about what this particular clinic will experience.
  </div>

  <div class="practice">
    <h4>Quick Check</h4>

    <p><strong>Q1.</strong> The Poisson approximates the Binomial when:</p>

    <ul>
      <li>n large, p small</li>
      <li>n small, p large</li>
      <li>p = 0.5</li>
      <li>n = λ</li>
    </ul>

    <p><strong>Try 1.</strong> Let n = 500 and p = 0.004. Approximate P(X = 0).</p>

    <p><strong>Exercise 2.</strong> A classmate models the number of defective items among
    \(n = 20\) items with defect probability \(p = 0.25\) by a Poisson(5) distribution,
    justifying this by saying that \(np = 5\). Use the comparison above to
    explain what the error is and how large the error is for the probability
    \(P(X \ge 5)\).</p>

    <div class="answers">
      <p><strong>Q1:</strong> n large, p small</p>

      <p>
        <strong>Try 1:</strong> λ = np = 2.
      </p>

      <div class="fsaeq">
\[
P(X=0)\approx e^{-2}=0.1353
\]
      </div>

      <p>
        <strong>Exercise 2:</strong> The probability \(p = 0.25\) is not
        small, so the Poisson approximation is not justified here. The
        binomial variance is \(np(1 - p) = 3.75\), whereas the Poisson
        variance is 5, so the approximating distribution is too spread out.
        The exact probability is \(P(X \ge 5) = 0.5852\), whereas the Poisson
        approximation gives 0.5595, so the error is about 0.026. The error
        also lies in the tail direction that matters for the decision, so
        the exact binomial distribution should be used here.
      </p>
    </div>
  </div>

  <div class="callout extension">
    <p><strong>Extension — The limit, step by step.</strong> Prerequisite: limits, and comfort with the binomial probability mass function. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

    <p>
      Fix the mean count \(\lambda\) and the count \(k\) whose probability is
      wanted. As the number of trials \(n\) tends to infinity with the
      success probability set to \(p = \lambda / n\), the binomial
      probability converges to the Poisson probability:
    </p>

    <div class="fsaeq">
\[
\binom{n}{k}p^{k}(1-p)^{n-k}
\longrightarrow
\frac{e^{-\lambda}\lambda^{k}}{k!}
\]
    </div>

    <p>
      The proof splits the binomial probability into three factors and takes
      the limit of each separately:
    </p>

    <div class="fsaeq">
\[
\binom{n}{k}\left(\frac{\lambda}{n}\right)^{k}
\left(1-\frac{\lambda}{n}\right)^{n-k}
=
\frac{n(n-1)\cdots(n-k+1)}{n^{k}}
\cdot\frac{\lambda^{k}}{k!}
\cdot\left(1-\frac{\lambda}{n}\right)^{n}
\cdot\left(1-\frac{\lambda}{n}\right)^{-k}
\]
    </div>

    <p>
      The first factor tends to 1 because it is a product of \(k\) terms
      that each tend to 1, and the last factor tends to 1 for the same
      reason. The middle factor tends to \(e^{-\lambda}\), and multiplying
      the three limits together gives the Poisson probability
      \(e^{-\lambda}\lambda^{k}/k!\). The convergence can be watched
      numerically by setting \(\lambda = 2\) and evaluating
      \((1 - 2/n)^{n}\) at increasing values of \(n\): at \(n = 20\) it is
      0.1216, at \(n = 200\) it is 0.1340, and at \(n = 2000\) it is 0.1352,
      closing in on the limiting value \(e^{-2} = 0.1353\), exactly as the
      proof predicts. A chart of the same values against \(n\) on a log
      scale shows the gap to the dashed limit shrinking as \(n\) grows with
      \(np\) fixed. The full argument is on the slides.
    </p>
  </div>

  <p>
    The approximation gives a computational shortcut, and the coding lab at
    the end of the week builds directly on this large-\(n\), small-\(p\)
    setting. The next section asks a more important modelling question: what
    happens when real data refuse to behave like a Poisson distribution at
    all? The approximation returns in 6.7.2, where a learner runs it and
    compares it with the exact answer.
  </p>

  <h3>6.3.3 Overdispersion Warning</h3>

  <p>
    <strong>Predict first.</strong> Weekly admissions average 3.9 but
    their variance is 8.3, while a Poisson model demands variance equal
    to mean. Predict whether a Poisson(4) model will understate or
    overstate the chance of a week with 12 or more admissions — or get it
    about right. Keep your answer; the worked example below tests it.
  </p>

  <p>
    The Poisson model makes a very strong promise:
  </p>

  <div class="fsaeq">
\[
Var(X)=E[X]=\lambda
\]
  </div>

  <p>
    Real datasets often break that promise.
  </p>

  <div class="callout definition">
    <strong>Overdispersion.</strong> Overdispersion occurs when the
    variance of the counts exceeds the mean by more than sampling variation
    can explain, producing more variability than a Poisson model allows.
  </div>

  <p>
    Overdispersion matters because a Poisson model fitted to overdispersed
    data produces confidence intervals that are too narrow and tail
    probabilities that are too small. Ordinary extreme events may
    incorrectly appear impossible — and in risk work that is the dangerous
    direction to be wrong, because the model reassures precisely where it
    should alarm. Three common causes are worth recognising on sight: the
    rate itself varies, as between busy and quiet weeks; the events cluster,
    as cases do in an outbreak; or there are far too many zeros, as when
    most policyholders never claim at all. Each cause breaks a different
    Poisson assumption, so naming the cause is the first step towards a
    better model.
  </p>

  <p>
    A simple first check compares the sample variance with the sample mean:
  </p>

  <div class="fsaeq">
\[
\text{Dispersion ratio}
=
\frac{s^2}{\bar{x}}
\]
  </div>

  <p>
    Values near 1 support a Poisson model. Large values above 1 suggest
    overdispersion. Remedies exist in later modelling topics, including
    quasi-Poisson and negative binomial models, which allow the variance to
    exceed the mean in a controlled way. For now, the professional habit is
    simply to flag overdispersion when it appears, and to say plainly that
    Poisson-based uncertainties would be too small.
  </p>

  <div class="callout extension">
    <p><strong>Extension — One overdispersed sample, looked at closely.</strong> Prerequisite: the dispersion ratio above. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

    <p>
      <strong>Worked example: 20 days of counts (synthetic).</strong>
      Suppose daily counts are observed over 20 days. The observed mean is
      6.1, the observed variance is 26.94, and the ratio of the variance to
      the mean is therefore 4.42, whereas the Poisson model demands that this
      ratio should be 1. A chart of the counts against the numbers expected
      under a Poisson(6.1) model shows the failure in both tails at once:
    </p>

    <table>
      <tr><th>Daily count</th><th>0–2</th><th>3–5</th><th>6–8</th><th>9–11</th><th>12+</th></tr>
      <tr><td>Observed days</td><td>5</td><td>7</td><td>3</td><td>2</td><td>3</td></tr>
      <tr><td>Expected under Poisson(6.1)</td><td>1.15</td><td>7.44</td><td>8.14</td><td>2.82</td><td>0.45</td></tr>
    </table>

    <p>
      The data contain too many quiet days at the low end, where the observed
      bars rise well above the expected bars, and too many extreme days at the
      high end, where they rise above again. The middle of the distribution
      is correspondingly depleted, because the observed days have been pushed
      out towards both extremes. The data are too quiet <em>and</em> too
      extreme for a Poisson model with a single fixed rate, and that pattern
      is the signature of a rate that varies from day to day.
    </p>

    <p>
      The size of the failure can be put on a scale. Under a Poisson model,
      the statistic \((n - 1)s^{2}/\bar{x}\) has mean approximately
      \(n - 1 = 19\) in this setting, but for these counts it takes the value
      \(19 \times 26.94 / 6.1 = 83.9\), whereas a variance-to-mean ratio of
      1.2 would give the much smaller value 22.8. A formal chi-square test
      comes later in the course, but a value of 83.9 against an expected value
      of 19 cannot be waved away as sampling variation.
    </p>
  </div>

  <h4>Worked Example: 156 Weeks of Admissions (Synthetic)</h4>

  <p>
    A synthetic dataset contains weekly admission counts with mean 3.9 and
    variance 8.3:
  </p>

  <div class="fsaeq">
\[
\bar{x}=3.9
\]

\[
s^2=8.3
\]

\[
\frac{8.3}{3.9}=2.13
\]
  </div>

  <p>
    The variance is more than twice the mean, so this dataset is clearly
    overdispersed. The cost shows up in the tail: under a Poisson(4) model
    the probability of 12 or more admissions in a week is 0.0009, about one
    week in 1,000 — yet in the data, 4 of the 156 weeks had 12 or more
    admissions. The model is wrong, not the data, and a Poisson-based
    staffing plan would have under-staffed those bad weeks badly. The
    opening prediction was therefore the first option: the Poisson model
    understates the chance of a very busy week.
  </p>

  <div class="callout note">
    <strong>Interactive widget.</strong> The overdispersion chart compares
    the 156 observed weekly admission counts with the counts expected under
    a Poisson(3.9) model. Where do the bars of the data rise above the
    Poisson line, and where do they fall below it? Which end of the
    distribution does the Poisson model get most wrong — and why is that
    the end that matters most for planning beds and staff?
  </div>

  <h4>Near-Poisson Example (Synthetic, Seed 3)</h4>

  <p>
    Not every dataset fails the check. Ten years of weekly counts, drawn
    with seed 3, have mean 4.00 and variance 3.79:
  </p>

  <div class="fsaeq">
\[
\bar{x}=4.00
\]

\[
s^2=3.79
\]

\[
\frac{3.79}{4.00}=0.95
\]
  </div>

  <p>
    This sample is close to the Poisson fingerprint. No weeks recorded 12 or
    more events, while the fitted Poisson model predicts approximately 0.5
    such weeks over the whole 520-week period — 520 × 0.000915 ≈ 0.48 — so the
    agreement is reasonably good. A week-to-week rate-variability simulator
    lets you re-draw samples like this one: with seed 3 it reproduces these
    counts exactly, and with other seeds it shows how much the ratio wobbles
    from sample to sample even when the model is right.
  </p>

  <p>
    Think again about rainfall. A steady drizzle may produce counts that
    behave much like a Poisson process. A weather system that alternates
    between calm periods and intense downpours often produces much more
    variation: the average count may remain unchanged, but the spread
    becomes larger because different weather regimes are being mixed
    together. A Poisson model assumes every raindrop comes from the same
    steady cloud. Overdispersion means the weather itself changes — some
    days it drizzles and some days it pours — so the count in your minute
    depends on which kind of day you happened to pick. Mixing weathers is
    not an error in the data to be cleaned away; it is information about how
    the process really behaves, and a good model needs to represent it.
  </p>

  <h4>What to Do When the Ratio Is Not 1</h4>

  <p>
    Report the ratio and the plot rather than a single verdict word, because
    the evidence should be visible to the reader. Then look for structure:
    different weekday and weekend rates, changing weather, a faulty sensor,
    or events that trigger further events through clustering can all produce
    a varying rate, and modelling the grouping that generates it often
    removes the overdispersion, because each group may be well described by
    its own Poisson rate. Do not "fix" the problem by inflating
    \(\lambda\): a larger value raises the mean as well as the variance,
    and it still forces the variance-to-mean ratio to equal 1, so it would
    under-predict the quiet days even more severely than the original model.
    Ignoring the problem is also costly: the Poisson tails are too small
    when the counts are overdispersed, so an outcome such as 12 or more
    incidents looks rarer than it really is, and the bad days would be
    under-staffed.
  </p>

  <h4>Clinic Calls Analysis (Synthetic)</h4>

  <p>
    The ideas above are now put to work on real teaching data. The file
    <code>clinic_hourly_synthetic.csv</code> holds hourly call counts for a
    clinic switchboard: 63 rows, with 3 missing values coded as −99. The
    analysis starts from an improved prompt, written to the five-clause
    contract from Topic 1.9: it names the file, the count variable, the
    missing-value code, the window and the exact tail definition, and it
    asks for R code (base R: dpois/ppois/qpois) and Python code (pandas,
    NumPy, scipy.stats.poisson) that print rows, missing count and valid
    \(n\) first, then the mean, variance, variance/mean and the Fisher
    dispersion statistic with its chi-square-approximation upper-tail
    p-value, then \(P(X = 0)\), \(P(X \le 2)\), \(P(X \ge 6)\), the
    half-hour \(P(X = 0)\) with \(\lambda\) rescaled, and the 95%
    quantile — stating exactly which endpoint each cumulative function
    includes, and saying what the code cannot check about the constant-rate
    and independence assumptions. A weak prompt such as "Are the clinic
    calls Poisson? What is the chance of 6 or more? Analyse my data." names
    none of those, so the tool must guess, and the commonest guess to get
    wrong is whether \(P(X \ge 6)\) subtracts \(P(X \le 5)\) or \(P(X \le 6)\).
  </p>

  <p>
    The code the prompt produces reads the file, prints the rows and the
    missing count before any statistic, and computes every summary from the
    data. The R code was checked by running it (R 4.3.3, base R only):
  </p>

  <pre class="r-code"># AI-generated code, checked by running (R 4.3.3, base R only)
# Synthetic teaching data only. No randomness, so no seed is needed.
d <- read.csv("data/clinic_hourly_synthetic.csv")
cat(sprintf("R %s | rows read: %d\n", getRversion(), nrow(d)))
cat(sprintf("missing (-99): %d\n", sum(d$calls == -99)))
x <- d$calls[d$calls != -99]              # calls per hour, count
cat(sprintf("valid n: %d\n", length(x)))
lam <- mean(x); s2 <- var(x)              # var() divides by n - 1
cat(sprintf("mean (lambda-hat): %.4f calls/hour\n", lam))
cat(sprintf("variance: %.4f  var/mean: %.4f\n", s2, s2 / lam))
D <- (length(x) - 1) * s2 / lam           # Fisher dispersion statistic
cat(sprintf("dispersion D: %.2f on %d df\n", D, length(x) - 1))
cat(sprintf("chi-square approx. upper-tail p: %.4f\n",
            pchisq(D, length(x) - 1, lower.tail = FALSE)))
cat(sprintf("P(X = 0)  = dpois(0, lam)      = %.4f\n", dpois(0, lam)))
cat(sprintf("P(X <= 2) = ppois(2, lam)      = %.4f\n", ppois(2, lam)))
cat(sprintf("P(X >= 6) = 1 - ppois(5, lam)  = %.4f\n", 1 - ppois(5, lam)))
cat(sprintf("half-hour lambda: %.4f  P(X = 0) = %.4f\n",
            lam / 2, dpois(0, lam / 2)))
cat(sprintf("95%% quantile qpois(0.95, lam) = %d calls\n",
            qpois(0.95, lam)))</pre>

  <pre class="r-output">R 4.3.3 | rows read: 63
missing (-99): 3
valid n: 60
mean (lambda-hat): 3.2333 calls/hour
variance: 2.8938  var/mean: 0.8950
dispersion D: 52.80 on 59 df
chi-square approx. upper-tail p: 0.7018
P(X = 0)  = dpois(0, lam)      = 0.0394
P(X <= 2) = ppois(2, lam)      = 0.3730
P(X >= 6) = 1 - ppois(5, lam)  = 0.1092
half-hour lambda: 1.6167  P(X = 0) = 0.1986
95% quantile qpois(0.95, lam) = 6 calls</pre>

  <p>
    The Python counterpart is the same analysis in the other language, and
    its output was verified by running it (Python 3.12.3, scipy 1.11.4):
  </p>

<pre><code># AI-generated code, checked by running (Python 3.12.3)
# Synthetic teaching data only. No randomness, so no seed is needed.
import platform
import numpy as np, pandas as pd
from scipy.stats import poisson, chi2
print(f"Python {platform.python_version()} | scipy poisson")
d = pd.read_csv("data/clinic_hourly_synthetic.csv")
print(f"rows read: {len(d)}")
print(f"missing (-99): {(d.calls == -99).sum()}")
x = d.loc[d.calls != -99, "calls"].to_numpy()   # calls per hour
print(f"valid n: {len(x)}")
lam = x.mean(); s2 = x.var(ddof=1)  # numpy default ddof=0 differs!
print(f"mean (lambda-hat): {lam:.4f} calls/hour")
print(f"variance: {s2:.4f}  var/mean: {s2 / lam:.4f}")
D = (len(x) - 1) * s2 / lam         # Fisher dispersion statistic
print(f"dispersion D: {D:.2f} on {len(x) - 1} df")
print(f"chi-square approx. upper-tail p: {chi2.sf(D, len(x)-1):.4f}")
print(f"P(X = 0)  = poisson.pmf(0, lam) = {poisson.pmf(0, lam):.4f}")
print(f"P(X <= 2) = poisson.cdf(2, lam) = {poisson.cdf(2, lam):.4f}")
print(f"P(X >= 6) = poisson.sf(5, lam)  = {poisson.sf(5, lam):.4f}")
print(f"half-hour lambda: {lam/2:.4f}  P(X = 0) = "
      f"{poisson.pmf(0, lam/2):.4f}")
print(f"95% quantile poisson.ppf(0.95, lam) = "
      f"{int(poisson.ppf(0.95, lam))} calls")</code></pre>

  <pre class="r-output">Python 3.12.3 | scipy poisson
rows read: 63
missing (-99): 3
valid n: 60
mean (lambda-hat): 3.2333 calls/hour
variance: 2.8938  var/mean: 0.8950
dispersion D: 52.80 on 59 df
chi-square approx. upper-tail p: 0.7018
P(X = 0)  = poisson.pmf(0, lam) = 0.0394
P(X <= 2) = poisson.cdf(2, lam) = 0.3730
P(X >= 6) = poisson.sf(5, lam)  = 0.1092
half-hour lambda: 1.6167  P(X = 0) = 0.1986
95% quantile poisson.ppf(0.95, lam) = 6 calls
</pre>

  <p>
    Reading the output, the diagnostics come first: 63 rows were read, 3
    were missing (−99), and the valid sample size is \(n = 60\) hourly
    counts — every later number rests on those counts. The estimate is
    \(\hat\lambda = 3.2333\) calls per hour, close to the 3.2 of the worked
    example in 6.3.1, with variance 2.8938 and variance-to-mean ratio 0.8950:
    near the Poisson value 1, and slightly under it. The Fisher dispersion
    statistic is:
  </p>

  <div class="fsaeq">
\[
D=\frac{(n-1)s^2}{\bar{x}}
\]
  </div>

  <p>
    Under a Poisson model, \(D\) is approximately distributed as
    \(\chi^2\) with \(n - 1\) degrees of freedom. Here \(D = 52.80\) on 59
    df, with an upper-tail p-value of 0.7018: no evidence against a Poisson
    model, which is a statement about compatibility, not proof that the rate
    is constant. Under Poisson(3.2333), \(P(X = 0) = 0.0394\),
    \(P(X \le 2) = 0.3730\) and \(P(X \ge 6) = 0.1092\); the half-hour rate
    is 1.6167 with \(P(X = 0) = 0.1986\), and the 95% quantile is 6 calls.
    A chart of the 60 observed hours against the hours expected under
    Poisson(3.2333) shows neither end of the distribution in excess, unlike
    the overdispersed daily counts in the Extension box above. Remember that <code>var()</code>
    in R divides by \(n - 1\) when computing the sample variance, while
    NumPy's <code>.var()</code> defaults to dividing by \(n\) — the Python
    code states <code>ddof=1</code> explicitly so the two languages agree,
    and the same check matters whenever results are compared across tools.
  </p>

  <p>
    The three languages agree on the tail once each endpoint is named. In R,
    <code>ppois(k, lam)</code> is \(P(X \le k)\), inclusive of \(k\), so the
    6-or-more tail is <code>1 - ppois(5, lam)</code>. In Python,
    <code>poisson.sf(k, lam)</code> is \(P(X \gt k)\), so the same tail is
    <code>sf(5)</code>: the survival-function argument sits one below the
    threshold, and <code>sf(6)</code> would answer \(P(X \ge 7)\) — the
    off-by-one error to watch for. In Excel,
    <code>POISSON.DIST(k, lam, TRUE)</code> is the cumulative \(P(X \le k)\),
    inclusive like <code>ppois</code>, so the tail is
    <code>=1-POISSON.DIST(5,3.2333,TRUE)</code>, while <code>FALSE</code>
    returns the single probability \(P(X = k)\). All three agree on 0.1092
    once the endpoint is named, and agreement after naming the endpoint is
    the real cross-check. The endpoint trap is the same in the worked
    examples: <code>ppois(5, lam)</code> is \(P(X \le 5)\), inclusive of 5,
    so writing <code>1 - ppois(6, lam)</code> would silently answer
    \(P(X \ge 7)\), and the half-hour line divides \(\lambda\) by 2
    <em>before</em> calling <code>dpois</code> — the rate is rescaled for
    the window, never reused unchanged. Recomputing the tail by hand from
    the mass function, summing \(P(X = 0)\) to \(P(X = 5)\) and subtracting
    from 1, gives 0.1092 as well.
  </p>

  <div class="workbench">
    <strong>WebR workbench task.</strong>
    <ol>
      <li>Calculate the sample mean and variance for the clinic dataset.</li>
      <li>Compute the variance-to-mean ratio.</li>
      <li>Calculate \(P(X = 0)\), \(P(X \le 2)\) and \(P(X \ge 6)\).</li>
      <li>Repeat using Python or Excel.</li>
      <li>Ask Copilot to draft the code, then verify every reported value independently.</li>
    </ol>
  </div>

  <div class="callout note">
    <strong>Verification checklist.</strong>
    When Copilot generates code, confirm:
    <ul>
      <li>Sample variance is used where appropriate.</li>
      <li>The variance-to-mean ratio is computed correctly.</li>
      <li>Expected tail counts are calculated as n × probability.</li>
      <li>All probabilities match independent software calculations.</li>
    </ul>
  </div>

  <div class="callout note">
    <strong>Ask Copilot to draft it for you.</strong> Ask Copilot to draft a
    dispersion check for a column of weekly counts: pandas code that, for a
    column "admissions" of weekly counts, prints n, mean, variance, the
    ratio variance/mean, and the number of weeks with at least 12 admissions
    alongside the number expected under a Poisson with the same mean. Before
    running anything, read the draft and check two things: is the variance
    the sample variance (<code>ddof=1</code>)? And is the expected count
    \(n \times P(X \ge 12)\) under Poisson, not \(n \times P(X = 12)\)? Run
    the draft on the seed-3 counts and compare with the values above: n =
    520, mean 4.00, variance 3.79, ratio 0.95, observed 0 weeks with 12 or
    more, expected about 0.5.
  </div>

  <p>
    The same output deserves a C.R.O.S.S. audit, and the audit shows what
    agreement between tools can and cannot prove. <strong>Count:</strong>
    63 rows, 3 missing (−99), valid \(n = 60\) hourly counts — printed
    before any statistic, as the prompt required. <strong>Recompute:</strong>
    by hand from the mass function, \(P(X \ge 6) = 1 - P(X \le 5) = 0.1092\)
    at \(\hat\lambda = 3.2333\), matching both outputs, and the half-hour
    rate 1.6167 is \(\hat\lambda / 2\), rescaled for the window.
    <strong>Other tools:</strong> R (<code>1 - ppois(5, lam)</code>),
    Python (<code>poisson.sf(5, lam)</code>) and Excel
    (<code>1-POISSON.DIST(5,lam,TRUE)</code>) agree once each endpoint is
    named. <strong>Statistical principles:</strong> variance/mean = 0.8950
    and the Fisher dispersion test gives \(p = 0.7018\), so overdispersion
    is not indicated — but constant rate and independence remain assumptions
    about how the hours were chosen, not facts the test established.
    <strong>Sources and scope:</strong> the dataset is synthetic teaching
    data, and the claim is scoped to hours like those recorded, under a
    Poisson(3.2333) model, with no causal reading. Agreement between tools
    checks arithmetic and endpoints; it cannot check whether the rate was
    constant across the hours recorded. A good follow-up asks what the
    constant rate and independence would look like in these data, and what
    changes if the hours include both rush hours and quiet hours — the
    answer should ask for timestamps and grouping variables instead of
    declaring the model proven.
  </p>

  <h4>Choosing a Count Model: A Short Checklist</h4>

  <p>
    The three modelling choices of this topic can be put as three questions
    in order. Is there a fixed number \(n\) of trials, each ending in
    success or failure? Then use the Binomial(\(n, p\)) model, and check
    independence. Is the count taken in a window with a steady rate? Then
    use the Poisson(\(\lambda\)) model, with \(\lambda\) stated per window.
    Is the variance much larger than the mean? Then the counts are
    overdispersed, so model the varying rate rather than using Poisson.
    Every arrow in that checklist is an assumption to defend when a
    probability is reported from the chosen model: write the defence of the
    assumption next to the number reported, because if the defence is
    missing, the number is not finished, however accurate the arithmetic
    behind it may be. Poisson probabilities are statements made inside a
    model with a stated window and a stated rate, and they become claims
    about the world only after the constant-rate check, the independence
    check and the mean-equals-variance check have survived contact with the
    data. Report every Poisson probability together with its window, its
    rate, and the checks that support the model.
  </p>

  <div class="practice">
    <h4>Quick Check</h4>

    <p><strong>Q1.</strong> Overdispersion means:</p>

    <ul>
      <li>variance &lt; mean</li>
      <li>mean = 0</li>
      <li>no zeros</li>
      <li>variance &gt; mean</li>
    </ul>

    <p><strong>Try 1.</strong> A dataset has mean 2.0 and variance 2.1. Is it overdispersed?</p>

    <p><strong>Applied 1.</strong> If λ = 60, is an observed count of 60 unusually low?
    Compare with λ ± 2√λ.</p>

    <p><strong>Applied 2.</strong> If modelling car arrivals, are arrivals truly independent?</p>

    <p><strong>Applied 3.</strong> If the arrival rate is 2.2 per hour and the airline doubles
    its flights, should λ remain 2.2?</p>

    <p><strong>Exercise 3.</strong> Suppose that a bus company models the number of breakdowns
    per week as a Poisson count, and finds a mean of 3.0 breakdowns per week and a variance
    of 9.6 over a year of summary data. What do you conclude from these summaries, and what
    information do you ask for next?</p>

    <p><strong>Exercise 4.</strong> An AI tool reports the following claim about the clinic
    setting. "Since λ = 3.2, the probability of exactly the average, 3.2 calls, is the
    highest probability of all." Refuse the claim or repair the claim, and justify your
    response.</p>

    <div class="answers">
      <p><strong>Q1:</strong> variance &gt; mean</p>

      <p>
        <strong>Try 1:</strong> Mean = 2.0, variance = 2.1.
      </p>

      <div class="fsaeq">
\[
\frac{2.1}{2.0}=1.05
\]
      </div>

      <p>
        Slightly above 1. This is not strong evidence of overdispersion by itself.
        The dataset would require further investigation.
      </p>

      <p>
        <strong>Applied 1:</strong> For λ = 60:
      </p>

      <div class="fsaeq">
\[
60\pm2\sqrt{60}
=
60\pm15.49
\]
      </div>

      <p>
        The approximate expected range is 44.5 to 75.5, so 60 is not unusually low.
      </p>

      <p>
        <strong>Applied 2:</strong> Independence of car arrivals depends on the context.
        Congestion, traffic lights and platoons of vehicles can violate independence.
      </p>

      <p>
        <strong>Applied 3:</strong> If flights double, the rate may change. The original λ
        should not be assumed valid without checking the new operating conditions.
      </p>

      <p>
        <strong>Exercise 3:</strong> The ratio of the variance to the mean is
        \(9.6 / 3.0 = 3.2\), far from the value 1 that the Poisson model requires, so
        the weekly counts are overdispersed and Poisson tail probabilities for bad
        weeks are understated. Ask for the weekly series together with the dates and
        with covariates such as the season, the fleet age and the route, because those
        data may reveal the varying rate. Do not simply raise the value of \(\lambda\),
        because doing so would raise the mean as well as the variance.
      </p>

      <p>
        <strong>Exercise 4:</strong> Refuse the claim as stated, because counts are
        integers, so the probability of exactly 3.2 calls is \(P(X = 3.2) = 0\). The
        most likely single count is 3 calls, and its probability from the probability
        mass function is \(P(X = 3) = 0.2226\). Even that most likely count occurs in
        only about 22% of hours, so the average outcome is not the same thing as a
        typical outcome.
      </p>
    </div>
  </div>

  <div class="callout extension">
    <p><strong>Extension — Why a varying rate inflates the variance.</strong> Prerequisite: conditional mean and conditional variance, and the laws of total expectation and total variance. You can skip this box without losing the thread — it is not needed for this topic's Quick Checks, Try items or assessments.</p>

    <p>
      Overdispersion has a precise mechanism. Suppose the count satisfies
      \(X \mid \Lambda \sim \text{Poisson}(\Lambda)\), where the random rate
      \(\Lambda\) has mean \(E[\Lambda] = \mu\) and variance
      \(Var(\Lambda) = \tau^{2} \gt 0\). The law of total expectation gives
      \(E[X] = E[\Lambda] = \mu\), because the conditional mean of \(X\)
      given \(\Lambda\) is \(\Lambda\) itself. The law of total variance
      then gives \(Var(X) = E[\Lambda] + Var(\Lambda) = \mu + \tau^{2}\),
      because the conditional variance of \(X\) given \(\Lambda\) is also
      \(\Lambda\) itself:
    </p>

    <div class="fsaeq">
\[
E[X]=\mu
\]

\[
Var(X)=\mu+\tau^{2}\gt\mu
\]
    </div>

    <p>
      When \(\tau^{2} = 0\) the model reduces to the plain Poisson model.
      A concrete case makes the arithmetic visible: suppose half of the days
      have rate \(\lambda = 1\) and the other half have rate
      \(\lambda = 7\). The overall mean count is 4, but the variance is
      \(Var(X) = 4 + 9 = 13\), so the ratio of the variance to the mean is
      3.25 — the extra 9 is the variance of the rate itself, \(\tau^{2}\).
      Mixing two rates does not average the problem away; it adds a whole
      second source of variation on top of the Poisson variation within each
      rate. The full argument is on the slides.
    </p>
  </div>

  <p>
    Before trusting any Poisson model, check whether the mean and variance
    tell the same story. If they do not, the tail probabilities may be
    misleading — and overdispersion returns in E2.11.3, where the varying
    rate is modelled rather than merely flagged.
  </p>

  <p>
    This topic began with discrete counts. The next topic, 6.4 Continuous Random
    Variables, moves from counting events to measuring quantities such as waiting
    times, lengths and heights.
  </p>

</section>

## Change notes — Muse-only fix pass rework (2026-12-15)

Full rewrite from scratch under the 2026-12-15 07:44 rule. The pilot draft
(2,714 words after remediation) was the pre-correction draft, never reworked
under rewrite-from-scratch; this file replaces it in full. Substance kept
from the frozen source and the T6_3 v1.4 slide deck; no sentence carried over.

1. **US contexts replaced.** The New York heart-attack illustration (about
   8 million residents, 4.4 AMI admissions a day, simulated 365 days, mean
   4.38, SD about 2) is removed entirely. Its place as the small-rate
   illustration is taken by the Hong Kong rainy-hour help desk
   (λ = 2.4 messages per hour, P(X = 0) = 0.0907, P(X ≥ 5) = 0.0959,
   half-hour λ = 1.2, P(X = 0) = 0.3012), and the large-rate fit check is
   the Hong Kong Observatory lightning extract. No Hong Kong hospital
   figures were invented.
2. **Equation boxes fixed.** All `fsaeq` blocks hold mathematics only
   (pmf, E[X] = Var(X) = λ, SD, rescaling, binomial→Poisson limit,
   dispersion ratio, D, the three-factor limit, the random-rate result).
   Definitions, warnings, interpretations and the "in words" readings are
   in prose or labelled callouts. The frozen folded "EQUATION BLACKBOARD"
   prose blocks are not carried forward.
3. **R code / workbench added.** 6.3.1: R blocks for the help desk (λ = 3),
   clinic (λ = 3.2) and rainy-hour help desk (λ = 2.4) with output rendered
   from Python recomputation and verified by execution in R 4.3.3
   (Muse-only R execution pass, 2026-12-16; all four R blocks match their
   shown output exactly); a Python (scipy) counterpart with executed output; Excel
   POISSON.DIST formulas; a WebR workbench task (λ = 3 → 4, check values
   0.0183 and 0.0511). 6.3.3: the clinic Part B analysis with the deck's
   real R code verbatim and its shipped R 4.3.3 output verbatim, plus the
   deck's Python code verbatim with output re-executed on this VM
   (Python 3.12.3, scipy 1.11.4) and diffed clean against the shipped
   output file. R/Python/Excel endpoint comparison (ppois inclusive,
   sf argument one below the threshold, POISSON.DIST) and a C.R.O.S.S.
   audit of the clinic output.
4. **Readings.** None in the body; no "Read:"/"Source:" lines; no authors
   named in body text. All six readings for this topic were verified real
   before the packet was built; DELETE list empty. Readings survive only as
   credits-section entries.
5. **Examples / figures / widgets kept (substance, wording fresh).**
   Help desk λ = 3 (P(0) = 0.0498, P(2) = 0.2240, P(≥8) = 0.0119,
   two-hour λ = 6, P(0) = 0.0025); clinic λ = 3.2 (P(0) = 0.0408,
   P(≤2) = 0.3799, P(≥6) = 0.1054, SD ≈ 1.79, half-hour λ = 1.6);
   λ = 2 vs λ = 4 pmf shape and P(X ≥ 8 | λ = 4) ≈ 0.0511; HKO lightning
   (days with lightning per June–August month, n = 30, mean 17.17,
   median 17, var 18.35, SD 4.28, ratio 1.07, min 8 in July 2022, max 26
   in August 2018; daily strokes too bursty: 3,653 days, 2,815 zero days,
   max 14,358 on 6 June 2020, mean 117.9); C&SD live births 60,856 (2016)
   → 31,053 (2025); lost bags (0.0802 vs 0.0803); exact-vs-Poisson
   comparison in prose (0.0517/0.0527, 0.5688/0.5595, 0.5852/0.5595, error
   0.026 at p = 0.25, variance ratios 1.01 vs 1.33); chips
   (10,000 × 0.0003 = 3); horse-kick deaths (labelled historical classic);
   football goals, rare-disease cases, insurance claims; limit convergence
   (0.1216/0.1340/0.1352 → 0.1353); 20 daily counts (mean 6.1, var 26.94,
   ratio 4.42, D = 83.9 vs 19); 156 weeks admissions (3.9/8.3/2.13,
   P(X ≥ 12 | λ = 4) = 0.0009, 4 of 156 weeks); seed-3 weeks
   (4.00/3.79/0.95, 0 observed vs 0.5 expected in 520 weeks); two-rate
   example (mean 4, var 13, ratio 3.25); clinic Part B data (63 rows,
   3 missing, n = 60, λ̂ = 3.2333, var 2.8938, ratio 0.8950, D = 52.80,
   p = 0.7018, P(0) = 0.0394, P(≤2) = 0.3730, P(≥6) = 0.1092,
   half-hour 1.6167, P(0) = 0.1986, q95 = 6). Printer transfer (n = 40,
   mean 1.05, var 1.0744, ratio 1.0232, P(0) = 0.3499, P(≥3) = 0.0897) was
   kept in the rework and CUT in the §10 conformance pass — see item 9. Widgets: λ slider (0.5→10, with Binomial(30, 0.1)
   overlay), binomial-vs-Poisson bar comparison, overdispersion bar chart,
   week-to-week rate-variability simulator (seed 3). Analogies kept with
   their "where the picture breaks": raindrops on a paving stone, city
   night lights from a plane, drizzle vs downpour. Practice: Q1 in each
   subtopic; Try 1 typos (λ = 2, P(0) = 0.1353), Try 1 n = 500/p = 0.004
   (λ = 2, P(0) = 0.1353), Try 1 mean 2.0/var 2.1 (ratio 1.05); Applied 1–3
   (λ = 60: 44.5–75.5; car arrivals; flights double); deck Exercises 1, 3
   and 4 with answers (λ = 2.5: 0.0821/0.1088/0.833; bus breakdowns
   9.6/3.0 = 3.2; refuse P(X = 3.2), P(X = 3) = 0.2226) and Exercise 2
   (n = 20/p = 0.25: error 0.026) against the prose comparison. Returns:
   6.3.1 → 6.3.3, 6.4.2; 6.3.2 → 6.7.2; 6.3.3 → E2.11.3; lead-in to 6.4.
   Deck-only material NOT carried into the website topic (it stays on the
   slides): the seedlings quadrat worked example (λ = 1.5: 0.2231/0.0656
   — the area-window idea is kept as one clause in the definition); the
   exact-vs-Poisson table as a table (its numbers are kept in prose); the
   1,000-items worked example (0.0525 vs 0.0527 — the same λ = 2
   comparison is carried by the prose comparison, and its
   "approximation error is only one error" habit is kept as a sentence
   after lost bags); the full quoted improved prompt (its requirements are
   described in prose; the copy-ready text is on the slides).
6. **Numbers changed vs the pilot draft.** None of the pilot's verified
   numbers changed. One addition from the slide deck, recomputed in
   Python: the clinic worked example at λ = 3.2 (0.0408/0.3799/0.8946/
   0.1054/1.79; half-hour 1.6: 0.2019/0.0788). The frozen λ = 3 help-desk
   numbers are kept as the lead worked example and in the R/Python code;
   the deck's λ = 3.2 clinic example is a second worked example, kept
   distinct from λ = 3, λ = 2.4 and λ̂ = 3.2333, so the worked example,
   the data estimate and the slides agree. The duplicated sentence "The
   approximation gives a computational shortcut." appears once (6.3.2
   closing, as a clause). Practice labels are unique within each block
   ("Applied 1", "Applied 2", "Applied 3").
7. **Core + Extension (§10).** Core carries everything the Quick Checks,
   Try items, Exercises and assessments require. Extension boxes (5):
   mean/variance derivation; the binomial→Poisson limit, step by step,
   with the (1−2/n)^n convergence values; why a varying rate inflates the
   variance (random-rate Λ, two-rate example); the night-lights picture
   (moved from 6.3.2 core in the conformance pass); one overdispersed
   sample, looked at closely — the 20 daily counts with the binned
   observed-vs-expected table and the D = 83.9 scale (moved from 6.3.3
   core in the conformance pass). Each states its prerequisite
   and skippability. Word counts (body-only, tags stripped, whitespace
   split; method as in the W2/W6 remediation): core 7,446, extension 1,103,
   total 8,549 (6.3.1: 2,941; 6.3.2: 1,664; 6.3.3: 3,755, each including
   its Extension box share where applicable; lead-in 189). Per-subtopic
   cores: 6.3.1: 2,767; 6.3.2: 1,279; 6.3.3: 3,211. The core exceeds
   the §10 guide (~1,000–2,500) — see item 9 and the ledger entry.
8. **Uncertainties / flags.** (a) The seed-3 near-Poisson summaries (mean
   4.00, variance 3.79) are carried from the frozen source; no raw file
   exists for them, so only the derived probability (520 × P(X ≥ 12 |
   λ = 4) = 0.476 ≈ 0.5) was recomputed. (b) The improved prompt is
   described in prose rather than quoted in full; the copy-ready text is
   on the slides. (c) The deck's expected-values file carries one stray
   line ("daily: mean=6.1000 var=0.3499 ratio=0.0574 D=1.09") that
   contradicts its own [PASS] lines and the daily-counts file
   (var 26.9368, ratio 4.4159, D = 83.9); the recomputed file values are
   used here and the stray line is flagged for the slide side. (d) R
   outputs in 6.3.1 were Python recomputations rendered in R's print style
   (7 significant digits); they are now verified by execution in R 4.3.3
   (R execution pass, 2026-12-16 — the executed output matches the shown
   blocks exactly, digit for digit). The 6.3.3 R output is the deck's
   shipped verbatim R 4.3.3 output, re-executed in R 4.3.3 from the deck
   file in the same pass and matching exactly. (e) Core word
   count exceeds the §10 guide (~1,000–2,500) — core 7,446 after the
   conformance pass; see item 9 and the ledger entry for the
   split-vs-accept flag, in line with the 6.2 (core 5,522) and 4.6
   (core 5,412) precedents.
9. **Core + Extension conformance pass (§10, 2026-12-15).** Local edits
   only, no gateway calls. Backup of the pre-conformance file in
   `topics/6.3/pre-conformance-2026-12-15/`. Word counts before → after
   (body-only, tags stripped, whitespace split; B38/B40 method):
   total 8,659 → 8,549; core 7,992 → 7,446 (−546); extension 667 → 1,103
   (+436). Per subtopic before → after (core + ext): lead-in 189 + 0
   (unchanged); 6.3.1: 2,767 + 174 (unchanged); 6.3.2: 1,376 + 248 →
   1,279 + 385; 6.3.3: 3,660 + 245 → 3,211 + 544. Study-time header
   recomputed: about 340 minutes (ESTIMATE, ~25 words/min from 8,549
   total body words, rounded to the nearest 5 minutes; the 345-minute
   header is superseded).
   - **Moved to Extension (2).** (i) 6.3.2 night-lights analogy →
     "Extension — The night-lights picture" (prerequisite: the law of
     rare events and the binomial variance above). (ii) 6.3.3 twenty-day
     daily-counts worked example with the binned observed-vs-expected
     table, the both-tails reading and the D = 83.9 scale → "Extension —
     One overdispersed sample, looked at closely" (prerequisite: the
     dispersion ratio above); its "both" prediction hook is removed with
     it, and the 6.3.3 predict-first is re-pointed to the admissions
     example (mean 3.9, variance 8.3, P(X ≥ 12 | λ = 4) = 0.0009 vs 4 of
     156 weeks observed — the Poisson model understates the chance of a
     very busy week). The overdispersion widget note stays in core,
     reworded to the 156-week admissions chart (observed weeks vs
     Poisson(3.9) expected), as the packet §8 widget wording requires;
     the clinic-lab pointer now reads "the overdispersed daily counts in
     the Extension box above".
   - **Cut (1).** The printer-transfer "Method transfer" callout and its
     practice-block answer (transfer_printer_synthetic.csv, n = 40, mean
     1.05, var 1.0744, ratio 1.0232, P(0) = 0.3499, P(≥3) = 0.0897).
     Substance survives in the deck as the transfer exercise (λ = 1.05);
     no practice item or later section depended on it.
   - **Not moved, not cut (decided, not overlooked).** All packet §8
     keep-list items stay in core: help desk λ = 3, HKO lightning (days
     with lightning per June–August month), C&SD live births, lost bags,
     chips, horse-kick deaths, 156-week admissions, seed-3 weeks, the
     λ slider, the binomial-vs-Poisson bar comparison, the overdispersion
     bar chart, the rate-variability simulator, all Q1/Try items and the
     three Applied items. The 6.3.3 clinic lab stays in core (the
     workbench depends on it) with its R/Python code and verbatim
     outputs. The exact-vs-Poisson comparison prose stays in core
     (Exercise 2 depends on it). The 6.3.1 raindrop analogy, "Where you
     meet it", lightning and live-births sections, and the R/Python/Excel
     code stay in core (core teaching / §4 parity / audit-verified facts).
   - **Core still above the §10 guide — split-vs-accept for Kan.** After
     the faithful (a)/(b)/(c) pass the core is 7,446 (per-subtopic cores
     2,767 / 1,279 / 3,211), still ~3× the ~2,500 guide and larger than
     the 6.2 (5,522) and 4.6 (5,412) precedents. No further teaching was
     cut to chase the number. The weight is structural: 6.3.1 core alone
     (2,767) exceeds the guide, and 6.3.3 core (3,211) carries the
     load-bearing clinic lab with its full R + Python code and outputs
     (337 words of code/output). A split would need Kan's call on what
     moves where; there is no clean seam (the clinic lab cannot move out
     of 6.3.3, and 6.3.1 has no Extension-qualifying block left).
   - **Audit fix in this pass.** The clinic Python shown output block
     differed from the executed output by one trailing newline; the
     newline is restored, so executed output now matches the shown block
     byte-for-byte (verified by re-executing the block in the deck
     directory and diffing against the shipped
     `outputs/poisson_clinic_python.txt`, which matches exactly). The
     four R output blocks keep their no-trailing-newline convention
     (the executed R output ends with a newline; the shown blocks omit
     it, as throughout the R execution pass — the pass's comparison strips
     leading/trailing blank lines). No numbers changed in this
     pass; every number in the body was recomputed in Python — see
     `fixpass/notes-6.3-conformance.md`.
10. **R execution pass (2026-12-16, Muse-only fix pass).** All four R
    blocks executed in R 4.3.3 (r-base 4.3.3-2build2, Ubuntu base repo) via
    the main pass's harness (`fixpass/run_r_63_28.py`,
    `source(print.eval = TRUE)`): **4/4 OK** — every actual output
    matches its shown output exactly, digit for digit. No fixes to any
    shown output. The 6.3.1 outputs, previously Python recomputations
    rendered in R's print style, are now verified by real R execution;
    the 6.3.3 clinic output was re-executed from the deck file
    (`fs_slides/topics/W06/T6_3/data/clinic_hourly_synthetic.csv`; 63
    rows, 3 × −99, n = 60) and matches the deck's shipped verbatim R
    4.3.3 output exactly. No randomness in the topic, so no seed is
    needed. Stale "Rscript is not installed" wording in items 3, 8(d)
    and 9 updated. Full per-block log:
    `fixpass/r-execution-log-6.3-2.8.md`; raw outputs:
    `fixpass/r-run/6.3.Rout`.
