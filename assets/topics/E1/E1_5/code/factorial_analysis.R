# Factorial revision study: two-factor ANOVA (base R only)
d <- read.csv("data/factorial_revision_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
d$format <- relevel(factor(d$format), ref = "worked")
d$feedback <- relevel(factor(d$feedback), ref = "delayed")
cm <- tapply(d$score, list(d$format, d$feedback), mean)
cs <- tapply(d$score, list(d$format, d$feedback), sd)
cn <- tapply(d$score, list(d$format, d$feedback), length)
cat("cell n: worked", cn["worked", ], " practice", cn["practice", ], "\n")
cat(sprintf("cell means: worked %.2f %.2f | practice %.2f %.2f\n",
            cm["worked", "delayed"], cm["worked", "immediate"],
            cm["practice", "delayed"], cm["practice", "immediate"]))
cat(sprintf("cell SDs: worked %.2f %.2f | practice %.2f %.2f\n",
            cs["worked", "delayed"], cs["worked", "immediate"],
            cs["practice", "delayed"], cs["practice", "immediate"]))
fit <- lm(score ~ format * feedback, data = d)
tab <- anova(fit)  # Type I sequential SS, in formula order
cat(sprintf("Type I SS: format %.2f feedback %.2f interaction %.2f\n",
            tab["format", "Sum Sq"], tab["feedback", "Sum Sq"],
            tab["format:feedback", "Sum Sq"]))
cat(sprintf("F(1,36): %.2f %.2f %.2f | p: %.4f %.4g %.4f\n",
            tab["format", "F value"], tab["feedback", "F value"],
            tab["format:feedback", "F value"], tab["format", "Pr(>F)"],
            tab["feedback", "Pr(>F)"], tab["format:feedback", "Pr(>F)"]))
mse <- tab["Residuals", "Mean Sq"]
cat(sprintf("MSE %.2f on 36 df, residual SD %.2f\n", mse, sqrt(mse)))
cat("coefficients (worked/delayed reference):",
    sprintf("%.2f", coef(fit)), "\n")
# Marginal (emmeans-style) means by hand: emmeans is not installed here,
# and under balance they equal the raw marginal means.
cat(sprintf("marginal means: worked %.2f practice %.2f | delayed %.2f immediate %.2f\n",
            mean(cm["worked", ]), mean(cm["practice", ]),
            mean(cm[, "delayed"]), mean(cm[, "immediate"])))
se_simple <- sqrt(mse * 2 / 10); tcrit <- qt(0.975, 36)
for (f in c("worked", "practice")) {
  est <- cm[f, "immediate"] - cm[f, "delayed"]
  cat(sprintf("feedback effect in %s: %+.2f, 95%% CI (%.2f, %.2f)\n",
              f, est, est - tcrit * se_simple, est + tcrit * se_simple))
}
est <- (cm["practice", "immediate"] - cm["practice", "delayed"]) -
       (cm["worked", "immediate"] - cm["worked", "delayed"])
se_con <- sqrt(mse * 4 / 10)
cat(sprintf("interaction contrast %.2f, SE %.2f, t %.2f, p %.4f, 95%% CI (%.2f, %.2f)\n",
            est, se_con, est / se_con, 2 * pt(-abs(est / se_con), 36),
            est - tcrit * se_con, est + tcrit * se_con))
rev_tab <- anova(lm(score ~ feedback * format, data = d))
cat(sprintf("Type I reversed order SS: feedback %.2f format %.2f interaction %.2f\n",
            rev_tab["feedback", "Sum Sq"], rev_tab["format", "Sum Sq"],
            rev_tab["feedback:format", "Sum Sq"]))
d0 <- read.csv("data/factorial_revision_synthetic.csv")  # fresh defaults
cat("default alphabetical coefficients:",
    sprintf("%.2f", coef(lm(score ~ format * feedback, data = d0))), "\n")
cat(R.version.string, "\n")
