# AI-generated code, checked by running (R 4.3.3, base R).
# Follow-ups 1-2 on the same synthetic capstone file.
d <- read.csv("data/capstone_synthetic.csv")
vars <- c("score", "hours", "prior", "tutor")
cc <- d[complete.cases(d[, vars]), ]
crude <- coef(lm(score ~ hours, data = cc))["hours"]
fit <- lm(score ~ hours + prior + tutor, data = cc)
d_prior <- coef(lm(prior ~ hours, data = cc))["hours"]
d_tutor <- coef(lm(tutor ~ hours, data = cc))["hours"]
cat(sprintf("crude %.3f = adjusted %.3f + prior %.3f x %.3f + tutor %.3f x %.3f\n",
            crude, coef(fit)["hours"], coef(fit)["prior"], d_prior,
            coef(fit)["tutor"], d_tutor))
cat(sprintf("identity check: %.3f\n", coef(fit)["hours"] +
            coef(fit)["prior"] * d_prior + coef(fit)["tutor"] * d_tutor))
r <- residuals(fit)
cat(sprintf("residual SD: %.3f  max |residual|: %.3f\n",
            summary(fit)$sigma, max(abs(r))))
cat(sprintf("Shapiro-Wilk W = %.4f  p = %.4f\n",
            shapiro.test(r)$statistic, shapiro.test(r)$p.value))
