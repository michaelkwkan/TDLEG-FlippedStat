# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/transfer_check.R
d <- read.csv("data/transfer_field_trial_synthetic.csv")
d$block <- factor(d$block); d$regime <- factor(d$regime)
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(table(d$block, d$regime))
fit <- aov(yield_kg ~ block + regime, data = d)
print(summary(fit))
mse <- deviance(fit) / df.residual(fit)
m <- tapply(d$yield_kg, d$regime, mean)[c("control", "standard",
                                           "enhanced")]
contrast <- function(c) {
  est <- sum(c * m); se <- sqrt(mse * sum(c^2 / 10)); t <- est / se
  c(est = est, se = se, t = t, p = 2 * pt(-abs(t), 23),
    lo = est - qt(0.975, 23) * se, hi = est + qt(0.975, 23) * se)
}
print(round(m, 2)); cat("MSE:", round(mse, 3),
                        " error df:", df.residual(fit), "\n")
print(round(contrast(c(-0.5, -0.5, 1)), 4))
print(round(contrast(c(-1, 1, 0)), 4))
cat(R.version.string, "\n")
