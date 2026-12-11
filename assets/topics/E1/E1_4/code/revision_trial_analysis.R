# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/revision_trial_analysis.R
d <- read.csv("data/revision_trial_synthetic.csv")
d$block <- factor(d$block); d$format <- factor(d$format)
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(table(d$block, d$format))
print(round(sapply(split(d$score, d$format),
  function(x) c(n = length(x), mean = mean(x), sd = sd(x))), 2))
fit <- aov(score ~ block + format, data = d)  # Type I SS, in this order
print(summary(fit))
mse <- deviance(fit) / df.residual(fit)
cat("MSE:", round(mse, 2), " error df:", df.residual(fit), "\n")
fit2 <- aov(score ~ format + block, data = d)  # swapped order
cat("swapped-order format SS:",
    round(summary(fit2)[[1]]["format", "Sum Sq"], 1),
    " (balanced: unchanged)\n")
crd <- aov(score ~ format, data = d)  # WRONG here: blocks dropped
cat("dropped-block fingerprint: error df", df.residual(crd),
    " MSE", round(deviance(crd) / df.residual(crd), 1), "\n")
print(shapiro.test(residuals(fit)))
m <- tapply(d$score, d$format, mean)[c("worked", "peer", "ai_prompt")]
contrast <- function(c) {
  est <- sum(c * m); se <- sqrt(mse * sum(c^2 / 8)); t <- est / se
  c(est = est, se = se, t = t, p = 2 * pt(-abs(t), 18),
    lo = est - qt(0.975, 18) * se, hi = est + qt(0.975, 18) * se)
}
print(round(contrast(c(-0.5, -0.5, 1)), 4))  # psi1: ai vs avg(other two)
print(round(contrast(c(-1, 1, 0)), 4))       # psi2: peer vs worked
cat("lm treatment coding (reference ai_prompt, block 1):\n")
print(round(coef(lm(score ~ block + format, data = d)), 2))
cat("lm sum coding (effects tau, beta):\n")
print(round(coef(lm(score ~ block + format, data = d,
  contrasts = list(block = contr.sum, format = contr.sum))), 2))
cat(R.version.string, "\n")
