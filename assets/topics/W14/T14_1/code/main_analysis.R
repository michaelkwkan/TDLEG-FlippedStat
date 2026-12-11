# Topic 14.1 main analysis -- AI-generated code, checked by running (R 4.3.3)
d <- read.csv("data/capstone_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
print(colSums(is.na(d)))
cc <- d[complete.cases(d[, c("hours", "prior", "tutor", "score")]), ]
cat("complete cases:", nrow(cc), "\n")
print(table(cc$tutor))

# Block C: Welch two-sample comparison (R t.test default: Welch)
w <- t.test(score ~ tutor, data = cc)
cat(sprintf("means: tutored %.2f, not %.2f\n",
            mean(cc$score[cc$tutor == 1]), mean(cc$score[cc$tutor == 0])))
cat(sprintf("Welch diff %.2f, t = %.2f, df = %.1f, p = %.3f\n",
            -diff(w$estimate), w$statistic, w$parameter, w$p.value))
cat(sprintf("Welch 95%% CI: %.2f to %.2f\n", -w$conf.int[2], -w$conf.int[1]))

# Block D: crude then pre-declared adjusted model, same 205 rows
crude <- lm(score ~ hours, data = cc)
cat(sprintf("crude hours slope %.2f (SE %.2f), R2 = %.3f\n",
            coef(crude)[2], coef(summary(crude))[2, 2],
            summary(crude)$r.squared))
fit <- lm(score ~ hours + prior + tutor, data = cc)
print(round(coef(summary(fit))[, 1:2], 2))
print(round(confint(fit), 2))
cat(sprintf("adjusted R2 = %.3f, residual SD = %.2f, df = %d\n",
            summary(fit)$r.squared, summary(fit)$sigma, fit$df.residual))

# Diagnostics: standardised residuals, leverage, Cook's D
r <- rstandard(fit); h <- hatvalues(fit); D <- cooks.distance(fit)
cat(sprintf("max |std resid| %.2f (%d above 3); max leverage %.3f\n",
            max(abs(r)), sum(abs(r) > 3), max(h)))
cat(sprintf("max Cook D %.2f; flagged-row Cook D %.2f\n",
            max(D), D[which.max(abs(r))]))

# Holdout check using the pre-declared split column
tr <- cc[cc$holdout == "train", ]; te <- cc[cc$holdout == "test", ]
pred <- predict(lm(score ~ hours + prior + tutor, data = tr), te)
cat(sprintf("holdout %d/%d: model RMSE %.2f, baseline %.2f\n",
            nrow(tr), nrow(te), sqrt(mean((te$score - pred)^2)),
            sqrt(mean((te$score - mean(tr$score))^2))))

# Follow-ups: pooled t; drop flagged row; add hours^2
p <- t.test(score ~ tutor, data = cc, var.equal = TRUE)
cat(sprintf("follow-up pooled: t = %.2f, df = %.0f, p = %.3f\n",
            p$statistic, p$parameter, p$p.value))
fit2 <- lm(score ~ hours + prior + tutor,
           data = cc[-which.max(abs(r)), ])
cat(sprintf("follow-up drop flagged (n=204): hours %.2f, tutor %.2f\n",
            coef(fit2)[2], coef(fit2)[4]))
fitq <- lm(score ~ hours + I(hours^2) + prior + tutor, data = cc)
cat(sprintf("follow-up quadratic: hours %.2f, hours^2 %.3f (p = %.3f)\n",
            coef(fitq)[2], coef(fitq)[3],
            coef(summary(fitq))[3, 4]))
cat(R.version.string, "\n")
