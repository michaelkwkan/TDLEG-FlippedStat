# AI-generated code, checked by running. Topic 8.1.5 sidedness.
# Run from this topic folder: Rscript code/sidedness.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/app_scores_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")             # n/missing first
cat("missing score_points:", sum(is.na(d$score_points)), "\n")
z <- (mean(d$score_points) - 65) / (sd(d$score_points) / 6)
cat(sprintf("z = %.4f\n", z))
cat(sprintf("p two-sided = %.4f\n", 2 * pnorm(z, lower.tail = FALSE)))
cat(sprintf("p upper = %.4f\n", pnorm(z, lower.tail = FALSE)))
cat(sprintf("p lower = %.4f\n", pnorm(z)))  # default lower tail
e <- read.csv("data/defect_items_synthetic.csv")
cat("defect rows:", nrow(e), " missing:", sum(is.na(e$defect)),
    " defects x =", sum(e$defect), "\n")
# binom.test default is two-sided; the ceiling needs "greater".
bt <- binom.test(sum(e$defect), nrow(e), p = 0.02,
                 alternative = "greater")
cat(sprintf("exact binomial p = %.4f\n", bt$p.value))
se0 <- sqrt(0.02 * 0.98 / 400)
cat(sprintf("normal shortcut p = %.4f\n",
            pnorm((0.01 - 0.02) / se0, lower.tail = FALSE)))
