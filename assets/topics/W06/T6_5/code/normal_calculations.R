# Normal calculations (AI-generated code, checked by running)
# Run from the topic folder: Rscript code/normal_calculations.R
cat(R.version.string, "\n")
d <- read.csv("data/exam_scores_synthetic.csv")
cat("rows read:", nrow(d), "\n")
cat("missing (-99):", sum(d$score_marks == -99), "\n")
x <- d$score_marks[d$score_marks != -99]
cat("valid n:", length(x), "\n")
# R sd() divides by n - 1
cat(sprintf("mean = %.2f marks, sd = %.2f marks\n",
            mean(x), sd(x)))
# Model X ~ N(65, 8^2); pnorm gives P(X <= x) by default
cat(sprintf("P(X > 78) = %.4f\n",
            pnorm(78, mean = 65, sd = 8, lower.tail = FALSE)))
cat(sprintf("P(57 < X < 73) = %.4f\n",
            pnorm(73, 65, 8) - pnorm(57, 65, 8)))
cat(sprintf("90th percentile = %.2f marks\n",
            qnorm(0.90, mean = 65, sd = 8)))
# Binomial(100, 0.5): exact vs normal approximation
cat(sprintf("exact P(X >= 60) = %.4f\n",
            pbinom(59, 100, 0.5, lower.tail = FALSE)))
cat(sprintf("corrected approx = %.4f\n",
            pnorm(59.5, 50, 5, lower.tail = FALSE)))
cat(sprintf("uncorrected approx = %.4f\n",
            pnorm(60, 50, 5, lower.tail = FALSE)))
# QQ check: standardised scores vs normal quantiles
z <- sort((x - mean(x)) / sd(x))
theo <- qnorm(((1:length(x)) - 0.5) / length(x))
cat(sprintf("top score %d: sample z = %.2f, theo = %.2f\n",
            max(x), max(z), max(theo)))
cat("no randomness, so no seed is needed\n")
