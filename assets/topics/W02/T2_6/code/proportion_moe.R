# AI-generated code, checked by running. Topic 2.6 proportions and MOE.
# Run from this topic folder: Rscript code/proportion_moe.R
cat(R.version.string, "\n")
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/commute_synthetic.csv")       # synthetic teaching data
cat("rows in file:", nrow(d), "\n")               # print n/missing first
cat("missing long_commute (-99):", sum(d$long_commute == -99), "\n")
y <- d$long_commute[d$long_commute != -99]        # drop -99 missing code
n <- length(y); x <- sum(y)                       # valid n; successes
cat("valid n:", n, " successes:", x, " failures:", n - x, "\n")
phat <- mean(y)                                   # mean of 0/1 = x/n
se <- sqrt(phat * (1 - phat) / n)                 # plug-in (Wald) SE
moe <- 1.96 * se                                  # approx. 95% Wald MOE
cat(sprintf("p-hat: %.4f  SE: %.4f  Wald MOE: %.4f\n", phat, se, moe))
cat(sprintf("Wald (normal approx.) 95%% CI: (%.4f, %.4f)\n",
            phat - moe, phat + moe))
cat("success-failure check (>=10 each):", x >= 10 && (n - x) >= 10, "\n")
# Default prop.test: Wilson score WITH Yates continuity correction
cat("prop.test default (Wilson + Yates):",
    sprintf("(%.4f, %.4f)\n", prop.test(x, n)$conf.int[1],
            prop.test(x, n)$conf.int[2]))
cat("prop.test correct=FALSE (Wilson):",
    sprintf("(%.4f, %.4f)\n", prop.test(x, n, correct = FALSE)$conf.int[1],
            prop.test(x, n, correct = FALSE)$conf.int[2]))
cat("binom.test (Clopper-Pearson exact):",
    sprintf("(%.4f, %.4f)\n", binom.test(x, n)$conf.int[1],
            binom.test(x, n)$conf.int[2]))
cat("worst-case approx. bound 0.98/sqrt(n):", sprintf("%.4f\n", 0.98/sqrt(n)))
