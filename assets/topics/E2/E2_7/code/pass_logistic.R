d <- read.csv("data/pass_synthetic.csv")
cat("rows", nrow(d), "missing cells", sum(is.na(d)), "\n")
print(table(tutorial = d$tutorial, pass = d$pass))
# glm adds the intercept automatically; tutorial reference level is 0
fit <- glm(pass ~ hours + tutorial, data = d, family = binomial)
print(round(coef(summary(fit)), 3))
cat("AIC", round(AIC(fit), 2), "\n")
wald <- exp(cbind(OR = coef(fit), confint.default(fit)))
cat("Wald OR 95% CI (confint.default)\n"); print(round(wald, 3))
suppressMessages(library(MASS))
prof <- exp(cbind(OR = coef(fit), suppressMessages(confint(fit))))
cat("Profile-likelihood OR 95% CI (MASS confint)\n"); print(round(prof, 3))
grid <- data.frame(hours = rep(c(2, 6, 10), 2),
                   tutorial = rep(c(0, 1), each = 3))
grid$p <- round(predict(fit, grid, type = "response"), 3)
print(grid, row.names = FALSE)
pr <- predict(fit, data.frame(hours = 6, tutorial = c(0, 1)),
              type = "link", se.fit = TRUE)
lo <- 1 / (1 + exp(-(pr$fit - 1.96 * pr$se.fit)))
hi <- 1 / (1 + exp(-(pr$fit + 1.96 * pr$se.fit)))
cat("Wald-on-eta 95% CI for p at hours=6: no tutorial (",
    round(lo[1], 3), ",", round(hi[1], 3), ") tutorial (",
    round(lo[2], 3), ",", round(hi[2], 3), ")\n", sep = "")
cat(R.version.string, "\n")
