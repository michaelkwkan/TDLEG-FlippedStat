# Topic 11.5: compare nested models M1-M4 on the same 120 rows.
# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/compare_models.R
d <- read.csv("data/quiz_models_synthetic.csv")
cat("rows:", nrow(d), " cols:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
forms <- list(score ~ x1, score ~ x1 + x2,
              score ~ x1 + x2 + x3,
              score ~ x1 + x2 + x3 + x4 + x5)
fits <- lapply(forms, function(f) lm(f, data = d))  # same rows
cv_rmse <- function(f) {          # 5 folds: row number mod 5
  fold <- (seq_len(nrow(d)) - 1) %% 5; sq <- c()
  for (k in 0:4) {
    m <- lm(f, data = d[fold != k, ])
    sq <- c(sq, (d$score[fold == k] -
                 predict(m, d[fold == k, ]))^2)
  }
  sqrt(mean(sq))
}
for (i in 1:4) {
  m <- fits[[i]]; s <- summary(m)
  cat(sprintf(paste0("M%d p=%d RSS=%.1f R2=%.3f adjR2=%.3f ",
                     "AIC=%.1f BIC=%.1f trainRMSE=%.3f ",
                     "cvRMSE=%.3f\n"),
              i, length(coef(m)), sum(resid(m)^2),
              s$r.squared, s$adj.r.squared, AIC(m), BIC(m),
              sqrt(mean(resid(m)^2)), cv_rmse(forms[[i]])))
}
cat("Nested F tests (pairwise anova):\n")
print(anova(fits[[1]], fits[[2]]))   # add x2: real term
print(anova(fits[[2]], fits[[3]]))   # add x3: noise term
print(anova(fits[[2]], fits[[4]]))   # add x3, x4, x5 jointly
cat("x3 coefficient in M3, t-based 95% CI:\n")
print(confint(fits[[3]])["x3", ])
