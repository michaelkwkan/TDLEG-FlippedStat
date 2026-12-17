# FlippedStat v12.x — Week 7 From Samples to Populations: Estimation

**Complete first draft of Topics 7.1–7.10, with change notes and chapter smoothing notes**

**Prepared for:** Muse (audit). Kan (Director) holds release authority.

**Status:** corrected finalised draft. Not for deployment. The live site (v11.32.3) is untouched.

**R execution:** all 35 lesson R blocks were run by Muse in R 4.3.3 on 16 December 2026 (35/35 exit 0, no warnings), and each block's verbatim console output now sits under it. Every ⟦R …⟧ placeholder (41 occurrences, 40 values) is filled from that output, and both ⟦VERIFY⟧ marks are resolved. Eight new R blocks support the optional Further Practice sets (labels ending -P or -Q). Muse ran them in R 4.3.3 on 16 December 2026 (8/8 exit 0, no warnings, 0 mismatches against the answers), and their verbatim output now sits under each block.

**Status of this file:** corrected finalised draft, 16 December 2026. Muse's audit: PASS, with one minor correction (C1, 7.3 word arithmetic), applied here (Part I).

**Companion files:**
- `W7_R_SCRIPTS.R` — all R blocks, labelled.
- `clinic_waits.csv` — recovered from the build.

---

# Topic 7.1 Block C Pre-Check

**Study time: about 75 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 1 of 10*

**Companion slides for Topic 7.1 (Block C Pre-Check):** [slides (PDF)](slides/topics/W07/T7_1/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_1/main-selfstudy.pdf)

**Lesson video:** No video for this topic by design.

## Looking Back Before Moving On

Weeks 5 and 6 worked in one direction. You were handed the rules of a chance process — a fair die, a binomial model with a known p, a normal curve with a stated mean and standard deviation — and you predicted what data that process would produce. Block C, which starts now, works in the opposite direction. From here on you will hold one set of data and try to say something honest about the process, or the population, that produced it.

That reversal depends on the forward reasoning being secure. Every interval in this week is built from a sampling distribution, and a sampling distribution is a probability distribution: it uses the same counting rules, expectation rules and normal curves that Block B taught. The pre-check exists to find out, before the new ideas arrive, whether those tools are ready to use.

### 7.1.1 Ten Items on Block B

**Study time: about 60 minutes**

#### What the Pre-Check Contains

The pre-check has ten multiple-choice items, and they come in two parts.

- **Eight drawn items.** These are drawn at random from the check items of the Week 5 and Week 6 topics. At the time of writing the pool holds 63 items across 16 topics. The draw is spread across topics and never uses a topic that comes later in the study order. Pressing *New draw* gives a fresh selection from the same pool.
- **Two fixed items.** These are the same in every draw. Each one shows a confident claim from an AI assistant and asks whether you should accept it. They test a habit rather than a formula: checking how the data were collected before trusting the conclusion drawn from them.

None of the items asks about standard errors, confidence intervals or tests. Those ideas are what this week teaches, so a pre-check on them would only measure guesses. The items check the Block B ideas the new material will lean on.

The score is feedback for you alone and counts towards no mark. Different draws are separate random samples from the pool and have not been made equally difficult, so a score that changes between draws is expected and not a sign of progress or decline. (That last sentence is itself a Block C idea, and the Extension box at the end of this topic makes it precise.)

#### How to Take It

:::callout{title="Session plan"}
Attempt all ten items without notes or AI, answering at the speed of your first instinct (about 11 minutes). Then read the feedback for every item, including the ones you got right (about 3 minutes). Finally, write down one or two revision targets using the table further down this page (about 1 minute).
:::

Answering quickly is deliberate. The aim is to record what you can do without help, because that is the knowledge you will draw on when a new idea arrives halfway through a later topic.

#### Why Each Family of Items Matters This Week

The drawn items come from several families. Each family is needed somewhere specific in Week 7, and knowing where helps you decide what to revise.

| Item family (Weeks 5–6) | Where Week 7 needs it |
|---|---|
| Counting outcomes, combinations, the addition rule | Reading a proportion as a count out of n (7.2, 7.8) |
| Conditional probability and independence | The independence condition behind every standard error (7.3.4, 7.7.2) |
| Expectation and variance rules, such as E[aX + b] and variances adding | Why SE(x̄) = σ/√n, and why the variances of two group means add (7.2.2, 7.9.1) |
| Binomial, Poisson, exponential and normal models | The shapes sampling distributions take, and the success–failure condition (7.3, 7.8) |
| Simulation, seeds and Monte Carlo error | Checking interval coverage by simulation (7.3.3, 7.6.2) |
| Refusing an unsupported claim | Asking about the design before admiring a narrow interval (7.3.4) |

#### An Example Draw, With Answers

The quiz on the website draws its own items. The ten below are one actual draw (seed 150), printed so that you can see the style of the items and check your reasoning. Try each one before reading its answer.

**Pre-check item 1.** How many equally likely outcomes are there when two distinguishable dice are rolled? Options: 11; 12; 21; 36.
*Answer: 36.* Each of the 6 faces of the first die can pair with each of the 6 faces of the second, giving 6 × 6 = 36 ordered outcomes. The tempting answer 11 counts the possible totals 2 to 12, and those totals are not equally likely.

**Pre-check item 2.** "Memoryless" means… Options: the past wait changes the future wait; the remaining wait has the same distribution regardless of time already waited; the mean is 0; the variance is 0.
*Answer: the remaining wait has the same distribution regardless of time already waited.* This is the defining property of the exponential distribution from 6.4.3. A taxi stand served at random does not "owe" you a taxi because you have stood there for a while.

**Pre-check item 3.** A simulated probability agrees with the exact answer if the difference is… Options: exactly 0; less than 0.1; within about 2 Monte Carlo standard errors; any size, as long as a seed was set.
*Answer: within about 2 Monte Carlo standard errors.* A simulation estimate wobbles, and its standard error measures how much. Insisting on exact equality would reject a correct simulation, and a seed makes a result repeatable, not right.

**Pre-check item 4.** To check whether arriving late is independent of travelling by MTR, you compare… Options: the counts of late arrivals in each row of the table; the totals; P(late | MTR) and P(late | not MTR); n.
*Answer: P(late | MTR) and P(late | not MTR).* Independence means the conditional probability of being late is the same in both groups. Raw counts can differ just because the groups differ in size.

**Pre-check item 5.** The success–failure condition requires… Options: n ≥ 30; p = 0.5; np ≥ 10 and n(1 − p) ≥ 10; σ known.
*Answer: np ≥ 10 and n(1 − p) ≥ 10.* The normal approximation to a count needs enough expected successes and enough expected failures. Topic 7.8 shows what happens to an interval when this condition fails.

**Pre-check item 6.** ⁵C₂ = ? Options: 5; 10; 20; 25.
*Answer: 10.* There are 5 × 4 = 20 ordered choices of two items from five, and each unordered pair has been counted twice.

**Pre-check item 7.** If E[X] = 5, then E[2X + 3] = ? Options: 5; 8; 10; 13.
*Answer: 13.* Expectation passes through a linear rule: E[2X + 3] = 2E[X] + 3 = 13. Topic 7.2 uses the same rule to find the centre of the sampling distribution of a mean.

**Pre-check item 8.** P(A | B) is computed using the total of… Options: B; A; A ∩ B; all units.
*Answer: B.* Conditioning on B restricts attention to the units in B, so B's total becomes the denominator.

**Pre-check item 9 (fixed).** An AI assistant writes: "The survey of 300 gym members shows Hong Kong adults exercise 5 hours a week." Do you accept it? Options: accept; refuse, because the sample does not represent Hong Kong adults; accept with a footnote; refuse, because n is too small.
*Answer: refuse, because the sample does not represent Hong Kong adults.* Gym members exercise more than adults in general, so the conclusion reaches a population the sample was never drawn from. A sample of 300 is not too small. The problem is who was in it, and no footnote repairs that.

**Pre-check item 10 (fixed).** An AI assistant writes: "Ice-cream sales and drownings are correlated (r = 0.8), so ice cream causes drowning." Do you accept it? Options: accept; refuse, because this is an association from observational data and temperature confounds it; accept if p < 0.05; refuse, because r must be 1.
*Answer: refuse, because this is an association from observational data and temperature confounds it.* Hot weather increases both ice-cream sales and swimming. A small p-value would make the association more convincing, but it would still be an association, not evidence of a cause.

#### Turning a Score Into a Revision Plan

| If you missed an item on… | Revisit |
|---|---|
| Counting and combinations | Topic 5.2 and 5.4 |
| Conditional probability, independence, Bayes | Topics 5.6–5.9 |
| Expectation and variance rules | Topic 6.1 |
| Binomial, Poisson and exponential models | Topics 6.2–6.4 |
| The normal model and the success–failure condition | Topic 6.5 |
| Simulation and Monte Carlo error | Topics 6.6–6.7 |
| A fixed refusal item | Topic 5.10 and the study-design work in Week 2 |

#### A Preview of Block C

Here is one picture of where the week is heading. It is meant as a preview, not a test.

A computer can pretend to run the same small study again and again. Each time, it draws 16 students from a synthetic population whose true mean sleep is known to be μ = 7 hours, and it builds an interval for the mean using the method of Topic 7.7. Running this 100 times gives 100 horizontal lines. Most of them cross the true value, and a few miss it.

**[Widget: 100 intervals — the chart shows 100 intervals from 100 simulated studies. Those that miss μ = 7 are drawn in red.]**

In the run produced by the R code below, 6 of the 100 intervals miss μ. A method labelled "95%" is expected to miss about 5 times in 100, so a count of a few either side of 5 is ordinary. Topic 7.6 explains why. For now, hold on to one idea: the 95% describes how often the method succeeds over many studies. It is not a property of any one line.

**Preview task.** Count the red intervals in the chart and compare your count with the 5 that a 95% method predicts on average. Would exactly 5 misses be more surprising, or less surprising, than 6?
*Answer:* Neither should surprise you. The number of misses in 100 intervals varies from run to run, with a standard deviation of about √(100 × 0.05 × 0.95) ≈ 2.2. Counts of 5 and 6 are both well within ordinary variation, and exactly 5 is not especially likely, at roughly 18% (Topic 7.6.2 computes this).

**Try 7.1-a.** A poll of 1,000 people reports 52% ± 3%. The ±3% is the margin of error: roughly how far the estimate might be from the truth because of random sampling alone. Can you conclude that the population value must lie between 49% and 55%, and that nothing outside that range is possible?
*Hint:* Ask what the margin of error measures and what it leaves out.
*Answer:* No. The range 49% to 55% comes from a method that captures the truth in about 95% of polls like this one, so values outside it are unlikely but not impossible. The margin also covers only random sampling error. If the poll reached the wrong people, or asked a leading question, the truth could sit well outside the range however carefully the ±3% was computed.

#### Check Your Answers With R

You can verify several of the arithmetic items with base R. The code also produces the preview picture's count of misses, so that the number quoted above comes from code you can run yourself.

```r
# [R 7.1-A] Checking pre-check arithmetic with base R
6 * 6                      # item 1: ordered outcomes for two dice
choose(5, 2)               # item 6: 5C2
EX <- 5; 2 * EX + 3        # item 7: E[2X + 3] when E[X] = 5
# item 2: memorylessness of an exponential wait with mean 10 minutes
rate <- 1 / 10
p_more_than_5_fresh <- pexp(5, rate, lower.tail = FALSE)
p_more_than_5_after_15 <- pexp(20, rate, lower.tail = FALSE) /
                          pexp(15, rate, lower.tail = FALSE)
c(fresh = p_more_than_5_fresh, after_15 = p_more_than_5_after_15)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 36
[1] 10
[1] 13
    fresh  after_15 
0.6065307 0.6065307
```

```r
# [R 7.1-B] Preview: 100 simulated studies of mean sleep, n = 16 each
set.seed(7106)                      # same seed as R 7.6-A
mu <- 7; sigma <- 1.2; n <- 16; studies <- 100
tstar <- qt(0.975, df = n - 1)
miss <- logical(studies)
for (i in 1:studies) {
  x  <- rnorm(n, mean = mu, sd = sigma)
  se <- sd(x) / sqrt(n)
  lower <- mean(x) - tstar * se
  upper <- mean(x) + tstar * se
  miss[i] <- (mu < lower) || (mu > upper)
}
sum(miss)                           # number of intervals that miss mu
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 6
```

:::workbench{title="WebR workbench"}
Open the WebR panel and run R 7.1-A. Then change the waiting time already spent from 15 minutes to 40 minutes in the memorylessness lines, and predict the result before running it. Both printed probabilities should equal e^(−0.5), about 0.607. If they do not, find the line that has gone wrong.
:::

:::ai{title="AI companion task — explain a miss, then verify it"}
**Goal.** Use an AI assistant to explain one pre-check item you got wrong. Do the verification yourself.

**Prompt.** "I answered [option] to this question: [paste the item]. The correct answer is [option]. Explain in three sentences why my answer is wrong, without introducing any new numbers, and give one R line that would check the correct answer."

**Verify.**
- Run the suggested R line. Does it print the value the explanation claims?
- Does the explanation use only the numbers in the item? An explanation that brings in figures of its own needs to be checked line by line.
- Can you restate the reason in your own words without looking? If not, mark the topic in the revision table as a target.
:::

#### One-Minute Summary

- The pre-check is a baseline for your own use. A low score costs nothing and shows where Week 7 needs to do its work.
- It checks Block B tools: counting, conditional probability, expectation rules, distribution models, simulation error, and refusing claims the design cannot support.
- Watch the wording of intervals from now on. The 95% belongs to the method over repeated samples, not to the single interval in front of you.

:::extension{title="Extension — How Much Does One Draw Tell You?" prerequisite="Binomial distribution (6.2)"}
A score on eight drawn items is itself a statistic, so it has a sampling distribution of its own. Suppose, as a simplified model, that you answer each Block B item correctly with probability 0.75 and that items behave independently. Your score X on the eight drawn items is then binomial.

$$
X \sim \mathrm{Bin}(8,\ 0.75), \qquad E[X] = 8(0.75) = 6, \qquad \mathrm{SD}(X) = \sqrt{8(0.75)(0.25)}
$$

The standard deviation is about 1.22 items. A student who has genuinely mastered three-quarters of the material can therefore easily score 5 on one draw and 7 on the next. The model puts the chance of 5 or fewer at about 0.32, and the chance of a perfect 8 at about 0.10. A single draw is one sample from your own sampling distribution, which is exactly the situation the rest of this week studies.

```r
# [R 7.1-C] Extension: the sampling distribution of an 8-item score
p <- 0.75; k <- 8
sqrt(k * p * (1 - p))          # SD of the score
pbinom(5, size = k, prob = p)  # P(score <= 5)
dbinom(8, size = k, prob = p)  # P(perfect score)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 1.224745
[1] 0.3214569
[1] 0.1001129
```

**Extension practice.** Under the same model, how would the standard deviation of the *proportion* correct change if the quiz had 32 drawn items instead of 8?
*Answer:* The proportion correct has standard deviation √(p(1 − p)/k). Making k four times larger halves it, from about 0.153 to about 0.077. This is the square-root law that Topic 7.2.3 develops.
:::

#### Looking Ahead

The pre-check has asked what you could do with known probabilities. Topic 7.2 begins the reversal. Instead of reasoning from a population to a sample, it imagines repeating one sampling process many times and watches a statistic change from sample to sample. The way that statistic is spread out across repeated samples is the central object of the whole week.


---

# Topic 7.2 Sampling Distributions

**Study time: about 140 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 2 of 10*

**Companion slides for Topic 7.2 (Sampling Distributions):** [slides (PDF)](slides/topics/W07/T7_2/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_2/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/H-w5bqzflg4)

## One Sample, Many Possible Samples

Two classmates each choose 25 CUHK students at random and ask how long they slept last night. One reports a mean of 6.8 hours and the other 7.1 hours. Nobody has blundered, and neither answer is the faulty one. Two careful random samples of one population should be expected to differ slightly, and the size of that difference is what this topic measures.

The key move is a thought experiment that runs through the whole of Week 7. Your study produced one sample, but it could have produced many others. If you imagine every sample of the same size that the design could have drawn, you can ask how the statistic behaves across all of them. Where does it centre? How widely does it spread? What shape does it take? The answers make up the **sampling distribution**, and every standard error, interval and "95%" later in the week is a statement about it.

### 7.2.1 Repeated Sampling

**Study time: about 50 minutes**

#### The Core Idea

A **statistic** is a number computed from a sample, such as a sample mean x̄ or a sample proportion p̂. Different random samples contain different people, so the statistic changes from sample to sample. This unavoidable variation is called **sampling variability**. It is not carelessness and not bias. It is what happens when a part stands in for the whole.

Now imagine drawing every possible sample of size n, computing the statistic in each, and collecting all those values. Their distribution is the **sampling distribution** of the statistic. Three features describe it:

- its **centre**, which tells you whether the statistic aims at the right target;
- its **spread**, which tells you how far a typical sample lands from that target;
- its **shape**, which tells you whether a bell curve is a fair description.

#### Building the Intuition

Think of a single sample as one photograph of a moving crowd at the MTR interchange at Kowloon Tong. It depends on the instant the shutter clicked. The sampling distribution is the pile of every photograph that might have been taken instead. Its spread shows how far a single photograph can be trusted as a portrait of the crowd.

The picture has one limit that matters. A real study holds a single photograph, since nobody can turn back time and photograph the crowd again on demand. The pile exists only in imagination. Imagining it is still worthwhile: its width says how close your single statistic probably is to the truth, much as knowing a bathroom scale's wobble tells you how much to believe one reading.

Sampling variability appears long before any formula. Polls of Hong Kong voters taken on a single day by different organisations regularly disagree by a point or two, even when each organisation is careful. That disagreement is sampling variability. It is why a one-point gap between two polls should never make a headline. On a rice-packing line, the mean weight of 20 bags checked each day moves up and down between days, though the machine is set exactly right, and the cause is the same.

#### Worked Example: 2,000 Samples of 25

The worked example uses a synthetic population whose truth we control: the sleep of CUHK students, modelled as normal with mean μ = 7.0 hours and standard deviation σ = 1.2 hours. A synthetic population lets us check every result against the right answer, which no real study can do.

1. Draw 25 students at random and record their sample mean x̄.
2. Repeat the whole draw 2,000 times, each time with 25 new students.
3. Draw a histogram of the 2,000 sample means. This is a simulated picture of the sampling distribution.

**[Widget: sampling-distribution explorer — slide n from 5 to 100 and watch the histogram of sample means.]**

In the R run below, the 2,000 sample means average 7.00 hours, very close to μ = 7.0. Their standard deviation is 0.240 hours. Topic 7.2.2 shows this should be close to 1.2/√25 = 0.24 hours. Any one real study's x̄ is best thought of as one value pulled from this histogram: usually near the centre, occasionally out in a tail.

The same experiment with only five students per sample shows the effect of a small n. The first two simulated samples of five give means of 6.89 and 7.24 hours. Across 2,000 samples of five, the means spread with a standard deviation of 0.538 hours, more than twice the spread for n = 25. A five-person study of sleep can easily land half an hour or more from the truth.

```r
# [R 7.2-A] Sampling distribution of the mean: synthetic sleep, mu = 7.0, sigma = 1.2
set.seed(7201)
mu <- 7.0; sigma <- 1.2; reps <- 2000

means25 <- replicate(reps, mean(rnorm(25, mean = mu, sd = sigma)))
c(mean_of_means = mean(means25), sd_of_means = sd(means25),
  theory_se = sigma / sqrt(25))

means5 <- replicate(reps, mean(rnorm(5, mean = mu, sd = sigma)))
round(head(means5, 2), 2)            # the first two samples of five
c(sd_of_means_n5 = sd(means5), theory_se_n5 = sigma / sqrt(5))

hist(means25, breaks = 40, main = "2,000 sample means, n = 25",
     xlab = "Mean sleep (h)")
abline(v = mu, lwd = 2)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
mean_of_means   sd_of_means     theory_se 
    6.9968308     0.2404241     0.2400000 
[1] 6.89 7.24
sd_of_means_n5   theory_se_n5 
     0.5376434      0.5366563
```

#### Hong Kong Application: Many Teaching Polls

Proportions behave the same way. For the proportion laboratory this week we use a known Hong Kong figure. According to the Census and Statistics Department's land population figures for mid-2025 (C&SD Table 110-02001), 4,092.7 thousand of Hong Kong's 7,497.8 thousand residents lived in the New Territories, a share of p ≈ 0.546. Treat that official share as a known population proportion and imagine a teaching poll that picks n = 400 residents at random and records the share living in the New Territories.

These are simulated teaching draws, not a Census and Statistics Department survey, and the SE computed from them is a calculation on a published share, not an official standard error. One caution applies to every official figure this week. Hong Kong's 18 districts are units of administration. They were not chosen at random from the population, so formulas built on random sampling of residents should never be applied to district-level figures. Four simulated polls give p̂ = 0.5925, 0.5075, 0.5525 and 0.5625. None of them hits 0.546 exactly. Repeated 10,000 times, the values of p̂ form a histogram centred at 0.5457 with standard deviation 0.0251, close to the theoretical 0.0249 derived in 7.2.2.

```r
# [R 7.2-B] Teaching polls: New Territories share, n = 400 per poll
set.seed(7202)
p <- 4092.7 / 7497.8; n <- 400
phat <- rbinom(10000, size = n, prob = p) / n
round(head(phat, 4), 4)
c(p = p, mean_phat = mean(phat), sd_phat = sd(phat),
  theory_se = sqrt(p * (1 - p) / n))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 0.5925 0.5075 0.5525 0.5625
         p  mean_phat    sd_phat  theory_se 
0.54585345 0.54569375 0.02506606 0.02489465
```

#### Two Pitfalls

The most persistent pitfall in this topic is confusing two spreads. The spread of the **data** is measured by the standard deviation (SD). The spread of the **statistic** across samples is measured by the standard error (SE), which 7.2.2 defines. A second pitfall is to read a "bad" sample, one whose estimate lands far from the truth, as proof that the method failed or someone cheated. Honest random samples sometimes land in the tail. The sampling distribution says how often.

:::extension{title="Extension — Python Route (Optional Cross-Check)" prerequisite="Topic 7.2.1 worked example; basic Python"}
Python cross-check only. Every number used in the lesson comes from the R blocks; this panel shows the same idea in a second language, so that a result can be confirmed by an independent route.

```python
import numpy as np
rng = np.random.default_rng(7201)                 # Python's own seed: numbers differ from R's
means25 = rng.normal(7.0, 1.2, size=(2000, 25)).mean(axis=1)
print(f"mean of means {means25.mean():.4f}, SD of means {means25.std(ddof=1):.4f}, theory {1.2/np.sqrt(25):.4f}")
```

```text
## Python 3 output (run by Copilot, 2026-12-16)
mean of means 7.0038, SD of means 0.2356, theory 0.2400
```

NumPy's random-number generator is not R's, so the Python numbers differ slightly from R 7.2-A (7.00 and 0.240). Both sit where the theory says, 7.0 and 1.2/√25 = 0.24. That agreement is the check.
:::

#### Practice

**Sort 7.2.1.** Classify each as a *population distribution*, a *sample distribution* or a *sampling distribution*: (a) the heights of all 4,000 first-year students; (b) the heights of the 25 students you measured; (c) the mean heights from 1,000 imagined samples of 25.
*Answer:* (a) population distribution; (b) sample distribution; (c) sampling distribution.

**Try 7.2.1-a.** If you studied your own data closely enough, could a single study show you its sampling distribution? Reply in one sentence and name what a single study does show.
*Hint:* Count how many values of x̄ one study produces.
*Answer:* No. One study gives one value of the statistic. The sampling distribution describes how that statistic would vary over repeated samples, and you can only reach it through theory or simulation.

**Check 7.2.1.** The sampling distribution of x̄ describes… (a) the values in your sample; (b) the population; (c) the values of x̄ over repeated samples; (d) outliers.
*Answer:* (c). It is a distribution of a statistic across samples, not of individual observations.

**Explore 7.2.1.** In the widget, slide n from 5 up to 100. What happens to the centre of the histogram as n grows, and what happens, separately, to its width?
*Answer:* The centre stays at μ = 7 for every n. The width shrinks steadily as n grows, quickly at first and then more slowly.

#### Further Practice (Optional, Hong Kong Contexts)

These items are optional and sit outside the core learning path. Every scenario is synthetic unless it says otherwise. The numbers in the answers are checked by R 7.2-P below.

**Further practice 7.2.1-a.** The MTR Corporation wants to know what share of all weekday commuters on the Tuen Ma Line pay with a mobile app. A survey team asks 500 randomly chosen commuters and finds that 62% do. Name the parameter and the statistic, give each its symbol, and say which of the two would change if the team surveyed a different 500 commuters.
*Answer:* The parameter is p, the share of **all** weekday Tuen Ma Line commuters who pay by app; it is unknown and fixed. The statistic is p̂ = 0.62, the share among the 500 surveyed. A new random 500 would give a different p̂, because the people would be different. The parameter would stay exactly where it is.

**Further practice 7.2.1-b.** An Environmental Protection Department inspector takes water samples at one bathing beach each morning and records the mean *E. coli* count. Suppose single samples vary with an SD of about 24 counts per 100 mL. How much does the daily mean typically wobble with 10 samples a day, and with 40?
*Answer:* The wobble of a mean is its standard error, σ/√n. With 10 samples: 24/√10 = 24/3.162 ≈ 7.6 counts per 100 mL. With 40 samples: 24/√40 = 24/6.325 ≈ 3.8 counts. Four times the samples halves the wobble.

**Further practice 7.2.1-c.** Two research assistants each draw repeated random samples from the synthetic sleep population of this week (μ = 7.0 h, σ = 1.2 h). One always uses n = 25 and the other n = 100. Compare the centre, spread and shape of the two sampling distributions of x̄.
*Answer:* Centre: both are centred at μ = 7.0 h, because x̄ is unbiased. Spread: SE = 1.2/√25 = 0.24 h against 1.2/√100 = 0.12 h, so the n = 100 histogram is half as wide. Shape: both are normal, because the population itself is normal; with a skewed population the n = 100 histogram would be closer to a bell.

**Further practice 7.2.1-d.** Suppose 30% of all CUHK undergraduates commute more than an hour each way. For random samples of n = 50 and n = 200, give the centre and the SE of p̂, and check the success–failure condition for each.
*Answer:* Centre: p = 0.30 in both cases. SE at n = 50: √(0.30 × 0.70/50) = √0.0042 ≈ 0.0648. SE at n = 200: √(0.30 × 0.70/200) = √0.00105 ≈ 0.0324. Expected counts: 50 × 0.30 = 15 and 50 × 0.70 = 35, both at least 10; 200 × 0.30 = 60 and 140. Both sample sizes pass, and the larger one is twice as precise.

**Further practice 7.2.1-e.** Which statement describes the sampling distribution of the mean? (a) the spread of the values in your one sample; (b) the distribution of x̄ across all the random samples of the same size the design could have produced; (c) the distribution of the population; (d) the distribution of the sample's outliers.
*Answer:* (b). It is a distribution of a statistic over repeated samples. Option (a) is the sample distribution and option (c) the population distribution.

```r
# [R 7.2-P] Further practice 7.2.1: standard errors and expected counts
c(beach_n10 = 24 / sqrt(10), beach_n40 = 24 / sqrt(40))
c(sleep_n25 = 1.2 / sqrt(25), sleep_n100 = 1.2 / sqrt(100))
p <- 0.30; n <- c(50, 200)
data.frame(n = n, se = sqrt(p * (1 - p) / n), successes = n * p, failures = n * (1 - p))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
beach_n10 beach_n40 
 7.589466  3.794733 
 sleep_n25 sleep_n100 
      0.24       0.12 
    n         se successes failures
1  50 0.06480741        15       35
2 200 0.03240370        60      140
```

### 7.2.2 The Standard Error

**Study time: about 40 minutes**

#### The Core Idea

The spread of a sampling distribution is the number you will quote most often, so it has its own name. The **standard error** (SE) of a statistic is the standard deviation of its sampling distribution. In plain words, it is the typical distance between the statistic and the parameter it estimates.

For a sample mean and for a sample proportion, the standard errors take these forms. The first uses the population SD σ, which is usually unknown, so in practice the sample SD s stands in for it. The second replaces the unknown p with the sample proportion p̂.

:::equation
$$
\mathrm{SE}(\bar x) = \frac{\sigma}{\sqrt{n}} \approx \frac{s}{\sqrt{n}}, \qquad
\mathrm{SE}(\hat p) = \sqrt{\frac{p(1-p)}{n}} \approx \sqrt{\frac{\hat p(1-\hat p)}{n}}
$$
:::

Read the two formulas as one idea in two settings. Each is a measure of how much one observation varies, divided by √n. The variability of individuals is fixed by the population, while dividing by √n tells you how much averaging calms it down.

#### SD and SE Are Different Questions

:::callout{title="SD versus SE"}
The **SD** describes how individuals vary around their mean. It answers: how different are students from one another? The **SE** describes how a statistic varies around the parameter over repeated samples. It answers: how precisely has the average been pinned down? Collecting more data leaves the SD roughly where it is and makes the SE smaller.
:::

The same mean can come with two very different companions, and a reader needs to know which one is being reported. "Mean sleep 6.6 h (SD 1.2 h)" tells readers about students: a typical student sleeps about 1.2 hours more or less than the average. "Mean sleep 6.6 h (SE 0.30 h)" tells readers about the estimate: the average itself is uncertain by about 0.3 hours. Every error bar on a chart should say which of the two it shows.

A dartboard makes the distinction concrete. The SD is how much individual darts scatter, throw by throw. The SE is how much the centre of a group of five darts shifts when you throw another group of five. Averages of a few darts still wobble noticeably, while averages of hundreds hardly move.

#### Why the Formulas Look Like This

Both formulas come straight from Week 6. A sample mean of n independent observations has variance σ²/n (Topic 6.1.3), and taking the square root gives σ/√n. A sample proportion is also a mean: the mean of n zero-or-one variables, each with variance p(1 − p) (Topic 6.2.1). Applying the same rule gives √(p(1 − p)/n). The companion slides set out the derivation line by line.

#### Worked Example: Sleep and a Campus Poll

This week's main sleep sample is a synthetic dataset of 16 CUHK students, constructed to have x̄ = 6.6 hours and s = 1.2 hours exactly. Its values, in hours, are listed in R 7.2-C.

1. **Standard error at n = 16.** SE = 1.2/√16 = 1.2/4 = 0.30 hours.
2. **The same spread, a larger sample.** If 25 students had shown the same spread, the SE would be 1.2/√25 = 0.24 hours. This matches the simulated spread of the means in 7.2.1.
3. **Reading the SE.** A typical sample mean lands within about one SE of μ. If the sampling distribution is close to normal, roughly 95% of sample means fall within about 2 SE. At n = 25 that is about 0.48 hours.
4. **A proportion.** A random poll of n = 400 CUHK students finds p̂ = 0.58 in favour of longer library opening hours. Then SE = √(0.58 × 0.42/400) ≈ 0.0247.
5. **Reporting.** Write the result in a form a reader can audit: "58% in favour (SE 2.5 points, n = 400)".

The idea extends well beyond surveys. In one arm of a clinical trial with 200 patients, blood pressure might vary with an SD of 15 mmHg among patients, while the SE of the arm's mean is only 15/√200 ≈ 1.06 mmHg. On the Hong Kong stock market, daily returns might swing with an SD of 1.5%, which is unsettling to watch. The average return over 250 trading days, however, has an SE of only about 0.095%.

```r
# [R 7.2-C] SD versus SE for this week's sleep sample, and three other SEs
sleep16 <- c(4.1, 5.0, 5.6, 5.9, 5.9, 6.1, 6.2, 6.4,
             6.7, 6.8, 7.4, 7.4, 7.5, 7.6, 8.5, 8.5)   # synthetic, constructed
n  <- length(sleep16)
sd_sleep <- sd(sleep16)
se_sleep <- sd_sleep / sqrt(n)
c(n = n, mean = mean(sleep16), SD = sd_sleep, SE = se_sleep)
1.2 / sqrt(25)                         # same spread, n = 25
sqrt(0.58 * 0.42 / 400)                # campus poll
15 / sqrt(200)                         # blood-pressure arm, mmHg
1.5 / sqrt(250)                        # mean daily return, per cent
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
   n mean   SD   SE 
16.0  6.6  1.2  0.3 
[1] 0.24
[1] 0.02467793
[1] 1.06066
[1] 0.09486833
```

In Excel, the standard error of a column of data in A2:A17 is `=STDEV.S(A2:A17)/SQRT(COUNT(A2:A17))`. Note that `COUNT` ignores blank cells, so n is the number of values actually used.

#### Practice

**Sort 7.2.2.** Label each as describing the SD or the SE: (a) how much students' sleep varies; (b) how precise the average sleep estimate is; (c) shrinks as n grows; (d) stays roughly the same as n grows.
*Answer:* (a) SD; (b) SE; (c) SE; (d) SD.

**Try 7.2.2-a.** Working by hand, find the SE of the mean when the sample SD is 15 and 36 observations were taken.
*Hint:* Divide by √n.
*Answer:* 15/√36 = 15/6 = 2.5.

**Try 7.2.2-b.** The standard error of a mean is σ/√n. By how much must n grow to halve the standard error?
*Hint:* What must √n do?
*Answer:* By a factor of four. Halving σ/√n needs √n to double, so n must be multiplied by 4.

**Check 7.2.2.** As n increases, the SD of the data… (a) shrinks to 0; (b) grows; (c) equals the SE; (d) stays about the same.
*Answer:* (d). The SD describes individuals, and adding more individuals does not make them more alike.

**Explore 7.2.2.** The SD-versus-SE widget shows two histograms side by side: one of individual students and one of sample means. Before moving any slider, decide which of the two widths belongs in a confidence interval for the mean, and describe the error that using the wrong one would cause.
*Answer:* The narrower histogram of sample means, whose width is the SE. An interval built from the SD would be far too wide for the mean. It would describe where individual students lie, not where the population mean plausibly lies.

### 7.2.3 How the Standard Error Shrinks with n

**Study time: about 30 minutes**

#### The Core Idea

The standard error formula shows that precision costs data. The exchange rate, however, is unforgiving. Because n appears under a square root, a sample twice as large cuts the SE by only about 29%. Cutting the SE in half takes a sample four times as large.

:::equation
$$
\frac{\mathrm{SE}_{\text{new}}}{\mathrm{SE}_{\text{old}}} = \sqrt{\frac{n_{\text{old}}}{n_{\text{new}}}}, \qquad
\text{e.g. } \sqrt{\tfrac{1}{2}} \approx 0.707
$$
:::

The ratio says that the SE scales with the square root of the ratio of sample sizes. Doubling n multiplies the SE by about 0.707, a cut of 29%. Quadrupling n multiplies it by exactly 0.5.

#### Building the Intuition

Precision grows the way a tree grows tall, not the way a wall rises brick by brick. Early growth is fast, because each new observation still changes the average noticeably. Later growth is slow, because the average is already stable. The first few hundred observations buy a great deal of precision. The next few thousand buy much less, polishing an SE that is already small.

The picture also shows what extra data cannot do. A tree planted in the wrong place does not move however tall it grows. A biased design is the wrong place, and a larger sample just produces a more precise wrong answer. Topic 7.3.4 returns to this.

#### Worked Example: The Square-Root Law in Numbers

Keep σ = 1.2 hours fixed and let the sleep sample grow.

| n | SE = 1.2/√n (hours) |
|---|---|
| 25 | 0.240 |
| 100 | 0.120 |
| 400 | 0.060 |
| 2,500 | 0.024 |

Four times the data halves the SE, and sixteen times the data quarters it. Even 2,500 students leave an SE of 0.024 hours, about a minute and a half, which is small but not zero.

Polls follow the same arithmetic. A poll with a 95% margin of about ±5 points at n = 400 needs n = 1,600, four times as many respondents, to reach about ±2.5 points. This is why so many published polls use about 1,000 respondents: going to 4,000 would only cut a margin of about ±3 points to about ±1.5 points, at roughly four times the cost. At the far end of the scale, 10 million records produce a minute standard error, and a dashboard or an AI summary can present that as if it were certainty. The tiny SE describes random sampling error only. It says nothing about whether the 10 million records came from the right population.

#### Hong Kong Application: Does Population Size Matter?

A random sample of 1,000 Hong Kong residents and a random sample of 1,000 residents of a town of 50,000 give almost equally precise means. This surprises many people, but it follows from the formula. The SE depends on n, not on the size of the population, provided the population is much larger than the sample. The number of people measured sets the precision. The number left unmeasured barely matters.

```r
# [R 7.2-D] The square-root law, and the finite-population correction
sigma <- 1.2
n <- c(25, 100, 400, 2500)
data.frame(n = n, SE = round(sigma / sqrt(n), 3))
1 - sqrt(1/2)                                   # cut in SE from doubling n
qnorm(0.975) * sqrt(0.25 / c(400, 1600))        # poll margins at p = 0.5
fpc <- function(n, N) sqrt((N - n) / (N - 1))
c(hong_kong = fpc(1000, 7497800), small_town = fpc(1000, 50000))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
     n    SE
1   25 0.240
2  100 0.120
3  400 0.060
4 2500 0.024
[1] 0.2928932
[1] 0.04899910 0.02449955
 hong_kong small_town 
 0.9999334  0.9899594
```

:::extension{title="Extension — The Finite-Population Correction" prerequisite="7.2.2; sampling without replacement (Topic 2.4.3)"}
When a sample is drawn without replacement from a population of size N, the standard error of the mean has an extra factor.

$$
\mathrm{SE}(\bar x) = \frac{\sigma}{\sqrt{n}}\sqrt{\frac{N-n}{N-1}}
$$

The correction depends on the sampling fraction n/N, not on N alone. For a sample of 1,000 from the 7,497.8 thousand residents of Hong Kong (land population, mid-2025; C&SD Table 110-02001), the factor is 0.99993, so the correction makes no practical difference. For the same sample from a town of 50,000, the factor is about 0.990, a 1% reduction in the SE. The factor only becomes important when the sample is a large part of the population: surveying 600 of a faculty's 800 students, for example, gives a factor of about 0.50.

**Extension practice.** A department surveys 600 of its 800 students at random. By what factor does the finite-population correction shrink the SE, compared with the formula σ/√n?
*Answer:* √(200/799) ≈ 0.50. The SE is about half what the uncorrected formula gives, because three-quarters of the population has been measured.
:::

#### Practice

**Try 7.2.3-a.** With 50 observations the SE is 0.3. Keeping the population and the design unchanged, what is it with 200 observations, and why does this need only one step of reasoning?
*Hint:* By what factor has n grown?
*Answer:* 0.15. Because n has been multiplied by exactly 4, the SE is divided by √4 = 2.

**Try 7.2.3-b.** Is a random sample of 1,000 Hong Kong residents much less precise than a random sample of 1,000 people in a town of 50,000? Use the formula to decide, then say in one sentence why the people left out hardly affect precision.
*Hint:* Look for N in SE = σ/√n.
*Answer:* No. When the population is much larger than the sample, precision depends on n alone. The SE measures how much a sample of this size wobbles, and that does not depend on how many people were left out.

**Check 7.2.3.** For the SE to fall to a third of its value, the sample size must grow by a factor of… (a) 3; (b) 6; (c) √3; (d) 9.
*Answer:* (d) 9, because √9 = 3.

**Explore 7.2.3.** Slide the sample size in the SE-against-n widget from 25 up to 1,600. Keep two ratios in view: how many times bigger n has become, and how many times smaller the SE has become.
*Answer:* n grows 64-fold while the SE shrinks only 8-fold, because √64 = 8. The gap between the two ratios is the square-root law.

## AI Companion Task: Simulate a Sampling Distribution

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft, in R, a simulation that builds a sampling distribution by drawing many new samples and recording the mean each time.

**Prompt.** "Write commented R code that sets one seed, takes 2,000 independent samples of 25 values from N(7.0, 1.2²), saves the mean of every sample, and reports the average and the SD of those 2,000 means. Do the same again with samples of 100."

**Verify.**
- Is a fresh sample generated on every pass of the loop, or is one sample being recycled or shuffled? Recycling one sample produces a falsely narrow distribution.
- Is the SD of the simulated means compared with 1.2/√n? Simulation and formula should agree closely. A clear disagreement means one of them is set up wrongly.
- Is the seed set once, at the top, so that the whole run can be reproduced?
- A second draft task: ask for code that prints n, mean, SD and SE of a column `sleep_hours` (non-missing values only), each labelled with units. Check that n is the number of non-missing values actually used, that SE = SD/√n with the same n, and that the labels say plainly which number is the SD and which the SE.
:::

:::workbench{title="WebR workbench"}
Run R 7.2-A, then change 25 to 100 in the `means25` line and predict the new SD of the means before running it. Your prediction should be 1.2/√100 = 0.12. Next, change the seed and run again. The SD of the means should change only in the third decimal place. If it changes more than that, ask why.
:::

## One-Minute Summary

- A statistic varies from sample to sample even when every sample is drawn honestly. Its sampling distribution has a centre, a spread and a shape.
- The standard error is the spread of that distribution: SE(x̄) = σ/√n ≈ s/√n and SE(p̂) ≈ √(p̂(1 − p̂)/n). Keep it separate from the SD, which describes individuals.
- The SE shrinks with √n, so halving it costs four times the data. Population size barely matters, and bias does not shrink at all.

## Looking Ahead

Centre and spread are now in hand. One feature remains. The simulated sampling distributions in this topic all looked like bells, even for a proportion, which can take only a handful of values. Topic 7.3 explains why this happens, how large n must be for it to happen, and what it cannot fix.


---

# Topic 7.3 Central Limit Theorem

**Study time: about 150 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 3 of 10*

**Companion slides for Topic 7.3 (Central Limit Theorem):** [slides (PDF)](slides/topics/W07/T7_3/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_3/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/fqjVqEDKfi0)

## Why Do the Histograms Keep Looking Like Bells?

Topic 7.2 gave the centre and spread of a sampling distribution. Its simulations also showed something it did not explain. The histogram of sample means looked like a bell, and so did the histogram of teaching-poll proportions, even though a proportion is built from nothing but zeros and ones. This topic names the result behind that pattern and treats it with care. It states when the bell appears, how much data the bell needs, what goes wrong when it has not yet formed, and the one kind of error it can never repair.

### 7.3.1 The Theorem

**Study time: about 40 minutes**

#### The Core Idea

The **Central Limit Theorem** (CLT) says the following. Suppose n observations are drawn independently and at random from a population whose mean is μ and whose standard deviation σ is finite. Once n is sufficiently large, the sample mean x̄ is approximately normal, centred at μ, with standard deviation σ/√n.

:::equation
$$
\bar x \ \dot\sim\ N\!\left(\mu,\ \frac{\sigma^2}{n}\right), \qquad \mathrm{SE}(\bar x) = \frac{\sigma}{\sqrt{n}}
$$
:::

The dot over the tilde means "approximately distributed as". In the notation N(μ, σ²) the second number is a variance, so the SD of x̄ is σ/√n, the standard error from Topic 7.2.

Notice what the theorem does **not** require. The population does not need to be normal. It can be skewed, lumpy or flat. What the theorem needs is independent observations, a population with finite spread, and enough of them. Centre, spread and shape of the sampling distribution are then all known together.

Proportions are covered too, because p̂ is the mean of zero-or-one values. When observations are independent and the **success–failure condition** holds — np ≥ 10 and n(1 − p) ≥ 10 — p̂ is approximately normal with mean p and standard error √(p(1 − p)/n).

#### Building the Intuition

Averages tame extremes. A single heavy spender is balanced by the many modest spenders around them, and one unusually short night's sleep is diluted by typical nights. The mean is therefore pulled far less violently than any single observation, and the wobble that remains settles into a symmetric bell.

Picture a choir of untrained singers, each wildly off-key in one direction or the other. Taken together, their mean pitch sits near the intended note and varies around it in a bell shape, as long as each singer's error is their own. The picture also shows where the theorem breaks. If every singer copies the same wrong singer, the errors no longer cancel. If the choir is singing the wrong song, the average is wrong however many voices join.

:::extension{title="Extension — Two Everyday Consequences: Laboratory Averages and Insurance Pools" prerequisite="7.3.1 Core Idea"}
The same reasoning explains two everyday facts. In a laboratory, averages of repeated measurements have errors that are close to normal even when single measurement errors are not, which is why an averaged reading can be given a normal-based uncertainty and a single reading cannot. An insurer's total annual claims across a large pool of policies are close to normal, even though each policy's claim is extremely skewed: nothing in most years, a large amount in rare years.
:::

#### Worked Example: Skewed Daily Spending

Daily spending per person in Hong Kong is a deliberately awkward case. It is strongly right-skewed: most people spend modest amounts on a given day, and a few spend a great deal. As a synthetic model, take an exponential distribution with mean HK$80 and standard deviation HK$80.

1. **One person.** Under this model, the chance that one person spends more than HK$100 in a day is e^(−100/80) ≈ 0.287. Large values are common, because a single spender is often out in the long right tail.
2. **A group of 40.** By the CLT, the mean spending of 40 randomly chosen people is approximately normal with mean HK$80 and standard error 80/√40 ≈ HK$12.65, written N(80, 12.65²).
3. **The normal approximation.** P(x̄ > 100) ≈ P(Z > (100 − 80)/12.65) = P(Z > 1.58) ≈ 0.057.
4. **The check.** Because this is a model, two other answers are available. A simulation of 100,000 groups gives 0.0648. The exact answer, from the gamma distribution that the mean of exponentials follows, is about 0.065. The normal approximation is slightly low because some of the population's skew survives in the mean of 40. The Extension box below quantifies how much.

**[Widget: CLT explorer — three buttons switch between one person, a mean of a few people and a mean of many. The skewness of the plotted values is printed above the histogram.]**

```r
# [R 7.3-A] Skewed daily spending: exponential, mean HK$80, groups of 40
set.seed(7301)
mu <- 80; n <- 40
se <- mu / sqrt(n)                                  # SD equals mean for an exponential
c(one_person = pexp(100, rate = 1/mu, lower.tail = FALSE),
  normal_approx = pnorm(100, mean = mu, sd = se, lower.tail = FALSE),
  exact_gamma = pgamma(100, shape = n, rate = n/mu, lower.tail = FALSE))
xbar <- replicate(100000, mean(rexp(n, rate = 1/mu)))
mean(xbar > 100)                                    # simulated P(mean > 100)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
   one_person normal_approx   exact_gamma 
   0.28650480    0.05692315    0.06457037 
[1] 0.06475
```

#### Hong Kong Application: The Teaching Poll

The New Territories teaching poll from 7.2 satisfies both conditions for a proportion. The draws are independent random selections. The expected counts are np = 400 × 0.546 ≈ 218 and n(1 − p) ≈ 182, both far above 10. So p̂ is approximately normal with mean 0.546 and SE ≈ 0.0249. The CLT then tells us how often a poll lands within 5 percentage points of the truth: P(|p̂ − p| ≤ 0.05) ≈ P(|Z| ≤ 0.05/0.0249) ≈ 0.955. This is the reasoning that the margin of error in Topic 7.8 formalises.

```r
# [R 7.3-B] How often does a teaching poll land within 5 points of p?
p <- 4092.7 / 7497.8; n <- 400
se <- sqrt(p * (1 - p) / n)
c(np = n * p, n_1_minus_p = n * (1 - p), se = se)
pnorm(0.05 / se) - pnorm(-0.05 / se)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
          np  n_1_minus_p           se 
218.34138014 181.65861986   0.02489465 
[1] 0.9554059
```

:::extension{title="Extension — The Theorem Stated Precisely" prerequisite="Standardisation (6.5); the gamma family is mentioned but not required"}
In its classical form, for independent and identically distributed observations with mean μ and finite variance σ², the standardised mean converges in distribution to the standard normal.

$$
\frac{\sqrt{n}\,(\bar x - \mu)}{\sigma} \ \longrightarrow\ N(0, 1) \quad \text{as } n \to \infty
$$

The theorem describes a limit. It does not say how close the approximation is at any particular n. For exponential data the exact distribution of the mean is a gamma distribution, and the skewness of x̄ is 2/√n. At n = 40 that is 2/√40 ≈ 0.32, small but not zero, which is why the normal approximation in the worked example slightly underestimates the right-tail probability (0.057 against the exact 0.065).

**Extension practice.** For exponential data, how large must n be for the skewness of x̄ to fall below 0.1?
*Answer:* 2/√n < 0.1 requires √n > 20, so n > 400.
:::

#### Practice

**Try 7.3.1-a.** Samples of 64 are taken from a population whose SD is 20. Find the standard error of x̄ and state its units.
*Hint:* σ/√n.
*Answer:* 20/√64 = 2.5, in the same units as the original measurements.

**Check 7.3.1.** The CLT says the sampling distribution of x̄ is approximately normal… (a) only if the population is normal; (b) only for proportions; (c) for large n, almost whatever the population shape; (d) never.
*Answer:* (c). The theorem is about the shape of the mean, not the shape of the data.

**Explore 7.3.1.** In the CLT explorer, click through the three buttons and watch the printed skewness. What happens to it as you move from one person to a mean of a few and then a mean of many?
*Answer:* The skewness falls sharply. It is large for one person, smaller for a mean of a few and close to zero for a mean of many, while the centre stays at HK$80.

**Try 7.3.1-b.** For each response, decide whether the natural summary is a mean or a proportion: (a) hours of sleep last night; (b) whether a student lives in the New Territories; (c) the number of MTR trips taken in a week; (d) whether a resident supports a policy.
*Answer:* (a) mean; (b) proportion; (c) mean; (d) proportion. Numerical responses are summarised by a mean, and yes/no responses by a proportion.

### 7.3.2 How Large Must n Be?

**Study time: about 35 minutes**

#### The Core Idea

The theorem's phrase "large enough" is often replaced by a slogan: "thirty or more and all is well." In truth the answer turns on the **shape of the population**. A badly bent population leaves averaging more work to do before the bell appears.

- If the population is already normal, x̄ is normal for every n.
- With mild skew, n of about 15 to 30 is usually enough.
- With strong skew or heavy tails, n may need to be in the hundreds or more.
- For proportions, count expected successes and failures rather than total observations: np ≥ 10 and n(1 − p) ≥ 10.

So "n ≥ 30" is a rule of thumb for mild skew. It is not a guarantee for every dataset.

#### Building the Intuition

Think of kneading dough. A smooth mixture is ready almost at once, while a mixture full of lumps needs long working. Skew plays the part of the lumps and n the part of the kneading. Some dough never smooths at all: populations with extremely heavy tails, including some whose variance is infinite, break the theorem's conditions, and no sample size produces the promised bell.

:::extension{title="Extension — Three Contrasting Cases: Heights, Hospital Costs and Rare Complications" prerequisite="7.3.2 Core Idea"}
Three contrasting cases show the range. For adult heights, a mean of n = 10 is already close to normal, because heights are near-normal in the population. Little straightening is needed, although precision is a separate question. Hospital costs are the opposite case. A few patients cost a hundred times the median, so the average of even 50 patients may still be visibly skewed, and a budget built on a normal approximation would understate the chance of an expensive year. A complication that affects 1% of patients needs n ≥ 1,000 before np ≥ 10, since that is the point at which about ten complications can be expected. Proportions for rare events demand much larger samples than the total n makes it seem.
:::

#### Worked Example: Three Populations at n = 30

Compare three synthetic populations at the same sample size, n = 30, and print the skewness of the simulated means rather than judging by eye.

1. **Normal population.** The skewness of the means is −0.05, essentially zero.
2. **Mildly skewed gamma population** (shape 4, population skewness 1). The skewness of the means is 0.19. The means are already nearly normal.
3. **Strongly skewed lognormal population** (log-scale SD 1.2, population skewness about 11). The skewness of the means is 1.97. At n = 30 the bell curve is not yet a safe description.

A skewness falling towards zero is the theorem at work. A skewness that stays large is the warning.

**[Widget: three populations — switch between normal, gamma and lognormal populations, and compare the histogram of means at n = 30 with the bell curve drawn over it.]**

```r
# [R 7.3-C] Skewness of the sample mean at n = 30, three populations
set.seed(7302)
skew <- function(x) { m <- mean(x); mean((x - m)^3) / mean((x - m)^2)^1.5 }
reps <- 20000; n <- 30
m_norm  <- replicate(reps, mean(rnorm(n)))
m_gamma <- replicate(reps, mean(rgamma(n, shape = 4)))
m_lnorm <- replicate(reps, mean(rlnorm(n, meanlog = 0, sdlog = 1.2)))
round(c(normal = skew(m_norm), gamma = skew(m_gamma), lognormal = skew(m_lnorm)), 2)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
   normal     gamma lognormal 
    -0.05      0.19      1.97
```

#### When the Success–Failure Condition Fails

For a proportion, a small expected count produces a lumpy distribution. Take p = 0.25 and n = 10, so np = 2.5. One possible sample is no, no, yes, yes, no, no, no, no, no, no, giving p̂ = 0.2. Across many simulated samples, p̂ can take only the eleven values 0, 0.1, …, 1. Its histogram is unimodal but clearly skewed and lumpy, nothing like the smooth normal curve with the same mean (0.25) and SD (√(0.25 × 0.75/10) ≈ 0.137). As np and n(1 − p) both grow, the histogram fills in and becomes symmetric. Whatever the sample size, it stays centred at p, because p̂ is an unbiased estimator of p.

In a real poll p is unknown, so the condition is checked with p̂ in its place. This is the **plug-in principle**. For a teaching poll with p̂ = 0.53 from n = 400, the counts are 212 and 188, comfortably above 10.

```r
# [R 7.3-D] A lumpy sampling distribution: p = 0.25, n = 10
set.seed(7303)
phat <- rbinom(10000, size = 10, prob = 0.25) / 10
table(phat)                                   # only 11 possible values
c(mean = mean(phat), sd = sd(phat), theory_sd = sqrt(0.25 * 0.75 / 10))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
phat
   0  0.1  0.2  0.3  0.4  0.5  0.6  0.7  0.8 
 553 1896 2903 2438 1437  566  166   34    7 
     mean        sd theory_sd 
0.2488400 0.1369764 0.1369306
```

:::extension{title="Extension — How Fast Does Skewness Fade?" prerequisite="7.3.1"}
If a population has skewness γ₁, the skewness of the mean of n independent observations is γ₁/√n.

$$
\gamma_1(\bar x) = \frac{\gamma_1}{\sqrt{n}}, \qquad \gamma_1(\bar x) < 0.2 \iff n > 25\,\gamma_1^{2}
$$

For mild skew (γ₁ = 1), n > 25 is enough, which is roughly where the familiar rule of thumb comes from. For the lognormal population above, γ₁ ≈ 11.2, so the same target needs n > 25 × 11.2² ≈ 3,100. Strong skew raises the required sample size from tens to thousands.

**Extension practice.** A population has skewness 3. How large must n be for the skewness of x̄ to fall below 0.2?
*Answer:* n > 25 × 3² = 225.
:::

:::extension{title="Extension — Python Route (Optional Cross-Check): When the Bell Never Forms" prerequisite="Topic 7.3.2; basic Python"}
Python cross-check only. Every number used in the lesson comes from the R blocks; this panel shows the same idea in a second language, so that a result can be confirmed by an independent route.

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(7306)
for n in (30, 300, 3000):
    m = (rng.pareto(1.5, size=(10000, n)) + 1).mean(axis=1)   # Pareto, shape 1.5: infinite variance
    print(f"n = {n:4d}: skewness of the means {stats.skew(m):6.2f}")
```

```text
## Python 3 output (run by Copilot, 2026-12-16)
n =   30: skewness of the means  38.00
n =  300: skewness of the means  54.40
n = 3000: skewness of the means  33.42
```

A Pareto population with shape 1.5 has a finite mean but an infinite variance, so it breaks the CLT's finite-spread condition. The skewness of the means does not settle towards zero as n grows; it jumps about at large values, driven by a few enormous draws. This is the dough that never smooths, from the Building the Intuition paragraph above.
:::

#### Practice

**Sort 7.3.2.** Decide whether a small n is fine for the mean, or a large n is needed: (a) adult heights; (b) annual insurance claims per policy; (c) roughly symmetric exam marks; (d) the proportion of patients with a 1% complication.
*Answer:* (a) small n fine; (b) large n needed; (c) small n fine; (d) large n needed.

**Try 7.3.2-a.** A success occurs with probability 0.02. Find the smallest sample size for which the success–failure condition holds.
*Hint:* Solve np ≥ 10 for n.
*Answer:* n ≥ 10/0.02 = 500. The failure count, 0.98n, is then far above 10.

**Check 7.3.2.** "n ≥ 30 guarantees normality of x̄" is… (a) a rough rule that fails for strongly skewed data; (b) always true; (c) true for proportions only; (d) the definition of the CLT.
*Answer:* (a). How large n must be depends on the shape of the population.

**Explore 7.3.2.** Switch the widget to the lognormal population. How does the histogram of means compare with the bell curve drawn over it?
*Answer:* The histogram is still visibly right-skewed. Its peak sits to the left of the curve's peak, and its right tail extends beyond the curve.

### 7.3.3 Skewed Populations and Interval Coverage

**Study time: about 25 minutes**

#### The Core Idea

Shape matters most when it changes a conclusion. When the population is skewed, the sampling distribution of x̄ at moderate n is itself slightly skewed in the same direction, a diluted copy of the population's shape. A symmetric interval built on the normal or t curve then misses the true mean more often than its label promises. Its actual **coverage**, the proportion of intervals that contain the true value, falls below the stated level. The misses are also unbalanced: most of them happen on one side, since the stretched tail of the sample means extends further on the skewed side.

#### Building the Intuition

The CLT straightens a bent nail one hammer blow at a time. A slightly bent nail needs a few blows. A badly bent nail needs many more, and before then any measurement that assumes the nail is straight will be off in a predictable direction. No single number of blows suits every nail.

#### Worked Example: How Often Does a "95%" Interval Catch the Mean Wait?

The clinic waiting-time file `clinic_waits.csv`, first met in Week 4, records 230 visits. Of these, 31 have no wait recorded, leaving n = 199 recorded waits. The mean wait is 12.27 minutes and the median is 10.7 minutes. The gap between them is itself a sign of right skew, and the sample skewness is 2.45.

To measure the damage skew does to intervals, treat the 199 recorded waits as if they were the whole population, with known mean 12.27 minutes.

1. At each sample size n = 5, 10, 30, 100 and 199, draw 4,000 random samples (with replacement) from the 199 waits.
2. From each sample, build a 95% t interval exactly as a researcher would (Topic 7.7).
3. Count how many intervals contain 12.27. That proportion is the actual coverage.

In the R run below, the actual coverage is 0.916 at n = 5, 0.919 at n = 10, 0.926 at n = 30 and 0.943 at n = 100, all against the advertised 95%. At the real sample size, n = 199, it is 0.937. That is slightly below the figure for n = 100, but each coverage figure here carries a Monte Carlo standard error of about 0.004, so the two are equal within simulation noise; the table is reported exactly as run. The interval from the full dataset can be trusted reasonably well. The failure is a small-sample failure, which is exactly where researchers are most tempted to lean on a formula.

**[Widget: coverage against n — find the sample size at which coverage first reaches 94%.]**

```r
# [R 7.3-E] Coverage of the 95% t interval when the population is skewed
waits <- read.csv("clinic_waits.csv")
w <- waits$wait_min[!is.na(waits$wait_min)]
skew <- function(x) { m <- mean(x); mean((x - m)^3) / mean((x - m)^2)^1.5 }
c(rows = nrow(waits), missing = sum(is.na(waits$wait_min)), n = length(w),
  mean = mean(w), median = median(w), skewness = skew(w))

set.seed(7304)
mu <- mean(w)
coverage <- function(n, reps = 4000) {
  hit <- replicate(reps, {
    x <- sample(w, n, replace = TRUE)
    ci <- mean(x) + c(-1, 1) * qt(0.975, n - 1) * sd(x) / sqrt(n)
    ci[1] <= mu && mu <= ci[2]
  })
  mean(hit)
}
sizes <- c(5, 10, 30, 100, 199)
data.frame(n = sizes, coverage = sapply(sizes, coverage))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
      rows    missing          n       mean     median   skewness 
230.000000  31.000000 199.000000  12.267839  10.700000   2.449066 
    n coverage
1   5  0.91550
2  10  0.91875
3  30  0.92600
4 100  0.94300
5 199  0.93725
```

Coverage is one question; whether the mean is the right summary at all is another. The Extension below takes that second question to the clinic and to hospital budgets.

:::extension{title="Extension — Hong Kong Application: Is the Mean the Right Summary?" prerequisite="7.3.3 worked example"}
Whenever a mean is computed from skewed data, ask two things. Can the interval be trusted at this sample size? Second, is the mean the right summary for the question? For a statement about the typical patient's experience at the clinic, the median of 10.7 minutes is the better summary. For the total burden on the clinic's staff, the mean is the right one, because a total is the mean multiplied by the number of patients. Health-service budgets work the same way. A hospital cluster budgets from the mean cost per patient, however skewed the individual costs. For that purpose the mean is the correct target. What needs care is the interval around it: a simulation check and an honest statement of coverage.

There are honest options, and none of them is "ignore it". You can check coverage by simulation or the bootstrap, gather more data so that the averaging has longer to act, or report the median if typical experience is the real question.
:::

:::extension{title="Extension — The Sample as a Stand-In Population" prerequisite="7.3.3 worked example"}
The worked example treated the observed sample as if it were the population and resampled from it. This is the central idea of the **bootstrap**, developed in the course's Extension unit E3. Skew-corrected bootstrap intervals, such as the percentile and BCa intervals, usually come closer to their nominal coverage at small n than the symmetric t interval. The cost is extra computation, and the method still assumes the original sample was random.

**Extension practice.** Why must the resampling in R 7.3-E be done *with* replacement when n = 199?
*Answer:* Drawing 199 values from 199 without replacement would reproduce the original sample exactly, every time. Every "sample" would be identical and the simulation would say nothing about variability.
:::

#### Practice

**Try 7.3.3-a.** A colleague argues that skewed data rule out any confidence interval for the mean. In a short paragraph, say which part of this is sound, which part goes too far, and how you would handle the clinic waits.
*Hint:* Think about the CLT, the size of n and what the question is asking.
*Answer:* The warning is right that skew can lower the coverage of a t interval, especially at small n. It is overstated for the clinic data, because with n = 199 the CLT has done most of its work and the simulated coverage is close to 95%. I would compute the t interval, check its coverage by simulation as in R 7.3-E, and ask whether the mean or the median answers the actual question.

**Check 7.3.3.** When the population is skewed and n is moderate, the sampling distribution of x̄ is… (a) slightly skewed in the same direction; (b) exactly normal; (c) skewed in the opposite direction; (d) uniform.
*Answer:* (a). The mean inherits a diluted version of the population's skew, which fades as n grows.

**Explore 7.3.3.** In the coverage widget, locate the first sample size where coverage reaches 94%. How does it compare with the rule-of-thumb 30?
*Answer:* In the run of R 7.3-E, coverage first reaches 94% at n = 100 (0.943). The reading at n = 199, 0.937, is a little lower only because of simulation noise of about ±0.004 per figure. Compare that value with 30: for a population this skewed, the rule of thumb is too optimistic.

### 7.3.4 What the Theorem Does Not Fix

**Study time: about 35 minutes**

#### The Core Idea

Imagine collecting 50,000 online responses, computing a beautifully narrow interval and discovering later that it missed the truth badly. The CLT covers **random sampling error** only: the variation that arises because one random sample was drawn and not another. Bias in who ends up in the sample is outside its reach, and it does not fix dependence between observations, because neither of these is the error the theorem describes.

With very large samples this limitation does the most damage. The standard error becomes tiny as n grows while the bias stays exactly where it was, so the result is a very precise interval around the wrong value. This combination of maximum confidence and minimum correctness is sometimes called the **big data paradox**. It is a design failure, and the formula hides it.

Dependence breaks the machinery in a different way. Students in the same tutorial, repeated measurements on the same people and successive days in a time series all carry less independent information than their count suggests. The formula's standard error is then too small.

#### Building the Intuition

The CLT is like a very precise scale on a market stall in Mong Kok. It reports whatever is placed on it to two decimal places. Put the wrong bag of rice on it and you get a very precise wrong weight, while the scale itself works perfectly. The scale cannot tell you which bag you were meant to weigh.

#### Worked Example: 50,000 Self-Selected Responses Against 1,000 Random Ones

Build a simulated population of one million in which support for a proposal is exactly 30%. Any method that repeatedly lands far from 30% is failing, however narrow its intervals look.

1. **An online poll.** Let supporters be 1.57 times as likely as opponents to answer, a mild and realistic amount of self-selection. The respondents now arrive in large numbers but are no longer a random sample. The share of supporters among respondents is aimed at 1.57(0.30)/(1.57(0.30) + 0.70) ≈ 0.402. In the R run, 49,779 people respond, giving an estimate of 0.3992 with 95% interval 0.3949 to 0.4035.
2. **A genuine random sample of 1,000.** The estimate is 0.2920 with 95% interval 0.2638 to 0.3202, a margin of about ±2.8 points. The interval is much wider, but it is centred near the right value.
3. **The moral.** Precision is not accuracy. A narrow interval measures how consistently a method repeats itself, not how close it lands to the truth.

**[Widget: two intervals — the self-selected online poll and the random sample, drawn against the true value of 30%.]**

```r
# [R 7.3-F] Self-selection: a huge biased sample against a small random one
set.seed(7305)
N <- 1e6
support <- c(rep(1, 0.30 * N), rep(0, 0.70 * N))       # truth: exactly 30%
base_rate <- 0.0427                                     # opponents' response rate
respond <- rbinom(N, 1, ifelse(support == 1, 1.57 * base_rate, base_rate)) == 1
ci <- function(x) { p <- mean(x); n <- length(x)
  round(c(n = n, estimate = p, p + c(-1, 1) * qnorm(0.975) * sqrt(p * (1 - p) / n)), 4) }
ci(support[respond])                                    # online poll
ci(sample(support, 1000))                               # random sample of 1,000
1.57 * 0.30 / (1.57 * 0.30 + 0.70)                      # where the online poll is aimed
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
         n   estimate                       
49779.0000     0.3992     0.3949     0.4035 
        n  estimate                     
1000.0000    0.2920    0.2638    0.3202 
[1] 0.4022203
```

#### Hong Kong Application: Who Answered?

Large online polls have produced narrow intervals that missed election outcomes by several times their quoted margins. Sampling error did not cause those misses. The respondents were the wrong people, and there were a great many of them. Hospital records raise the same issue in a public-health setting. Patients in Hong Kong's public hospitals are not a random sample of the community, being on average older, sicker and more likely to seek care. A disease rate estimated from hospital records can therefore be far from the community rate, however complete the records are.

:::callout{title="Check the design first"}
Before admiring a narrow interval, ask three questions. Who could have ended up in the sample? Could the chance of responding depend on the answer? Are the observations independent, or are they clustered by tutorial, household or person? The CLT answers none of these questions.
:::

:::extension{title="Extension — Why Bias Survives Any n" prerequisite="Mean squared error (7.5.4) is previewed here"}
Topic 7.5.4 introduces the mean squared error of an estimator, which splits into squared bias plus variance. For a mean from a biased design with bias b, the variance term shrinks with n but the bias term does not.

$$
\mathrm{MSE} = b^{2} + \frac{\sigma^{2}}{n} \ \longrightarrow\ b^{2} \quad \text{as } n \to \infty
$$

With 50,000 responses the variance term is almost zero, so nearly all of the remaining error is bias: about 10 percentage points in the simulation above. A related decomposition from survey statistics expresses the error of a non-random sample as the product of three things: the correlation between responding and the answer, a factor that grows with the share of the population left out, and the population's spread. Even a tiny correlation between responding and the answer, multiplied by a large population, can outweigh the benefit of a huge n.

**Extension practice.** A biased design has bias 0.10 and σ = 0.46. What is the MSE at n = 1,000 and at n = 50,000?
*Answer:* At n = 1,000: 0.01 + 0.2116/1,000 ≈ 0.01021. At n = 50,000: 0.01 + 0.2116/50,000 ≈ 0.01000. Fifty times the data removes almost nothing, because almost all of the error is bias.
:::

#### Practice

**Sort 7.3.4.** Does the CLT help or not? (a) random sampling noise in x̄; (b) volunteers more motivated than average; (c) a skewed population with a random sample of n = 500; (d) students clustered in the same tutorials; (e) a survey that only reaches smartphone users.
*Answer:* (a) helps; (b) does not help; (c) helps; (d) does not help; (e) does not help.

**Try 7.3.4-a.** An AI assistant computes the mean rating of a campus food app from 80,000 ratings and offers "95% CI 4.21 to 4.23" as decisive. Which question comes before admiring that precision, and what reply would satisfy you?
*Hint:* Think about the design before the arithmetic.
*Answer:* Ask who rated the app and how they came to rate it. App ratings are voluntary responses: people with strong opinions rate more often. A satisfactory answer would describe a random sample of users, or at least show that raters resemble all users. Without that, the narrow interval measures precision around a possibly biased value.

**Check 7.3.4.** Which does the CLT fix? (a) selection bias; (b) dependence; (c) random sampling variability; (d) measurement bias.
*Answer:* (c). The theorem describes random error only.

**Explore 7.3.4.** Compare the two intervals in the widget. Which belongs in a briefing to a decision-maker, and which would a headline writer prefer?
*Answer:* The random-sample interval is the one to report, because it is centred near the truth. The online interval looks more impressive because it is narrower. The gap between those two answers is the trap.

## AI Companion Task: A CLT Demonstration

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft, in R, a demonstration that draws samples from a skewed population and plots the means at several sample sizes.

**Prompt.** "Write R code that sets a seed once, generates 5,000 samples from an exponential distribution with mean 1 at each of n = 1, 5 and 30, plots the three histograms of sample means in one row sharing a common horizontal scale, and prints the skewness of the means at each n."

**Verify.**
- Is the horizontal scale identical in all three panels? Rescaled axes hide or inflate the narrowing of the means, which is the whole point of the picture.
- Does the printed skewness fall as n grows, towards zero? For an exponential population it should be close to 2, 2/√5 ≈ 0.89 and 2/√30 ≈ 0.37.
- Is the seed set once, at the top?
:::

:::workbench{title="WebR workbench"}
Upload `clinic_waits.csv` to the WebR panel and run R 7.3-E. Then add n = 50 to `sizes` and predict, before running, whether its coverage will lie between the values for n = 30 and n = 100. Next, re-run with a different seed. Coverage figures based on 4,000 intervals wobble by about ±0.35 percentage points (one Monte Carlo SE), so differences smaller than that between runs are noise.
:::

## One-Minute Summary

- Means of many independent observations are approximately normal, N(μ, σ²/n), almost whatever the population's shape, once n is large enough for that shape.
- "Large enough" depends on skewness: tens for mild skew, hundreds or thousands for strong skew, and np ≥ 10 and n(1 − p) ≥ 10 for proportions. Under-formed bells make intervals miss more often than advertised.
- The theorem covers random sampling error only. It does nothing about biased selection or dependence, and a huge biased sample gives a precise wrong answer.

## Looking Ahead

The normal curve has been doing all the work so far, but it assumed σ was known. In practice σ is estimated from the same data, and that extra uncertainty needs a curve of its own. Topic 7.4 introduces the t distribution, along with the χ² and F distributions that later weeks will use.


---

# Topic 7.4 t, Chi-Square and F Distributions

**Study time: about 95 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 4 of 10*

**Companion slides for Topic 7.4 (t, Chi-Square and F Distributions):** [slides (PDF)](slides/topics/W07/T7_4/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_4/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/TCeRAz4DngQ)

## Three Curves That Appear in Every Output

The sampling distributions of means and proportions are now familiar, and the normal curve has described them well. From this point on, three more curves appear in almost every table and software printout: t, χ² and F. This topic explains where each comes from, which job each does and how to read the numbers it supplies. You will rarely need their formulas. You will constantly need to know which curve a method uses and why.

### 7.4.1 Three Families of Curves

**Study time: about 30 minutes**

#### The Core Idea

**Why the normal curve is not enough.** The SE of a mean is σ/√n, but σ is almost never known. As with proportions, the sample value stands in for it, so the SE becomes s/√n. With plenty of data, s is close to σ and nothing much changes. With a small sample, s is itself uncertain. It may come out too small, and then x̄ appears more precise than it really is. Treating (x̄ − μ)/(s/√n) as if it were normal understates how far x̄ can stray.

The three families each answer a different need.

- **t** is a bell centred at 0 with heavier tails than the normal. It describes a mean standardised with the estimated s in place of σ. Its tails are heavier because the denominator itself varies from sample to sample.
- **χ²** (chi-square) takes only positive values and is skewed to the right. It is built from sums of squared normal variables, and squaring removes any chance of a negative value. It is the curve for tables of counts.
- **F** is a ratio of two variance estimates. It is the curve for comparing several group means at once, in the analysis of variance (ANOVA) met later in the course, and for judging a regression model as a whole.

Each is not one curve but a **family**, indexed by degrees of freedom (df), which 7.4.2 defines. As the df grow, t approaches the standard normal, because s becomes a reliable stand-in for σ. χ² becomes more symmetric as its many squared terms average out.

#### Building the Intuition

The t distribution is the normal curve wearing a thicker coat. The extra thickness in the tails is an honest allowance for not knowing σ. With more data, s steadies and the coat can be thinned, until by about 30 df the two curves are hard to tell apart by eye.

Each curve has a natural home in a CUHK setting:

- **t:** a confidence interval for mean sleep from just 16 students, where σ is unknown and s must stand in for it.
- **χ²:** whether the faculty a student belongs to is linked to where they prefer to study, a question answered from a table of counts.
- **F:** whether three teaching methods produce different mean marks, beyond what student-to-student variation alone would produce.

#### Worked Example: Match Each Method to Its Curve

| Job | Curve | Degrees of freedom |
|---|---|---|
| Interval for one mean with σ unknown (Topic 7.7) | t | n − 1 |
| Test of independence in an r × c table of counts (later weeks) | χ² | (r − 1)(c − 1) |
| Comparing k group means, N observations in total (ANOVA) | F | (k − 1, N − k) |
| A regression slope (later in the course) | t | n − 2 |
| The overall regression test | F | (number of slopes, n − number of slopes − 1) |

**[Widget: three families — switch between t, χ² and F and adjust the df. Inspect where each curve is defined.]**

```r
# [R 7.4-A] The three families, and where each can take values
curve(dnorm(x), -4, 4, lty = 2, ylab = "density", main = "t with 3 df against the normal")
curve(dt(x, df = 3), -4, 4, add = TRUE, lwd = 2)
c(P_t3_below_minus1 = pt(-1, df = 3),         # t can be negative
  P_chisq4_below_0  = pchisq(0, df = 4),       # chi-square cannot
  P_F_2_27_below_0  = pf(0, df1 = 2, df2 = 27))# F cannot
# tail beyond 2 under the normal and under t with 3, 10 and 30 df
round(c(normal = 2 * pnorm(-2), t3 = 2 * pt(-2, 3),
        t10 = 2 * pt(-2, 10), t30 = 2 * pt(-2, 30)), 4)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
P_t3_below_minus1  P_chisq4_below_0  P_F_2_27_below_0 
        0.1955011         0.0000000         0.0000000 
normal     t3    t10    t30 
0.0455 0.1393 0.0734 0.0546
```

:::extension{title="Extension — How the Three Curves Are Built" prerequisite="Normal and χ² variables (6.5); independence (5.7)"}
The three families are linked by construction. Let Z be standard normal and V be χ² with ν df, independent of each other. Dividing Z by the square root of V/ν gives a t variable. Dividing one χ² variable by its df, and then by another independent χ² variable divided by its df, gives an F variable.

$$
\frac{Z}{\sqrt{V/\nu}} \sim t_{\nu}, \qquad
\frac{V_1/\nu_1}{V_2/\nu_2} \sim F_{\nu_1,\,\nu_2}, \qquad
t_{\nu}^{2} \sim F_{1,\,\nu}
$$

The last identity says that a squared t variable is an F variable with 1 numerator df. This is why, in simple regression, the overall F statistic equals the square of the slope's t statistic (Topic 10.4.5).

**Extension practice.** If T has a t distribution with 20 df, what is the distribution of T²?
*Answer:* F with 1 and 20 df.
:::

#### Practice

**Sort 7.4.1.** Match each to t, χ² or F: (a) an interval for one mean with σ unknown; (b) a test of independence in a two-way table; (c) comparing several group means; (d) symmetric with heavier tails than the normal; (e) a ratio of two variance estimates.
*Answer:* (a) t; (b) χ²; (c) F; (d) t; (e) F.

**Try 7.4.1-a.** Reasoning from construction, not recall, decide which of the three curves allows values below zero. Give one sentence of justification for each curve.
*Hint:* Look at what is squared or divided.
*Answer:* Only t. A t variable has a normal numerator, which can be negative. A χ² variable is a sum of squares, which is never negative. An F variable is a ratio of two such sums, and a ratio of positive quantities is positive.

**Check 7.4.1.** As the df increase, the t distribution approaches… (a) the standard normal; (b) χ²; (c) F; (d) uniform.
*Answer:* (a). As s becomes a reliable estimate of σ, the extra tail weight disappears.

**Explore 7.4.1.** Switch between the three families in the widget and look at where each curve is defined. Which can take negative values, and what in their construction decides that?
*Answer:* Only t extends below zero. χ² and F start at zero because they are built from squared quantities.

### 7.4.2 Degrees of Freedom

**Study time: about 25 minutes**

#### The Core Idea

Every curve in 7.4.1 came with a "df", quoted without explanation. **Degrees of freedom** are the number of values left at liberty after the data have been used to estimate something. Every estimate ties the values together with one restriction, and every restriction costs one independent piece of information about spread. Each estimated parameter uses up one degree of freedom.

#### Building the Intuition

Picture guests choosing seats at a banquet. Each rule the host announces removes one choice, and only the choices left over are genuinely open. Estimating a parameter adds one such rule.

A budget shows the same structure. A HK$1,000 budget split among four items lets you choose the amounts for three items freely. The fourth is fixed by whatever remains of the HK$1,000. Four numbers and one constraint leave 3 degrees of freedom.

#### Worked Example: The Forced Fifth Value

Five numbers average 10, so their total is 50. If the first four are 8, 12, 9 and 11, they add to 40, and the last number is forced to be 10. It has no choice in the matter. Five values measured around their own mean therefore carry only four degrees of freedom.

The same reasoning explains a rule met when spread was first summarised. Deviations from the sample mean must sum to zero, so only n − 1 of them are free. That is why the sample variance divides by n − 1. Topic 7.5.2 shows the consequence: dividing by n instead gives a variance that is too small on average.

Three cases occur so often that they are worth knowing by heart:

- A one-sample t procedure has n − 1 df, because the mean was estimated.
- A χ² test on a table with r rows and c columns has (r − 1)(c − 1) df, since the margins of the table fix the remaining cells.
- Simple regression residuals have n − 2 df, because an intercept and a slope are both estimated.

More degrees of freedom mean a steadier variance estimate, so the t multiplier shrinks and intervals become narrower.

**[Widget: df slider — move the df from 1 to 99 and watch the t curve and its two-sided tail area beyond 1.96.]**

```r
# [R 7.4-B] Degrees of freedom: the forced value, and how t tails shrink with df
x4 <- c(8, 12, 9, 11)
fifth <- 5 * 10 - sum(x4); fifth
c(sum_of_deviations = sum(c(x4, fifth) - mean(c(x4, fifth))))
df <- c(1, 2, 5, 10, 15, 30, 60, 99)
data.frame(df = df, tail_beyond_1.96 = round(2 * pt(-1.96, df), 4))
min(which(2 * pt(-1.96, 1:200) < 0.055))   # first df with tail area below 0.055
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 10
sum_of_deviations 
                0 
  df tail_beyond_1.96
1  1           0.3003
2  2           0.1891
3  5           0.1073
4 10           0.0784
5 15           0.0688
6 30           0.0593
7 60           0.0546
8 99           0.0528
[1] 56
```

:::extension{title="Extension — Degrees of Freedom as Dimensions" prerequisite="Vectors; the χ² distribution"}
Geometrically, the vector of deviations from the mean, x − x̄·**1**, is perpendicular to the vector of ones, so it lives in an (n − 1)-dimensional space. For normal data this gives the sampling distribution of the sample variance.

$$
\frac{(n-1)\,s^{2}}{\sigma^{2}} \sim \chi^{2}_{\,n-1}
$$

In a regression with p slopes plus an intercept, the residuals lose p + 1 dimensions and have n − p − 1 df. The χ² result above is the ingredient that, combined with a normal numerator, produces the t distribution of 7.4.1.

**Extension practice.** A regression has 3 slopes, an intercept and n = 50 observations. How many residual df does it have?
*Answer:* 50 − 3 − 1 = 46.
:::

#### Practice

**Try 7.4.2-a.** A table of counts has 3 rows and 4 columns. Before using the formula, reason from the fixed totals: how many df does its χ² test have?
*Hint:* (r − 1)(c − 1).
*Answer:* (3 − 1)(4 − 1) = 6.

**Try 7.4.2-b.** With 16 observations, how many df does a one-sample t procedure carry, and which estimate accounts for the one that is lost?
*Hint:* n − 1.
*Answer:* 15. The sample mean, estimated from the same 16 values, uses up one degree of freedom.

**Check 7.4.2.** Simple linear regression residuals have df… (a) n; (b) n − 1; (c) 2; (d) n − 2.
*Answer:* (d). Two parameters, an intercept and a slope, are estimated.

**Explore 7.4.2.** Slide the df in the widget from 1 to 99 and watch the tail area beyond ±1.96. Roughly where does it come close to 0.05, the normal curve's value, and what follows for using 1.96 when n is small?
*Answer:* In the R 7.4-B run, the tail area first falls below 0.055 at 56 df. With fewer df than that, 1.96 leaves noticeably more than 5% in the tails, so an interval built with it would be too narrow.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.4-P below.

**Further practice 7.4.2-a.** A t interval for mean daily step count is built from 12 hall residents. How many degrees of freedom does it use, and what is the two-sided 95% multiplier?
*Answer:* df = n − 1 = 11, because the sample mean uses up one degree of freedom. t\* = qt(0.975, 11) ≈ 2.201.

**Further practice 7.4.2-b.** Find t\* for each case: (i) n = 6, 90% confidence; (ii) n = 21, 98%; (iii) n = 29, 95%; (iv) n = 12, 99%.
*Hint:* A two-sided level L leaves (1 − L)/2 in each tail, so ask R for the 1 − (1 − L)/2 quantile.
*Answer:* (i) df = 5, qt(0.95, 5) ≈ 2.015. (ii) df = 20, qt(0.99, 20) ≈ 2.528. (iii) df = 28, qt(0.975, 28) ≈ 2.048. (iv) df = 11, qt(0.995, 11) ≈ 3.106. Higher confidence and fewer df both push t\* up.

**Further practice 7.4.2-c.** A report on Hong Kong secondary-school sleep quotes a 95% t interval and states that its multiplier was 2.093. Working backwards, how many students were measured?
*Answer:* Search the t table, or R, for the df whose 0.975 quantile is 2.093: qt(0.975, 19) ≈ 2.093. So df = 19 and n = df + 1 = 20 students.

```r
# [R 7.4-P] Further practice 7.4.2: degrees of freedom and multipliers
qt(0.975, 11)
round(c(i = qt(0.95, 5), ii = qt(0.99, 20), iii = qt(0.975, 28), iv = qt(0.995, 11)), 3)
round(qt(0.975, 17:21), 3)          # which df gives 2.093?
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
[1] 2.200985
    i    ii   iii    iv 
2.015 2.528 2.048 3.106 
[1] 2.110 2.101 2.093 2.086 2.080
```

### 7.4.3 Critical Values

**Study time: about 25 minutes**

#### The Core Idea

A 95% interval from ten observations multiplies the standard error by 2.262, noticeably more than 1.96. That number is a **critical value**: the boundary beyond which only a stated fraction of a distribution lies. A two-sided 95% interval leaves 2.5% in each tail.

:::equation
$$
z^{*} = \Phi^{-1}(0.975) \approx 1.960, \qquad t^{*}_{\,\nu} = F_{t_{\nu}}^{-1}(0.975)
$$
:::

In words, z\* is the point with 97.5% of the standard normal to its left, and t\* is the corresponding point for the t distribution with ν df. Because t has heavier tails, t\* is larger than z\* until the sample is large. It pays for the uncertainty in s.

#### Reading Critical Values With Software

You do not need printed tables. Each tool has a function, and the argument it expects differs from tool to tool, which is where most mistakes happen.

| Quantity | R | Excel |
|---|---|---|
| Two-sided 95% t\* with df | `qt(0.975, df)` | `=T.INV.2T(0.05, df)` |
| Two-sided 95% z\* | `qnorm(0.975)` | `=NORM.S.INV(0.975)` |
| Upper 5% point of χ² | `qchisq(0.95, df)` | `=CHISQ.INV.RT(0.05, df)` |
| Upper 5% point of F | `qf(0.95, df1, df2)` | `=F.INV.RT(0.05, df1, df2)` |

R and `NORM.S.INV` take the cumulative area to the left (0.975). `T.INV.2T` takes the *total* two-tailed area (0.05). Mixing the two conventions gives a one-sided value and an interval that is too narrow.

#### Worked Example: How t\* Approaches 1.96

| df | t\* (two-sided 95%) |
|---|---|
| 5 | 2.571 |
| 9 | 2.262 |
| 15 | 2.131 |
| 29 | 2.045 |
| 99 | 1.984 |
| ∞ (normal) | 1.960 |

A small laboratory study with n = 6 has 5 df, so t\* = 2.571. Its intervals are about 31% wider than the normal multiplier would suggest, because 2.571/1.960 ≈ 1.31. By 99 df the difference is under 1.3%.

Software also gives tail areas, the reverse question. Under t with 18 df, the area below −2.10 is 0.0250. Under t with 20 df, the area above 1.65 is 0.0573, against about 0.049 under the normal. Under t with only 2 df, the area more than 3 units from 0 is 0.0955, while under the normal it is about 0.003: with few df the difference is dramatic. Under t with 19 df, the area above −1.79 is 1 − 0.0447 = 0.9553.

**[Widget: critical values — move the df and read t\*; find the df at which t\* first comes within 0.05 of 1.96.]**

```r
# [R 7.4-C] Critical values and tail areas with base R
df <- c(5, 9, 15, 29, 99)
data.frame(df = df, t_star = round(qt(0.975, df), 3))
qnorm(0.975)
qt(0.975, 5) / qnorm(0.975)                    # how much wider at n = 6
round(c(pt(-2.10, 18), pt(1.65, 20, lower.tail = FALSE),
        2 * pt(-3, 2), pt(-1.79, 19, lower.tail = FALSE)), 4)
min(which(qt(0.975, 1:200) - qnorm(0.975) < 0.05))  # first df within 0.05 of 1.96
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
  df t_star
1  5  2.571
2  9  2.262
3 15  2.131
4 29  2.045
5 99  1.984
[1] 1.959964
[1] 1.311545
[1] 0.0250 0.0573 0.0955 0.9553
[1] 49
```

:::extension{title="Extension — Tables, χ² Tails and a Hand Approximation" prerequisite="7.4.3 core"}
**Printed tables.** A t table lists t\* by row (df) and column (tail area). It can only show selected df, so for df = 42.4, as in a Welch interval (Topic 7.9.1), software is the only exact route. The usual hand fallback is to use the next smaller df in the table, which gives a slightly wider, conservative interval.

**χ² upper tails.** χ² is used for p-values in Weeks 8–9, which means upper-tail areas. With software: χ² with 3 df above 6.25 has area 0.1001; 2 df above 4.3, 0.1165; 5 df above 5.1, 0.4038; 7 df above 11.7, 0.1109; 4 df above 10, 0.0404; 3 df above 9.21, 0.0266. In R, the first is `pchisq(6.25, df = 3, lower.tail = FALSE)`. As the df grow, the centre of the χ² curve moves right (its mean equals its df), its spread grows and its shape becomes more symmetric.

**A hand approximation for t\*.** For ν df,

$$
t^{*}_{\,\nu} \approx z^{*}\left(1 + \frac{1 + z^{*2}}{4\nu}\right)
$$

For ν = 9 this gives 1.96 × 1.134 ≈ 2.22 against the exact 2.262. The approximation is a little low at small df and improves as ν grows.

```r
# [R 7.4-D] Extension: chi-square upper tails and the hand approximation
round(c(pchisq(6.25, 3, lower.tail = FALSE), pchisq(4.3, 2, lower.tail = FALSE),
        pchisq(5.1, 5, lower.tail = FALSE), pchisq(11.7, 7, lower.tail = FALSE),
        pchisq(10, 4, lower.tail = FALSE), pchisq(9.21, 3, lower.tail = FALSE)), 4)
z <- qnorm(0.975)
c(approx_df9 = z * (1 + (1 + z^2) / (4 * 9)), exact_df9 = qt(0.975, 9))
c(chisq_6df = qchisq(0.95, 6), F_2_27 = qf(0.95, 2, 27))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 0.1001 0.1165 0.4038 0.1109 0.0404 0.0266
approx_df9  exact_df9 
  2.223550   2.262157 
chisq_6df    F_2_27 
12.591587  3.354131
```

**Extension practice.** Using `qchisq`, what is the 5% upper critical value of χ² with 6 df, the df of a 3 × 4 table?
*Answer:* `qchisq(0.95, 6)` gives about 12.59.
:::

#### Practice

**Try 7.4.3-a.** Sixteen observations, σ unknown, a 95% two-sided interval for the mean: state the df and the multiplier for the standard error.
*Hint:* df = n − 1.
*Answer:* df = 15 and t\* = 2.131 (`qt(0.975, 15)`).

**Check 7.4.3.** The Excel formula for a two-sided 95% t critical value with 9 df is… (a) `=T.INV(0.95,9)`; (b) `=NORM.S.INV(0.975)`; (c) `=T.INV.2T(0.05,9)`; (d) `=T.DIST(0.05,9)`.
*Answer:* (c). `T.INV.2T` takes the total two-tailed area. Option (a) gives a one-sided value, and option (b) ignores the df.

**Explore 7.4.3.** Locate the first df at which t\* is less than 0.05 above 1.96. Past that point, does the leftover gap matter in ordinary reporting?
*Answer:* In the R 7.4-C run, this happens at 49 df. Beyond that point the difference changes an interval's width by less than about 2.6%, which rarely matters in a report. Using t\* is still the correct habit, because it costs nothing.

## AI Companion Task: A Critical-Value Table

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft, in R, a table of critical values with the matching Excel formula beside each value.

**Prompt.** "Write R code giving the two-sided 95% multipliers for the t distribution at 2, 5, 9, 29 and 99 df and for the standard normal. Put the equivalent Excel formula in a comment beside each value."

**Verify.**
- Does the code use `qt(0.975, df)`, which leaves 2.5% in the upper tail, rather than `qt(0.95, df)`, which gives a one-sided value?
- Do the Excel comments use `T.INV.2T(0.05, df)`, where 0.05 is the combined area of both tails?
- Type two of the Excel formulas into a spreadsheet and check that the values agree with R to three decimals. Agreement must be checked, not assumed because both look plausible. For df = 2 the value should be 4.303.
:::

:::workbench{title="WebR workbench"}
Run R 7.4-C. Then predict t\* for df = 60 before computing it, using the table above to bracket your guess between the values for 29 and 99. Check with `qt(0.975, 60)`. Finally, compute `qt(0.95, 15)` and explain in one sentence why it is smaller than 2.131 and which kind of interval it belongs to.
:::

## One-Minute Summary

- Each curve has its job. Means standardised by s use t; tables of counts use χ²; ratios of variance estimates, including comparisons of several group means, use F.
- Degrees of freedom count the values left free after estimation. A one-sample t uses n − 1, an r × c table (r − 1)(c − 1), and simple regression n − 2.
- Critical values cut off stated tail areas. For small df, t\* is larger than 1.96. Get it from `qt(0.975, df)` or `T.INV.2T(0.05, df)`, and check it against a known value.

## Looking Ahead

The machinery is now in place: sampling distributions, their shape, and the reference curves they are read against. Topic 7.5 steps back to ask a question that comes before any interval. What makes one way of guessing a population value better than another?


---

# Topic 7.5 Point Estimation

**Study time: about 110 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 5 of 10*

**Companion slides for Topic 7.5 (Point Estimation):** [slides (PDF)](slides/topics/W07/T7_5/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_5/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/SSnjAoK3sZA)

## A Single Best Guess, and How to Judge It

Before wrapping a guess in an interval, it is worth asking where the guess comes from. "The average" is a recipe that can be applied to any sample. "6.6 hours" is what that recipe produced from one sample. This topic separates the two and then asks how a recipe should be judged. The answer uses the thread of the whole week: a recipe is judged by how it performs over many possible samples, not by the one number it gave today.

### 7.5.1 Estimator and Estimate

**Study time: about 30 minutes**

#### The Core Idea

An **estimator** is a recipe that turns any sample into a guess about a parameter. Since the sample is random, so is the output of the recipe, and the estimator therefore has a sampling distribution. An **estimate** is the particular number that the rule gives for the data you actually have.

The notation marks the difference. A parameter is written with a Greek letter, θ in general or μ for a population mean. The estimator wears a hat, θ̂, and here it is the sample mean x̄. When the rule is applied to the 16 students of this week's sleep sample, the estimate is μ̂ = 6.6 hours. The hat signals a guess about the population, rather than a description of the sample. For a simple random sample, the sample mean *is* the natural estimate of μ, but the two ideas remain different. One describes the data in hand; the other makes a claim about everyone else.

#### Building the Intuition

An estimator is a fishing technique, and an estimate is the particular fish caught today. One catch settles nothing about the technique's quality. A good technique can have a bad day and a poor one can get lucky, so techniques are judged over many days.

Several reasonable estimators can aim at the same target. The mean, the median and the trimmed mean all estimate the centre of a symmetric population, yet they react very differently to unusual values. Choosing among them is a real decision. A poll offers a simpler pair: the estimator is "divide the number of yes answers by n", and the estimate might be 0.58. In football, an estimator of a striker's true scoring rate in the Hong Kong Premier League is goals divided by matches played, and the estimate after 20 matches might be 0.45 goals per match.

#### Worked Example: Three Recipes, One Sample

1. Draw one random sample of 25 students from the synthetic sleep population (μ = 7.0 h, σ = 1.2 h). This single dataset will be given to every recipe below in exactly the same way.
2. The mean gives 7.02 hours, the median gives 7.10 hours, and the 10% trimmed mean, which discards the most extreme tenth at each end, gives 7.05 hours.
3. All three are estimates of the same parameter: the mean sleep of the population from which the 25 were drawn. That is what makes the comparison fair. The target is fixed and only the method of guessing changes.
4. Which recipe is best cannot be settled from this one sample, because one sample cannot separate systematic error from bad luck. That is a question about many samples, which the next three subtopics answer.

**[Widget: three markers — the mean, median and trimmed mean of one sample, drawn on a dotplot of the data.]**

```r
# [R 7.5-A] Three estimators applied to one sample of 25
set.seed(7501)
x <- round(rnorm(25, mean = 7.0, sd = 1.2), 1)     # synthetic sleep, hours
c(mean = mean(x), median = median(x), trimmed10 = mean(x, trim = 0.10))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
     mean    median trimmed10 
 7.016000  7.100000  7.047619
```

A point estimate is a single number. Topic 7.6 adds an interval estimate, which reports a range and a level of confidence.

#### Practice

**Sort 7.5.1.** Label each as an estimator, an estimate or a parameter: (a) "divide the number of yes answers by n"; (b) 0.58; (c) the true proportion of all CUHK students who would say yes; (d) "take the middle value of the sorted data".
*Answer:* (a) estimator; (b) estimate; (c) parameter; (d) estimator.

**Try 7.5.1-a.** Name two estimators of the centre of a symmetric population.
*Hint:* Look back at the summaries of centre in Week 3.
*Answer:* The sample mean and the sample median. The trimmed mean is a third.

**Check 7.5.1.** An estimator is… (a) a fixed number; (b) the true value; (c) a chart; (d) a rule applied to a sample.
*Answer:* (d). It is the recipe, not the dish.

**Explore 7.5.1.** In the widget, which marker lies furthest from the other two, and why might that be?
*Answer:* In the R 7.5-A sample it is the median, 7.10 hours, against 7.02 for the mean and 7.05 for the trimmed mean, and all three lie within about 0.1 hours of μ = 7.0. Which marker is the odd one out changes from sample to sample. When a sample contains one or two unusually short or long nights, the mean moves towards them while the median and trimmed mean hardly move, so in those samples it is the mean that stands apart.

### 7.5.2 Bias

**Study time: about 35 minutes**

#### The Core Idea

A bathroom scale that always reads 1 kg light gives perfectly consistent and consistently wrong weights. That systematic miss, present on average rather than through bad luck, is **bias**, and it is the first test of any recipe. The bias of an estimator is its average value over all possible samples, minus the true parameter.

:::equation
$$
\mathrm{Bias}(\hat\theta) = E(\hat\theta) - \theta
$$
:::

An estimator is **unbiased** when this difference is zero: on average over repeated samples it hits the target. The sample mean x̄ is unbiased for μ, and the sample proportion p̂ is unbiased for p. Unbiased does not mean correct in every sample. It means the centre of the sampling distribution sits on the target.

#### Building the Intuition

After a long session at the dartboard, bias is the gap between the middle of all your darts and the bullseye. It is a matter of aim, not steadiness. A player whose darts always land a hand's width left of centre has a bias of that size, no matter how tight the cluster.

Two kinds of bias must be kept apart, because the remedies are different. **Estimator bias** is a property of the formula. **Sampling bias** is a property of how the data were collected. Suppose a survey at a Hong Kong university interviews only students using the campus gym. The mean of their weekly exercise hours is an unbiased estimate for gym users, but it is biased for all students, because the sampled population and the target population differ. A perfectly unbiased formula applied to a biased sample still gives a biased answer.

#### Worked Example: Dividing by n or by n − 1

The sample variance divides the sum of squared deviations by n − 1. Dividing by n looks more natural, so why not do that?

**A thought experiment.** One student reports 7.0 hours of sleep. The spread of this sample is zero, which is a correct description of the sample, but as an estimate of the population's spread it is absurd: one observation cannot show any variation. With two students, at 6.5 and 7.5 hours, dividing by n gives a variance of 0.25 (SD 0.5 h), while dividing by n − 1 gives 0.5 (SD about 0.71 h). The small sample has not had enough chance to reveal the population's spread, and the error is systematic: too small.

**A simulation.** Take a population whose variance is known, σ² = 1.2² = 1.44. Draw 40,000 samples of size 5, and calculate the variance both ways on each sample, so the two recipes are compared on exactly the same data.

1. Averaged over the 40,000 samples, s² with divisor n − 1 gives 1.442, centred on 1.44 to within simulation wobble. That is what unbiasedness promises: the right centre over many samples, not accuracy in each one.
2. The divisor-n version averages 1.154, about 4/5 of the truth. No amount of extra simulation would move that centre, because the shortfall is built into the recipe.
3. The 4/5 is exactly (n − 1)/n for n = 5. The simulation confirms a piece of algebra.

:::equation
$$
E\!\left[\frac{1}{n}\sum_{i=1}^{n}(x_i - \bar x)^2\right] = \frac{n-1}{n}\,\sigma^{2}, \qquad
E(s^{2}) = E\!\left[\frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar x)^2\right] = \sigma^{2}
$$
:::

The shortfall arises because each deviation is taken from x̄, and x̄ is always nearer to its own sample than μ is. Dividing by n − 1 instead of n cancels the fraction (n − 1)/n exactly. The companion slides give the derivation.

**[Widget: n against n − 1 — two histograms of simulated variances, with an orange line at σ² = 1.44.]**

```r
# [R 7.5-B] Bias of the divisor-n variance, n = 5, sigma^2 = 1.44
set.seed(7502)
reps <- 40000; n <- 5
v <- replicate(reps, {
  x <- rnorm(n, mean = 7.0, sd = 1.2)
  ss <- sum((x - mean(x))^2)
  c(s2 = ss / (n - 1), divisor_n = ss / n)
})
rowMeans(v)
(n - 1) / n * 1.44                         # what the algebra predicts for divisor n
two <- c(6.5, 7.5)
c(var_divisor_n = mean((two - mean(two))^2), var_s2 = var(two), sd_s = sd(two))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
       s2 divisor_n 
 1.441974  1.153579 
[1] 1.152
var_divisor_n        var_s2          sd_s 
    0.2500000     0.5000000     0.7071068
```

:::extension{title="Extension — Why s Is Still Slightly Biased" prerequisite="7.5.2 core; concave functions"}
Dividing by n − 1 makes s² unbiased for σ², but its square root s is still slightly biased low for σ. The square root is a concave function, so the average of √(s²) is less than √(average of s²). This is Jensen's inequality. For normal samples of size 2, the expected value of s is σ√(2/π) ≈ 0.80σ. With σ = 1.2 hours, samples of two students give an average s of about 0.96 hours. The effect fades quickly as n grows and is usually ignored.

```r
# [R 7.5-C] Extension: the average sample SD for n = 2
set.seed(7503)
s2draw <- replicate(40000, sd(rnorm(2, mean = 7.0, sd = 1.2)))
c(mean_s = mean(s2draw), theory = 1.2 * sqrt(2 / pi))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
   mean_s    theory 
0.9606921 0.9574615
```

**Extension practice.** Does the bias of s matter for the t interval?
*Answer:* Not in practice. The t distribution is derived for the statistic that uses s, so the interval's coverage already accounts for the way s behaves.
:::

#### Practice

**Try 7.5.2-a.** With samples of five, the divisor-n variance is on average what fraction of σ²?
*Hint:* (n − 1)/n.
*Answer:* 4/5 = 0.8.

**Try 7.5.2-b.** For the two sleep values 6.5 and 7.5 hours, compute the variance with divisor n and with divisor n − 1.
*Hint:* The mean is 7.0, and both deviations are ±0.5.
*Answer:* The sum of squared deviations is 0.5. Dividing by 2 gives 0.25, and dividing by 1 gives 0.5.

**Check 7.5.2.** An estimator is unbiased if… (a) its average over repeated samples equals θ; (b) it equals θ in every sample; (c) its variance is 0; (d) n is large.
*Answer:* (a). Unbiasedness is a long-run property.

**Explore 7.5.2.** In the widget, which histogram is centred on the orange line?
*Answer:* The histogram for s², with divisor n − 1. The divisor-n histogram is centred below the line, at about 80% of it.

#### Further Practice (Optional, Hong Kong Contexts)

**Further practice 7.5.2-a.** A tutor estimates the spread of quiz marks in tutorials of 10 students by dividing the sum of squared deviations by n. On average, what fraction of the true variance σ² will this recipe report? What change removes the shortfall?
*Answer:* The divisor-n recipe averages (n − 1)/n × σ² = 9/10 × σ², so it reports 90% of the true variance on average. Dividing by n − 1 = 9 instead gives s², whose average is exactly σ².

**Further practice 7.5.2-b.** True or false? (a) An unbiased estimator gives the right answer in every sample. (b) An unbiased formula applied to a survey of gym users is unbiased for the exercise hours of all Hong Kong adults. (c) Bias is the gap between the average of the estimator over repeated samples and the parameter.
*Answer:* (a) False. Unbiased means right on average over repeated samples; any one sample can miss. (b) False. That is sampling bias: the sampled population differs from the target, and no formula repairs it. (c) True. Bias(θ̂) = E(θ̂) − θ.

### 7.5.3 Variance and Efficiency

**Study time: about 25 minutes**

#### The Core Idea

Bias asks whether a recipe aims at the right place. Two familiar recipes pass that test together: for a symmetric population, the mean and the median are both unbiased for the centre. The tie is broken by **variance**, the square of the estimator's standard error, which records how widely its values spread from one sample to the next. When two estimators are both unbiased, choose the one whose variance is smaller. It is called the more **efficient** estimator.

#### Building the Intuition

Variance is how tightly the darts group, wherever they land. It measures steadiness, not aim. Darts packed closely in the wrong spot are precise yet inaccurate, and that is why 7.5.4 scores bias and variance together.

Which estimator is steadier depends on the population's tails. For normal populations the median's SE is roughly 1.25 times that of the mean, which means the median requires about 57% more observations for equal precision. With heavy-tailed data the order reverses. Extreme values drag the mean around while barely moving the median, so robustness pays off. This is why the median of daily returns on the Hong Kong stock market describes a "typical" day more steadily than the mean in a period that includes a crash. One catastrophic session can dominate a mean, while the median keeps describing the ordinary run of days. Judging panels use the same idea: a trimmed mean of judges' scores is less affected by one judge who goes wild.

Sensible estimators also improve as samples grow, which is called **consistency**: the sampling distribution closes in on the target, so extra data really does produce better guesses.

#### Worked Example: Mean Against Median, n = 25

Draw 5,000 samples of 25 from two populations and apply both recipes to the *same* samples.

1. **Normal population (σ = 1).** The SD of the sample means is 0.203 and the SD of the sample medians is 0.255. The ratio is close to the theoretical √(π/2) ≈ 1.253, which is evidence that the simulation can be trusted.
2. **Heavy-tailed population (t with 2 df).** The SD of the means rises to 0.659, while the SD of the medians stays at 0.290. The median is now much less variable than the mean.
3. **The lesson.** The winner depends on the population's tails, not on any universal ranking. A recipe chosen without looking at the shape of the data is a gamble. This is the same advice that matched the summary to the shape in Week 3, now backed by sampling distributions.

**[Widget: mean against median — switch populations and compare the widths of the two histograms.]**

```r
# [R 7.5-D] Efficiency: SD of mean and median over the same 5,000 samples
set.seed(7504)
reps <- 5000; n <- 25
sim <- function(draw) {
  est <- replicate(reps, { x <- draw(n); c(mean = mean(x), median = median(x)) })
  apply(est, 1, sd)
}
normal <- sim(function(n) rnorm(n))
heavy  <- sim(function(n) rt(n, df = 2))
rbind(normal = normal, t2 = heavy)
c(ratio_normal = unname(normal["median"] / normal["mean"]), theory = sqrt(pi / 2))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
            mean    median
normal 0.2029901 0.2546002
t2     0.6592337 0.2904116
ratio_normal       theory 
    1.254250     1.253314
```

:::extension{title="Extension — The Large-Sample Variance of the Median" prerequisite="Density functions (6.4)"}
For large n, the variance of the sample median depends on the population density f at the median m.

$$
\mathrm{Var}(\text{median}) \approx \frac{1}{4\,n\,f(m)^{2}}
$$

For a normal population this equals (π/2)(σ²/n). The relative efficiency of the median against the mean is therefore 2/π ≈ 0.64, and the SE ratio is √(π/2) ≈ 1.25. For t with 2 df the population variance is infinite, so the mean's variance is infinite too, while the median's stays finite.

**Extension practice.** Normal data, σ = 12, n = 36. What are the approximate standard errors of the mean and the median?
*Answer:* The mean's SE is 12/6 = 2.0. The median's is about 1.253 × 2.0 ≈ 2.51.
:::

#### Practice

**Try 7.5.3-a.** Normal data, n = 100, σ = 10. What is the approximate SE of the median?
*Hint:* 1.253σ/√n.
*Answer:* About 1.253 × 10/10 ≈ 1.25.

**Check 7.5.3.** For heavy-tailed data, which can have lower variance? (a) the mean; (b) both equal; (c) neither; (d) the median.
*Answer:* (d). The median is robust to extreme values.

**Explore 7.5.3.** Switch populations in the widget. Which histogram is narrower in each case?
*Answer:* For the normal population, the histogram of means is narrower. For the heavy-tailed population, the histogram of medians is narrower.

### 7.5.4 Mean Squared Error

**Study time: about 5 minutes**

Bias and variance can disagree. Estimator A may be unbiased but jumpy, while B is slightly biased but steady. Neither virtue settles the choice alone, so a single score that combines both is useful: the **mean squared error** (MSE). The full treatment is an Extension, because the assessments in this week need only the idea that a small bias can be worth accepting when it buys a large drop in variance. The idea returns in the prediction weeks later in the course.

:::extension{title="Extension — Mean Squared Error and the Bias–Variance Trade-Off" prerequisite="7.5.2 and 7.5.3"}
Averaged over repeated samples, the squared gap between estimate and truth is the MSE, and it divides exactly into two pieces.

$$
\mathrm{MSE}(\hat\theta) = E\big[(\hat\theta - \theta)^2\big] = \mathrm{Bias}(\hat\theta)^2 + \mathrm{Var}(\hat\theta),
\qquad \mathrm{RMSE} = \sqrt{\mathrm{MSE}}
$$

In words, the error comes partly from aiming off target and partly from scattering. The root mean squared error (RMSE) returns the score to the original units. Think of an archer whose score is the total distance from the bullseye over many shots: a steady archer aiming slightly off centre can beat a perfectly aimed but shaky one.

**Worked example: A against B.**

1. Estimator A has bias 0 and variance 4, so MSE = 0² + 4 = 4. All of its error comes from scatter.
2. Estimator B has bias 1 and variance 1, so MSE = 1² + 1 = 2, split evenly between aim and scatter.
3. B has half A's MSE despite its bias, because the 3 units of variance it saves outweigh the 1 unit of squared bias it accepts.
4. In original units, the RMSE is 2.0 for A and about 1.41 for B. B's typical total error is about 30% smaller, a difference a decision-maker can feel.

**A variance estimator that trades bias for steadiness.** For normal data, dividing the sum of squared deviations by n + 1 gives a biased estimator of σ² with a *lower* MSE than s². R 7.5-E checks this by simulation at n = 5.

**Applications.** A smoothed forecast leans towards typical weather and so carries some bias, yet its overall error can be smaller than the raw model's, since calming the model's extreme swings removes more variance than it adds in bias. In machine learning, ridge regression deliberately shrinks coefficients towards zero, accepting some bias in each one to reduce variance and overall prediction error: the bargain estimator B made, on a larger scale.

```r
# [R 7.5-E] Extension: MSE of three divisors for sigma^2, n = 5
set.seed(7505)
n <- 5; sigma2 <- 1.44
ss <- replicate(40000, { x <- rnorm(n, 7.0, 1.2); sum((x - mean(x))^2) })
mse <- function(est) mean((est - sigma2)^2)
round(c(divisor_n_minus_1 = mse(ss / (n - 1)), divisor_n = mse(ss / n),
        divisor_n_plus_1 = mse(ss / (n + 1))), 4)
c(A = 0^2 + 4, B = 1^2 + 1, RMSE_A = sqrt(4), RMSE_B = sqrt(2))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
divisor_n_minus_1         divisor_n  divisor_n_plus_1 
           1.0288            0.7435            0.6906 
       A        B   RMSE_A   RMSE_B 
4.000000 2.000000 2.000000 1.414214
```

**Try 7.5.4-a.** An estimator has bias 0.5 and SE 1.2. What are its MSE and RMSE?
*Hint:* MSE = bias² + variance, and variance = SE².
*Answer:* MSE = 0.25 + 1.44 = 1.69, so RMSE = 1.3.

**Check 7.5.4.** MSE equals… (a) bias + variance; (b) bias² + variance; (c) variance only; (d) bias².
*Answer:* (b).

**Explore 7.5.4.** The widget shows two clouds of estimates around a magenta line marking the truth. Which cloud's typical point is closer to the line?
*Answer:* The tight, slightly off-centre cloud (estimator B). Its points are on average closer to the line than those of the wide cloud centred on it.
:::

## AI Companion Task: Compare Two Estimators

:::ai{title="Draft, then verify"}
**Goal.** Use an AI assistant to draft, in R, a simulation comparing the mean and the median as estimators. Treat the draft as material to check, not as an answer.

**Prompt.** "Write seeded R code that generates 5,000 samples of 25 from a standard normal and 5,000 from a t distribution on 2 df. For each population, report how much the sample mean and the sample median vary across samples (their SDs)."

**Verify.**
- Are the mean and median computed from the *same* simulated samples? If each recipe gets its own samples, one may have been handed luckier data.
- In each population, which estimator has the smaller SD? The ranking should reverse between the normal and the heavy-tailed case.
- Does the normal-case ratio come out near 1.25? If it is far from that, look for a coding error before interpreting anything.
:::

:::workbench{title="WebR workbench"}
Run R 7.5-B. Then change n from 5 to 20 and predict the average of the divisor-n variance before running: (19/20) × 1.44 = 1.368. Explain in one sentence why the bias of the divisor-n recipe becomes less important as n grows, even though it never disappears.
:::

## One-Minute Summary

- The estimator is the recipe; the estimate is today's output. Different recipes may target one parameter.
- Judge an estimator by its sampling distribution. Bias measures aim, E(θ̂) − θ; variance measures steadiness. Dividing by n − 1 makes s² unbiased, and estimator bias is not the same as sampling bias.
- Among unbiased estimators, prefer the more efficient one. The mean wins for normal data and the median for heavy tails. When aim and steadiness conflict, MSE = bias² + variance scores both together.

## Looking Ahead

A point estimate hides how far wrong it might be. Topic 7.6 wraps the estimate in an interval and asks what the "95%" attached to that interval actually promises. It is a property of the method over repeated samples, and the topic refuses three tempting misreadings before any formula appears.


---

# Topic 7.6 Confidence Intervals and Coverage

**Study time: about 115 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 6 of 10*

**Companion slides for Topic 7.6 (Confidence Intervals and Coverage):** [slides (PDF)](slides/topics/W07/T7_6/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_6/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/0rNL6XitBQw)

## From a Guess to a Net

A point estimate is a spear thrown into cloudy water at the spot where a fish was last seen, and it usually misses. A **confidence interval** is a net, a range of plausible values with a known chance of catching the parameter. If you want to be more certain of catching it, the net must be wider. This topic is about what that "known chance" really means, how to check that it is honest, and what it costs.

### 7.6.1 What 95% Refers To

**Study time: about 40 minutes**

#### Three Readings to Refuse First

A report says: "We are 95% confident that the mean sleep of students is between 6.2 and 7.0 hours." Before any formula, it is worth being clear about what that sentence does **not** say, because each of the following readings is tempting and each is wrong.

:::callout{title="Three wrong readings of “95%”"}
1. **About individuals.** "95% of students sleep between 6.2 and 7.0 hours." The interval is about the population *mean*, not about individual students, who vary far more widely.
2. **About the next sample.** "There is a 95% chance that the next study's mean will fall between 6.2 and 7.0." The next study's mean has its own sampling variability and is not what the interval targets.
3. **About this interval and μ.** "There is a 95% probability that μ lies between 6.2 and 7.0." In this framework μ is a fixed number. It is either in this interval or not, and the 95% is not a probability about this particular interval.
:::

The correct reading attaches the 95% to the **method**. If the study were repeated many times, each time drawing a new sample and building an interval in the same way, about 95% of those intervals would contain μ. "We are 95% confident" is shorthand for trust in a procedure with that long-run success rate.

#### Building the Intuition

A confidence-interval method is a ring-toss stall at a Lunar New Year fair. The stall is set up so that 95% of throws ring the peg. Once your ring has landed, it has either ringed the peg or it has not. The 95% belongs to the stall, not to your single throw. The twist in statistics is that you cannot see the peg, so you never learn whether your own throw succeeded.

#### The Formula, Now That Its Meaning Is Clear

Topic 7.3 showed that x̄ is approximately normal around μ with standard error SE. So, before any data are collected, there is a 0.95 chance that x̄ will end up no more than 1.96 standard errors away from μ. Rearranging that statement to put μ in the middle gives the interval.

:::equation
$$
P\big(\mu - 1.96\,\mathrm{SE} \le \bar x \le \mu + 1.96\,\mathrm{SE}\big) = 0.95
\ \Longrightarrow\
\bar x \pm 1.96\,\mathrm{SE}
$$

$$
\text{estimate} \pm (\text{critical value}) \times \mathrm{SE}
$$
:::

The probability statement is about the random sample, before it is drawn. After the data are in, the endpoints are fixed numbers, which is exactly why the 95% has to be read as a property of the method. Nothing is special about 1.96 except that it captures 95% of a normal curve. A 90% interval uses 1.645, a 99% interval uses about 2.576, and a 70% interval uses about 1.04. The product of the critical value and the SE is the **margin of error**.

#### Worked Example: Watch 100 Intervals

1. Simulate 100 studies. In each, 16 students are drawn from a synthetic population with mean sleep set at μ = 7 hours, which means every interval can be marked right or wrong.
2. Each study builds its own interval, x̄ ± 2.131 × s/4. Here 2.131 is t\* for 15 df (Topic 7.4.3) and s/4 = s/√16 is the standard error.
3. In this run, 6 of the 100 intervals miss μ = 7 and are drawn in red, while the rest catch it. A 95% method misses about 5 times in 100 on average.
4. Your real study is one of these lines, drawn once from a population whose μ you do not know, and you cannot tell which colour it is. The careful wording exists to protect exactly that uncertainty.

This is the same run as the preview in Topic 7.1, produced by the same seed.

**[Widget: 100 intervals — red lines miss μ = 7, green lines catch it. Click any line to see its endpoints.]**

#### Hong Kong Application: One Interval for the Clinic

The clinic file has n = 199 recorded waits, with mean 12.27 minutes and SD 7.26 minutes. Its 95% t interval for the mean wait, computed in R 7.6-A, runs from 11.25 to 13.28 minutes. The correct reading is: "We are 95% confident that the mean wait across visits of this kind is between 11.25 and 13.28 minutes." Reading 1 above would claim that 95% of patients wait between 11.25 and 13.28 minutes. With an SD of more than 7 minutes, that is plainly false: many patients wait less than 5 minutes and some more than half an hour.

Intervals also have dates. A poll taken during a moment of intense public concern describes that moment. If the question matters later, the interval cannot simply be reused, and a new sample is needed.

```r
# [R 7.6-A] 100 intervals (same seed as R 7.1-B), and the clinic's 95% t interval
set.seed(7106)
mu <- 7; sigma <- 1.2; n <- 16; studies <- 100
tstar <- qt(0.975, df = n - 1)
ints <- t(replicate(studies, { x <- rnorm(n, mu, sigma)
  mean(x) + c(-1, 1) * tstar * sd(x) / sqrt(n) }))
miss <- ints[, 1] > mu | ints[, 2] < mu
sum(miss)
plot(NULL, xlim = range(ints), ylim = c(1, studies), xlab = "mean sleep (h)", ylab = "study")
segments(ints[, 1], 1:studies, ints[, 2], 1:studies, col = ifelse(miss, "red", "darkgreen"))
abline(v = mu, lwd = 2)

waits <- read.csv("clinic_waits.csv")
t.test(waits$wait_min)$conf.int          # t.test drops the missing values
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
[1] 6
[1] 11.25251 13.28317
attr(,"conf.level")
[1] 0.95
```

:::extension{title="Extension — A Different Kind of Interval" prerequisite="Bayes' theorem (5.8)"}
The probability statement behind a confidence interval concerns random endpoints before the data are drawn.

$$
P\big(L(X) \le \mu \le U(X)\big) = 0.95
$$

After the data are in, the probability that the fixed μ lies between the fixed numbers L and U is either 0 or 1. The reading "95% probability that μ is in this interval" belongs to a different framework, the Bayesian one, in which μ itself has a probability distribution describing belief about it. A Bayesian **credible interval** does carry such a statement, but it needs a prior distribution (Topic 5.8.3). With large samples and vague priors the two kinds of interval are often numerically similar. They answer different questions, and they can differ substantially when samples are small or the prior is strong.

**Extension practice.** Why can a frequentist not say "μ has a 95% probability of being in [11.25, 13.28]"?
*Answer:* In the frequentist view μ is a fixed constant, not a random quantity, so it has no probability distribution. What is random, and repeatable, is the interval-building procedure.
:::

#### Practice

**Sort 7.6.1.** Correct or incorrect? (a) "95% of intervals built this way contain μ." (b) "There is a 95% probability that μ is in [6.2, 7.0]." (c) "95% of students sleep 6.2–7.0 h." (d) "We are 95% confident that μ is between 6.2 and 7.0 h."
*Answer:* (a) correct; (b) incorrect; (c) incorrect; (d) correct, as shorthand for (a).

**Try 7.6.1-a.** Write a correct sentence for a 90% confidence interval of 120 to 135 minutes for the mean round-trip commute time of a population of commuters.
*Hint:* Attach the confidence to the method and name the parameter.
*Answer:* "We are 90% confident that the mean round-trip commute time in this population is between 120 and 135 minutes." In other words, intervals built this way would capture the population mean in about 90% of repeated samples.

**Try 7.6.1-b.** In the chart of 100 intervals, some lines miss μ = 7. Does a missing interval prove that μ could not have been 7?
*Hint:* Look at how the misses arose.
*Answer:* No. The simulation was built with μ = 7, and some honest samples still landed far enough away to miss it. Values outside an interval are implausible, not impossible.

**Check 7.6.1.** The 95% in a 95% confidence interval refers to… (a) the data; (b) the probability that μ moves; (c) 95% of individuals; (d) the long-run success rate of the method.
*Answer:* (d).

**Explore 7.6.1.** Choose any green interval in the widget. Does it have a 95% chance of containing 7, or does it just contain 7?
*Answer:* It simply contains it. Once an interval has been built, the question of whether it contains μ has a yes-or-no answer.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.6-P below.

**Further practice 7.6.1-a.** A synthetic telephone poll of 1,000 Hong Kong adults finds 41% in favour of longer Sunday opening hours at public libraries, with a 95% interval of 38% to 44%. Correct or incorrect? (i) 95% of Hong Kong adults are between 38% and 44% in favour. (ii) We are 95% confident that between 38% and 44% of all Hong Kong adults are in favour. (iii) If the poll were repeated, 95% of the repeat polls would find between 38% and 44%. (iv) The method used captures the true share in about 95% of polls like this one.
*Answer:* (i) Incorrect, and meaningless: individuals are either in favour or not. (ii) Correct, as shorthand for (iv). (iii) Incorrect: the interval targets the population share, not the next poll's result. (iv) Correct.

**Further practice 7.6.1-b.** In a synthetic health survey of 1,500 randomly chosen Hong Kong adults, 675 (45%) report at least one long-term health condition. Build a 95% interval and interpret it.
*Answer:* Counts 675 and 825 both exceed 10. SE = √(0.45 × 0.55/1,500) ≈ 0.0128. Margin = 1.96 × 0.0128 ≈ 0.0252. Interval 0.45 ± 0.025, about 42.5% to 47.5%. We are 95% confident that between about 42.5% and 47.5% of Hong Kong adults like those sampled report a long-term condition.

**Further practice 7.6.1-c.** A synthetic school survey of 2,000 randomly chosen secondary students finds that 300 (15%) report having been bullied online in the past year. Give a 95% interval. Does it say that 15% of students in every school are affected?
*Answer:* SE = √(0.15 × 0.85/2,000) ≈ 0.00798; margin ≈ 1.96 × 0.00798 ≈ 0.0156; interval about 13.4% to 16.6%. No: it estimates one territory-wide share. Individual schools can be well above or below it.

**Further practice 7.6.1-d.** An online shop finds that 40 of 500 randomly chosen first-time visitors (8%) create an account. Its analyst writes "95% CI 5.6% to 10.4%". Check the arithmetic, then judge the statement "there is a 95% chance that the true rate is between 5.6% and 10.4%".
*Answer:* SE = √(0.08 × 0.92/500) ≈ 0.0121; margin ≈ 1.96 × 0.0121 ≈ 0.0238; interval 0.080 ± 0.024 = 5.6% to 10.4%, so the arithmetic is right. The sentence is not: the true rate is fixed and is either inside or not. The 95% belongs to the method.

**Further practice 7.6.1-e.** A synthetic screening survey of 1,200 university students finds 336 (28%) above an anxiety-symptom cut-off. Build a 99% interval. Would a 95% interval be wider or narrower?
*Answer:* SE = √(0.28 × 0.72/1,200) ≈ 0.01296. At 99%, z\* = 2.576, margin ≈ 0.0334, interval about 24.7% to 31.3%. A 95% interval uses 1.96, margin ≈ 0.0254, so it is narrower: about 25.5% to 30.5%.

**Further practice 7.6.1-f.** From 64 randomly chosen attendances at one public hospital's accident and emergency department, a 95% interval for the mean waiting time is 128 to 147 minutes (synthetic). Correct or incorrect? (i) The sample mean was 137.5 minutes. (ii) The margin of error is 9.5 minutes. (iii) 95% of patients waited between 128 and 147 minutes. (iv) To halve the margin, about 256 attendances would be needed.
*Answer:* (i) Correct: the centre is (128 + 147)/2 = 137.5. (ii) Correct: half the width is (147 − 128)/2 = 9.5. (iii) Incorrect: the interval is about the mean, and individual waits vary far more. (iv) Correct to a good approximation: halving the margin needs four times the data, 4 × 64 = 256.

**Further practice 7.6.1-g.** Thirty classmates each draw their own random sample and build a 95% interval for the same μ. How many intervals are expected to miss? What is the chance that all thirty catch μ?
*Answer:* Expected misses: 30 × 0.05 = 1.5. With independent samples, P(all 30 catch μ) = 0.95³⁰ ≈ 0.215. So about four times in five at least one classmate's interval misses, which is ordinary, not a sign of error.

**Further practice 7.6.1-h.** Which statement about a single computed 95% confidence interval is correct? (a) μ lies in it with probability 0.95. (b) It contains 95% of the data. (c) It was produced by a method that captures μ in about 95% of samples. (d) The next sample mean will fall inside it with probability 0.95.
*Answer:* (c). Options (a), (b) and (d) are the three readings refused in 7.6.1.

**Further practice 7.6.1-i.** Ten randomly chosen CUHK students record yesterday's screen time, in hours: 5.2, 6.8, 4.9, 7.5, 6.1, 5.8, 8.0, 6.4, 5.5, 6.8 (synthetic). Build the 95% t interval by hand and check it in R.
*Answer:* x̄ = 63.0/10 = 6.30 h; s ≈ 0.997 h; SE = 0.997/√10 ≈ 0.315 h; df = 9, t\* = 2.262; margin ≈ 2.262 × 0.315 ≈ 0.713 h. Interval about 5.59 to 7.01 hours. The ten values look roughly symmetric with no outlier, which a t interval at n = 10 needs.

```r
# [R 7.6-P] Further practice 7.6.1 and 7.6.3
wald <- function(x, n, level = 0.95) { p <- x / n; z <- qnorm(1 - (1 - level) / 2)
  se <- sqrt(p * (1 - p) / n); round(c(phat = p, se = se, lower = p - z * se, upper = p + z * se), 4) }
rbind(health_675_1500 = wald(675, 1500), bullying_300_2000 = wald(300, 2000),
      accounts_40_500 = wald(40, 500), anxiety_99 = wald(336, 1200, 0.99),
      anxiety_95 = wald(336, 1200))
c(centre = (128 + 147) / 2, margin = (147 - 128) / 2, n_needed = 4 * 64)
c(expected_misses = 30 * 0.05, all_catch = 0.95^30)
screen <- c(5.2, 6.8, 4.9, 7.5, 6.1, 5.8, 8.0, 6.4, 5.5, 6.8)       # synthetic
c(mean = mean(screen), sd = sd(screen), se = sd(screen) / sqrt(10)); t.test(screen)$conf.int
rbind(lib_90 = wald(410, 1000, 0.90), lib_95 = wald(410, 1000), lib_99 = wald(410, 1000, 0.99))
c(width_95_n100 = 2 * qnorm(0.975) * sqrt(0.25 / 100), width_90_n50 = 2 * qnorm(0.95) * sqrt(0.25 / 50))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
                  phat     se  lower  upper
health_675_1500   0.45 0.0128 0.4248 0.4752
bullying_300_2000 0.15 0.0080 0.1344 0.1656
accounts_40_500   0.08 0.0121 0.0562 0.1038
anxiety_99        0.28 0.0130 0.2466 0.3134
anxiety_95        0.28 0.0130 0.2546 0.3054
  centre   margin n_needed 
   137.5      9.5    256.0 
expected_misses       all_catch 
      1.5000000       0.2146388 
     mean        sd        se 
6.3000000 0.9966611 0.3151719 
[1] 5.587032 7.012968
attr(,"conf.level")
[1] 0.95
       phat     se  lower  upper
lib_90 0.41 0.0156 0.3844 0.4356
lib_95 0.41 0.0156 0.3795 0.4405
lib_99 0.41 0.0156 0.3699 0.4501
width_95_n100  width_90_n50 
    0.1959964     0.2326174 
```

### 7.6.2 Coverage by Simulation

**Study time: about 25 minutes**

#### The Core Idea

Is "95% coverage" just a claim? In real studies the truth is hidden, but in a simulation it is known, so you can watch the method work and count its misses yourself. The **coverage** of a method is the fraction of its intervals that capture the true parameter when sampling is repeated from one population. Coverage is what the confidence level claims, measured. A trustworthy 95% method achieves close to 95% in the settings it is recommended for. One that achieves much less is overconfident, whatever the elegance of its formula.

A coverage check has four steps: fix a known population; draw many samples; build an interval from each; count the hits.

#### Building the Intuition

Coverage is the ring-toss stall's true record, found by counting thousands of throws rather than believing the stall's own signboard. A simulation does the counting quickly, and in a simulation the peg is visible. A rigged stall shows up in the tally.

Coverage falls below the nominal level when assumptions fail. The usual causes are worth memorising:

- small samples from skewed populations (Topic 7.3.3);
- dependence between observations;
- the simple Wald interval for a proportion when p is near 0 or 1 (Topic 7.8), where simulations show coverage falling to 85% or lower, while the Wilson interval stays near 95%;
- multiplying by z\* rather than t\* after estimating σ from a small sample.

In every case the intervals come out too narrow or off-centre, and they miss too often.

#### Worked Example: t Against z at n = 8

1. Run 2,000 simulated studies. Each draws 8 students from N(7, 1.2²), so μ is known to be 7 hours.
2. **The t interval**, which allows for estimating σ from only 8 values, has coverage 0.950, close to the 95% on the label.
3. **The z interval**, which keeps the multiplier 1.96 while using s, has coverage 0.912. Theory puts it at 90.9%. These intervals are too narrow for such small samples.
4. **How much variation is normal?** In 100 intervals from a true 95% method, the number of misses has mean 5 and SD √(100 × 0.05 × 0.95) ≈ 2.2. Seeing 3 or 8 misses in a classroom simulation is ordinary variation, not a refutation. Exactly 5 misses happens only about 18% of the time.

**[Widget: running coverage — switch between the t and z intervals and watch where the running coverage settles.]**

```r
# [R 7.6-B] Coverage of t and z intervals at n = 8
set.seed(7602)
mu <- 7; sigma <- 1.2; n <- 8; reps <- 2000
hits <- replicate(reps, {
  x <- rnorm(n, mu, sigma); se <- sd(x) / sqrt(n)
  c(t = abs(mean(x) - mu) <= qt(0.975, n - 1) * se,
    z = abs(mean(x) - mu) <= qnorm(0.975) * se)
})
rowMeans(hits)                                     # simulated coverage
1 - 2 * pt(-qnorm(0.975), df = n - 1)              # theoretical z-interval coverage
c(sd_misses = sqrt(100 * 0.05 * 0.95), P_exactly_5 = dbinom(5, 100, 0.05))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
     t      z 
0.9495 0.9115 
[1] 0.9091755
  sd_misses P_exactly_5 
  2.1794495   0.1800178
```

:::extension{title="Extension — How Precise Is a Coverage Estimate?" prerequisite="Monte Carlo error (6.6.4)"}
The number of hits in R simulated intervals is binomial with R trials and success probability equal to the true coverage. A coverage estimate therefore has its own Monte Carlo standard error.

$$
\mathrm{SE}_{\text{MC}} = \sqrt{\frac{0.95 \times 0.05}{R}}
$$

With R = 100 this is about 2.2 percentage points, and with R = 10,000 about 0.22 points. A coverage study needs thousands of replications before differences of one percentage point can be taken seriously.

**Extension practice.** How many replications make the Monte Carlo SE of a 95% coverage estimate about 0.1 percentage points?
*Answer:* 0.0475/R = 0.001² gives R = 47,500.
:::

:::extension{title="Extension — Python Route (Optional Cross-Check)" prerequisite="Topic 7.6.2 worked example; basic Python"}
Python cross-check only. Every number used in the lesson comes from the R blocks; this panel shows the same idea in a second language, so that a result can be confirmed by an independent route.

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(7602)
x = rng.normal(7, 1.2, size=(20000, 8))
m, se = x.mean(axis=1), x.std(axis=1, ddof=1) / np.sqrt(8)
t_hit = np.abs(m - 7) <= stats.t.ppf(0.975, 7) * se
z_hit = np.abs(m - 7) <= stats.norm.ppf(0.975) * se
print(f"t coverage {t_hit.mean():.4f}, z coverage {z_hit.mean():.4f}, z theory {1 - 2*stats.t.cdf(-stats.norm.ppf(0.975), 7):.4f}")
```

```text
## Python 3 output (run by Copilot, 2026-12-16)
t coverage 0.9502, z coverage 0.9099, z theory 0.9092
```

With 20,000 simulated studies and Python's own seed, the t interval covers about 95% and the z interval about 91%, in line with R 7.6-B (0.950 and 0.912) and with the theoretical 90.9%.
:::

#### Practice

**Try 7.6.2-a.** You simulate 2,000 intervals and 1,820 of them cover μ. What is the coverage, and is it acceptable for a "95%" method?
*Hint:* Compare the gap with the Monte Carlo SE.
*Answer:* 1,820/2,000 = 91%. The Monte Carlo SE at R = 2,000 is about 0.5 percentage points, so a shortfall of 4 points is far larger than simulation noise. The method under-covers.

**Check 7.6.2.** Coverage is estimated by… (a) one interval; (b) the proportion of simulated intervals containing the true value; (c) the SE; (d) the p-value.
*Answer:* (b).

**Explore 7.6.2.** Switch the widget to the z interval. Where does the running coverage settle?
*Answer:* Near 91%, below the 95% label. With the t interval it settles near 95%.

### 7.6.3 Width and Sample Size

**Study time: about 35 minutes**

#### The Core Idea

Coverage asks whether the label is honest. Width asks the practical follow-up. Imagine the faculty receives an interval for mean sleep so wide that it includes both "nothing to worry about" and "a serious concern". Which levers narrow it?

:::equation
$$
\text{width} = 2 \times (\text{critical value}) \times \mathrm{SE}, \qquad
\text{width} = 2\,t^{*}_{\,n-1}\,\frac{s}{\sqrt{n}} \ \text{for a mean}
$$
:::

The formula exposes three levers:

- **Confidence level.** Higher confidence means a larger critical value and a wider interval.
- **Sample size.** Width is proportional to 1/√n, so halving it requires four times the data.
- **Variability.** A smaller s gives a narrower interval. Better measurement or a paired design (Topic 7.9.3) can reduce it.

#### Building the Intuition

Return to the net. A wider net, which corresponds to a higher confidence level, catches the fish more reliably while pinning down its position less exactly. A smaller net locates the fish more precisely but misses more often. Extra confidence always costs width, and the curve sets the price. With large samples, moving from 95% to 99% widens an interval by about 31%, because 2.576/1.960 ≈ 1.31.

The square root has the same consequence as in Topic 7.2.3. Doubling the sample, the improvement that intuition usually suggests, narrows an interval by only about 29%. Precision targets must therefore be set before a budget is spent, which is exactly what Topic 7.10 does. Pollsters accept ±3 points at 95% confidence, with n of about 1,000, as a compromise between cost and precision. Clinical trials are planned to be large enough that the interval for the treatment effect can exclude effects too small to be worth having.

#### Worked Example: Sleep, s = 1.2

1. With n = 16 and s = 1.2, the SE is 0.3 hours, so the 95% width is 2 × 2.131 × 0.3 ≈ 1.28 hours. That is wide enough to leave the faculty's question unresolved.
2. Quadrupling the sample to n = 64 halves the SE to 0.15 hours. The 95% width becomes 2 × 1.998 × 0.15 ≈ 0.60 hours, a little under half the original, because t\* also shrinks slightly.
3. Keeping n = 64 but raising the level to 99% widens the interval to 2 × 2.656 × 0.15 ≈ 0.80 hours, giving back about a third of the precision the larger sample bought.
4. No shortcut exists. A narrow interval held with high confidence needs a large n, a small s, or both.

#### Hong Kong Application: One Teaching Poll at Three Levels

Suppose one teaching poll of n = 400 residents finds p̂ = 0.53 living in the New Territories. The SE is √(0.53 × 0.47/400) ≈ 0.0250. At 90% the interval is 0.53 ± 1.645 × 0.0250, about 0.489 to 0.571. At 95% it is about 0.481 to 0.579, and at 99% about 0.466 to 0.594. All three happen to contain the known share, 0.546. Each step up in confidence buys a wider net. The coverage claim concerns the procedure: if such teaching polls were repeated, about 95% of their 95% intervals would contain 0.546. Any one interval either contains it or does not, and none of these intervals is an official estimate.

**[Widget: width planner — choose a target width and read off the n needed.]**

```r
# [R 7.6-C] Width: three levers, and one poll at three confidence levels
width <- function(n, s = 1.2, level = 0.95) 2 * qt(1 - (1 - level) / 2, n - 1) * s / sqrt(n)
round(c(n16_95 = width(16), n64_95 = width(64), n64_99 = width(64, level = 0.99)), 2)
qnorm(0.995) / qnorm(0.975)                       # 99% against 95%, large n
phat <- 0.53; n <- 400; se <- sqrt(phat * (1 - phat) / n)
lv <- c(0.90, 0.95, 0.99); z <- qnorm(1 - (1 - lv) / 2)
round(cbind(level = lv, lower = phat - z * se, upper = phat + z * se), 3)
min(which(sapply(2:500, width) <= 0.5)) + 1       # smallest n with 95% width <= 0.5 h
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
n16_95 n64_95 n64_99 
  1.28   0.60   0.80 
[1] 1.314223
     level lower upper
[1,]  0.90 0.489 0.571
[2,]  0.95 0.481 0.579
[3,]  0.99 0.466 0.594
[1] 91
```

:::extension{title="Extension — Solving the Width Formula for n" prerequisite="7.6.3 core"}
If the critical value is approximated by z\*, which does not depend on n, the width formula can be solved for n directly.

$$
w = \frac{2 z^{*} s}{\sqrt{n}} \ \Longrightarrow\ n = \left(\frac{2 z^{*} s}{w}\right)^{2}
$$

For a 95% width of 0.5 hours with s = 1.2, this gives n = (2 × 1.96 × 1.2/0.5)² ≈ 88.5, so 89 students. The exact t-based answer, found by search in R 7.6-C, is 91, slightly larger because t\* exceeds z\*. This is the sample-size formula of Topic 7.10, written in terms of the full width rather than the margin.

**Extension practice.** Using the z\* version, what n gives a 95% width of 0.3 hours with s = 1.2?
*Answer:* (2 × 1.96 × 1.2/0.3)² ≈ 245.9, so 246 students.
:::

#### Practice

**Sort 7.6.3.** Does each change make the interval wider or narrower? (a) raising confidence from 95% to 99%; (b) quadrupling n; (c) a more variable population; (d) a paired design that reduces variability.
*Answer:* (a) wider; (b) narrower; (c) wider; (d) narrower.

**Try 7.6.3-a.** An interval has width 2.0 at n = 50. What is the width at n = 200, at the same confidence and with the same s?
*Hint:* Divide by √4.
*Answer:* About 1.0. (t\* also falls slightly, from 2.010 to 1.972, so the exact width is a little under 1.0.)

**Try 7.6.3-b.** To be more certain of capturing a parameter, should an interval be wider or narrower?
*Answer:* Wider, just as a wider net is more likely to catch the fish.

**Check 7.6.3.** Raising confidence from 95% to 99% with the same data makes the interval… (a) wider; (b) narrower; (c) unchanged; (d) invalid.
*Answer:* (a). The critical value is larger.

**Explore 7.6.3.** With s = 1.2, use the width planner to find the sample size that gives a 95% interval 0.5 hours wide.
*Answer:* About 89 by the z\* formula, and 91 by the exact t-based search in R 7.6-C.

#### Further Practice for 7.6.3 (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.6-P above.

**Further practice 7.6.3-a.** The library poll in 7.6.1-a had p̂ = 0.41 from n = 1,000. Build its 90% and 99% intervals and say what each extra level of confidence costs.
*Answer:* SE = √(0.41 × 0.59/1,000) ≈ 0.01555. 90%: 0.41 ± 1.645 × 0.01555 = 0.41 ± 0.0256, about 38.4% to 43.6%. 95%: about 38.0% to 44.0%. 99%: 0.41 ± 2.576 × 0.01555 = 0.41 ± 0.0401, about 37.0% to 45.0%. Each step up in confidence widens the net.

**Further practice 7.6.3-b.** If the same poll had reached 4,000 adults with the same p̂, how would the 95% margin change?
*Answer:* The SE scales with 1/√n, and √(4,000/1,000) = 2, so the margin halves, from about ±3.0 points to about ±1.5 points.

**Further practice 7.6.3-c.** With p̂ = 0.5, which is wider: a 95% interval from n = 100 or a 90% interval from n = 50? Decide before calculating, then check.
*Answer:* Widths: 2 × 1.96 × √(0.25/100) ≈ 0.196 against 2 × 1.645 × √(0.25/50) ≈ 0.233. The 90% interval from n = 50 is wider. Halving n inflates the width by √2 ≈ 1.41, which outweighs the smaller multiplier (1.645/1.96 ≈ 0.84).

## AI Companion Task: Check an Interpretation, Then Name the Method

:::ai{title="Wording companion, then computing companion"}
**Goal.** Let an AI assistant critique your wording of an interval, while the numbers and the final verdict remain yours.

**Prompt 1.** "Below is how I have interpreted a 95% confidence interval: [paste]. Judge it against the standard frequentist reading. If it is wrong, name the error and give a one-sentence correction that uses only my numbers."

**Verify.**
- Does the reply reject any claim that the interval describes individual people?
- Does it keep the 95% attached to the procedure, never to the chance that μ sits in this interval?
- Are all of the original numbers unchanged, with none added?

**Prompt 2.** "In R, read `clinic_waits.csv` and give a 95% confidence interval for the mean of `wait_min`. Drop the blank entries and report how many there were. State the method first (one-sample t interval with n − 1 df), then print n, mean, SD, standard error and both endpoints so I can check each one."

**Verify.**
- Does the output report 31 blanks and n = 199, and an interval from 11.25 to 13.28 minutes, matching R 7.6-A?
- Is the method named before the result, so that a reader knows which interval was computed?
:::

:::workbench{title="WebR workbench"}
Run R 7.6-A, change the seed and run it three more times, writing down the number of misses each time. Your four counts should mostly lie between about 1 and 9. Then change `qt(0.975, df = n - 1)` to `qnorm(0.975)` and predict whether the misses will rise or fall before running.
:::

## One-Minute Summary

- The 95% is the method's success rate over many repetitions. Any single interval simply does or does not contain μ. Refuse the three wrong readings: about individuals, about the next sample, about a probability for this interval.
- Coverage can be checked by simulation with a known truth. Skew, dependence, the Wald proportion interval and z\* with small n all push coverage below its label.
- Width = 2 × critical value × SE. Higher confidence widens it, larger n narrows it at a 1/√n rate, and smaller variability narrows it.

## Looking Ahead

The intervals in this topic were introduced through their meaning. Topic 7.7 turns the interval for a mean into a procedure you can run and audit step by step, and asks when its two numbers deserve to be believed.


---

# Topic 7.7 Interval for a Mean

**Study time: about 115 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 7 of 10*

**Companion slides for Topic 7.7 (Interval for a Mean):** [slides (PDF)](slides/topics/W07/T7_7/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_7/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/dmSUuaNvG-E)

## Putting the Pieces Together

Everything needed for an interval for a population mean is now available. Topic 7.2 supplied the standard error and Topic 7.3 the near-normal shape. Topic 7.4 supplied t\* to pay for estimating σ, and Topic 7.6 the correct reading of "95%". This topic assembles them into a procedure, states the conditions under which its two numbers deserve belief, and measures how much rough treatment the procedure can take.

Remember the reading from 7.6 before any number appears. The 95% will describe the method across repeated samples. It will not describe 95% of individuals, the next sample's mean, or a probability that μ sits in this one interval.

### 7.7.1 The One-Sample t Interval

**Study time: about 35 minutes**

#### The Core Idea

For a mean, σ is unknown and is estimated from the same sample, so the multiplier comes from the t distribution with n − 1 degrees of freedom. The interval is the sample mean plus or minus t\* standard errors.

:::equation
$$
\bar x \pm t^{*}_{\,n-1}\,\frac{s}{\sqrt{n}}, \qquad \mathrm{SE} = \frac{s}{\sqrt{n}}, \qquad \mathrm{df} = n - 1
$$
:::

In words: start at x̄ and go out t\* standard errors in each direction. t\* is the two-sided critical value for the chosen level, slightly larger than z\* so as to allow for the extra uncertainty from estimating σ.

The procedure has six steps, and each one can be audited:

1. Record x̄, s and n.
2. Compute SE = s/√n.
3. Set df = n − 1 and find the two-sided t\*.
4. Compute the margin of error, t\* × SE.
5. Form the interval x̄ ± margin.
6. Interpret it with units and the population named.

#### Building the Intuition

Picture a t interval as a measuring rule marked with its own error bars: the estimate in the centre, the uncertainty reaching the same distance either way, so anyone reading it sees the value and its reliability together. The picture is accurate only when the conditions of 7.7.2 hold. A ruler printed on a warped strip gives confident readings that are still wrong.

#### Worked Example: 16 Students, x̄ = 6.6, s = 1.2

1. **Record.** This week's synthetic sleep sample has n = 16, x̄ = 6.6 hours and s = 1.2 hours.
2. **Standard error.** SE = 1.2/√16 = 1.2/4 = 0.30 hours. This is how far the mean of 16 such sleep times typically strays. Keep the two spreads apart. The SD of 1.2 hours describes how individual students differ, and the SE of 0.30 hours describes how precisely their average is known.
3. **Critical value.** With df = 15, the two-sided 95% value is t\* = 2.131, noticeably larger than 1.96 because σ was estimated from only 16 values.
4. **Margin.** 2.131 × 0.30 ≈ 0.639 hours, about 38 minutes either side of the sample mean.
5. **Interval.** 6.6 ± 0.639 gives 5.96 to 7.24 hours.
6. **Interpretation.** "We are 95% confident that the mean sleep of the student population is between 5.96 and 7.24 hours (n = 16)." Keep one more decimal place than the raw data.

For comparison, the incorrect z interval would use 1.96 and give a margin of 0.588 hours. The t interval is about 8.7% wider, which is the honest cost of not knowing σ.

**[Widget: t interval and z interval — the two intervals for the sleep sample drawn one above the other.]**

```r
# [R 7.7-A] The six steps for the sleep sample, then t.test for the clinic waits
sleep16 <- c(4.1, 5.0, 5.6, 5.9, 5.9, 6.1, 6.2, 6.4,
             6.7, 6.8, 7.4, 7.4, 7.5, 7.6, 8.5, 8.5)   # synthetic, constructed
n <- length(sleep16); xbar <- mean(sleep16); s <- sd(sleep16)
se <- s / sqrt(n); df <- n - 1; tstar <- qt(0.975, df)
margin <- tstar * se
c(n = n, mean = xbar, sd = s, se = se, df = df, t_star = tstar,
  margin = margin, lower = xbar - margin, upper = xbar + margin)
t.test(sleep16)$conf.int                   # the same interval in one call
qt(0.975, df) / qnorm(0.975)               # how much wider than the z interval

waits <- read.csv("clinic_waits.csv")
t.test(waits$wait_min)                     # full output; 31 missing values dropped
quiet <- c(78, 74, 81, 69, 75, 77)          # synthetic quiz scores, quiet floor
c(mean = mean(quiet), sd = sd(quiet)); t.test(quiet)$conf.int
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
         n       mean         sd         se         df     t_star     margin 
16.0000000  6.6000000  1.2000000  0.3000000 15.0000000  2.1314495  0.6394349 
     lower      upper 
 5.9605651  7.2394349 
[1] 5.960565 7.239435
attr(,"conf.level")
[1] 0.95
[1] 1.087494

	One Sample t-test

data:  waits$wait_min
t = 23.827, df = 198, p-value < 2.2e-16
alternative hypothesis: true mean is not equal to 0
95 percent confidence interval:
 11.25251 13.28317
sample estimates:
mean of x 
 12.26784 

     mean        sd 
75.666667  4.082483 
[1] 71.38236 79.95097
attr(,"conf.level")
[1] 0.95
```

In Excel, with the data in A2:A17, `=CONFIDENCE.T(0.05, STDEV.S(A2:A17), COUNT(A2:A17))` returns the **margin of error**, not the interval. The endpoints are `=AVERAGE(A2:A17)` minus and plus that margin. Checking that the interval is centred on x̄ catches the most common slip.

#### Hong Kong Application: Clinic Waits

`t.test` on the 199 recorded clinic waits gives a mean of 12.27 minutes and a 95% interval from 11.25 to 13.28 minutes, with 198 df. The same shape of report appears across Hong Kong settings. A CUHK canteen sampling 40 receipts might report mean spend as HK$86 ± HK$9, so the population mean spend plausibly lies between about HK$77 and HK$95. A laboratory study reports a mean reaction time over 12 trials of 312 ms (95% CI 296 to 328 ms).

A very small sample shows what the interval does when information is scarce. In a synthetic teaching sample, the midterm quiz marks of six residents of a "quiet" hostel floor are 78, 74, 81, 69, 75 and 77, with x̄ = 75.67 and s = 4.08. Five df give t\* = 2.571, and the 95% interval, 75.67 ± 2.571 × 4.08/√6, runs from about 71.4 to 80.0 marks. An interval almost nine marks wide is the honest verdict on how little six students reveal about a whole floor. These are calculations on synthetic scores, not official CUHK data. Topic 7.9.1 compares this floor with a "social" floor.

:::extension{title="Extension — Where the Interval Comes From" prerequisite="7.4.1 Extension; rearranging inequalities"}
For normal data, the standardised mean using s follows a t distribution exactly.

$$
T = \frac{\bar x - \mu}{s/\sqrt{n}} \sim t_{\,n-1}, \qquad
P\big(-t^{*} \le T \le t^{*}\big) = 0.95
$$

Rearranging the inequality to isolate μ gives x̄ − t\*s/√n ≤ μ ≤ x̄ + t\*s/√n, which is the interval. A quantity like T, whose distribution does not depend on the unknown parameter, is called a **pivot**. The interval also has a second reading, used in Week 8: it contains exactly those values μ₀ that a two-sided t test at the 5% level would not reject (Topic 8.4.1).

**Extension practice.** A 95% interval for mean sleep is 5.96 to 7.24 hours. Would a two-sided 5% test reject H₀: μ = 7?
*Answer:* No, because 7 lies inside the interval.
:::

#### Practice

**Try 7.7.1-a.** x̄ = 50, s = 8, n = 25. Construct the 95% confidence interval.
*Hint:* t\*₂₄ = 2.064.
*Answer:* SE = 8/5 = 1.6; margin = 2.064 × 1.6 ≈ 3.30; interval (46.70, 53.30).

**Try 7.7.1-b.** A report gives a 95% interval of 5.96 to 7.24 hours from n = 16. Working backwards, recover x̄ and s.
*Hint:* x̄ sits at the centre, and half the width equals t\* times s/√n.
*Answer:* x̄ = (5.96 + 7.24)/2 = 6.60. The half-width is 0.64, so SE = 0.64/2.131 ≈ 0.300 and s = 0.300 × 4 ≈ 1.20.

**Check 7.7.1.** The df for a one-sample t interval with n = 30 is… (a) 1; (b) 28; (c) 29; (d) 30.
*Answer:* (c) 29, which is n − 1.

**Explore 7.7.1.** In the widget, how much wider is the t interval than the incorrect z interval for the sleep sample?
*Answer:* About 8.7% wider: 2.131/1.960 ≈ 1.087.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.7-P below.

**Further practice 7.7.1-a.** Thirty-six lunch boxes bought at random from campus canteens cost a mean of HK$42.5 with SD HK$6.3 (synthetic). Build the 95% interval for the mean price.
*Answer:* SE = 6.3/6 = 1.05; df = 35, t\* ≈ 2.030; margin ≈ 2.13. Interval about HK$40.37 to HK$44.63.

**Further practice 7.7.1-b.** A 90% t interval for mean revision hours per week, from n = 25, runs from 65 to 77 minutes per day. Recover x̄, the margin and s.
*Answer:* x̄ = (65 + 77)/2 = 71; margin = 6. For 90% with df = 24, t\* = qt(0.95, 24) ≈ 1.711. SE = 6/1.711 ≈ 3.507, so s = 3.507 × √25 ≈ 17.5 minutes.

**Further practice 7.7.1-c.** A random sample of 40 Tuen Mun residents who work on Hong Kong Island reports a mean one-way commute of 52 minutes, SD 18 minutes (synthetic). Give the 95% interval.
*Answer:* SE = 18/√40 ≈ 2.846; df = 39, t\* ≈ 2.023; margin ≈ 5.76. Interval about 46.2 to 57.8 minutes.

**Further practice 7.7.1-d.** For the same commuters, build the 99% interval and explain the change in width.
*Answer:* t\* = qt(0.995, 39) ≈ 2.708; margin ≈ 2.708 × 2.846 ≈ 7.71; interval about 44.3 to 59.7 minutes. It is wider because a 99% net must catch μ more often, and the only way to do so with the same data is to widen.

**Further practice 7.7.1-e.** Fifteen randomly chosen urban taxi drivers log a mean daily distance of 243 km, SD 38 km (synthetic). Give the 95% interval and state one condition you would check first.
*Answer:* SE = 38/√15 ≈ 9.81; df = 14, t\* ≈ 2.145; margin ≈ 21.0; interval about 222.0 to 264.0 km. With n = 15, check the shape: a dotplot should show no extreme day, such as one airport-run marathon, that would dominate x̄ and s.

**Further practice 7.7.1-f.** Twelve students' reaction times in a laboratory task, in milliseconds, are 286, 301, 275, 322, 298, 310, 289, 334, 279, 305, 296 and 317 (synthetic). Compute the 95% interval by hand and in R.
*Answer:* x̄ = 3,612/12 = 301.0 ms; s ≈ 17.70 ms; SE ≈ 17.70/√12 ≈ 5.11 ms; df = 11, t\* ≈ 2.201; margin ≈ 11.25 ms. Interval about 289.8 to 312.2 ms.

**Further practice 7.7.1-g.** R prints the following for t.test(waits) on a synthetic clinic file: "t = 23.83, df = 198, p-value < 2.2e-16; 95 percent confidence interval: 11.25 13.28; mean of x 12.27". Which three numbers belong in a report on mean waiting time, and which line answers a question nobody asked?
*Answer:* Report the mean (12.27 minutes), the interval (11.25 to 13.28 minutes) and n = 199 (df + 1). The t and p-value test H₀: μ = 0, a mean wait of zero minutes, which nobody believes. That line is R's default test, not a finding.

```r
# [R 7.7-P] Further practice 7.7.1
tci <- function(m, s, n, level = 0.95) { t <- qt(1 - (1 - level) / 2, n - 1); se <- s / sqrt(n)
  round(c(t_star = t, se = se, margin = t * se, lower = m - t * se, upper = m + t * se), 3) }
rbind(lunch = tci(42.5, 6.3, 36), commute_95 = tci(52, 18, 40),
      commute_99 = tci(52, 18, 40, 0.99), taxi = tci(243, 38, 15))
c(t_star_90_df24 = qt(0.95, 24), s = 6 / qt(0.95, 24) * 5)
rt <- c(286, 301, 275, 322, 298, 310, 289, 334, 279, 305, 296, 317)   # synthetic, ms
c(mean = mean(rt), sd = sd(rt)); t.test(rt)$conf.int
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
           t_star    se margin   lower   upper
lunch       2.030 1.050  2.132  40.368  44.632
commute_95  2.023 2.846  5.757  46.243  57.757
commute_99  2.708 2.846  7.707  44.293  59.707
taxi        2.145 9.812 21.044 221.956 264.044
t_star_90_df24              s 
      1.710882      17.534815 
     mean        sd 
301.00000  17.69951 
[1] 289.7543 312.2457
attr(,"conf.level")
[1] 0.95
```

### 7.7.2 Conditions

**Study time: about 30 minutes**

#### The Core Idea

Because the t recipe is now routine, it can be applied to any column of numbers, and that is the risk. Two endpoints always come out, deserved or not. Three conditions carry the interval:

1. **Random.** The data come from a random sample or a randomised experiment.
2. **Independent.** The observations are independent of one another. When sampling without replacement, keep n below about 10% of the population.
3. **Nearly normal.** The sampling distribution of x̄ is nearly normal, either because the population is nearly normal or because n is large enough.

A practical rule for the third condition:

- **n below about 15.** The data should be roughly symmetric with no outliers.
- **n from about 15 to 40.** Mild skew is tolerable. Strong skew or extreme values are not.
- **Large n.** The CLT covers moderate non-normality, provided there are no extreme outliers.

Check the shape with a dotplot or a normal QQ plot before computing. If a condition fails, say so and change the analysis rather than reporting the interval as if all were well.

#### Building the Intuition

Conditions are the safety inspection on a lift in a Hong Kong housing estate. Like the formula, the lift will operate with or without an inspection. A failed inspection is still a reason to stay out of it, and a failed condition is a reason not to publish. Where the picture breaks is that a lift failure is visible and a bad interval is not. Nothing in a printed interval announces that a condition was violated.

Independence fails through clustering or repeated measurement, and it makes the standard error too small. The nightly sleep of the same 5 students over 20 nights gives 100 numbers, but not 100 independent observations. Shape fails visibly in small samples. A sample of 8 waiting times that contains one wait of 95 minutes fails the check at a glance, because that single value will dominate both x̄ and s. Topic 7.7.3 shows how much.

#### Worked Example: Three Samples of 12

Three synthetic samples of 12 waiting times, in minutes, come from three different clinics.

1. **Clinic A** is roughly symmetric with no isolated extremes. Its 95% t interval, 14.34 to 17.83 minutes, can be trusted at face value.
2. **Clinic B** is strongly right-skewed (sample skewness 1.65). At n = 12, coverage is doubtful and the interval, 7.27 to 20.73 minutes, will miss more often than advertised. Consider estimating a median, or analysing the data on a log scale, rather than forcing a mean-based interval.
3. **Clinic C** has one wait of 110 minutes. That value inflates s and pulls x̄ towards itself. The interval is 6.43 to 41.07 minutes with it and 14.25 to 17.57 minutes without it. Investigate whether the value is a recording error or a genuine extreme, then report both versions so readers can judge the sensitivity.
4. **None of these checks can repair a non-random sample.** A beautifully symmetric convenience sample is still a convenience sample. Its interval describes the wrong population with great apparent precision.

**[Widget: three samples — dotplots of the three clinics' waits, each with its t interval.]**

```r
# [R 7.7-B] Three synthetic samples of 12 waits (minutes): symmetric, skewed, outlier
A <- c(11, 13, 14, 15, 15, 16, 16, 17, 18, 18, 19, 21)
B <- c(6, 7, 7, 8, 8, 9, 10, 11, 14, 19, 28, 41)
C <- c(12, 13, 14, 15, 15, 16, 16, 17, 18, 19, 20, 110)
skew <- function(x) { m <- mean(x); mean((x - m)^3) / mean((x - m)^2)^1.5 }
ci <- function(x) round(c(mean = mean(x), sd = sd(x), t.test(x)$conf.int, skew = skew(x)), 2)
rbind(A = ci(A), B = ci(B), C = ci(C), C_without_110 = ci(C[C != 110]))
stripchart(list(A = A, B = B, C = C), method = "stack", pch = 16, xlab = "wait (min)")
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
               mean    sd              skew
A             16.08  2.75 14.34 17.83 -0.06
B             14.00 10.59  7.27 20.73  1.65
C             23.75 27.26  6.43 41.07  2.97
C_without_110 15.91  2.47 14.25 17.57  0.11
```

:::extension{title="Extension — How Much Does Clustering Cost?" prerequisite="Cluster sampling (Topic 2.4.2)"}
Independence is the condition that no sample size cures. When observations come in clusters of size m, with intra-cluster correlation ρ, the true variance of x̄ is inflated by about the **design effect**.

$$
\mathrm{Deff} \approx 1 + (m - 1)\,\rho
$$

Suppose a survey of sleep samples whole tutorials of m = 20 students, and students in the same tutorial are mildly alike, with ρ = 0.05. Then Deff ≈ 1 + 19 × 0.05 = 1.95. The variance is nearly doubled, so the true SE is about √1.95 ≈ 1.40 times the naive s/√n. An interval computed as if the students were independent would be about 30% too narrow.

**Extension practice.** With m = 20 and ρ = 0.05, how many independent students is a sample of 400 clustered students worth?
*Answer:* 400/1.95 ≈ 205. This is the **effective sample size**.
:::

#### Practice

**Sort 7.7.2.** Are the conditions acceptable or doubtful? (a) a random sample of 60 students, with mild skew; (b) n = 6 with one huge outlier; (c) the same 10 people measured 10 times, treated as n = 100; (d) a randomised experiment, n = 25, roughly symmetric.
*Answer:* (a) acceptable; (b) doubtful; (c) doubtful; (d) acceptable.

**Try 7.7.2-a.** A t interval has been built from 200 social-media posts gathered with a keyword search. Which condition should worry you most?
*Hint:* Ask how the posts were selected.
*Answer:* Random sampling. Posts selected by a keyword are not a random sample of any clearly defined population, so the interval has no clear target.

**Check 7.7.2.** For n = 10, the t interval needs data that are… (a) any shape; (b) binary; (c) roughly symmetric without outliers; (d) strongly skewed.
*Answer:* (c). With a small n, the interval relies on the population being nearly normal.

**Explore 7.7.2.** Which of the three clinic samples would you trust a t interval for?
*Answer:* Clinic A. Clinic B is too skewed for n = 12, and Clinic C's interval depends heavily on one value.

#### Further Practice (Optional, Hong Kong Contexts)

**Further practice 7.7.2-a.** For each design, name the condition most at risk. (i) Twenty minibus drivers' blood pressure, measured every hour of one shift, analysed as 160 independent readings. (ii) Mean spending from the first 50 customers through a Mong Kok shop's door on a Saturday. (iii) Eight waiting times, one of which is 95 minutes. (iv) A random sample of 80 students' sleep, mildly right-skewed.
*Answer:* (i) Independence: repeated readings on the same driver are linked, so the SE would be far too small. (ii) Random sampling: the first 50 Saturday customers are a convenience sample of one day and one shop. (iii) Near-normality: at n = 8 one extreme value controls x̄ and s; report with and without it. (iv) None seriously: at n = 80 mild skew is covered by the CLT.

**Further practice 7.7.2-b.** A hall committee samples 120 of the hall's 900 residents at random, without replacement, to estimate mean weekly study hours. Does the 10% guideline hold, and what is the consequence?
*Answer:* 120/900 ≈ 13.3%, above 10%. The usual SE slightly overstates the uncertainty. The finite-population factor √((900 − 120)/(900 − 1)) = √(780/899) ≈ 0.931 shows the true SE is about 7% smaller. Using the usual formula is conservative, not dangerous, and the report should say so.

### 7.7.3 Robustness

**Study time: about 30 minutes**

#### The Core Idea

Imagine 25 waiting times from a Hong Kong clinic that are mildly skewed, with no extreme outliers. Should the t interval be abandoned? Within limits, the news is good. Once n is moderate the t interval is **robust** to gentle departures from normality, meaning its real coverage remains near 95% although the population is not normal. Its robustness does *not* extend to heavy skew in small samples, to influential outliers, or to dependence between observations. Those three failures still stop or reshape the analysis.

#### Building the Intuition

Robustness is how well a bridge copes with uneven loads. It is fine with a few heavy lorries spread across a long span, and dangerous with one enormous load on a short span. In the same way, the t interval absorbs mild skew at moderate n, but one dominating value in a small sample controls the result. Dependence is a weakened foundation, and no extra length of bridge fixes it.

#### Worked Example: Coverage Across Populations

Simulation measures robustness directly. Draw samples from populations with known means, build t intervals and count how often they capture the mean.

1. **Normal population.** Coverage is about 95% at every sample size, as theory promises.
2. **Mildly skewed gamma population** (shape 4). Coverage is slightly under 95% at n = 5 and essentially back to 95% by n = 20.
3. **Strongly skewed lognormal population.** Coverage is clearly under 95% at small n and recovers only slowly.

The coverage table from R 7.7-C gives the values for this run: at n = 10, the lognormal coverage is 0.792.

**The clinic data.** The 199 recorded clinic waits are strongly right-skewed, with sample skewness 2.45, so they sit towards the strong end. Their interval is nonetheless trustworthy because n is large. Topic 7.3.3 measured its coverage at n = 199 as close to 95%. The same interval built from only 10 waits would deserve much less trust.

**A small pilot.** A synthetic pilot study records 8 waits: 9, 10, 11, 12, 12, 14, 16 and 95 minutes. With the 95-minute wait included, the 95% t interval runs from −2.23 to 46.98 minutes. Its lower end is a negative waiting time, an impossible value that signals the failure. Without that wait, the interval is 9.80 to 14.20 minutes. A single value decides the result, so report the interval with and without it, and never quote one version by itself.

**[Widget: coverage across populations — coverage against n for the three populations.]**

```r
# [R 7.7-C] Robustness: coverage across populations, and the pilot with and without 95
set.seed(7703)
cover <- function(draw, mu, n, reps = 4000) mean(replicate(reps, {
  x <- draw(n); ci <- t.test(x)$conf.int; ci[1] <= mu && mu <= ci[2] }))
sizes <- c(5, 10, 20, 40)
tab <- sapply(sizes, function(n) c(
  normal    = cover(function(n) rnorm(n), 0, n),
  gamma     = cover(function(n) rgamma(n, shape = 4), 4, n),
  lognormal = cover(function(n) rlnorm(n, 0, 1.2), exp(1.2^2 / 2), n)))
colnames(tab) <- paste0("n=", sizes); round(tab, 3)

pilot <- c(9, 10, 11, 12, 12, 14, 16, 95)              # synthetic pilot, minutes
round(rbind(with_95 = t.test(pilot)$conf.int,
            without_95 = t.test(pilot[pilot != 95])$conf.int), 2)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
            n=5  n=10  n=20  n=40
normal    0.948 0.955 0.951 0.958
gamma     0.933 0.938 0.938 0.945
lognormal 0.773 0.792 0.843 0.856
            [,1]  [,2]
with_95    -2.23 46.98
without_95  9.80 14.20
```

#### A Practical Habit

The cheapest robustness check is to compute the interval with and without any suspicious value. Should the two disagree, publish both, so readers can judge how much weight one value carries. Should they agree, that stability deserves a sentence in the report too. For a population you suspect is skewed, a small simulation like R 7.7-C, run at your own n, tells you how far to trust the label.

:::extension{title="Extension — Why Two-Sided Intervals Are More Robust" prerequisite="7.7.3 core"}
A refined approximation, the Edgeworth expansion, shows how coverage error depends on n and on the population skewness γ₁.

$$
\text{one-sided bound: error} \approx O\!\left(\frac{\gamma_1}{\sqrt{n}}\right), \qquad
\text{two-sided interval: error} \approx O\!\left(\frac{1}{n}\right)
$$

Skew pushes the two tails' errors in opposite directions, so in a two-sided interval they largely cancel. A one-sided bound has only one tail, so its error shrinks more slowly. Skewed data are therefore a bigger threat to one-sided statements such as "the mean wait is at most 13 minutes" than to two-sided intervals.

**Extension practice.** For skewed data, which deserves more caution at n = 20: a 95% two-sided interval or a 97.5% one-sided upper bound?
*Answer:* The one-sided bound. Its coverage error shrinks only at rate 1/√n.
:::

#### Practice

**Try 7.7.3-a.** For n = 10, which hurts the t interval more: mild skew or one extreme outlier?
*Hint:* Think about what one value does to x̄ and s in a small sample.
*Answer:* One extreme outlier. It distorts both the centre and the width at once.

**Check 7.7.3.** Which violation does a larger n *not* cure? (a) dependence between observations; (b) mild skew; (c) small outliers; (d) a non-normal shape.
*Answer:* (a). Dependence.

**Explore 7.7.3.** For the strongly skewed population in the widget, how far short of 95% is the coverage at n = 10?
*Answer:* Read from R 7.7-C: the lognormal coverage at n = 10 is 0.792, a shortfall of about 15.8 percentage points.

## AI Companion Task: A t Interval With Every Step Printed

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft, in R, a t interval calculation that prints every intermediate step, so that each number can be checked by hand.

**Prompt.** "Write R code that, for any numeric vector, works out the 95% t confidence interval for its mean, printing n, mean, SD, SE, df, t*, margin and the interval, and then confirms the result with t.test(). Add the matching Excel formulas as comments."

**Verify.**
- Are the df n − 1, as the one-sample t interval requires, rather than a normal-curve shortcut?
- Is the critical value `qt(0.975, df)`, leaving 2.5% in each tail?
- If Excel is the cross-check, does the draft use `CONFIDENCE.T` and then add and subtract it from the mean? `CONFIDENCE.T` returns the margin, not the endpoints.
- Run the draft on `sleep16`. It should print 5.96 and 7.24 to two decimals. If it does not, find the step that differs.
:::

:::workbench{title="WebR workbench"}
Run R 7.7-B. Then replace the 110 in sample C with 30 and predict, before running, how much the interval narrows. Finally, draw a normal QQ plot of sample B with `qqnorm(B); qqline(B)` and describe the curvature in one sentence.
:::

## One-Minute Summary

- The one-sample t interval is x̄ ± t\*ₙ₋₁ × s/√n. Six auditable steps run from x̄, s and n through the SE and the margin to the endpoints.
- It needs a random sample, independent observations and a nearly normal sampling distribution. Look at a dotplot or QQ plot before computing. Larger n cannot cure dependence.
- It is robust to mild skew at moderate n, but not to strong skew at small n, to influential outliers or to dependence. Report with and without suspicious values.

## Looking Ahead

So far every interval has been for an average of measurements. Topic 7.8 turns to proportions, where the familiar margin-of-error formula hides a weakness near 0 and 1, and a better interval repairs it.


---

# Topic 7.8 Interval for a Proportion

**Study time: about 95 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 8 of 10*

**Companion slides for Topic 7.8 (Interval for a Proportion):** [slides (PDF)](slides/topics/W07/T7_8/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_8/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/0XwDjPQ2pro)

## From Averages to Shares

Estimation so far has centred on means. Many of the questions asked in Hong Kong, however, are about shares: the proportion of residents living in the New Territories, of students supporting a policy, of patients with a side-effect. A proportion is a mean of zeros and ones, so the machinery carries over. One weakness carries over as well. The simple formula behaves badly near 0 and 1, which is exactly where safety questions and rare events live. This topic shows the failure and then the repair.

As in every interval topic, the 95% will describe the method over repeated samples. It will not describe 95% of individuals, the next poll's result, or a probability that p lies in one particular interval.

### 7.8.1 The Wald Interval and Its Failures

**Study time: about 40 minutes**

#### The Core Idea

The familiar margin-of-error interval for a proportion is called the **Wald interval**.

:::equation
$$
\hat p \pm z^{*}\sqrt{\frac{\hat p(1-\hat p)}{n}}
$$
:::

It has the estimate-plus-or-minus-margin shape, with the sample proportion doing two jobs at once: p̂ is the centre of the interval, and inside the square root it also sets the standard error. With a big sample and a p̂ comfortably inside the range, the two roles cause no trouble, because p̂ is a trustworthy stand-in for the unknown p. Outside those conditions it breaks down, sometimes conspicuously, producing endpoints under 0 or over 1, where no proportion can lie.

:::callout{title="Check both counts first"}
Before trusting a Wald interval, check np̂ ≥ 10 and n(1 − p̂) ≥ 10. In words, the sample needs at least about ten successes and at least about ten failures. A big total does not meet the condition by itself: 1,000 observations containing just three failures fail the second check, whatever the headline n.
:::

#### Building the Intuition

Imagine a ruler that warps whenever it is laid near the edge of a table, the edges being 0 and 1, which no proportion can pass. Close to an edge its scale is distorted, so a reading either runs off the table or collapses to a single point. In the middle of the table the ruler is perfectly good.

#### When Wald Works: A Large Sample

A random sample of 800 CUHK students finds 560 (p̂ = 0.70) in favour of extending library hours during examinations. The counts are 560 and 240, both far above 10. The SE is √(0.70 × 0.30/800) ≈ 0.0162, and the 95% interval is 0.70 ± 1.96 × 0.0162, about 0.668 to 0.732. "We are 95% confident that between about 67% and 73% of CUHK students support the extension." In a case like this the Wald interval is fine, and the repaired interval in 7.8.2 gives almost the same answer.

#### Hong Kong Application: A Known Share as the Population

The New Territories share of Hong Kong's 2025 mid-year land population, 4,092.7/7,497.8 ≈ 54.6%, is an official figure (C&SD Table 110-02001, land population, mid-2025), so for planning it can play the part of a known population proportion. In a simple random teaching sample of n = 400, the standard error √(p(1 − p)/n) is about 0.0249, so the 95% margin of error is about 4.9 percentage points, as in Topics 7.2 and 7.3. In a real survey p would be unknown and p̂ would be plugged in. Here the official table plays the role of the population and the teaching sample is the sample.

Some official Hong Kong series are poor material for these formulas. Daily weather readings and monthly birth counts are ordered in time, and successive values are dependent, so they are not random samples from anything. The formulas of this week assume independent draws.

#### Worked Example: 2 of 20, and 0 of 30

1. **Two failures in twenty.** In a tutorial of 20 students, 2 fail a quiz, so p̂ = 2/20 = 0.10. The Wald SE is √(0.1 × 0.9/20) ≈ 0.067. An SE two-thirds the size of the estimate itself signals that twenty students say very little about a rate this low.
2. **The interval.** 0.10 ± 1.96 × 0.067 ≈ 0.10 ± 0.131 gives (−0.031, 0.231). The negative lower limit is the visible symptom. The underlying problem is np̂ = 2, far short of ten. Cutting the endpoint at 0 would hide the symptom without curing the poor coverage underneath.
3. **No failures in thirty.** In another tutorial, 0 of 30 students fail. Now p̂ = 0, the estimated SE is 0, and the interval shrinks to [0, 0].
4. **Why that is absurd.** The interval claims the failure rate is exactly zero. Thirty students cannot rule out a true rate of a few per cent: a 5% failure rate would produce no failures in thirty students about a fifth of the time (0.95³⁰ ≈ 0.21). An interval worth trusting must leave room for that possibility. Topic 7.8.2 builds one.

The same edge appears in more serious settings. In medicine, fifty patients with no adverse events have not shown that the risk is zero, but the Wald interval reports [0, 0] as if they had. The interval of 7.8.2 gives roughly [0, 7%], conceding that a risk of a few per cent is still consistent with fifty patients free of events. In quality control, 3 defective items in 40 gives p̂ = 0.075 with only three successes. With so few successes the condition is not met, and the defect rate needs the repaired interval, not Wald.

**[Widget: Wald against Wilson — red bars show Wald intervals and green bars show Wilson intervals for the same counts.]**

```r
# [R 7.8-A] Wald intervals: where they work and where they fail
wald <- function(x, n, level = 0.95) {
  p <- x / n; z <- qnorm(1 - (1 - level) / 2); se <- sqrt(p * (1 - p) / n)
  round(c(phat = p, se = se, lower = p - z * se, upper = p + z * se), 4) }
rbind(library_800 = wald(560, 800), fail_2_of_20 = wald(2, 20),
      fail_0_of_30 = wald(0, 30), adverse_0_of_50 = wald(0, 50),
      defects_3_of_40 = wald(3, 40))
p <- 4092.7 / 7497.8; se <- sqrt(p * (1 - p) / 400)
c(p = p, se = se, margin_points = 100 * qnorm(0.975) * se)
0.95^30                                     # chance of no failures in 30 if p = 0.05
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
                 phat     se   lower  upper
library_800     0.700 0.0162  0.6682 0.7318
fail_2_of_20    0.100 0.0671 -0.0315 0.2315
fail_0_of_30    0.000 0.0000  0.0000 0.0000
adverse_0_of_50 0.000 0.0000  0.0000 0.0000
defects_3_of_40 0.075 0.0416 -0.0066 0.1566
            p            se margin_points 
   0.54585345    0.02489465    4.87926195 
[1] 0.2146388
```

:::extension{title="Extension — Why Wald Fails, and the Other Repairs" prerequisite="7.8.1 core; the idea of a test (previewed)"}
The Wald interval effectively evaluates the SE at p̂ instead of at each candidate value of p. Near the boundaries, p̂(1 − p̂) badly underestimates the true variance, so coverage collapses.

When a condition fails, the ideas of intervals and tests remain the same, but the technique changes:

- **Success–failure fails, interval.** Use the Wilson interval (7.8.2), or the Clopper–Pearson "exact" binomial interval, available in R as `binom.test(x, n)$conf.int`.
- **Success–failure fails, test (Week 8).** Simulate the null distribution of p̂ using the null value p₀, as in Topic 6.6.1.
- **Independence fails.** Ask how and why. Cluster samples have suitable methods, though they lie beyond an introductory course. A convenience sample has essentially no method that can confidently correct its bias.

These methods cover well-defined problems. They are the first shelf of a very large library.

**Extension practice.** Compute the Clopper–Pearson interval for 0 adverse events in 50 patients, and compare its upper end with the Wilson value of about 0.071.
*Answer:* `binom.test(0, 50)$conf.int` gives an upper end of about 0.0711, almost identical to Wilson's 0.0713. For a zero count the two repairs agree closely. Elsewhere the exact interval is usually the wider of the two, because it is built to cover at least 95% for every p.
:::

#### Practice

**Try 7.8.1-a.** n = 50 and p̂ = 0.04. Is the Wald interval appropriate?
*Hint:* Compute np̂.
*Answer:* No. np̂ = 2, which is well below 10.

**Try 7.8.1-b.** True or false: "For a proportion, n ≥ 30 is enough for the normal model."
*Answer:* False. The condition for proportions is about counts, np̂ ≥ 10 and n(1 − p̂) ≥ 10, not about n alone.

**Check 7.8.1.** When p̂ = 0, the Wald interval… (a) is very wide; (b) collapses to [0, 0]; (c) is negative; (d) is exact.
*Answer:* (b). The estimated SE is 0.

**Explore 7.8.1.** Compare the red and green bars in the widget. Which method respects the 0 boundary?
*Answer:* Wilson (green). Its bars stay within [0, 1], while the Wald bars cross below 0 or collapse to a point.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.8-P, at the end of the 7.8.2 Further Practice set.

**Further practice 7.8.1-a.** A synthetic labour survey of 500 randomly chosen Hong Kong employees finds that 170 (34%) usually work more than 50 hours a week. Check the conditions and give the SE of p̂.
*Answer:* Counts 170 and 330, both at least 10; the 500 are a small fraction of all employees, so independence is reasonable. SE = √(0.34 × 0.66/500) ≈ 0.0212, about 2.1 percentage points.

**Further practice 7.8.1-b.** In a tutorial of 40, 2 students (5%) have not submitted the first assignment. Is a Wald interval appropriate?
*Answer:* No. np̂ = 40 × 0.05 = 2, far below 10. A Wald interval would dip below zero. Use the Wilson interval of 7.8.2.

**Further practice 7.8.1-c.** In a synthetic survey of 1,200 residents, 216 (18%) use the public libraries' e-book service at least weekly. Give the 95% Wald interval.
*Answer:* Counts 216 and 984 pass. SE = √(0.18 × 0.82/1,200) ≈ 0.01109; margin ≈ 1.96 × 0.01109 ≈ 0.0217; interval about 15.8% to 20.2%.

### 7.8.2 The Wilson Interval

**Study time: about 35 minutes**

#### The Core Idea

The Wald failures raise an obvious question. Can an interval always stay between 0 and 1 and still behave well when n is small? The **Wilson** (or **score**) interval works through every possible value of p and asks whether the p̂ actually observed would be unsurprising if that value were true. It judges each candidate using the standard error computed *at that candidate*, not at p̂, and the interval collects every candidate that passes. Because the SE is never evaluated at an extreme p̂, the interval stays inside [0, 1] and keeps its coverage near 95% even for small n.

Its centre is pulled slightly towards 0.5, away from whichever boundary p̂ is close to, and its width adapts instead of collapsing. This gentle shrinkage is not a fudge. It is what happens when each candidate p is tested with the SE that belongs to it, and it is largest in small samples, exactly where it helps most.

**Plus four**, also called the Agresti–Coull interval, delivers most of the improvement by hand. Pretend the sample had two extra successes and two extra failures, and then use the ordinary Wald formula.

#### Building the Intuition

Wilson is a ruler designed for the table's edges. It stretches the scale where proportions are squeezed against a boundary and leaves it almost unchanged in the middle. The cost is that Wilson's endpoints are harder to compute by hand, so software does the work, and the method must be named so that readers know which interval they are looking at.

#### Worked Example: Repairing the Two Intervals

1. **2 of 20.** The Wilson interval is (0.028, 0.301). It lies entirely within the possible range and sits higher than the Wald interval, because with only two failures the data cannot rule out a rate approaching 30%.
2. **Plus four.** Adjust to 4 successes in 24 trials, so p̃ = 4/24 ≈ 0.167. The Wald formula on the adjusted figures gives (0.018, 0.316), close to Wilson, and obtained with nothing more than the formula already known.
3. **0 of 30.** Wilson gives (0, 0.114). Zero remains possible, but so does a failure rate up to about 11%. A memorable shortcut, the **rule of three**, puts the upper end for a zero count near 3/n = 0.10. That is close enough to Wilson to serve as a mental check whenever a report claims that no events means no risk.
4. **Coverage settles the matter.** An exact calculation over all possible samples at n = 20 with true p = 0.10 shows that Wald intervals cover the truth only 87.6% of the time despite their 95% label, while Wilson intervals cover it 95.7% of the time. Coverage, the long-run promise, is the standard by which the two methods should be judged, not the tidiness of either formula.

```r
# [R 7.8-B] Wilson intervals (prop.test without continuity correction), plus four, exact coverage
wilson <- function(x, n) round(prop.test(x, n, correct = FALSE)$conf.int[1:2], 3)
rbind(fail_2_of_20 = wilson(2, 20), fail_0_of_30 = wilson(0, 30),
      adverse_0_of_50 = wilson(0, 50), penalties_9_of_10 = wilson(9, 10),
      library_560_of_800 = wilson(560, 800))
pt4 <- 4 / 24; round(pt4 + c(-1, 1) * qnorm(0.975) * sqrt(pt4 * (1 - pt4) / 24), 3)
3 / 30                                                    # rule of three
exact_cov <- function(n, p, method) {
  x <- 0:n; z <- qnorm(0.975)
  ci <- t(sapply(x, function(k) if (method == "wald") {
          ph <- k / n; ph + c(-1, 1) * z * sqrt(ph * (1 - ph) / n)
        } else prop.test(k, n, correct = FALSE)$conf.int[1:2]))
  sum(dbinom(x, n, p)[ci[, 1] <= p & p <= ci[, 2]]) }
suppressWarnings(round(c(wald = exact_cov(20, 0.10, "wald"),
                         wilson = exact_cov(20, 0.10, "wilson")), 3))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
                    [,1]  [,2]
fail_2_of_20       0.028 0.301
fail_0_of_30       0.000 0.114
adverse_0_of_50    0.000 0.071
penalties_9_of_10  0.596 0.982
library_560_of_800 0.667 0.731
[1] 0.018 0.316
[1] 0.1
  wald wilson 
 0.876  0.957
```

`prop.test` may print a warning that the chi-squared approximation may be incorrect when counts are small. The warning refers to the test it also performs. The Wilson interval it returns is still the one wanted here.

#### Hong Kong Application: The Top Edge

A Hong Kong Premier League striker has converted 9 of 10 penalties. Wilson's interval, (0.60, 0.98), allows that the long-run rate might be only three in five. Wald's, (0.71, 1.09), extends past certainty. Ten kicks cannot justify that, and Wilson's interval makes the limitation plain. The same reasoning matters for vaccine side-effect rates from small early trials. The counts of serious events are small and the proportions are close to zero, so an interval that shrank to a point or dipped below zero would deceive precisely the people who depend on a truthful upper limit.

**[Widget: coverage against p — Wald and Wilson coverage at n = 20 for every p from 0.01 to 0.99.]**

:::extension{title="Extension — The Wilson Formula" prerequisite="Solving a quadratic inequality"}
Wilson solves |p̂ − p| ≤ z\*√(p(1 − p)/n) for p. The solution has a centre pulled towards ½ and a half-width that never collapses.

$$
\text{centre} = \frac{\hat p + \dfrac{z^{2}}{2n}}{1 + \dfrac{z^{2}}{n}}, \qquad
\text{half-width} = \frac{z}{1 + \dfrac{z^{2}}{n}}\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^{2}}{4n^{2}}}
$$

With p̂ = 0 the half-width is still positive, which is why the interval never shrinks to a point. Coverage curves for both methods zigzag as p changes, because p̂ can take only the values 0, 1/n, …, 1. Wilson's zigzag stays close to 95%. Wald's falls far below it near the edges.

**Extension practice.** Use the formula to find the Wilson centre for 0 of 30 at 95% confidence.
*Answer:* z² ≈ 3.84, so the centre is (0 + 3.84/60)/(1 + 3.84/30) ≈ 0.064/1.128 ≈ 0.057, and the interval runs from 0 to 2 × 0.057 ≈ 0.114.
:::

#### Practice

**Try 7.8.2-a.** A striker has converted 9 penalties in 10. Which of the two intervals for the long-run rate keeps below 1? What does the other one's upper end reveal about whether its conditions were met?
*Hint:* Count the failures.
*Answer:* Wilson, at about 0.60 to 0.98. Wald's upper end of about 1.09 shows its condition has failed: there is only one failure, far below ten.

**Check 7.8.2.** The Wilson interval's main advantage is… (a) good coverage, and it stays in [0, 1] for small n or extreme p̂; (b) it is always narrower; (c) it has no formula; (d) it uses t\*.
*Answer:* (a). It behaves better at the edges.

**Explore 7.8.2.** Using the coverage widget, find where Wald performs worst, and say whether Wilson ever falls well short of 95%.
*Answer:* Wald is worst near p = 0 and p = 1, where its coverage falls far below 95%. Wilson stays close to 95% across the range, dipping only modestly in places.

#### Further Practice for 7.8.2 (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.8-P below.

**Further practice 7.8.2-a.** Three of 25 residents of one hall report food poisoning after a dinner event. Compare the Wald and Wilson 95% intervals.
*Answer:* p̂ = 0.12, np̂ = 3. Wald: SE ≈ 0.065, interval about −0.007 to 0.247, below zero. Wilson: about 0.042 to 0.300. Wilson stays inside [0, 1] and is shifted upwards, as small counts near zero require.

**Further practice 7.8.2-b.** None of 40 newly installed ticket gates failed in their first month. Give the Wilson 95% upper limit and compare it with the rule of three.
*Answer:* Wilson gives 0 to about 0.088. The rule of three gives 3/40 = 0.075. Both say a failure rate of several per cent is still consistent with forty clean gates.

**Further practice 7.8.2-c.** A courier delivers 47 of 50 sampled parcels on time. Give both intervals and say which to report.
*Answer:* p̂ = 0.94, but n(1 − p̂) = 3 failures. Wald: about 0.874 to 1.006, past 1. Wilson: about 0.838 to 0.979. Report Wilson; three failures cannot support an upper limit above certainty.

**Further practice 7.8.2-d.** In 400 randomly chosen households, 120 (30%) own a pet. Do Wald and Wilson differ much here?
*Answer:* Wald: about 0.255 to 0.345. Wilson: about 0.257 to 0.347. With 120 successes and 280 failures, the two methods agree to within a few thousandths, as 7.8.2 predicts.

**Further practice 7.8.2-e.** One of 15 sampled bicycles at a rental kiosk has faulty brakes. Use the plus-four method, then compare with Wilson.
*Answer:* Add two successes and two failures: 3/19 ≈ 0.158. SE = √(0.158 × 0.842/19) ≈ 0.0837; interval 0.158 ± 0.164, about −0.006 to 0.322; truncate the lower end to 0 and say you did. Wilson: about 0.012 to 0.298. Plus-four repairs most of Wald's damage, but with only one success Wilson is the one to report.

**Further practice 7.8.2-f.** With p̂ = 0.10, how does the Wilson width change between n = 20 (2 successes) and n = 80 (8 successes)?
*Answer:* Width about 0.273 at n = 20 and about 0.134 at n = 80. Four times the data roughly halves the width, as for any interval.

**Further practice 7.8.2-g.** Two synthetic district surveys report Wilson intervals of 0.31 to 0.39 and 0.36 to 0.45. A journalist writes that the districts "clearly differ". Is that justified from these two intervals?
*Answer:* No. Overlapping separate intervals do not settle a comparison either way. The question needs an interval for the difference (Topic 7.9.2), built from the counts.

**Further practice 7.8.2-h.** In a synthetic survey, 260 of 500 commuters (52%) prefer a monthly MTR pass to pay-as-you-go. Is a 50:50 split plausible?
*Answer:* Wilson 95% interval about 0.476 to 0.563. It contains 0.50, so an even split is plausible; the data do not show a majority either way.

**Further practice 7.8.2-i.** Compute the exact coverage of the 95% Wald and Wilson intervals at n = 10 and true p = 0.20.
*Answer:* Summing binomial probabilities over the counts whose interval contains 0.20 gives about 0.886 for Wald and 0.967 for Wilson. Wald under-covers by about 6 points; Wilson errs on the safe side.

```r
# [R 7.8-P] Further practice 7.8.1 and 7.8.2
wald <- function(x, n) { p <- x / n; se <- sqrt(p * (1 - p) / n)
  round(c(p = p, se = se, lower = p - qnorm(0.975) * se, upper = p + qnorm(0.975) * se), 4) }
wilson <- function(x, n) round(suppressWarnings(prop.test(x, n, correct = FALSE))$conf.int[1:2], 4)
rbind(hours_170_500 = wald(170, 500), ebook_216_1200 = wald(216, 1200))
cases <- list(c(3, 25), c(0, 40), c(47, 50), c(120, 400), c(260, 500), c(1, 15), c(2, 20), c(8, 80))
t(sapply(cases, function(k) c(x = k[1], n = k[2], wald(k[1], k[2])[3:4], wilson = wilson(k[1], k[2]))))
pt4 <- 3 / 19; round(pt4 + c(-1, 1) * qnorm(0.975) * sqrt(pt4 * (1 - pt4) / 19), 3)   # plus four, 1 of 15
3 / 40                                                                            # rule of three
exact_cov <- function(n, p, method) { x <- 0:n
  ci <- t(sapply(x, function(k) if (method == "wald") { ph <- k / n
          ph + c(-1, 1) * qnorm(0.975) * sqrt(ph * (1 - ph) / n) }
        else suppressWarnings(prop.test(k, n, correct = FALSE))$conf.int[1:2]))
  sum(dbinom(x, n, p)[ci[, 1] <= p & p <= ci[, 2]]) }
round(c(wald = exact_cov(10, 0.2, "wald"), wilson = exact_cov(10, 0.2, "wilson")), 3)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
                  p     se  lower  upper
hours_170_500  0.34 0.0212 0.2985 0.3815
ebook_216_1200 0.18 0.0111 0.1583 0.2017
       x   n   lower  upper wilson1 wilson2
[1,]   3  25 -0.0074 0.2474  0.0417  0.2996
[2,]   0  40  0.0000 0.0000  0.0000  0.0876
[3,]  47  50  0.8742 1.0058  0.8378  0.9794
[4,] 120 400  0.2551 0.3449  0.2572  0.3466
[5,] 260 500  0.4762 0.5638  0.4762  0.5635
[6,]   1  15 -0.0596 0.1929  0.0119  0.2982
[7,]   2  20 -0.0315 0.2315  0.0279  0.3010
[8,]   8  80  0.0343 0.1657  0.0515  0.1851
[1] -0.006  0.322
[1] 0.075
  wald wilson 
 0.886  0.967 
```

## AI Companion Task: Wald and Wilson Side by Side

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft, in R, the Wald and Wilson intervals side by side for the same counts, so that the difference is visible in the output. The comparison is the deliverable, not either interval alone.

**Prompt.** "Write R code that shows the 95% Wald and Wilson intervals next to each other for 2 successes in 20 trials and for 0 in 30. Compute Wald from the formula, and Wilson with prop.test(x, n, correct = FALSE). Add a comment on which interval to report and why."

**Verify.**
- Is the Wilson method named explicitly, with `correct = FALSE`? With the default `correct = TRUE`, R returns a continuity-corrected interval, which is a different method.
- Does the code check np̂ and n(1 − p̂) before the Wald interval is trusted?
- Do the printed values match R 7.8-B: (0.028, 0.301) and (0, 0.114) for Wilson?
:::

:::workbench{title="WebR workbench"}
Run R 7.8-B. Then compute the exact coverage of both methods at n = 20 for p = 0.5 and p = 0.02, predicting before you run which method will be closer to 95% in each case. Near p = 0.5 they should agree closely. Near p = 0.02, Wald should fall well short.
:::

## One-Minute Summary

- The Wald interval p̂ ± z\*√(p̂(1 − p̂)/n) is fine for large n and p̂ away from 0 and 1. Check np̂ ≥ 10 and n(1 − p̂) ≥ 10 every time.
- It fails for small samples or extreme p̂: it crosses 0 or 1, collapses to a point and under-covers.
- The Wilson interval stays inside [0, 1] and keeps coverage near 95%. Ask for it by name in code, as `prop.test(x, n, correct = FALSE)`. Plus four and the rule of three are hand checks.

## Looking Ahead

One mean, one proportion: both are now handled honestly. Most real questions, however, compare two groups. Topic 7.9 builds intervals for differences, between two means, between two proportions, and within matched pairs.


---

# Topic 7.9 Intervals for Differences

**Study time: about 135 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 9 of 10*

**Companion slides for Topic 7.9 (Intervals for Differences):** [slides (PDF)](slides/topics/W07/T7_9/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_9/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/rGfKQzQUJsM)

## Comparing Two Groups

Single groups are now covered: the t interval for a mean and the Wilson interval for a proportion. Most real questions, however, are comparisons. Tutorial A averages 72 marks and tutorial B 66. Is A really better, or could the six-mark gap be sampling variability? This topic builds intervals for differences between two independent means, between two independent proportions, and within matched pairs, where the design changes the arithmetic.

The 95% keeps its meaning. It describes the method across repeated samples. It does not describe 95% of individual differences, the next study's gap, or a probability that the true difference lies in this one interval.

### 7.9.1 Difference of Two Means

**Study time: about 40 minutes**

#### The Core Idea

When two groups are independent, the natural estimate of μ₁ − μ₂ is x̄₁ − x̄₂. Its standard error combines the uncertainty of both groups.

:::equation
$$
\mathrm{SE}(\bar x_1 - \bar x_2) = \sqrt{\frac{s_1^{2}}{n_1} + \frac{s_2^{2}}{n_2}}, \qquad
(\bar x_1 - \bar x_2) \pm t^{*}_{\,\nu}\,\mathrm{SE}
$$
:::

Take the formula apart. One term, s²/n, comes from each group, and the two terms are summed *inside* the square root. Both means wobble independently, and either wobble moves the difference. The **Welch** interval does not assume the two population SDs are equal. It estimates each group's spread from its own data and adjusts the degrees of freedom ν accordingly. Software computes ν. By hand, the smaller of n₁ − 1 and n₂ − 1 is a safe, conservative substitute.

The rule from Topic 6.1.3 explains the sum: when two quantities are independent, the variance of their difference is their two variances added together. Standard errors themselves do not add. Their squares add, so the SE of a difference is always less than the two separate SEs added together.

Compare the interval with **zero**, which stands for no difference at all. An interval lying entirely on one side of 0 supports a difference in that direction. If it includes 0, the data are compatible with no difference, which is not the same as showing that there is none.

#### Building the Intuition

Measuring a gap with two wobbly measuring sticks joined end to end shows why the uncertainties accumulate. Each stick's shake moves the far end, and the shakes combine instead of offsetting each other, which is why the two variance terms are added. The picture breaks for paired data (7.9.3), where the two "sticks" wobble together and much of the wobble cancels.

#### Worked Example: Two Tutorials

1. **Summaries first.** Tutorial A: x̄ = 72, s = 10, n = 30. Tutorial B: x̄ = 66, s = 14, n = 25. B is both smaller and more variable, so it will contribute more of the uncertainty.
2. **Standard error.** SE = √(100/30 + 196/25) = √(3.33 + 7.84) ≈ 3.34 marks. B contributes 7.84 of the 11.17 inside the root, more than twice A's share.
3. **Degrees of freedom.** The Welch df come out at about 42.4. This is not a whole number, and it is less than 30 + 25 − 2 because the noisier group dominates the uncertainty. Then t\* ≈ 2.018.
4. **Interval.** 6 ± 2.018 × 3.34 ≈ 6 ± 6.74, giving about −0.7 to 12.7 marks.
5. **Reading.** The interval includes 0, so these data do not establish that A is better. They are equally compatible with A being better by up to about 13 marks. "No significant difference" must not be reported as "no difference". The honest summary is that the comparison is unresolved at these sample sizes.

**[Widget: separate and difference intervals — the two tutorials' own intervals above, the interval for the difference below, with a line at 0.]**

#### A Classic Randomised Experiment: Stem Cells in Sheep

This is a published randomised experiment that appears in many statistics textbooks. After a heart attack, sheep were allocated at random either to an embryonic stem cell (ESC) treatment or to a control group with no treatment, and the outcome was the change in the heart's pumping capacity (positive values mean stronger recovery). ESC group: n = 9, x̄ = 3.50, s = 5.17. Control group: n = 9, x̄ = −4.33, s = 2.76. Neither group shows clear outliers.

1. **Estimate.** 3.50 − (−4.33) = 7.83 percentage points.
2. **Conditions.** Random assignment makes the groups independent within and between.
3. **SE.** √(5.17²/9 + 2.76²/9) ≈ 1.95.
4. **Interval, conservative df.** With df = 8, t\* = 2.306, giving 7.83 ± 2.306 × 1.95, about 3.33 to 12.33.
5. **Interval, Welch df.** Software gives df ≈ 12.2 and an interval of about 3.58 to 12.08, slightly narrower.
6. **Reading.** Both intervals lie well above 0. We are 95% confident that, in sheep like these, ESCs improve pumping capacity by between about 3 and 12 percentage points on average. Because treatment was randomised, the difference can be attributed to the treatment.

#### Hong Kong Application: Quiet and Social Floors

Return to the synthetic hostel scores from Topic 7.7.1. Six "quiet-floor" students scored a mean of 75.67, and six "social-floor" students scored 60, 64, 58, 66, 61 and 63, a mean of 62.00. The difference is 13.67 points. With SE ≈ 2.04 and about 9.0 df, the Welch 95% interval stretches from roughly 9.0 to 18.3 marks. Only six students sit on each floor, yet the interval stays well clear of zero: scores vary little within a floor compared with the distance between the floors. The limits must travel with the conclusion. These are synthetic scores, students chose their floors, and the comparison says nothing about cause or about every hostel. The same structure appears in a clinical trial comparing mean blood pressure in two arms, and in a Hong Kong retailer comparing mean spend per customer at two branches.

```r
# [R 7.9-A] Welch intervals from summaries and from data
welch <- function(m1, s1, n1, m2, s2, n2, level = 0.95) {
  v1 <- s1^2 / n1; v2 <- s2^2 / n2; se <- sqrt(v1 + v2)
  df <- (v1 + v2)^2 / (v1^2 / (n1 - 1) + v2^2 / (n2 - 1))
  tstar <- qt(1 - (1 - level) / 2, df); d <- m1 - m2
  round(c(diff = d, se = se, df = df, t_star = tstar,
          lower = d - tstar * se, upper = d + tstar * se), 3) }
welch(72, 10, 30, 66, 14, 25)                       # tutorials
welch(3.50, 5.17, 9, -4.33, 2.76, 9)                # sheep, Welch df
7.83 + c(-1, 1) * qt(0.975, 8) * sqrt(5.17^2/9 + 2.76^2/9)   # sheep, conservative df = 8
quiet  <- c(78, 74, 81, 69, 75, 77)                 # synthetic
social <- c(60, 64, 58, 66, 61, 63)                 # synthetic
t.test(quiet, social)                               # Welch is R's default
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
  diff     se     df t_star  lower  upper 
 6.000  3.343 42.403  2.018 -0.744 12.744 
  diff     se     df t_star  lower  upper 
 7.830  1.954 12.217  2.175  3.582 12.078 
[1]  3.325153 12.334847

	Welch Two Sample t-test

data:  quiet and social
t = 6.6864, df = 9.0191, p-value = 8.904e-05
alternative hypothesis: true difference in means is not equal to 0
95 percent confidence interval:
  9.044396 18.288937
sample estimates:
mean of x mean of y 
 75.66667  62.00000
```

:::extension{title="Extension — The Welch–Satterthwaite Degrees of Freedom" prerequisite="7.9.1 core; 7.4.2"}
The Welch df combine the two variance terms in a way that gives more weight to the noisier group.

$$
\nu = \frac{\left(\dfrac{s_1^{2}}{n_1} + \dfrac{s_2^{2}}{n_2}\right)^{2}}
{\dfrac{(s_1^{2}/n_1)^{2}}{n_1 - 1} + \dfrac{(s_2^{2}/n_2)^{2}}{n_2 - 1}}
$$

The value always lies between the smaller of n₁ − 1 and n₂ − 1 and the pooled value n₁ + n₂ − 2. The older **pooled-variance** t interval is valid only if σ₁ = σ₂. With unequal sample sizes and unequal SDs it can badly misstate coverage, which is why Welch is the default in R's `t.test` and the recommended choice in this course.

**Extension practice.** For the tutorials, check that 42.4 lies between the two bounds.
*Answer:* The bounds are min(29, 24) = 24 and 30 + 25 − 2 = 53, and 24 < 42.4 < 53.
:::

#### Practice

**Try 7.9.1-a.** Group 1: x̄ = 20, s = 4, n = 16. Group 2: x̄ = 17, s = 3, n = 9. Find the SE of x̄₁ − x̄₂ and decide which group adds more uncertainty.
*Hint:* Add the two variance terms.
*Answer:* √(16/16 + 9/9) = √2 ≈ 1.41. The two groups contribute equally, 1 each, because group 2's smaller spread exactly offsets its smaller size.

**Check 7.9.1.** If a 95% interval for μ₁ − μ₂ includes 0… (a) the groups are equal; (b) the study failed; (c) a zero difference is plausible; (d) μ₁ < μ₂.
*Answer:* (c). A zero difference is plausible, but it has not been shown.

**Explore 7.9.1.** In the widget, do the two tutorials' separate intervals overlap? Does that settle the question?
*Answer:* They overlap. Overlap does not settle anything: two separate intervals can overlap while the interval for the difference excludes 0. Always build the difference's own interval.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.9-P, at the end of the 7.9.2 Further Practice set.

**Further practice 7.9.1-a.** Synthetic random samples of commuters to Central give: Tuen Mun, n = 40, x̄ = 61 minutes, s = 20; Sha Tin, n = 45, x̄ = 48 minutes, s = 15. Build the 95% Welch interval for Tuen Mun minus Sha Tin.
*Answer:* Difference 13 minutes. SE = √(400/40 + 225/45) = √15 ≈ 3.873. Welch df ≈ 71.8, t\* ≈ 1.994. Interval 13 ± 7.72, about 5.3 to 20.7 minutes. It lies above zero: Tuen Mun commutes are longer on average, by plausibly 5 to 21 minutes.

**Further practice 7.9.1-b.** Repeat 7.9.1-a with the conservative df, the smaller of n₁ − 1 and n₂ − 1. What changes?
*Answer:* df = 39, t\* ≈ 2.023, interval 13 ± 7.83, about 5.2 to 20.8 minutes. Slightly wider and so slightly safer. The conclusion is unchanged.

**Further practice 7.9.1-c.** Two campus canteens: mean lunch spend HK$38.2 (s = 9.5, n = 30) and HK$35.6 (s = 8.1, n = 28), synthetic. Give the Welch interval and a correct one-sentence conclusion.
*Answer:* Difference HK$2.6, SE ≈ 2.313, df ≈ 55.6, t\* ≈ 2.004, interval about −HK$2.0 to HK$7.2. It includes 0: these samples do not establish a difference, and are compatible with the first canteen being anything from HK$2 cheaper to HK$7 dearer.

### 7.9.2 Difference of Two Proportions

**Study time: about 40 minutes**

#### The Core Idea

The two-group logic transfers to proportions with one change of ingredient. Estimate p₁ − p₂ by p̂₁ − p̂₂. Each group contributes a Wald-style variance term, and the two terms add inside the root for the same independence reason as before.

:::equation
$$
\mathrm{SE}(\hat p_1 - \hat p_2) = \sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1} + \frac{\hat p_2(1-\hat p_2)}{n_2}}, \qquad
(\hat p_1 - \hat p_2) \pm z^{*}\,\mathrm{SE}
$$
:::

Trust the interval only if *both* groups, taken one at a time, contain roughly ten or more successes and ten or more failures. Topic 7.8's check now has to be passed once per group.

:::callout{title="Points, not per cent"}
Report a difference of proportions in **percentage points**, the arithmetic difference of two percentages, with the interval and the direction attached. A rise from 46.7% to 58.0% is 11.3 points, but about a 24% relative increase. Mixing up points and per cent is among the most frequent ways a sound interval gets reported wrongly.
:::

#### Building the Intuition

Comparing two proportions is like judging which of two blurry photographs shows the brighter scene. Both photographs contribute blur to the comparison, and focusing one of them does nothing about the other. Precision is bought with observations in both groups.

#### Worked Example: Science Against Arts

A random survey finds 116 of 200 Science students (58.0%) and 70 of 150 Arts students (46.7%) supporting a campus policy.

1. **Direction and estimate.** Science minus Arts: 0.580 − 0.467 = 0.113, or 11.3 percentage points in favour of Science.
2. **Conditions.** The counts are 116 and 84 for Science and 70 and 80 for Arts, all above 10.
3. **SE.** √(0.001218 + 0.001659) ≈ 0.0536, about 5.4 points. The Arts group contributes the larger term, despite its proportion being nearer the middle, because its sample is smaller.
4. **Interval.** 0.113 ± 1.96 × 0.0536 gives about 0.008 to 0.218, or 0.8 to 21.8 points. The interval is wide: it is compatible with a gap barely above zero and with a gap above twenty points. Both ends deserve to be reported.
5. **Reading.** The interval excludes 0, just barely, so the data support a real gap in the Science direction. Whether a gap that could be under one point matters in practice is a separate question, to be settled by what the decision needs. That distinction between statistical and practical significance returns in force when testing is taught.

**[Widget: Science against Arts — move one Arts respondent from "oppose" to "support" and watch the lower end of the interval.]**

#### Hong Kong Application: Vaccination in Two Districts

Official district vaccination figures describe whole district populations. They are not random samples, so they cannot be fed into this formula. The comparison below uses a labelled synthetic random sample instead. Suppose a survey randomly samples 400 adult residents of Sha Tin, of whom 316 (79.0%) report being vaccinated against seasonal influenza, and 360 adult residents of Sham Shui Po, of whom 252 (70.0%) do. These counts are synthetic teaching values, not survey results or official figures.

The difference is 9.0 percentage points (Sha Tin minus Sham Shui Po), with SE ≈ 0.0316 and 95% interval about 2.8 to 15.2 points. All four counts are well above 10. The interval excludes 0, and a gap of somewhere between 3 and 15 points would be large enough to matter for outreach planning. Reporting it with its interval keeps the gap from being exaggerated, and keeps it from being dismissed.

Large samples give very precise differences. A website with a click rate of 4.2% over 5,000 visits for one design and 3.6% over 5,000 for another shows a gap of 0.6 points, with a 95% interval of about −0.2 to 1.4 points. Even when such a difference is estimated precisely, whether a few extra clicks per thousand justify a redesign is a commercial judgement, not a statistical one.

#### Two Classic Randomised Experiments

Both are published randomised trials that appear widely in teaching material.

**Blood thinners after CPR (90% interval).** Of 50 patients in the control group, 11 survived. Of 40 given a blood thinner, 14 survived. All four counts (11, 39, 14, 26) are at least 10. The difference is 14/40 − 11/50 = 0.35 − 0.22 = 0.13, with SE ≈ 0.095. With z\* = 1.645 the 90% interval is about −0.027 to 0.287. It contains 0, so the data cannot tell whether blood thinners help or harm such patients.

**Fish oil and heart attacks over five years (95% interval).** Fish oil: 145 heart attacks among 12,933 participants. Placebo: 200 among 12,938. The proportions are 0.0112 and 0.0155, a difference of −0.0043. The SE is about 0.0014, and the 95% interval is about −0.0070 to −0.0015, entirely below zero. With proportions this small, also keep the baseline in view: the reduction is under half a percentage point on a baseline of about 1.5%.

```r
# [R 7.9-B] Differences of proportions: Wald-style intervals for two groups
diffprop <- function(x1, n1, x2, n2, level = 0.95) {
  p1 <- x1 / n1; p2 <- x2 / n2; z <- qnorm(1 - (1 - level) / 2)
  se <- sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2); d <- p1 - p2
  round(c(p1 = p1, p2 = p2, diff = d, se = se, lower = d - z * se, upper = d + z * se), 4) }
rbind(science_arts = diffprop(116, 200, 70, 150),
      one_more_arts = diffprop(116, 200, 71, 150),
      sha_tin_ssp  = diffprop(316, 400, 252, 360),          # synthetic
      clicks       = diffprop(210, 5000, 180, 5000),
      cpr_90       = diffprop(14, 40, 11, 50, level = 0.90),
      fish_oil     = diffprop(145, 12933, 200, 12938))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
                  p1     p2    diff     se   lower   upper
science_arts  0.5800 0.4667  0.1133 0.0536  0.0082  0.2185
one_more_arts 0.5800 0.4733  0.1067 0.0537  0.0015  0.2118
sha_tin_ssp   0.7900 0.7000  0.0900 0.0316  0.0281  0.1519
clicks        0.0420 0.0360  0.0060 0.0039 -0.0016  0.0136
cpr_90        0.3500 0.2200  0.1300 0.0955 -0.0271  0.2871
fish_oil      0.0112 0.0155 -0.0042 0.0014 -0.0070 -0.0015
```

:::extension{title="Extension — Small Counts and the Pooled SE" prerequisite="7.8.2 (Wilson)"}
If either group fails the success–failure check, switch to **Newcombe's method**. It builds a Wilson interval for each group and combines their endpoints into an interval for the difference. It behaves much better than the Wald-style formula when counts are small or proportions are extreme.

For a *test* of H₀: p₁ = p₂ (Topic 8.3.4), the SE is computed with a pooled proportion, because the null hypothesis says the two groups share one value.

$$
\hat p_{\text{pool}} = \frac{x_1 + x_2}{n_1 + n_2}, \qquad
\mathrm{SE}_{\text{test}} = \sqrt{\hat p_{\text{pool}}(1-\hat p_{\text{pool}})\left(\frac{1}{n_1} + \frac{1}{n_2}\right)}
$$

For an interval, the separate p̂ values are used. The two SEs usually agree closely, and when they disagree near a boundary, report the interval.

**Extension practice.** Compute the pooled proportion for Science against Arts.
*Answer:* (116 + 70)/(200 + 150) = 186/350 ≈ 0.531.
:::

#### Practice

**Try 7.9.2-a.** Independent samples of 100 give p̂₁ = 0.30 and p̂₂ = 0.20. Compute the SE of p̂₁ − p̂₂ and check the success–failure condition group by group.
*Hint:* Apply the formula, then count successes and failures in each group.
*Answer:* √(0.0021 + 0.0016) ≈ 0.0608. Yes: the counts are 30 and 70, and 20 and 80.

**Check 7.9.2.** A difference of proportions is best reported in… (a) per cent change only; (b) raw counts; (c) percentage points with an interval; (d) odds.
*Answer:* (c).

**Explore 7.9.2.** How close is the lower end of the Science–Arts interval to 0? What would one more Arts supporter do?
*Answer:* The lower end is only about 0.8 points above 0. With 71 Arts supporters instead of 70, the estimate drops to about 10.7 points and the lower end falls to about 0.1 points: still above 0, but only just. A conclusion this close to the boundary should be reported with that fragility.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.9-P below.

**Further practice 7.9.2-a.** In synthetic random samples of 500 students at two universities, 320 (64%) and 270 (54%) say they use a phone in bed after midnight on most nights. Build the 95% interval for the difference.
*Answer:* Difference 10.0 points. SE = √(0.64 × 0.36/500 + 0.54 × 0.46/500) ≈ 0.0309. Interval 0.100 ± 0.061, about 3.9 to 16.1 points.

**Further practice 7.9.2-b.** Check the success–failure condition for 7.9.2-a group by group.
*Answer:* University 1: 320 and 180. University 2: 270 and 230. All four counts are at least 10, so the interval is trustworthy on that count.

**Further practice 7.9.2-c.** A synthetic randomised comparison of two influenza vaccine formulations records influenza in 20 of 300 and 12 of 300 participants. Give the 95% interval for the difference in risk.
*Answer:* 0.0667 − 0.0400 = 0.0267 (2.7 points). SE ≈ 0.0183. Interval about −0.9 to 6.3 points. It includes zero; the trial cannot tell the formulations apart.

**Further practice 7.9.2-d.** A report says support rose "from 30% to 36%, a 6% increase". Correct the wording in two ways.
*Answer:* In percentage points it is a rise of 6 points. In relative terms it is a 20% increase, since 6/30 = 0.20. "6%" mixes the two.

**Further practice 7.9.2-e.** In synthetic samples of 400 each, 156 men (39.0%) and 118 women (29.5%) report regularly skipping breakfast. Give the 95% interval for men minus women.
*Answer:* Difference 9.5 points; SE ≈ 0.0334; interval about 3.0 to 16.0 points.

**Further practice 7.9.2-f.** Give the 90% interval for 7.9.2-e. Why is it narrower?
*Answer:* 0.095 ± 1.645 × 0.0334, about 4.0 to 15.0 points. A 90% net needs a smaller multiplier, 1.645 instead of 1.96.

**Further practice 7.9.2-g.** The interval in 7.9.2-e excludes zero. Does that show that being a man causes breakfast skipping?
*Answer:* No. Sex was not assigned at random, so the interval describes an association in these populations. Schedules, jobs or ages could explain the gap.

**Further practice 7.9.2-h.** A small synthetic pilot records a side effect in 4 of 30 treated and 1 of 28 control participants. Why should the Wald-style interval for the difference not be reported?
*Answer:* The success–failure check fails in both groups (4 and 1 events). The Wald-style interval, about −4.2 to 23.7 points, rests on a normal approximation that these counts cannot support. Use Newcombe's method (7.9.2 Extension) and say the pilot is far too small to settle safety.

```r
# [R 7.9-P] Further practice 7.9.1 and 7.9.2
welch <- function(m1, s1, n1, m2, s2, n2) { v1 <- s1^2 / n1; v2 <- s2^2 / n2; se <- sqrt(v1 + v2)
  df <- (v1 + v2)^2 / (v1^2 / (n1 - 1) + v2^2 / (n2 - 1)); t <- qt(0.975, df); d <- m1 - m2
  round(c(diff = d, se = se, df = df, t_star = t, lower = d - t * se, upper = d + t * se), 3) }
rbind(commute = welch(61, 20, 40, 48, 15, 45), canteens = welch(38.2, 9.5, 30, 35.6, 8.1, 28))
13 + c(-1, 1) * qt(0.975, 39) * sqrt(400 / 40 + 225 / 45)          # conservative df
diffprop <- function(x1, n1, x2, n2, level = 0.95) { p1 <- x1 / n1; p2 <- x2 / n2
  z <- qnorm(1 - (1 - level) / 2); se <- sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2); d <- p1 - p2
  round(c(diff = d, se = se, lower = d - z * se, upper = d + z * se), 4) }
rbind(phones = diffprop(320, 500, 270, 500), vaccine = diffprop(20, 300, 12, 300),
      breakfast_95 = diffprop(156, 400, 118, 400), breakfast_90 = diffprop(156, 400, 118, 400, 0.90),
      pilot = diffprop(4, 30, 1, 28))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
         diff    se     df t_star  lower  upper
commute  13.0 3.873 71.833  1.994  5.279 20.721
canteens  2.6 2.313 55.564  2.004 -2.035  7.235
[1]  5.166152 20.833848
               diff     se   lower  upper
phones       0.1000 0.0309  0.0393 0.1607
vaccine      0.0267 0.0183 -0.0092 0.0626
breakfast_95 0.0950 0.0334  0.0296 0.1604
breakfast_90 0.0950 0.0334  0.0401 0.1499
pilot        0.0976 0.0713 -0.0421 0.2373
```

### 7.9.3 Paired Differences

**Study time: about 40 minutes**

#### The Core Idea

The two methods above both required independent groups. Plenty of studies are designed differently. Twenty students might sit a quiz, attend a workshop, and then sit a second quiz. Every after-score belongs to a particular before-score. **Paired data** arise when every value in the first set belongs with one particular value in the second, because both come from the same person, place or object.

The analysis works on the differences, dᵢ = afterᵢ − beforeᵢ, always subtracted in the same order, and applies a one-sample t interval to them.

:::equation
$$
\bar d \pm t^{*}_{\,n-1}\,\frac{s_d}{\sqrt{n}}
$$
:::

Here d̄ and s_d are the mean and SD of the n differences.

Pairing removes person-to-person variation from the comparison. A strong student usually does well on both quizzes and a weaker student less well on both. Subtracting each student's first score from their second removes that personal level, leaving the change and some noise. The differences therefore vary much less than the scores, and the interval narrows accordingly.

Applying the Welch two-sample method to paired data is a design error. It throws away the pairing and treats the stable personal levels as noise.

#### Building the Intuition

Pairing judges each runner against their own earlier time instead of against someone else. It asks whether this particular runner got faster, with their usual level already accounted for, instead of "did the field get faster?". The same design appears in medicine, where blood pressure is measured before and after treatment in the same patients, and in sport, where the same athletes sprint in two types of shoe, so the interval isolates what the shoe adds.

#### Worked Example: A Workshop, n = 20

The synthetic workshop dataset records 20 students' quiz scores before and after a revision workshop (values in R 7.9-C).

1. **Form the differences.** After minus before: the 20 differences have mean d̄ = 3.1 marks and SD s_d ≈ 3.0 marks. This SD is far smaller than the spread of the scores themselves (about 7.7 before and 9.1 after). The pairing has already done its work.
2. **SE and critical value.** SE = 2.99/√20 ≈ 0.668 marks. The SD of about 3.0 marks describes how much individual students' improvements vary. The SE of 0.668 describes how precisely the *average* improvement is known. With 19 df, t\* = 2.093, exactly as in a one-sample t interval, because that is what this now is.
3. **Interval.** 3.1 ± 2.093 × 0.668 gives about 1.70 to 4.50 marks. The whole interval lies above zero, so the data support a real average improvement of plausibly between about two and four and a half marks. The size is stated, not just the direction.
4. **The wrong analysis.** Welch on the same scores, pretending the two sets are independent, gives SE ≈ 2.67 and an interval from about −2.3 to 8.5 marks. That includes 0 and would report the workshop as unproven. Same students, same scores, opposite conclusion. The paired analysis uses the design information and the Welch analysis throws it away.

**[Widget: before and after — one line per student from the before score to the after score.]**

```r
# [R 7.9-C] Paired workshop data (synthetic, constructed): right and wrong analyses
before <- c(55, 51, 53, 51, 57, 73, 64, 70, 56, 54, 61, 41, 54, 56, 61, 46, 57, 57, 46, 61)
after  <- c(54, 48, 59, 52, 61, 78, 67, 73, 57, 57, 62, 41, 61, 65, 68, 47, 63, 61, 48, 64)
d <- after - before
c(n = length(d), mean_d = mean(d), sd_d = sd(d), se = sd(d) / sqrt(length(d)),
  sd_before = sd(before), sd_after = sd(after))
t.test(after, before, paired = TRUE)$conf.int       # right: paired
t.test(after, before)$conf.int                      # wrong: Welch ignores the pairing
sqrt(var(after) / 20 + var(before) / 20)            # Welch SE
cor(before, after)                                  # why pairing helps
# textbook prices, summary only (synthetic): n = 30, mean difference HK$28, SD HK$60
28 + c(-1, 1) * qt(0.975, 29) * 60 / sqrt(30)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
         n     mean_d       sd_d         se  sd_before   sd_after 
20.0000000  3.1000000  2.9894552  0.6684625  7.6749764  9.1484828 
[1] 1.700892 4.499108
attr(,"conf.level")
[1] 0.95
[1] -2.310919  8.510919
attr(,"conf.level")
[1] 0.95
[1] 2.670206
[1] 0.9518217
[1]  5.595632 50.404368
```

#### Hong Kong Application: Campus Bookshop or Online?

A student society compares prices for a random sample of 30 required textbooks. Each book is priced at the campus bookshop and at an online seller, so each book supplies a pair of prices. The differences, bookshop minus online, have mean HK$28 and SD HK$60. These are synthetic teaching values. With df = 29 and t\* = 2.045, the 95% interval is 28 ± 2.045 × 60/√30, about HK$5.6 to HK$50.4. On average, the online price is plausibly between about HK$6 and HK$50 lower per book. Should every student therefore buy online? Not necessarily. The average difference hides books that cost more online, and delivery time and charges are part of the real comparison.

:::extension{title="Extension — Why Pairing Shrinks the Variance" prerequisite="Covariance and correlation"}
For pairs with within-pair correlation ρ, the variance of the mean difference is

$$
\mathrm{Var}(\bar d) = \frac{\sigma_1^{2} + \sigma_2^{2} - 2\rho\,\sigma_1\sigma_2}{n}
$$

With high within-person correlation, the subtracted term removes most of the variance. The Welch formula effectively assumes ρ = 0 and so keeps it all. In the workshop data the correlation between before and after scores is 0.95, which is why the paired SE is about a quarter of the Welch SE.

**Extension practice.** If σ₁ = σ₂ = 8 and ρ = 0.9, what is the SD of a single difference?
*Answer:* √(64 + 64 − 2 × 0.9 × 64) = √12.8 ≈ 3.58, against 11.3 if ρ were 0.
:::

#### Practice

**Sort 7.9.3.** Paired or independent? (a) the same students before and after; (b) two different tutorial groups; (c) the left and right eye of each patient; (d) a random sample of men and a random sample of women; (e) twins, one given each treatment.
*Answer:* (a) paired; (b) independent; (c) paired; (d) independent; (e) paired.

**Try 7.9.3-a.** Sixteen pairs give differences with mean 2 and SD 4. Build the 95% interval for the mean difference and say which df you used.
*Hint:* t\*₁₅ = 2.131.
*Answer:* SE = 4/4 = 1, so the interval is 2 ± 2.131, about (−0.13, 4.13), with df = 15.

**Try 7.9.3-b.** Two groups happen to have the same sample size, 25 each. Does that make the data paired?
*Answer:* No. Pairing comes from a link between particular observations, such as the same person measured twice, not from equal group sizes.

**Check 7.9.3.** For before-and-after scores on the same students, use… (a) a paired t interval on the differences; (b) Welch; (c) χ²; (d) two proportions.
*Answer:* (a). The same units were measured twice.

**Explore 7.9.3.** In the widget, most lines slope upwards. Why does the wrong analysis miss that?
*Answer:* Welch compares the two clouds of scores as wholes. The differences between students are much larger than the improvement, so the clouds overlap heavily and the shift is buried in the noise. Only the paired analysis follows each line.

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.9-Q below.

**Further practice 7.9.3-a.** Paired or independent? (i) The same 30 restaurants priced on a delivery app and at the counter. (ii) Air quality at Causeway Bay and at Tap Mun on 30 randomly chosen days, analysed day by day. (iii) Two separate random samples of Form 4 and Form 6 students. (iv) Each student's mark on a Chinese and an English mock paper.
*Answer:* (i) paired, by restaurant; (ii) paired, by day; (iii) independent; (iv) paired, by student.

**Further practice 7.9.3-b.** Twenty-five students' resting heart rate is measured on an ordinary day and on the morning of an examination. The differences (exam minus ordinary) have mean 6.2 beats per minute and SD 5.1 (synthetic). Give the 95% interval.
*Answer:* SE = 5.1/5 = 1.02; df = 24, t\* ≈ 2.064; margin ≈ 2.11. Interval about 4.1 to 8.3 beats per minute, entirely above zero.

**Further practice 7.9.3-c.** Eight restaurants' prices (HK$) for the same set meal at the counter are 88, 62, 115, 74, 96, 58, 132, 80, and on a delivery app 102, 71, 128, 85, 104, 70, 149, 88 (synthetic). Build the paired 95% interval for app minus counter.
*Answer:* Differences: 14, 9, 13, 11, 8, 12, 17, 8. Mean HK$11.50, SD ≈ 3.16, SE ≈ 1.118; df = 7, t\* ≈ 2.365; interval about HK$8.86 to HK$14.14. Every restaurant charges more on the app.

**Further practice 7.9.3-d.** Run the wrong analysis on 7.9.3-c: a Welch interval treating the two price lists as independent. What happens, and why?
*Answer:* The Welch interval is about −HK$17.0 to HK$40.0, which includes zero. Prices differ enormously between restaurants (from HK$58 to HK$149), and Welch treats that spread as noise. Pairing removes it: the correlation between the two price lists is about 0.996.

**Further practice 7.9.3-e.** A classmate computes the differences as counter minus app and reports the interval −14.14 to −8.86. Is that wrong?
*Answer:* No, provided the direction is stated. It is the same interval with the sign reversed. The report must say which was subtracted from which.

**Further practice 7.9.3-f.** In a synthetic study, 15 pairs of identical twins each have one twin assigned at random to a sleep-hygiene app. Why is a paired analysis appropriate, and what is the unit of analysis?
*Answer:* Twins share genes and upbringing, so their outcomes are linked. The unit is the twin pair, n = 15, analysed through the 15 within-pair differences.

**Further practice 7.9.3-g.** Thirty students sit two mock papers. The differences (paper 2 minus paper 1) have mean 1.2 marks and SD 4.5 (synthetic). Give the 95% interval and a careful conclusion.
*Answer:* SE = 4.5/√30 ≈ 0.822; df = 29, t\* ≈ 2.045; interval about −0.48 to 2.88 marks. It includes zero, so the papers cannot be shown to differ in difficulty; a gap of up to about 3 marks either way is still plausible.

```r
# [R 7.9-Q] Further practice 7.9.3
tci <- function(m, s, n) { t <- qt(0.975, n - 1); se <- s / sqrt(n); round(c(se = se, t_star = t,
  lower = m - t * se, upper = m + t * se), 3) }
rbind(heart = tci(6.2, 5.1, 25), mocks = tci(1.2, 4.5, 30))
counter <- c(88, 62, 115, 74, 96, 58, 132, 80)                       # synthetic, HK$
app     <- c(102, 71, 128, 85, 104, 70, 149, 88)
d <- app - counter; d
c(mean = mean(d), sd = sd(d), se = sd(d) / sqrt(8))
t.test(app, counter, paired = TRUE)$conf.int                      # right
t.test(app, counter)$conf.int                                     # wrong: ignores the pairing
cor(app, counter)
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
         se t_star  lower upper
heart 1.020  2.064  4.095 8.305
mocks 0.822  2.045 -0.480 2.880
[1] 14  9 13 11  8 12 17  8
     mean        sd        se 
11.500000  3.162278  1.118034 
[1]  8.85627 14.14373
attr(,"conf.level")
[1] 0.95
[1] -17.002  40.002
attr(,"conf.level")
[1] 0.95
[1] 0.9957804
```

## AI Companion Task: A Welch Interval With Every Step Visible

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft, in R, a Welch interval with every step shown — group summaries, SE, df, critical value and interval — so that each number can be checked against a hand calculation.

**Prompt.** "Write R code for a 95% Welch interval comparing mean scores in two groups. Show n, mean and SD for each group, then the SE of the difference, the Welch df, t* and the endpoints, and finish by checking the result against t.test()."

**Verify.**
- Is the Welch form used explicitly? In R, `t.test(x, y)` is Welch by default, while `var.equal = TRUE` gives the pooled interval. The draft should say which it uses.
- Is the direction of subtraction stated, and is it the same in the printout and in the interpretation?
- Is the design checked? If the two vectors are measurements on the same students, the right call is `paired = TRUE`, and an AI draft that silently runs Welch on paired data has made the design error of 7.9.3.
- Run the draft on the quiet-floor and social-floor scores. It should reproduce R 7.9-A: an interval of about 9.0 to 18.3.
:::

:::workbench{title="WebR workbench"}
Run R 7.9-C. Then shuffle the after-scores with `after_shuffled <- sample(after)`, which breaks the pairing, and run the paired interval again. Predict first whether it will widen. Finally, explain in one sentence why the shuffled paired analysis is no longer meaningful.
:::

## One-Minute Summary

- Two independent means: (x̄₁ − x̄₂) ± t\* √(s₁²/n₁ + s₂²/n₂), with Welch df. Read the interval against zero, and never report "not significant" as "no difference".
- Two independent proportions: (p̂₁ − p̂₂) ± z\* × SE, with the success–failure check in each group. Report in percentage points with the direction named.
- Paired data: analyse the differences with a one-sample t interval. Pairing removes person-to-person variation. Running Welch on paired data is a design error.

## Looking Ahead

Every interval so far started from data already collected. Topic 7.10 reverses the direction. It chooses the margin of error first and then works out how many observations are needed, and what that precision costs.


---

# Topic 7.10 Sample Size

**Study time: about 90 minutes**

*Week 7 · From Samples to Populations: Estimation · Topic 10 of 10*

**Companion slides for Topic 7.10 (Sample Size):** [slides (PDF)](slides/topics/W07/T7_10/main.pdf) · [self-study version with answers (PDF)](slides/topics/W07/T7_10/main-selfstudy.pdf)

**Lesson video:** [Watch on YouTube](https://youtu.be/btI0MM-8Hgo)

## Choose the Margin First, Then Buy the n

Every interval in this week started from data that had already been collected. Planning runs in the opposite direction. The CUHK Library wants to estimate student support for a change to opening hours to within ±3 percentage points, and it wants to know *before* the survey goes out how many responses that will take. This final topic turns the margin-of-error formula round to answer that question, and then asks what each extra point of precision costs.

### 7.10.1 Sample Size for a Mean and a Proportion

**Study time: about 40 minutes**

#### The Core Idea

Plan the sample size from the margin of error E that the decision actually needs. Collecting a round number of responses and discovering the precision afterwards gets this the wrong way round. The margin is a design choice, traded against cost, and two formulas turn that choice into a required number of completed responses.

For a proportion, start from E = z\*√(p(1 − p)/n) and solve for n. For a mean, start from E = z\*σ/√n.

:::equation
$$
n = \left(\frac{z^{*}}{E}\right)^{2} p(1-p) \quad \text{(proportion)}, \qquad
n = \left(\frac{z^{*}\sigma}{E}\right)^{2} \quad \text{(mean)}
$$
:::

Both formulas need a **planning value**, which is a guess made before the data exist. For a proportion, p(1 − p) is largest at p = 0.5, so p = 0.5 is the safe choice when nothing is known. For a mean, σ must be guessed from a pilot study, an earlier survey or a defensible range. Guessing σ too low leads to a sample that is too small and a margin wider than intended.

Two practical steps follow every calculation:

- **Round up** to the next whole person, never down. Rounding down delivers slightly less precision than promised.
- **Allow for non-response** by dividing by the expected response rate, which gives the number of invitations to send. Only completed responses determine the margin.

#### Building the Intuition

Sample-size planning is like buying paint before decorating a room. You estimate the area to cover (the planning value of σ or p), choose how thick a coat is needed (the margin E), and buy extra for spills (non-response). Buy too little and the job stops half-done. The picture breaks in one respect. If the room turns out larger than estimated, a second trip to the shop is easy, whereas topping up a survey after the fieldwork has closed is often impossible.

#### Worked Example: The Library Survey and Commute Times

1. **Proportion, p unknown.** For ±3 points at 95% confidence, take the worst case, p = 0.5. Then (1.96/0.03)² × 0.25 ≈ 1,067.1, so **1,068** completed responses are needed after rounding up. About a thousand respondents buy a margin of about ±3 points, which explains why that margin appears in so many published polls.
2. **Invitations.** If only 60% of invited students are expected to respond, invitations must number 1,068/0.6 = **1,780**. Planning for invitations rather than responses is the commonest way a survey falls short of its promised margin.
3. **Mean.** To estimate mean commuting time within ±2 minutes, with planning value σ ≈ 12 minutes: n = (1.96 × 12/2)² ≈ 138.3, rounded up to **139** commuters. This is far smaller than the proportion calculation, because σ is modest relative to the margin.
4. **Write the assumptions into the plan.** Record p, σ and the response rate, so that anyone can see what the sample size depends on.

#### Hong Kong Application: When a Good Planning Value Exists

Suppose a survey will estimate what share of Hong Kong's mid-year land population lives in the New Territories, and the official mid-2025 land-population figure of 54.6% (C&SD Table 110-02001) serves as the planning value. For ±3 points at 95%: n = 1.96² × 0.546 × 0.454/0.03² ≈ 1,058.1, which rounds up to 1,059. Planning with p = 0.5 instead would ask for 1,068, just nine extra interviews, since 54.6% is already near the worst case. These are planning calculations for teaching. They make no claim about how the Census and Statistics Department samples, and its population figures are compiled by methods far richer than one simple random sample.

Prior knowledge pays off far more when p is far from 0.5. A minibus operator wants to estimate the failure rate of a new tyre model to within 1 percentage point at 90% confidence (z\* = 1.645). Earlier tyre models failed at rates of 1.7%, 6.2% and 1.3%.

| Planning value p | n = (1.645/0.01)² × p(1 − p) | Rounded up |
|---|---|---|
| 0.017 | 452.1 | 453 |
| 0.062 | 1,573.4 | 1,574 |
| 0.013 | 347.1 | 348 |

Which planning value is right? Use the earlier model most similar to the new one, or the estimate based on the most data. Once the data arrive, recheck the success–failure condition. If the true rate turned out to be 0.5%, a sample of 453 tyres would contain only about two failures, and the Wilson interval of Topic 7.8.2 would be needed.

```r
# [R 7.10-A] Sample-size planning: round up, then allow for non-response
n_prop <- function(E, p = 0.5, level = 0.95) {
  z <- qnorm(1 - (1 - level) / 2); raw <- (z / E)^2 * p * (1 - p)
  c(raw = raw, n = ceiling(raw)) }
n_mean <- function(E, sigma, level = 0.95) {
  z <- qnorm(1 - (1 - level) / 2); raw <- (z * sigma / E)^2
  c(raw = raw, n = ceiling(raw)) }
n_prop(0.03)                                        # library survey
ceiling(n_prop(0.03)["n"] / 0.6)                    # invitations at 60% response
n_mean(2, sigma = 12)                               # commute times
n_prop(0.03, p = 4092.7 / 7497.8)                   # New Territories planning value
sapply(c(0.017, 0.062, 0.013), function(p) n_prop(0.01, p, level = 0.90))
n_prop(0.05); n_mean(5, sigma = 20); n_prop(0.04)   # practice items
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
     raw        n 
1067.072 1068.000 
   n 
1780 
     raw        n 
138.2925 139.0000 
     raw        n 
1058.098 1059.000 
        [,1]     [,2]     [,3]
raw 452.1234 1573.436 347.1483
n   453.0000 1574.000 348.0000
     raw        n 
384.1459 385.0000 
     raw        n 
61.46334 62.00000 
     raw        n 
600.2279 601.0000
```

:::extension{title="Extension — Small Populations and the Finite-Population Correction" prerequisite="7.2.3 Extension"}
When the population is small, a sample that is a large share of it gives more precision than the formula assumes. The planned n can then be reduced.

$$
n_{\text{adj}} = \frac{n}{1 + \dfrac{n - 1}{N}}
$$

For a ±3-point survey of a department with N = 800 students, the unadjusted n = 1,068 is larger than the department itself. The adjustment gives 1,068/(1 + 1,067/800) ≈ 457.6, so 458 completed responses. For a population of 7.5 million the adjustment changes nothing that matters.

When the goal is a test rather than an interval, sample size is planned from the effect worth detecting and the power required to detect it. Topic 8.3.2 develops that calculation.

**Extension practice.** A hall has N = 400 residents. What sample size gives ±5 points at 95%, before and after the adjustment?
*Answer:* Before: 385. After: 385/(1 + 384/400) ≈ 196.4, so 197.
:::

#### Practice

**Try 7.10.1-a.** With nothing known about p, a 95% margin of ±5 points is wanted. How many completed responses does that take, and what planning value guarantees the answer is safe?
*Hint:* Use p = 0.5.
*Answer:* (1.96/0.05)² × 0.25 ≈ 384.1, rounded up to 385. The value p = 0.5 is safe because it maximises p(1 − p).

**Try 7.10.1-b.** A mean is to be estimated to within 5 units at 95% confidence, and σ is thought to be about 20. Find the required n.
*Hint:* n = (z\*σ/E)².
*Answer:* (1.96 × 20/5)² ≈ 61.5, rounded up to 62.

**Try 7.10.1-c.** The Students' Union wants the margin of error for support of a proposed fee increase to be below 4 percentage points at 95% confidence. What is the minimum number of completed responses?
*Answer:* 1.96² × 0.25/0.04² ≈ 600.2, rounded up to 601.

**Check 7.10.1.** If p is unknown, the safest planning value is… (a) 0.1; (b) 0.9; (c) 0.5; (d) p̂ from a different study, always.
*Answer:* (c). It maximises p(1 − p).

**Explore 7.10.1.** In the planning widget, slide the margin from ±5 to ±1 points. How does n change?
*Answer:* It rises from 385 to 9,604, a 25-fold increase for a 5-fold improvement in the margin. That is the square law of 7.10.2.

**[Widget: planning calculator — choose E, the confidence level, p or σ, and the response rate.]**

#### Further Practice (Optional, Hong Kong Contexts)

The numbers in the answers are checked by R 7.10-P below.

**Further practice 7.10.1-a.** A district council survey must estimate a proportion to within ±2 points at 95% confidence, with nothing known in advance. How many completed responses?
*Answer:* (1.96/0.02)² × 0.25 = 2,401 (2,400.9 before rounding up).

**Further practice 7.10.1-b.** Last year's survey found about 20%. Using that as the planning value, how many responses for ±2 points at 95%?
*Answer:* (1.96/0.02)² × 0.20 × 0.80 ≈ 1,536.6, so 1,537. A planning value away from 0.5 saves about 860 interviews, provided it is trustworthy.

**Further practice 7.10.1-c.** At 90% confidence, how many responses give ±4 points with p unknown?
*Answer:* (1.645/0.04)² × 0.25 ≈ 422.7, so 423.

**Further practice 7.10.1-d.** A housing study wants mean monthly rent for subdivided units within ±HK$500 at 95%, with planning SD HK$3,500 (synthetic). Find n.
*Answer:* (1.96 × 3,500/500)² = (13.72)² ≈ 188.2, so 189 units.

**Further practice 7.10.1-e.** To estimate mean minibus waiting time within ±1.5 minutes at 99%, with planning SD 12 minutes, how many observations are needed?
*Answer:* (2.576 × 12/1.5)² ≈ 424.6, so 425.

**Further practice 7.10.1-f.** If only 45% of approached passengers in 7.10.1-e agree to take part, how many must be approached?
*Answer:* 425/0.45 ≈ 944.4, so 945. Always divide by the response rate and round up.

**Further practice 7.10.1-g.** Two districts will be compared with a difference-of-proportions interval of ±5 points at 95%, equal sample sizes and p unknown. How many per district?
*Answer:* Each group adds p(1 − p)/n to the variance, so n = (1.96/0.05)² × (0.25 + 0.25) ≈ 768.3, so 769 per district. Comparing two groups costs about twice the per-group sample of a single estimate.

```r
# [R 7.10-P] Further practice 7.10.1
z95 <- qnorm(0.975); z90 <- qnorm(0.95); z99 <- qnorm(0.995)
raw <- c(a = (z95 / 0.02)^2 * 0.25, b = (z95 / 0.02)^2 * 0.2 * 0.8, c = (z90 / 0.04)^2 * 0.25,
         d = (z95 * 3500 / 500)^2, e = (z99 * 12 / 1.5)^2, g = (z95 / 0.05)^2 * 0.5)
rbind(raw = round(raw, 2), n = ceiling(raw))
ceiling(ceiling(raw["e"]) / 0.45)                                   # 7.10.1-f invitations
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16 (finalised-draft run)
          a       b      c      d      e      g
raw 2400.91 1536.58 422.74 188.23 424.63 768.29
n   2401.00 1537.00 423.00 189.00 425.00 769.00
  e 
945 
```

### 7.10.2 The Cost of Halving the Margin

**Study time: about 25 minutes**

#### The Core Idea

The formulas of 7.10.1 say how many responses are needed. This last subtopic asks what precision costs. A manager complains that ±4 points is too loose and asks for ±2 "instead", as if the change were minor. It is not. Because E sits squared in the denominator of the planning formula, the required sample size is proportional to 1/E².

:::equation
$$
n \propto \frac{1}{E^{2}}, \qquad \frac{n_{\text{new}}}{n_{\text{old}}} = \left(\frac{E_{\text{old}}}{E_{\text{new}}}\right)^{2}
$$
:::

Halving the margin quadruples n. Cutting it to a third multiplies n by 9. Anyone who negotiates a survey budget needs this fact above all others.

#### Building the Intuition

Precision behaves like a telephoto lens that becomes four times as heavy each time its view is narrowed by half. One step of zoom is easy to carry; the next is a strain. Soon the equipment, not the scene, limits what can be photographed.

Costs usually scale with n, because each completed response has to be recruited, interviewed and processed. Fixed costs soften the ratio slightly but do not change the square law. Two habits follow. First, find out how much precision the decision requires before paying for extra. When support is around 70%, ±4 points is already enough to show it exceeds 50%, and spending four times as much to reach ±2 points would not alter the decision. Second, look for ways to reduce σ by design, such as pairing or better measurement, rather than buying n. Reducing σ shrinks the required sample in the same squared way.

#### Worked Example: HK$50 per Completed Response

1. **Baseline.** At HK$50 per completed response, a margin of ±4 points needs n = 601 and costs HK$30,050.
2. **Halve it.** ±2 points needs n = 2,401 and costs HK$120,050, an extra HK$90,000 for two points of precision that the manager's "just" did not mention.
3. **Halve it again.** ±1 point needs n = 9,604 and costs HK$480,200. Each step costs more than all the previous steps combined, which is why published polls so rarely go below ±2 points.
4. **Report the trade-off.** State the margin bought, the sample size and cost it required, and the decision the precision was meant to settle, so readers can judge whether the money was well spent.

```r
# [R 7.10-B] The square law in Hong Kong dollars
cost_per <- 50
E <- c(0.04, 0.02, 0.01)
n <- ceiling((qnorm(0.975) / E)^2 * 0.25)
data.frame(margin_points = 100 * E, n = n, cost_HKD = n * cost_per,
           extra_vs_previous = c(NA, diff(n * cost_per)))
c(times_n_6_to_2 = (6 / 2)^2, margin_n500 = 100 * qnorm(0.975) * sqrt(0.25 / 500))
```

```text
## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16
  margin_points    n cost_HKD extra_vs_previous
1             4  601    30050                NA
2             2 2401   120050             90000
3             1 9604   480200            360150
times_n_6_to_2    margin_n500 
      9.000000       4.382613
```

#### Hong Kong Application: Polls and Trials

Published polls in Hong Kong and elsewhere rarely report margins much below ±2 points, because the cost climbs steeply beyond that point while the decisions the poll supports seldom change. A margin much tighter than ±2 points is a cue to ask how many respondents there actually were. Experiments follow the same square law. Detecting an effect half as large needs about four times as many patients, so trials looking for small effects are big, slow and costly, and the smallest effect worth finding has to be settled before the first patient is enrolled. Week 8 turns that planning logic into the language of testing.

:::extension{title="Extension — Spending a Fixed Budget Well" prerequisite="Stratified sampling (Extension unit E1)"}
A cost-optimal design trades sampling variance against cost, choosing the design that minimises a combination of the two.

$$
\min_{\text{design}}\ \big[\, \mathrm{Var}(\hat\theta) + \lambda \times \text{cost} \,\big]
$$

Here λ expresses how much a unit of cost is worth in variance. In stratified sampling, **Neyman allocation** puts more of the sample where strata are larger and more variable, because that is where an extra response reduces the overall variance most. For a fixed budget, a well-stratified design can deliver a margin that a simple random sample could only match with a larger n.

**Extension practice.** Two strata are equal in size, but the SD in stratum 1 is twice that in stratum 2. Under Neyman allocation, what share of the sample goes to stratum 1?
*Answer:* Allocation is proportional to size × SD, so stratum 1 gets 2/(2 + 1) = two-thirds of the sample.
:::

#### Practice

**Try 7.10.2-a.** With 500 respondents the margin is about ±4.4 points. How many respondents would bring it down to ±2.2 points, and at HK$50 each, what would they cost?
*Hint:* Halving the margin multiplies n by 4.
*Answer:* 2,000 responses, costing HK$100,000 instead of HK$25,000.

**Check 7.10.2.** Reducing the margin from 6 points to 2 points multiplies n by… (a) 2; (b) 3; (c) 6; (d) 9.
*Answer:* (d). (6/2)² = 9.

**Explore 7.10.2.** How much does the last point of precision, from ±2 to ±1, cost at HK$50 per response?
*Answer:* HK$480,200 − HK$120,050 = HK$360,150, four times the cost of the step from ±4 to ±2.

## AI Companion Task: A Sample-Size Calculator

:::ai{title="Draft, then verify"}
**Goal.** Ask an AI assistant to draft a sample-size calculator in R, then check the rounding, the response-rate adjustment and the planning values by hand. A calculator that rounds down without saying so, or multiplies by the response rate instead of dividing, gives too small an n while appearing reliable.

**Prompt.** "Write two R functions, n_for_proportion(E, p = 0.5, conf = 0.95) and n_for_mean(E, sigma, conf = 0.95). Each should return the sample size rounded up to a whole number and accept an optional response_rate that increases n to allow for non-response. Show the output for a proportion with E = 0.03 and for a mean with E = 2 and sigma = 12."

**Verify.**
- Is `ceiling()` used, so that 600.2 becomes 601 rather than 600? `round()` would give 600 and slightly less precision than promised.
- Does the response rate *divide* n? With a 60% rate, 1,068 completed responses need 1,780 invitations, not 641.
- Do the printed values match R 7.10-A: 1,068 and 139?
- Is the planning value of σ stated in the output, so that a reader can see what the answer depends on?
:::

:::workbench{title="WebR workbench"}
Run R 7.10-A. Then double the planning σ for the commute survey from 12 to 24 minutes and predict the new n before running it. It should be about four times 139. Finally, set the response rate to 40% and recompute the invitations for the library survey.
:::

## One-Minute Summary

- Start from the margin the decision needs. For a proportion, n = (z\*/E)² p(1 − p), using p = 0.5 when nothing is known; for a mean, n = (z\*σ/E)².
- Always round up, divide by the response rate, and write the planning values into the plan. No sample size protects against bias.
- n is proportional to 1/E², so halving the margin quadruples the sample and the cost. Ask what precision the decision needs before buying more, and reduce σ by design where possible.

## Looking Ahead to Week 8

Estimation is now complete, from a single mean to the price of precision. Week 8 reuses the same machinery for a different question. Instead of asking where a parameter plausibly lies, it asks whether the data are compatible with one specific value. The standard error of this week becomes the denominator of a test statistic, and the interval–test link noted in 7.7.1 becomes a working tool.


---

# Week 7 Draft — Change Notes, Registers and Chapter Smoothing Notes

*For Muse's audit. None of this section is lesson text, and none of it is to appear on student-facing pages.*

## A. How to Read the Draft

| Convention | Meaning |
|---|---|
| `[R 7.x-Y]` | A labelled R code block, identical to the block of the same label in `W7_R_SCRIPTS.R`. Base R only, written for R 4.3.3. |
| `## Verbatim output, R 4.3.3, executed by Muse, 2026-12-16` | The console output Muse obtained by running the block above it in a fresh session (`Rscript --vanilla`, with `pdf(NULL)` only to suppress graphics devices). Pasted unedited from `W7_R_OUTPUTS_VERBATIM.txt`. |
| `[R 7.x-P]`, `[R 7.9-Q]` | New R blocks for the optional Further Practice sets, run by Muse on 16 December 2026 (finalised-draft run); verbatim output pasted under each. |
| Numbers written in full in the prose | Deterministic results. All of them were confirmed against Muse's R output on 16 December 2026 (Part C1), including every Further Practice answer (0 mismatches in the finalised-draft run). |
| `#### Further Practice (Optional, Hong Kong Contexts)` | Graded practice outside the core learning path, replacing the embedded textbook exercise sets (Part H). |
| `:::extension{…}` | An Extension box: visually distinct, skippable, with its prerequisite stated. Outside the core learning path. |
| `:::equation`, `:::callout`, `:::ai`, `:::workbench`, `[Widget: …]` | As before: an equation box, a callout, an AI companion task, a WebR workbench task, and a widget placeholder with its task. Widget placeholders are unchanged; Muse redraws the widgets in the fix pass. |

**Execution record for the eight new blocks.** Muse ran R 7.2-P, 7.4-P, 7.6-P, 7.7-P, 7.8-P, 7.9-P, 7.9-Q and 7.10-P in R 4.3.3, one fresh session each (`Rscript --vanilla`, `pdf(NULL)` prelude only): 8/8 exit 0, no errors, no warnings, and 0 mismatches against every number the answers state. The code Muse ran is identical to the code in this file (checked block by block after normalising whitespace).

## B. Word Counts and Study Time

**Basis, as decided by Kan on 16 December 2026.** Study time is now estimated on the **core learning path only**: the core prose and worked examples, read at **25 words per minute**. Excluded from the reading count: the full answers and hints of practice items, Extension boxes, the optional Further Practice sets, code and output blocks, and equation boxes. Allowances are added as before: 2 minutes per core practice item (Sort, Try, Check, Explore, Preview), 3 minutes per core R block, 10 minutes per topic for the AI companion and workbench tasks, and, for 7.1, a fixed 15 minutes for the ten pre-check items from the session plan. Subtopics are rounded to the nearest 5 minutes, and topic totals are rounded after summing the unrounded subtopics and framing. **The result is an estimate, not a measurement.** Nothing was trimmed to produce it.

| Topic | Core teaching prose (guideline ~2,500) | Core-path words (reading count) | Extension words | Further Practice words (optional) | All words | Study time (min) | Subtopic study times (min) |
|---|---|---|---|---|---|---|---|
| 7.1 | 1,136 | 1,048 | 204 | 0 | 2,378 | 75 | 7.1.1: 60 |
| 7.2 | 2,356 | 2,269 | 251 | 535 | 4,231 | 140 | 7.2.1: 50; 7.2.2: 40; 7.2.3: 30 |
| 7.3 | 2,430 | 2,320 | 1,041 | 0 | 4,682 | 150 | 7.3.1: 40; 7.3.2: 35; 7.3.3: 25; 7.3.4: 35 |
| 7.4 | 1,452 | 1,389 | 491 | 211 | 2,971 | 95 | 7.4.1: 30; 7.4.2: 25; 7.4.3: 25 |
| 7.5 | 1,808 | 1,741 | 662 | 183 | 3,398 | 110 | 7.5.1: 30; 7.5.2: 35; 7.5.3: 25; 7.5.4: 5 |
| 7.6 | 1,887 | 1,800 | 481 | 1,019 | 4,326 | 115 | 7.6.1: 40; 7.6.2: 25; 7.6.3: 35 |
| 7.7 | 1,896 | 1,834 | 399 | 684 | 3,677 | 115 | 7.7.1: 35; 7.7.2: 30; 7.7.3: 30 |
| 7.8 | 1,648 | 1,581 | 371 | 715 | 3,265 | 95 | 7.8.1: 40; 7.8.2: 35 |
| 7.9 | 2,433 | 2,347 | 416 | 1,129 | 4,875 | 135 | 7.9.1: 40; 7.9.2: 40; 7.9.3: 40 |
| 7.10 | 1,452 | 1,394 | 296 | 303 | 2,726 | 90 | 7.10.1: 40; 7.10.2: 25 |

"Core teaching prose" is the draft's original measure: prose, headings, tables and callouts, excluding code, output, equation boxes, Extension boxes, practice items and answers, AI and workbench tasks, and Further Practice. "Core-path words" is the stricter reading count behind the study-time headers; it also excludes headings and the stems of practice items.

**Total estimated study time for Week 7: 1,120 minutes (about 18.7 hours)**. That compares with 1,445 minutes on the old all-words basis, and with 1,135 minutes in the first finalised draft, before the 7.3 moves below. The optional Further Practice sets add about 325 minutes for a student who does all 68 items. That time is reported here and does not appear in any header.

**Length against the ~2,500-word guideline for core teaching prose.** This follows Kan's clarification of 16 December 2026: nothing is trimmed, the guideline holds for core teaching prose, and genuinely extra material moves into labelled, skippable Extension boxes.
- **7.3 was the only topic over the guideline**, at 2,774 words of core teaching prose (2,776 in the first draft). Three passages moved into new Extension boxes; none was cut. **7.3 is now 2,430**, which reconciles exactly: 2,774 − 364 (the three passages, by the draft's counter) − 9 (the heading "Hong Kong Application: Is the Mean the Right Summary?", which became the third box's title) + 29 (the bridge sentence) = 2,430. By whitespace split the passages are 366 words. The moves are logged in Part E, "Moved to Extension boxes".
- **Every other topic was already within the guideline** and is unchanged. The largest are 7.9 (2,433) and 7.2 (2,356).
- **Practice answers do not count towards the guideline** (Kan's ruling). Topics 7.2, 7.3, 7.6, 7.7 and 7.9 exceed 2,500 words only once practice answers are included. That is recorded for transparency and needs no action.
- **7.1** is estimated at 75 minutes on the core-path basis, down from 90.

## C. Numbers Register

### C1. Deterministic Numbers Used in the Prose (R-Confirmed by Muse, 2026-12-16: All PASS)

Every number below was recomputed in R 4.3.3 by Muse and matches at the stated rounding (`W7_R_AUDIT.md` §2). No prose number was contradicted.

| Where | Number(s) | Source of the computation |
|---|---|---|
| 7.1 | 36; ⁵C₂ = 10; E[2X + 3] = 13; e^(−0.5) ≈ 0.607; SD of misses ≈ 2.2; P(exactly 5 misses) ≈ 18% | R 7.1-A, R 7.6-B |
| 7.1 Ext | SD(score) ≈ 1.22; P(X ≤ 5) ≈ 0.32; P(8) ≈ 0.10; 0.153 → 0.077 | R 7.1-C |
| 7.2 | SE 0.30 (n = 16), 0.24 (n = 25), 0.0247 (p̂ = 0.58, n = 400), 1.06 mmHg, 0.095%; NT p = 0.5459, SE 0.0249 | R 7.2-B, R 7.2-C |
| 7.2.3 | 0.240 / 0.120 / 0.060 / 0.024; 29% (1 − 1/√2); ±4.9 → ±2.45 points; FPC factors 0.99993, 0.990, 0.50 | R 7.2-D |
| 7.3.1 | 0.287; SE 12.65; P(Z > 1.58) ≈ 0.057; exact gamma 0.065; np ≈ 218, n(1 − p) ≈ 182; skew of x̄ 2/√40 ≈ 0.32 | R 7.3-A, R 7.3-B |
| 7.3.2 | SD 0.137 (p = 0.25, n = 10); γ₁ (lognormal, σ = 1.2) ≈ 11.2; 25γ₁² ≈ 3,100; n ≥ 500 | R 7.3-D; Python only for γ₁ |
| 7.3.3 | Clinic file: 230 rows, 31 blank, n = 199, mean 12.27, median 10.7, skewness 2.45 | R 7.3-E |
| 7.3.4 | Target 0.402; random-sample margin ±2.8 points; MSE Extension values | R 7.3-F |
| 7.4 | t\* 2.571, 2.262, 2.131, 2.045, 1.984; 1.31×; tail areas 0.0250, 0.0573, 0.0955, 0.9553; χ² tails 0.1001, 0.1165, 0.4038, 0.1109, 0.0404, 0.0266; approximation 2.22; χ²₆ critical value 12.59 | R 7.4-C, R 7.4-D |
| 7.5 | 4/5; 1.152 (= 0.8 × 1.44); √(π/2) = 1.253; MSE 4 / 2, RMSE 2.0 / 1.41; 1.69 / 1.3; E[s] at n = 2 ≈ 0.96 | R 7.5-B, R 7.5-C, R 7.5-E |
| 7.6 | Clinic CI 11.25 to 13.28; widths 1.28 / 0.60 / 0.80; 2.576/1.96 ≈ 1.31; NT teaching poll intervals at 90/95/99%; theoretical z coverage 90.9%; Monte Carlo SE 2.2 / 0.22 / 0.5 points; n ≈ 89 (z version) | R 7.6-A, R 7.6-B, R 7.6-C |
| 7.7 | Sleep: SE 0.30, t\* 2.131, margin 0.639, CI 5.96 to 7.24, 8.7% wider than z; quiet floor 75.67, 4.08, CI 71.4 to 80.0; samples A, B and C; pilot −2.23 to 46.98 and 9.80 to 14.20; design effect 1.95 → ×1.40 | R 7.7-A, R 7.7-B, R 7.7-C |
| 7.8 | Library Wald (0.668, 0.732), Wilson (0.667, 0.731); 2/20 Wald (−0.031, 0.231), Wilson (0.028, 0.301); plus four (0.018, 0.316); 0/30 Wilson (0, 0.114); 0/50 upper 0.071; 9/10 Wilson (0.596, 0.982), Wald (0.714, 1.086); exact coverage 87.6% and 95.7%; 0.95³⁰ ≈ 0.21; Clopper–Pearson 0/50 upper 0.0711 | R 7.8-A, R 7.8-B |
| 7.9 | Tutorials SE 3.34, df 42.4, t\* 2.018, CI −0.74 to 12.74; sheep SE 1.95, CI 3.33 to 12.33 (df 8) and 3.58 to 12.08 (Welch df 12.2); floors diff 13.67, SE 2.04, df 9.0, CI 9.0 to 18.3; Science–Arts 0.113, SE 0.0536, CI 0.008 to 0.218; synthetic vaccination 9.0 points, SE 0.0316, CI 2.8 to 15.2; clicks −0.2 to 1.4 points; CPR (−0.027, 0.287); fish oil (−0.0070, −0.0015); workshop d̄ 3.1, s_d 2.99, SE 0.668, CI 1.70 to 4.50, Welch SE 2.67, CI −2.31 to 8.51; bookshop HK$5.6 to HK$50.4 | R 7.9-A, R 7.9-B, R 7.9-C |
| 7.10 | 1,068; 1,780; 139; 1,059; 453 / 1,574 / 348; 385; 62; 601; HK$30,050 / 120,050 / 480,200; ±4.4 at n = 500; FPC 458 and 197 | R 7.10-A, R 7.10-B |

### C2. Placeholder Fills (41 Occurrences, 40 Values, from `W7_R_OUTPUTS_VERBATIM.txt`)

| Placeholder | Exact R output | Written in the prose as |
|---|---|---|
| R 7.1-B and R 7.6-A: number of misses (same seed, 7106) | 6 | 6 |
| R 7.2-A: mean / SD of the 2,000 means | 6.9968308 / 0.2404241 | 7.00 / 0.240 |
| R 7.2-A: first and second n = 5 means; SD for n = 5 | 6.89, 7.24; 0.5376434 | 6.89, 7.24; 0.538 |
| R 7.2-B: first four p̂; mean; SD | 0.5925 0.5075 0.5525 0.5625; 0.54569375; 0.02506606 | as printed; 0.5457; 0.0251 |
| R 7.3-A: simulated P(x̄ > 100) | 0.06475 | 0.0648 |
| R 7.3-B: normal-approximation probability | 0.9554059 | 0.955 |
| R 7.3-C: skewness of means (normal, gamma, lognormal) | −0.05, 0.19, 1.97 | as printed |
| R 7.3-E: coverage at n = 5, 10, 30, 100, 199 | 0.91550, 0.91875, 0.92600, 0.94300, 0.93725 | 0.916, 0.919, 0.926, 0.943, 0.937 |
| R 7.3-E: smallest tabulated n with coverage ≥ 0.94 | 100 | n = 100, with a sentence on the non-monotone dip (note N1 below) |
| R 7.3-F: online n, estimate, interval | 49,779; 0.3992; 0.3949 to 0.4035 | as printed |
| R 7.3-F: random-sample estimate, interval | 0.2920; 0.2638 to 0.3202 | as printed |
| R 7.4-B: first df with tail below 0.055 | 56 | 56 |
| R 7.4-C: first df with t\* within 0.05 of 1.96 | 49 | 49 |
| R 7.5-A: mean, median, trimmed mean | 7.016, 7.100, 7.047619 | 7.02, 7.10, 7.05 |
| R 7.5-B: mean of s²; of divisor-n variance | 1.441974; 1.153579 | 1.442; 1.154 |
| R 7.5-D: SDs of means and medians (normal; t₂) | 0.2029901, 0.2546002; 0.6592337, 0.2904116 | 0.203, 0.255; 0.659, 0.290 |
| R 7.6-B: t and z coverage | 0.9495; 0.9115 | 0.950; 0.912 (theory 90.9% kept beside it) |
| R 7.6-C: smallest n with 95% width ≤ 0.5 h (two places) | 91 | 91 |
| R 7.7-C: lognormal coverage at n = 10 (two places) | 0.792 | 0.792; shortfall 15.8 points |
| R 7.9-C: before–after correlation | 0.9518217 | 0.95 |
| ⟦VERIFY⟧ × 2 (7.2.1, 7.8.1) | — | Removed; replaced by the citation "C&SD Table 110-02001, land population, mid-2025" (Part E) |

**Notes on the fills.**
- **N1 (7.3-E).** Coverage is 0.943 at n = 100 and 0.937 at n = 199. Each figure has a Monte Carlo SE of about √(0.94 × 0.06/4,000) ≈ 0.004, so the dip is noise. The table and the "first reaches 94% at n = 100" answer follow the run literally, and the prose now says why the later figure is lower. The table itself is unchanged.
- **Explore 7.5.1 answer, corrected to the run.** The draft said the mean is "usually the odd one out". In R 7.5-A the median (7.10) is the furthest from the other two (7.02, 7.05). The answer now reports the run and keeps the general point about outlying nights.

## D. Dataset Register

| Dataset | Status | Where used | Notes |
|---|---|---|---|
| `sleep16` (16 values, hours) | **Synthetic, constructed** (not drawn by an RNG) to give x̄ = 6.6 and s = 1.2 exactly at 0.1-hour resolution | 7.2.2, 7.7.1 | Values: 4.1, 5.0, 5.6, 5.9, 5.9, 6.1, 6.2, 6.4, 6.7, 6.8, 7.4, 7.4, 7.5, 7.6, 8.5, 8.5. Python gives mean 6.6000 and SD 1.2000. Because it is hard-coded, R and Python give identical results. |
| Sleep population N(7.0, 1.2²) | **Synthetic, fixed seeds** | 7.1-B, 7.2-A, 7.5, 7.6-A/B | Draws come directly from the normal model, so μ = 7.0 exactly. This replaces the source's 20,000-student finite population (μ 6.99, σ 1.206), as Kan approved. Seeds 7106, 7201, 7501–7505, 7602. 7.1-B and 7.6-A share seed 7106, so the preview and the lesson show the same picture. |
| `clinic_waits.csv` (230 rows: `visit_id`, `wait_min`) | **Existing course teaching file** (Week 4, lab 4.8), recovered byte for byte from the frozen build's embedded lab data | 7.3.3, 7.6.1, 7.7.1, 7.7.3 | Delivered with this draft, because Muse's workspace lacks it. SHA-256 `7c0eefb6e072aeb7b50691f1945cffc0e010822a3a530052b4af5443f2b938c8`. The CSV writer used here formats values with one decimal place, as they appear in the build. Rows 1–2 are 15.0 and 12.5. My recomputation: 31 blanks, n = 199, mean 12.268, SD 7.263, CI 11.253 to 13.283, median 10.7, maximum 55.6, skewness 2.449. |
| Three samples of 12 (clinics A, B, C) | **Synthetic, constructed** | 7.7.2 | These replace unseen source samples. The outlier at 110 is kept from the source. |
| Pilot n = 8 (includes a 95-minute wait) | **Synthetic, constructed** | 7.7.3 | This replaces the source pilot, which could not have come from the clinic file (its maximum is 55.6). |
| Quiet and social hostel floors (6 + 6) | **Synthetic**, from the source unchanged | 7.7.1, 7.9.1 | Values and results are unchanged from the source. |
| Workshop before and after (20 pairs) | **Synthetic, constructed** to match the source worked example (d̄ = 3.1, s_d ≈ 3.0, Welch SE ≈ 2.67) | 7.9.3 | s_d is 2.99, not exactly 3.0: with integer marks, s_d = 3.0 exactly is impossible when d̄ = 3.1. The paired CI 1.70 to 4.50 and the Welch CI −2.31 to 8.51 reproduce the source to two decimals. |
| Sha Tin and Sham Shui Po vaccination (316/400, 252/360) | **Synthetic counts** (Decision A) | 7.9.2 | Named districts; the lesson labels the counts as synthetic twice. |
| Library hours 560/800; campus poll 0.58 of 400; Science–Arts; bookshop prices; canteen receipts | **Synthetic scenarios** | 7.2, 7.8, 7.9, 7.7 | Each is labelled in the text where it appears. |
| New Territories share 4,092.7/7,497.8 | **Hong Kong official figure, verified** (Muse, 2026-12-16): C&SD Table 110-02001, land population, mid-2025 | 7.2, 7.3, 7.6, 7.8, 7.10 | NT 4,092.7 thousand of a 7,497.8 thousand land population = 54.6%; the Hong Kong Yearbook 2025 gives NT 4.09 million, 54.6%. This is the **land population**, not the revised total population (7,498,900 at mid-2025). Cited by table number in 7.2.1, 7.2.3 (Extension), 7.8.1 and 7.10.1. |
| Further Practice scenarios (68 items, 7.2–7.10) | **Synthetic**, written for this pass | Further Practice sets | Every scenario is synthetic and labelled in the set's lead line. No official Hong Kong figure is used in them. |
| Sheep ESC trial; CPR blood thinners; fish oil | **Published randomised trials, kept as labelled classic studies** (Decision B) | 7.9.1, 7.9.2 | No citation lines on the page; credit them on the acknowledgements page (Decision C). |

## E. Deletions, Replacements and Attribution Log

**Verification of sources.**
- **New Territories figures — verified by Muse, 16 December 2026.** C&SD Table 110-02001 (land population, mid-2025): New Territories 4,092.7 thousand of a total of 7,497.8 thousand, 54.6%. The Hong Kong Yearbook 2025 confirms NT 4.09 million, 54.6%. All ⟦VERIFY⟧ marks are removed, and the text cites "C&SD Table 110-02001, land population, mid-2025" wherever the figures appear. **Caution for every later use:** this is the *land* population. The revised *total* population at mid-2025 is 7,498,900, a different series, and the two must not be mixed in one calculation.
- The 7.3.4 source cited a 2018 paper for the data-defect decomposition. Under the "no citation-only material" rule, the idea is kept in the Extension without naming the paper or its author. If Kan wants it credited, it belongs on the acknowledgements page once verified.

**Moved to Extension boxes (Kan's length clarification, 16 December 2026).** Every passage below moved word for word, with no content cut. Each new box has a prerequisite line and can be skipped, like every Extension box.

| From (core) | Words | To | Why this material |
|---|---|---|---|
| 7.3.1 Building the Intuition, third paragraph (laboratory averages; an insurer's pooled claims) | 78 | New box: "Extension — Two Everyday Consequences: Laboratory Averages and Insurance Pools" (prerequisite: 7.3.1 Core Idea), in the same place | Applications of an intuition the core has already built (the choir and the spending examples). |
| 7.3.2 Building the Intuition, second paragraph (heights, hospital costs, a 1% complication) | 121 (123 by whitespace split) | New box: "Extension — Three Contrasting Cases: Heights, Hospital Costs and Rare Complications" (prerequisite: 7.3.2 Core Idea), in the same place | It illustrates the four Core Idea bullets, which remain core. Sort 7.3.2 can still be answered from those bullets alone. |
| 7.3.3 "Hong Kong Application: Is the Mean the Right Summary?" (both paragraphs; the heading becomes the box title) | 165 | New box: "Extension — Hong Kong Application: Is the Mean the Right Summary?" (prerequisite: 7.3.3 worked example), placed before the existing bootstrap Extension | This is a second question (which summary to use) beside the topic's question (coverage). Its 9-word heading moved with it as the box title. A 29-word bridge sentence stays in the core and points to it. |

**Effects of the moves.**
- **Core teaching prose for 7.3:** 2,774 → 2,430. Recounted passage by passage on 16 December 2026 with the draft's counter (the same counter that produced 2,774 and 2,430): 78 + 121 + 165 = 364 words moved, plus the 9-word heading that became the third box's title, minus the 29-word bridge added. 2,774 − 364 − 9 + 29 = 2,430. By whitespace split the passages are 78 + 123 + 165 = 366 words and the bridge is 29.
- **Study time:** 7.3 falls from 165 to 150 minutes, 7.3.2 from 40 to 35, and 7.3.3 from 30 to 25. 7.3.1 stays at 40 after rounding. The Week 7 total falls from 1,135 to 1,120 minutes.
- **Untouched:** no R block, widget, practice item or answer moved.
- **Optional readings:** not used. Each moved passage sits beside the core text it illustrates, so an Extension box fits better than a separate reading.

**Replaced or deleted (Decisions B, C and E).**

| Source item | Action | Replacement in the draft |
|---|---|---|
| Solar-energy poll (US; 88%, 0.887), 25 simulated solar intervals, 90% solar interval, wind-turbine 99% exercise | Deleted | New Territories teaching polls (7.2.1), the CLT check (7.3.1), one poll at three levels (7.6.3) |
| IQ simulations (n = 5, N = 1, 2, 10; ramp population; 50 intervals) | Replaced | Sleep population N(7, 1.2²) at n = 5 and 25 (7.2.1); three populations (7.3.2); 100 intervals (7.6.1) |
| Port Pirie and Whyalla IQ example | Replaced | One random sample of 25 sleepers (7.5.1) |
| "Cromulence" shoes, and the two-IQ-score SD of 8.4 | Replaced | Sleep thought experiment with 7.0, then 6.5 and 7.5 (7.5.2); average s at n = 2 (7.5 Extension) |
| Ebola quarantine poll (New York) | Deleted | Its lesson, that intervals have dates, is kept in 7.6.1 |
| Payday-lending interval (826, 70%) | Replaced | CUHK library-hours survey, 560/800 (7.8.1) |
| Risso's dolphins mercury | Deleted | The clinic, sleep and quiet-floor intervals carry 7.7.1 |
| UCLA Bookstore against Amazon (68 books) | Replaced | Synthetic campus bookshop against online, 30 books (7.9.3) |
| Stadium-fee survey ($200, 601) | Replaced | Students' Union fee survey (Try 7.10.1-c, 601) |
| Tyre failure rates | Kept, recontextualised | Minibus operator; numbers unchanged |
| AFL descriptives in the 7.6 R panel | Removed | Clinic `t.test` (R 7.6-A) |
| Café receipts (HK$86 ± HK$9) | Kept, recontextualised | CUHK canteen; numbers unchanged |
| "Python route (Think Stats)" panels (penguins, NSFG, Pareto) | **Kept as an optional Extension panel** (Kan's decision, 16 December 2026) | Three clearly labelled Extension boxes, "Python Route (Optional Cross-Check)", in 7.2.1, 7.3.2 (Pareto: when the bell never forms) and 7.6.2. Each is a Python cross-check only: it never supplies a lesson number and never replaces an R block. The code is new FlippedStat code run on this week's synthetic models, and its output is from my own Python 3 run. **Not reproduced:** the Think Stats datasets (penguins, NSFG) and the book's code. Their panel texts and placements are not in my evidence, and the book's CC BY-NC-SA licence needs Kan's check against the site's CC BY-SA 4.0 adaptation licence before any of its code is quoted. If Muse sends the original panel texts, I will move or extend the panels to match. |
| Embedded textbook exercise sets (OpenIntro and other codes; list in Part H) | **Replaced in this pass** | 68 new Hong Kong-context items in graded Further Practice sets, one per listed code (Part H). |

**Numbers changed, with the recomputation.**
1. **7.7.3 clinic skewness.** "~1" becomes 2.45, recomputed from the 199 values (moment skewness g₁). **Logged as corrected**: R gives 2.449066 (`W7_R_AUDIT.md`), so the source's "~1" was wrong.
2. **7.7.3 pilot (logged as corrected; R-confirmed).** The n = 8 pilot is a new synthetic dataset. The source's "8 to 33 / 9 to 16" pilot is replaced by a constructed synthetic pilot. Its intervals are now −2.23 to 46.98 with the 95-minute wait and 9.80 to 14.20 without it.
3. **7.9.2 Science–Arts (logged as corrected; R-confirmed: 0.1133, CI 0.0082 to 0.2185).** 47% of 150 is 70.5, which is not a possible count, so the Arts count is set to 70/150 = 46.7%. The difference becomes 11.3 points (was 11), the CI 0.8 to 21.8 points (was 0.5 to 21.5) and the relative increase 24% (was 23%).
4. **7.9.1 sheep, conservative df (logged as corrected; R-confirmed).** The interval now uses exact t\*₈ rather than a rounded table value. Using exact t\*₈ = 2.306 and the unrounded SE, the interval is 3.33 to 12.33 (the source rounded to 3.32 to 12.34). The Welch-df interval, 3.58 to 12.08, is added.
5. **7.9.3 (logged as corrected; R-confirmed).** The 7.9.3 worked example and its widget now share one workshop dataset. The widget's separate paired result (3.17, SE 0.69, CI 1.72 to 4.62) is gone. One constructed dataset now carries both the worked example and the widget.
6. **7.3 equation box.** "SEM = σ/N" is corrected to σ/√n.
7. **7.3.1 notation.** "N(80, 12.65)" becomes N(80, 12.65²), to match the register N(μ, σ²).
8. **Simulation results.** Values from the source's simulations (7.2.1, 7.3.1, 7.3.2, 7.3.3, 7.3.4, 7.5.1–7.5.3, 7.6.1, 7.6.2, 7.7.3) are **not** carried over, because the code that produced them is not shown. They are placeholders until R runs the shown code.
9. **Garbled HK$ amounts (Decision E).** The amounts were recovered from the build's embedded lesson data, not from the rendered text: HK$80 (7.3.1), HK$1,000 (7.4.2), HK$86 ± HK$9 (7.7.1), and HK$50, HK$30,050, HK$120,050 and HK$480,200 (7.10.2). All were rechecked by arithmetic.

## F. Per-Topic Change Notes (Body Content Only)

**7.1 Block C Pre-Check.**
- The introduction now describes the real item mix: 8 drawn items from the Week 5–6 pool (63 items across 16 topics, as the quiz reports) plus 2 fixed refusal items.
- New in the body: the family-to-use table and the revision table.
- The ten seed-150 items appear with full answers.
- The "100 intervals" picture and Try 7.1-a are kept as a labelled preview.
- R 7.1-A, 7.1-B and 7.1-C, a workbench task, and an AI task.
- Extension: the binomial model of a draw's score.

**7.2 Sampling Distributions.**
- Sleep simulation (n = 25 and 5) and New Territories teaching polls (10,000 × n = 400).
- An SD-versus-SE callout.
- The derivation of SE(p̂), pointing to 6.1.3 and 6.2.1.
- `sleep16` introduced.
- Square-root table, population-size argument, and the FPC Extension.
- All Sort, Try, Check and Explore items kept, plus the Navarro "halve the SE" exercise rewritten as Try 7.2.2-b.

**7.3 Central Limit Theorem.**
- Corrected equation box.
- Spending example with normal, simulated and exact answers.
- Proportion CLT with the New Territories check.
- Three populations at n = 30.
- Lumpy p̂ at n = 10, and the plug-in principle.
- Clinic coverage study (n = 5 to 199).
- Self-selection simulation.
- Extensions: the precise statement, skewness decay, the bootstrap idea, and MSE → bias².
- Try 7.3.1-b rewrites the "mean or proportion?" exercise.

**7.4 t, Chi-Square and F Distributions.**
- Why σ → s needs t.
- Families table and degrees-of-freedom cases.
- R and Excel critical-value table; software now in the core (Decision D).
- Tail areas.
- Extensions: constructions, the χ² variance result, tables, χ² tails and the approximation.

**7.5 Point Estimation.**
- Estimator, estimate and notation.
- Three recipes on one sample.
- Bias with the divisor-n simulation and the two-value thought experiment.
- Estimator bias against sampling bias.
- Efficiency simulation.
- 7.5.4 has a short core signpost; the full MSE treatment, its practice items and the n + 1 divisor simulation are in an Extension (Decision D).

**7.6 Confidence Intervals and Coverage.**
- The three wrong readings refused before the formula.
- Derivation by rearrangement.
- 100 intervals, using the same seed as 7.1.
- The clinic's interval as the Hong Kong reading.
- The credible-interval Extension.
- Coverage of t and z at n = 8, with the Monte Carlo SE Extension.
- Width levers, the poll at three levels, and the n-for-width Extension.

**7.7 Interval for a Mean.**
- Reminder of the three wrong readings.
- Six-step t interval on `sleep16`, with SD and SE separated.
- `CONFIDENCE.T` note.
- Clinic `t.test`, canteen, laboratory and quiet-floor examples.
- Working-backwards Try.
- Conditions, with three constructed samples.
- Design-effect Extension.
- Robustness simulation and the pilot.
- Edgeworth Extension.

**7.8 Interval for a Proportion.**
- Reminder of the three wrong readings.
- Wald formula, the counts callout, and a large-sample case where Wald works.
- New Territories as a known population.
- The dependence caution for weather and birth series.
- 2/20 and 0/30.
- Extension: other repairs and Clopper–Pearson.
- Wilson, plus four, the rule of three and exact coverage.
- Penalty taker in the Hong Kong Premier League.
- Wilson formula Extension.

**7.9 Intervals for Differences.**
- Reminder of the three wrong readings.
- Welch on the tutorials.
- Sheep, as a classic study.
- Quiet against social floor.
- Welch–Satterthwaite Extension.
- Science–Arts.
- Synthetic two-district vaccination (Decision A).
- Clicks, CPR and fish oil.
- Extension: Newcombe and the pooled SE.
- Paired workshop: right and wrong analyses.
- Bookshop prices.
- Variance-of-a-difference Extension.

**7.10 Sample Size.**
- Planning formulas, rounding up and response rate.
- Library and commute examples.
- New Territories planning value.
- Minibus tyres.
- FPC and power-pointer Extension.
- Square law, with the HK$50 table.
- Neyman-allocation Extension.
- 7.10.1 is core (Decision D).

## G. Open Decisions for Muse and Kan

1. **Widget dataset.** The 100-value `sleep_clean` array (mean 7.61, SD 1.147) is untouched. The text never quotes its numbers. Relabelling it or regenerating it is your and Kan's decision.
2. **Placement of widget tasks.** Several widgets are named after the source's figure keys. If the v12 build renames any of them, the `[Widget: …]` markers need updating.
3. **Python and Excel counterparts.** Excel formulas are given where they are standard, and R throughout. Python now appears only in the three optional "Python Route" Extension panels (Part E). Tell me if Kan wants panels in further topics, or the original Think Stats panels restored once their texts and licence are checked.
4. **Slide crosswalk.** I have not seen the v12 slides. Before the slides are regenerated, these points must be aligned:
   - SE = σ/√n (not σ/N);
   - solar removed;
   - `sleep16` and the N(7, 1.2²) population;
   - Science–Arts 70/150;
   - clinic skewness 2.45;
   - the New Territories citation (C&SD Table 110-02001, land population, mid-2025);
   - the new study-time headers (core learning path, 25 words per minute);
   - the three new 7.3 Extension boxes (Part E);
   - the new pilot;
   - the sheep intervals;
   - one workshop dataset;
   - Wilson as the reported proportion interval;
   - notation N(μ, σ²) throughout.
   The website points to the slides for derivations in 7.2.2, 7.5.2 and 7.6.1.

## G2. Decisions Applied in This Pass (Kan and Muse, 16 December 2026)

| Item | Decision | Applied as |
|---|---|---|
| Study-time basis | Core learning path at 25 words per minute; state the basis | Every header regenerated; basis stated in Part B |
| Length (clarified by Kan) | Do not trim; keep the ~2,500 guideline for core teaching prose; move genuinely extra material into labelled Extension boxes or optional readings, and record the moves | 7.3 brought from 2,774 to 2,430 by moving three passages into new Extension boxes (Part E); all other topics already within the guideline |
| New Territories share | Verified; remove ⟦VERIFY⟧; cite the C&SD table | Done in 7.2.1, 7.2.3, 7.8.1 and 7.10.1; land-population caution in Part E |
| ~70 textbook exercises | Rewrite into Hong Kong contexts now | 68 items in Further Practice sets (Part H) |
| Think Stats Python panel | Keep as an optional, labelled Extension panel; Python cross-check only | Three panels (Part E) |
| Recomputed numbers | Log as corrected | Part E, items 1–5 |

## H. Embedded Exercise Sets — Replaced by Hong Kong Further Practice

**Already rewritten before this pass** (unchanged): LX:8:0 (Try 7.2.2-b), LX:8:2 (Try 7.5.2-b), OX:xe-5-1 (Try 7.3.1-b), OX:xe-7-5 (Try 7.7.1-b), OX:xe-6-1 (Try 7.8.1-b), OX:xe-7-49 (Try 7.9.3-b), the "wider or narrower" check (Try 7.6.3-b), the "one interval misses" check (Try 7.6.1-b) and the "always buy online?" check (7.9.3 application).

**Rewritten in this pass: 68 items, one per listed code.** One limitation must be stated plainly. The original exercise texts are still not in my evidence: the build stores them as embed codes, and I could not extract the exercise store in this dialogue. Each new item is therefore written from scratch to the learning target of its slot (its subtopic, its place in the graded list, and what the code family usually asks), not paraphrased from the original wording. That also keeps all US-context and jamovi-book content out (Decision C). If Muse wants item-for-item fidelity, sending the exercise-store extract will let me check each slot and adjust it.

| Subtopic | Codes (in list order) | New items | R block |
|---|---|---|---|
| 7.2.1 | OX:xe-5-3, xe-5-5, xe-5-6, xe-5-34; LQ:8:1 | 7.2.1-a to e (MTR app share; beach water samples; sleep n = 25/100; long commutes; multiple choice) | R 7.2-P |
| 7.4.2 | OQ:7:1; OX:xe-7-2, xe-7-51 | 7.4.2-a to c (df and t\*; four critical values; recovering n from t\*) | R 7.4-P |
| 7.5.2 | LQ:8:2, LQ:8:0 | 7.5.2-a, b (divisor n at n = 10; true/false on bias) | arithmetic shown in full |
| 7.6.1 | OQ:5:1; LQ:8:4; OX:xe-5-7, xe-5-9, xe-5-13, xe-5-14, xe-5-11, xe-5-33; LX:8:1 | 7.6.1-a to i (library poll readings; long-term conditions; online bullying; account sign-ups; anxiety screening at 99%; A&E waits; thirty classmates; multiple choice; screen-time t interval) | R 7.6-P |
| 7.6.3 | OX:xe-5-8, xe-5-28, xe-5-12 | 7.6.3-a to c (90/95/99% library poll; n × 4; which interval is wider) | R 7.6-P |
| 7.7.1 | OX:xe-7-10, xe-7-55, xe-7-56, xe-7-52, xe-7-50, xe-7-6; OF:7:0 | 7.7.1-a to g (lunch boxes; working backwards; Tuen Mun commutes at 95% and 99%; taxi distances; reaction times; reading `t.test` output) | R 7.7-P |
| 7.7.2 | OX:xe-7-1, xe-7-8 | 7.7.2-a, b (which condition is at risk; the 10% guideline in a hall) | arithmetic shown in full |
| 7.8.1 | OX:xe-6-3, xe-6-2, xe-6-4 | 7.8.1-a to c (long working hours; 2 of 40; e-book users) | R 7.8-P |
| 7.8.2 | OX:xe-6-7, xe-6-6, xe-6-5, xe-6-48, xe-6-8, xe-6-10, xe-6-45, xe-6-9, xe-6-11 | 7.8.2-a to i (food poisoning; ticket gates; courier; pet owners; plus four; width and n; overlapping intervals; MTR passes; exact coverage) | R 7.8-P |
| 7.9.1 | OX:xe-7-32, xe-7-26, xe-7-30 | 7.9.1-a to c (Tuen Mun against Sha Tin; conservative df; two canteens) | R 7.9-P |
| 7.9.2 | OX:xe-6-19, xe-6-20, xe-6-21, xe-6-22, xe-6-17, xe-6-18, xe-6-30, xe-6-39 | 7.9.2-a to h (phones in bed; conditions; vaccine formulations; points against per cent; breakfast at 95% and 90%; association not cause; small pilot) | R 7.9-P |
| 7.9.3 | OQ:7:0; OX:xe-7-15, xe-7-16, xe-7-17, xe-7-18, xe-7-21, xe-7-22 | 7.9.3-a to g (paired or not; exam-day heart rate; app against counter prices; the wrong analysis; direction; twins; two mock papers) | R 7.9-Q |
| 7.10.1 | OF:6:1; OX:xe-6-16, xe-6-15, xe-7-13, xe-6-14, xe-6-43, xe-6-44 | 7.10.1-a to g (±2 points; planning p = 0.2; 90% ±4; subdivided-unit rent; minibus waits at 99%; response rate; two districts) | R 7.10-P |

**Rules applied to every item.** Each is synthetic and labelled. Each has a full answer: worked arithmetic for every number, or the reasoning for conceptual items, so none is a bare answer. Every number comes from the R block named in the table. I computed each answer independently in Python (SciPy), and Muse's R run of the eight blocks confirmed all of them (0 mismatches).

**Not rewritten, by design.** The guide and walk-through embeds (OG, OP, LW, LG) are navigation and animation panels, so they need a build decision, not text.

**Placement.** Each set sits at the end of its subtopic's Practice section, under the heading "Further Practice (Optional, Hong Kong Contexts)", outside the core learning path and outside the study-time headers.

## I. Finalisation Log (16 December 2026)

1. Received `W7_DRAFT_7.1-7.10.md` (240,152 bytes; SHA-256 `8ef0f920591de26fc03c3b1ca13efb511971cfe2a85bf99eb4bc468d83f6350e`) and used Muse's `W7_R_OUTPUTS_VERBATIM.txt` and `W7_R_AUDIT.md` from the previous turn.
2. Confirmed that the code in all 35 verbatim blocks is identical to the draft's blocks, after normalising whitespace.
3. Pasted each block's verbatim output under it (35 blocks).
4. Filled 41 placeholders (Part C2) and resolved both ⟦VERIFY⟧ marks.
5. Corrected the Explore 7.5.1 answer to match the run, and added the Monte Carlo note to 7.3.3.
6. Regenerated all 38 study-time headers on the core-path basis (Part B).
7. Added 68 Further Practice items with eight R blocks, and three Python Route Extension panels.
8. Logged the recomputed numbers as corrected (Part E).
9. **Length fix, revised after Kan's clarification:** three 7.3 passages moved into new Extension boxes (364 words by the draft's counter, 366 by whitespace split), the 9-word heading of the third became its box title, a 29-word bridge was added, and the three 7.3 study-time headers were regenerated (Part B; Part E, "Moved to Extension boxes").
10. **Not changed:** any lesson R block Muse ran, any widget placeholder, and any core prose beyond the fills and the two answer corrections above.

**Corrections after Muse's audit (16 December 2026, audit verdict PASS with one minor correction).**
- **C1 — 7.3 word arithmetic, corrected.** The audit found that the printed figures did not reconcile: the bridge sentence is 29 words, not 26, and 2,774 − 366 + 29 = 2,437, not 2,430. Recounting passage by passage with the draft's own counter gives 78 + 121 + 165 = 364 for the passages. The missing piece is the 9-word heading of the third passage, which was counted in 2,774 and left the core when it became the box title. 2,774 − 364 − 9 + 29 = 2,430, so the 2,430 figure stands. Part B, Part E and item 9 of the finalisation log now give the reconciled figures. **Correction to my previous reply:** I said the passages total 373 by the draft's counter. That figure was not computed and is wrong; the recount gives 364 plus the 9-word heading.
- **New R blocks pasted.** Muse's verbatim output for the eight Further Practice blocks (`W7_FINALISED_R_OUTPUTS.txt`) is pasted under each block, and the status lines are updated.
- **Not changed:** study-time headers (the 1,120-minute total reconciles, per the audit), any lesson text, any R code, any widget placeholder.


The ten drafts were written in one pass, in order, with one shared register. The notes below record the smoothing already applied and the points still to check in the formal smoothing pass.

**Transitions.**
- Every topic opens with a link back and closes with a "Looking Ahead" that names the next topic's question.
- The chain runs 7.1 (reversal) → 7.2 (wobble) → 7.3 (shape) → 7.4 (σ unknown) → 7.5 (judging recipes) → 7.6 (nets and "95%") → 7.7 (mean) → 7.8 (proportion) → 7.9 (two groups) → 7.10 (reverse the direction) → W8 (SE as the test statistic's denominator).
- Still to check in smoothing: the 7.4 → 7.5 hand-off. 7.5 opens without restating t, which is intended, but it should be read in sequence.

**Repeated introductions removed.**
- The New Territories share is introduced once, in 7.2.1, with its full provenance caution. Later topics (7.3, 7.6, 7.8, 7.10) refer back to it and keep only the "teaching draws, not a C&SD survey" clause.
- The clinic file is introduced in 7.3.3 as "first met in Week 4", then reused without re-introduction.
- `sleep16` is introduced in 7.2.2 and reused in 7.7.1.

**Signature refusal.**
- The three wrong readings are refused in full in 7.6.1 before any formula.
- They are named again in one sentence at the opening of 7.7, 7.8 and 7.9, before any formula, as the plan requires.
- SD versus SE is taught explicitly in 7.2.2 and restated wherever both appear (7.7.1 step 2; 7.9.3 step 2).

**Terms aligned across topics.**
- Hyphenation: "teaching poll", "synthetic", "success–failure condition", "plug-in principle".
- Interval names: "Wald interval", "Wilson interval", "Welch interval".
- "Margin of error" (never "error margin"), "coverage", "critical value t\*", "planning value".
- British spelling throughout: modelling, analyse, standardise.
- Notation register: x̄, μ, s, σ, p̂, SE, df, t, z, χ², F, N(μ, σ²), H₀.
- z\* is written as 1.96 in prose and as `qnorm(0.975)` = 1.959964 in code. With the R output in, no printed value depends on the difference: Muse's audit confirms every sample-size and interval figure at the stated rounding. The sample-size results do not: 1,068, 601, 2,401 and 9,604 are the same either way.

**Recurring metaphors.** Each topic uses at most two images, and none are reused for a different meaning: photographs (7.2), darts (7.2.2, 7.5), choir and dough (7.3), coat (7.4), fishing (7.5, 7.6), ring toss (7.6), ruler (7.7, 7.8), sticks and photographs (7.9), paint and lens (7.10). **To review:** darts appear in both 7.2.2 and 7.5. This is intentional, since 7.5 extends the dartboard to aim, steadiness and their combination, but the smoothing pass should confirm that the second use reads as a development, not a repetition.

**Voice check (run on this draft).**
- **12-word overlap scan.** Every topic was compared, outside code blocks, with the frozen extract. The first pass found 184 runs of 12 or more matching words. All of them were rewritten, and the re-scan finds **0 prose runs**.
- **Exempt from the scan.** Two kinds of match remain and are deliberate:
  - the option texts of two live pre-check quiz items in 7.1 (items 2 and 5), which must match what the quiz widget displays;
  - one R function signature in the 7.10 AI prompt.
- **Audit-language scan.** The lesson text contains no "frozen", "the source", "not in the source", "to keep", "jamovi" or "Navarro".
- **Rerun after finalisation.** The audit-language scan was rerun on the final body, including the new Further Practice sets and Python panels, and it is clean (see the scan line above). The 12-word overlap scan needs the frozen extract, which is not in this dialogue, so it has **not** been rerun. The new items were written from scratch, but the scan should still be rerun in the formal smoothing pass.
