# AI-generated code, checked by running (base R).
# Run from the topic folder. Fitting has no randomness.
d0 <- read.csv("data/transfer_workshop_synthetic.csv")
cat("rows:", nrow(d0), " missing baseline:",
    sum(is.na(d0$baseline)), " practice:",
    sum(is.na(d0$practice)), "\n")
d <- na.omit(d0)  # complete cases only
cat("analysed:", nrow(d), " attendance:",
    sprintf("%.4f", mean(d$attend)), "\n")
cat("crude no-sms/sms:", sprintf("%.4f",
    tapply(d$attend, d$sms, mean)), "\n")
fit <- glm(attend ~ baseline + practice + sms,
           data = d, family = binomial)  # logit link
print(round(coef(summary(fit))[, 1:3], 4))
cat("OR and Wald 95% CI:\n")
print(round(exp(cbind(OR = coef(fit),
                      confint.default(fit))), 4))
g <- expand.grid(baseline = 60, practice = c(2, 5),
                 sms = c(0, 1))
g$p <- predict(fit, g, type = "response")
print(round(g, 4), row.names = FALSE)
