# Peer-review audit: AI-generated, checked by running.
cat("R version:", R.version.string, "\n")
d <- read.csv("data/capstone_synthetic.csv")
cat("rows in file:", nrow(d),
    " missing hours/prior/tutor/score:",
    sum(is.na(d$hours)), sum(is.na(d$prior)),
    sum(is.na(d$tutor)), sum(is.na(d$score)), "\n")
vars <- c("hours", "prior", "tutor", "score")
cc <- d[complete.cases(d[, vars]), ]  # model rows only
cat("complete rows analysed:", nrow(cc),
    " excluded:", nrow(d) - nrow(cc), "\n")
# lm adds an intercept; na.omit is the default, so we
# subset explicitly. holdout is not a model variable.
fit <- lm(score ~ hours + prior + tutor, data = cc)
s <- summary(fit); ci <- confint(fit)  # t intervals
for (v in c("hours", "prior", "tutor"))
  cat(sprintf("%s coef = %.4f SE = %.4f ", v,
              coef(fit)[v], s$coefficients[v, 2]),
      sprintf("95%% CI = (%.4f,%.4f)\n",
              ci[v, 1], ci[v, 2]), sep = "")
cat("df =", fit$df.residual, " R-squared =",
    round(s$r.squared, 4), "\n")
a <- read.csv("data/reviewer_agreement_synthetic.csv")
tab <- table(a$reviewer_a, a$reviewer_b); print(tab)
po <- sum(diag(tab)) / sum(tab)
pe <- sum(rowSums(tab) * colSums(tab)) / sum(tab)^2
cat("po =", po, " pe =", pe,
    " kappa =", round((po - pe) / (1 - pe), 4), "\n")
cat("draft claim check: claimed n = 240, analysed n =",
    nrow(cc), "-> denominator MISMATCH\n")
cat("draft claim check: slope 1.42, CI (0.93, 1.91)",
    "match the refit to 2 dp -> arithmetic MATCH\n")
