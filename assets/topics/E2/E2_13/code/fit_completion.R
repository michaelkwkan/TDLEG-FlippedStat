# AI-generated code, checked by running (base R).
# Run from the topic folder. Fitting has no randomness.
d0 <- read.csv("data/completion_synthetic.csv")
cat("rows:", nrow(d0), " missing prior:",
    sum(is.na(d0$prior)), " hours:",
    sum(is.na(d0$hours)), "\n")
d <- na.omit(d0)  # complete cases only
cat("analysed:", nrow(d), " completion:",
    sprintf("%.4f", mean(d$complete)), "\n")
cat("crude no/reminder:", sprintf("%.4f",
    tapply(d$complete, d$reminder, mean)), "\n")
fit <- glm(complete ~ prior + hours + reminder,
           data = d, family = binomial)  # logit link
print(round(coef(summary(fit))[, 1:3], 4))
cat("OR and Wald 95% CI:\n")
print(round(exp(cbind(OR = coef(fit),
                      confint.default(fit))), 4))
g <- expand.grid(prior = 65, hours = c(2, 5, 8),
                 reminder = c(0, 1))
g$p <- predict(fit, g, type = "response")
print(round(g, 4), row.names = FALSE)
