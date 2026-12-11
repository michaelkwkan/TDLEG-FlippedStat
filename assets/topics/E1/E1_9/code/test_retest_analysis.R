# Test-retest reliability and agreement (base R)
d <- read.csv("data/confidence_test_retest_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
x <- d$first_score; y <- d$retest_score; diff <- y - x
cat(sprintf("first: mean %.1f, sd %.1f\n", mean(x), sd(x)))
cat(sprintf("retest: mean %.1f, sd %.1f\n", mean(y), sd(y)))
r <- cor(x, y)  # Pearson is the default method
z <- atanh(r); se <- 1 / sqrt(length(x) - 3)
cat(sprintf("r = %.3f, Fisher 95%% CI (%.2f, %.2f)\n",
            r, tanh(z - 1.96 * se), tanh(z + 1.96 * se)))
m <- mean(diff); s <- sd(diff)  # sd divides by n - 1
cat(sprintf("mean diff %.2f, sd diff %.2f\n", m, s))
cat(sprintf("95%% limits of agreement (%.2f, %.2f)\n",
            m - 1.96 * s, m + 1.96 * s))
# Shift check: add 5 to every retest score
cat(sprintf("shift +5: r = %.3f, mean diff %.2f\n",
            cor(x, y + 5), mean(y + 5 - x)))
cat(R.version.string, "\n")
