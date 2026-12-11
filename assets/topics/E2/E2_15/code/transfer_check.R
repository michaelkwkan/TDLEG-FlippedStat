# Transfer check, method-transfer exercise (base R, no randomness)
d <- read.csv("data/transfer_workshop_synthetic.csv")
cat("rows:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:", colSums(is.na(d)), "\n")
d <- d[complete.cases(d), ]
cat("analysed rows:", nrow(d), "\n")
fit <- glm(submitted ~ prior + attended, family = binomial, data = d)
b <- coef(fit)["attended"]; se <- sqrt(diag(vcov(fit)))["attended"]
cat(sprintf("attended OR=%.4f Wald 95%% CI=(%.4f, %.4f)\n",
            exp(b), exp(b - 1.96 * se), exp(b + 1.96 * se)))
grid <- data.frame(prior = 62, attended = c(0, 1))
p <- predict(fit, newdata = grid, type = "response")
cat(sprintf("pred prior62 attended0=%.4f attended1=%.4f\n", p[1], p[2]))
cat(sprintf("converted RR=%.4f RD=%+.4f at baseline %.4f\n",
            p[2] / p[1], p[2] - p[1], p[1]))
cat(sprintf("prior sd (n-1)=%.4f median (type 7)=%.4f\n",
            sd(d$prior), median(d$prior)))
cat("R version:", R.version.string, "\n")
