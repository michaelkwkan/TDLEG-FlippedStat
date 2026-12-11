# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/interval_survey.R
d <- read.csv("data/survey_support_synthetic.csv")
cat("rows:", nrow(d), "cols:", ncol(d), "missing:", sum(is.na(d)), "\n")
x <- d$successes[1]; n <- d$trials[1]; p <- x / n
se <- sqrt(p * (1 - p) / n)
cat(sprintf("count: %d of %d  p = %.4f\n", x, n, p))
cat(sprintf("Wald 95%% CI: %.4f to %.4f (margin %.4f)\n",
            p - 1.96 * se, p + 1.96 * se, 1.96 * se))
w <- prop.test(x, n, correct = FALSE)$conf.int
cat(sprintf("Wilson score (correct=FALSE): %.4f to %.4f\n", w[1], w[2]))
y <- prop.test(x, n)$conf.int  # default correct=TRUE
cat(sprintf("Wilson + Yates default: %.4f to %.4f\n", y[1], y[2]))
