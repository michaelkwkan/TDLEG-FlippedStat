# AI-generated code, checked by running (R 4.3.3, base R only).
d <- read.csv("data/capstone_synthetic.csv")
cat("rows:", nrow(d), "\n"); print(colSums(is.na(d)))
cc <- d[complete.cases(d[, c("hours", "prior", "tutor", "score")]), ]
cat("complete cases:", nrow(cc), "\n")
report <- function(label, fit, term = "hours", scale = 1) {
  ci <- confint(fit)[term, ] * scale
  tut <- if ("tutor" %in% names(coef(fit)))
    sprintf(" tutor %.2f", coef(fit)["tutor"]) else ""
  cat(sprintf("%-22s hours %5.2f (95%% CI %.2f to %.2f)%s n=%d\n",
              label, coef(fit)[term] * scale, ci[1], ci[2], tut, nobs(fit)))
}
primary <- lm(score ~ hours + prior + tutor, data = cc)
report("primary", primary)
# 1: mean-impute missing hours (score-missing rows stay out).
d_imp <- d[!is.na(d$score), ]
d_imp$hours[is.na(d_imp$hours)] <- mean(d$hours, na.rm = TRUE)
cat(sprintf("imputed hours value: %.2f over %d observed\n",
            mean(d$hours, na.rm = TRUE), sum(!is.na(d$hours))))
report("mean-impute hours", lm(score ~ hours + prior + tutor, data = d_imp))
# 2: drop largest absolute standardised residual.
k <- which.max(abs(rstandard(primary)))
cat(sprintf("flagged row: score %.1f, Cook D %.2f\n",
            cc$score[k], cooks.distance(primary)[k]))
report("drop flagged row",
       lm(score ~ hours + prior + tutor, data = cc[-k, ]))
# 3: functional form; convert to marginal effect at 6 hours.
logfit <- lm(score ~ log1p(hours) + prior + tutor, data = cc)
cat(sprintf("log(1+hours) coef %.2f per log-unit, tutor %.2f\n",
            coef(logfit)[2], coef(logfit)["tutor"]))
report("log marginal at 6h", logfit, term = "log1p(hours)", scale = 1/7)
quad <- lm(score ~ hours + I(hours^2) + prior + tutor, data = cc)
cat(sprintf("quadratic: hours %.2f, hours^2 %.3f (p = %.3f)\n",
            coef(quad)["hours"], coef(quad)["I(hours^2)"],
            coef(summary(quad))["I(hours^2)", 4]))
g <- c(0, 1, 12, 0, 0)
marg <- sum(g * coef(quad)); sem <- sqrt(t(g) %*% vcov(quad) %*% g)
tc <- qt(0.975, df.residual(quad))
cat(sprintf("%-22s hours %5.2f (95%% CI %.2f to %.2f) n=%d\n",
            "quadratic at 6h", marg, marg - tc * sem, marg + tc * sem, nobs(quad)))
# 4: drop tutor from the covariate set.
report("drop tutoring", lm(score ~ hours + prior, data = cc))
# 5: subgroups split at prior 62 (near the median).
cat(sprintf("complete-case median prior: %.1f\n", median(cc$prior)))
report("prior below 62",
       lm(score ~ hours + prior + tutor, data = cc[cc$prior < 62, ]))
report("prior 62 or above",
       lm(score ~ hours + prior + tutor, data = cc[cc$prior >= 62, ]))
for (lab in c("below", "above")) {
  sub <- if (lab == "below") cc[cc$prior < 62, ] else cc[cc$prior >= 62, ]
  f <- lm(score ~ hours + prior + tutor, data = sub)
  cat(sprintf("tutoring prior %s 62: %.2f (95%% CI %.2f to %.2f) n=%d\n",
              lab, coef(f)["tutor"], confint(f)["tutor", 1],
              confint(f)["tutor", 2], nobs(f)))
}
