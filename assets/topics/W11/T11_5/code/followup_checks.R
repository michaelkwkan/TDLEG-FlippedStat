# Topic 11.5 follow-ups: sequential anova and shuffled folds.
# AI-generated code, checked by running (R 4.3.3, base R only).
# Run from the topic folder: Rscript code/followup_checks.R
d <- read.csv("data/quiz_models_synthetic.csv")
forms <- list(score ~ x1, score ~ x1 + x2,
              score ~ x1 + x2 + x3,
              score ~ x1 + x2 + x3 + x4 + x5)
fits <- lapply(forms, function(f) lm(f, data = d))
cat("Sequential anova(m1, m2, m3, m4): one shared\n")
cat("denominator, from the largest model M4:\n")
print(anova(fits[[1]], fits[[2]], fits[[3]], fits[[4]]))
set.seed(7)                       # shuffled folds need a seed
fold <- sample(rep(0:4, length.out = nrow(d)))
cv_rmse <- function(f) {
  sq <- c()
  for (k in 0:4) {
    m <- lm(f, data = d[fold != k, ])
    sq <- c(sq, (d$score[fold == k] -
                 predict(m, d[fold == k, ]))^2)
  }
  sqrt(mean(sq))
}
cat("CV RMSE, shuffled folds (R set.seed(7)):\n")
for (i in 1:4)
  cat(sprintf("M%d cvRMSE=%.3f\n", i, cv_rmse(forms[[i]])))
