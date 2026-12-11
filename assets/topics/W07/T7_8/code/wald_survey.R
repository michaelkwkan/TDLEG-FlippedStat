# AI-generated code, checked by running. Topic 7.8.1 Wald interval.
# Run from this topic folder: Rscript code/wald_survey.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/survey_parttime_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")                  # n/missing first
cat("missing part_time:", sum(is.na(d$part_time)), "\n")
x <- sum(d$part_time); n <- nrow(d)                  # successes, trials
cat("x =", x, " n =", n, " failures =", n - x, "\n")
phat <- x / n; z <- qnorm(0.975)
se <- sqrt(phat * (1 - phat) / n)                    # plug-in Wald SE
cat(sprintf("p-hat = %.4f  Wald SE = %.4f\n", phat, se))
cat(sprintf("Wald 95%% CI: (%.4f, %.4f)\n", phat - z*se, phat + z*se))
cat("success-failure check (>=10 each):", x >= 10 && n - x >= 10, "\n")
# Defaults compared: prop.test is Wilson (score), NOT Wald.
w <- prop.test(x, n, correct = FALSE)$conf.int       # Wilson, no Yates
cat(sprintf("prop.test correct=FALSE (Wilson): (%.4f, %.4f)\n", w[1], w[2]))
wy <- prop.test(x, n)$conf.int                       # default: Yates on
cat(sprintf("prop.test default (Wilson+Yates): (%.4f, %.4f)\n", wy[1], wy[2]))
cp <- binom.test(x, n)$conf.int                      # Clopper-Pearson
cat(sprintf("binom.test (Clopper-Pearson): (%.4f, %.4f)\n", cp[1], cp[2]))
