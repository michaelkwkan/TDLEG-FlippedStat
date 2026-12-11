# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder: Rscript code/baseline_apd.R
d <- read.csv("data/pass_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("passed:", sum(d$pass), " attended tutorials:",
    sum(d$tutorial), "\n")
fit <- glm(pass ~ hours + tutorial, data = d,
           family = binomial)
print(round(coef(fit), 3))
or_tut <- exp(coef(fit)["tutorial"])
cat(sprintf("OR tutorial = %.2f\n", or_tut))
# Same odds ratio applied at six baseline probabilities.
p0 <- c(0.02, 0.10, 0.20, 0.50, 0.80, 0.95)
odds1 <- or_tut * p0 / (1 - p0)
p1 <- odds1 / (1 + odds1)
tab <- data.frame(baseline = p0, p1 = p1,
                  gain_pp = 100 * (p1 - p0),
                  risk_ratio = p1 / p0)
cat("baseline table: gain in percentage points\n")
print(round(tab, 3), row.names = FALSE)
# Average predicted difference: toggle tutorial for all
# 240 rows, holding hours at each row's observed value.
d0 <- d; d0$tutorial <- 0
d1 <- d; d1$tutorial <- 1
m0 <- mean(predict(fit, d0, type = "response"))
m1 <- mean(predict(fit, d1, type = "response"))
cat(sprintf("mean p tutorial off = %.3f, on = %.3f\n", m0, m1))
cat(sprintf("average predicted difference = %.3f (%.1f pp)\n",
            m1 - m0, 100 * (m1 - m0)))
cat(sprintf("1 / APD = %.1f (model-implied, not causal)\n",
            1 / (m1 - m0)))
# Follow-ups: baseline 0.35; risk ratios on the grid.
o <- or_tut * 0.35 / 0.65
cat(sprintf("baseline 0.35 -> p1 = %.3f (+%.1f pp)\n",
            o / (1 + o), 100 * (o / (1 + o) - 0.35)))
for (h in c(2, 6, 10)) {
  g <- data.frame(hours = h, tutorial = c(0, 1))
  p <- predict(fit, g, type = "response")
  cat(sprintf("hours=%d risk ratio = %.2f (OR stays %.2f)\n",
              h, p[2] / p[1], or_tut))
}
