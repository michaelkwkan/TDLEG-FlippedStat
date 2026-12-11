# Memo check, post-submission debrief (base R, no randomness)
d <- read.csv("data/completion_synthetic.csv")
cat("rows:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:", colSums(is.na(d)), "\n")
d <- d[complete.cases(d), ]
cat("analysed rows:", nrow(d), "\n")
stopifnot(all(d$complete %in% c(0, 1)), all(d$reminder %in% c(0, 1)))
fit <- glm(complete ~ prior + hours + reminder,
           family = binomial, data = d)
b <- coef(fit); se <- sqrt(diag(vcov(fit)))
for (nm in c("hours", "reminder")) {
  cat(sprintf("%s OR=%.4f Wald 95%% CI=(%.4f, %.4f)\n", nm,
              exp(b[nm]), exp(b[nm] - 1.96 * se[nm]),
              exp(b[nm] + 1.96 * se[nm])))
}
grid <- data.frame(prior = 65, hours = 5, reminder = c(0, 1))
p <- predict(fit, newdata = grid, type = "response")
cat(sprintf("pred prior65 hours5 reminder0=%.4f reminder1=%.4f\n",
            p[1], p[2]))
cat(sprintf("converted RR=%.4f RD=%+.4f at baseline %.4f\n",
            p[2] / p[1], p[2] - p[1], p[1]))
cat(sprintf("hours mean=%.4f sd (n-1)=%.4f median (type 7)=%.4f\n",
            mean(d$hours), sd(d$hours), median(d$hours)))
cat("R version:", R.version.string, "\n")
