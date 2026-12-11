# AI-generated code, checked by running (R 4.3.3, base R).
# Run from the topic folder: Rscript code/predict_grid.R
d <- read.csv("data/pass_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("passed:", sum(d$pass), " attended tutorials:",
    sum(d$tutorial), "\n")
# tutorial is numeric 0/1, so 0 (no tutorial) is reference.
fit <- glm(pass ~ hours + tutorial, data = d,
           family = binomial)
print(round(coef(summary(fit))[, 1:2], 3))
b <- coef(fit); se <- sqrt(diag(vcov(fit)))
cat(sprintf("OR tutorial = %.2f, Wald 95%% CI (%.2f, %.2f)\n",
            exp(b[3]), exp(b[3] - 1.96 * se[3]),
            exp(b[3] + 1.96 * se[3])))
grid <- expand.grid(hours = c(2, 6, 10), tutorial = c(0, 1))
grid <- grid[order(grid$hours, grid$tutorial), ]
# Default predict() in R is type = "link": eta, log-odds.
grid$eta <- predict(fit, grid)
grid$p <- predict(fit, grid, type = "response")
cat("grid: eta is log-odds, p is probability\n")
print(round(grid, 3), row.names = FALSE)
cat("check p = 1/(1+exp(-eta)), max error:",
    max(abs(grid$p - 1 / (1 + exp(-grid$eta)))), "\n")
# Follow-ups: hours 4 and 8; Wald CI for p at hours 6.
g2 <- expand.grid(hours = c(4, 8), tutorial = c(0, 1))
g2$p <- predict(fit, g2, type = "response")
cat("follow-up grid p at hours 4, 8:\n")
print(round(g2, 3), row.names = FALSE)
for (t in c(0, 1)) {
  x <- c(1, 6, t); eta <- sum(x * b)
  s <- sqrt(t(x) %*% vcov(fit) %*% x)
  cat(sprintf(paste0("Wald CI p hours=6 tutorial=%d: ",
    "(%.3f, %.3f), se(eta)=%.3f\n"), t,
    plogis(eta - 1.96 * s), plogis(eta + 1.96 * s), s))
}
# Flipped reference: tutorial = 1 becomes the baseline.
d$no_tutorial <- 1 - d$tutorial
fit2 <- glm(pass ~ hours + no_tutorial, data = d,
            family = binomial)
cat("flipped reference coefficients:\n")
print(round(coef(fit2), 3))
