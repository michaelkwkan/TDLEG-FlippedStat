df <- read.csv("data/schools_synthetic.csv")
xcols <- c("study_hours", "prior_score", "q1", "q2", "q3", "q4", "q5", "q6")
cat("rows:", nrow(df), "schools:", length(unique(df$school)), "\n")
cat("missing per column:\n")
print(colSums(is.na(df)))

fit_predict <- function(tr, te, alpha) {
  # Pipeline fitted on training rows only: median impute, then scale
  # (sd divides by n - 1), then ridge on centred y.
  med <- sapply(tr[xcols], median, na.rm = TRUE)
  Xtr <- tr[xcols]
  Xte <- te[xcols]
  for (cl in xcols) {
    Xtr[[cl]][is.na(Xtr[[cl]])] <- med[[cl]]
    Xte[[cl]][is.na(Xte[[cl]])] <- med[[cl]]
  }
  mu <- colMeans(Xtr)
  sdv <- sapply(Xtr, sd)
  Ztr <- scale(as.matrix(Xtr), center = mu, scale = sdv)
  Zte <- scale(as.matrix(Xte), center = mu, scale = sdv)
  beta <- solve(t(Ztr) %*% Ztr + alpha * diag(length(xcols)),
                t(Ztr) %*% (tr$score - mean(tr$score)))
  as.numeric(mean(tr$score) + Zte %*% beta)
}

alphas <- c(0.1, 1, 10, 100, 1000)
outer <- inner_best <- c()
for (k in sort(unique(df$outer_fold))) {
  te <- df[df$outer_fold == k, ]
  tr <- df[df$outer_fold != k, ]
  schools <- sort(unique(tr$school))  # inner folds by school
  scores <- sapply(alphas, function(a) {
    errs <- c()
    for (j in 1:4) {
      val_schools <- schools[seq(j, length(schools), by = 4)]
      va <- tr[tr$school %in% val_schools, ]
      tr_in <- tr[!tr$school %in% val_schools, ]
      errs <- c(errs, va$score - fit_predict(tr_in, va, a))
    }
    sqrt(mean(errs^2))
  })
  best <- which.min(scores)
  rmse <- sqrt(mean((te$score - fit_predict(tr, te, alphas[best]))^2))
  outer <- c(outer, rmse)
  inner_best <- c(inner_best, scores[best])
  cat(sprintf(paste0("outer fold %d: %d schools, chosen alpha %g, ",
                     "inner-best RMSE %.4f, outer RMSE %.4f\n"),
              k, length(unique(te$school)), alphas[best], scores[best], rmse))
}
cat(sprintf("outer mean RMSE %.4f (fold range %.4f to %.4f)\n",
            mean(outer), min(outer), max(outer)))
cat(sprintf("inner-best mean RMSE %.4f (do not report this)\n",
            mean(inner_best)))
cat("fits: 5 outer x (4 inner x 5 alphas + 1 refit) = 105\n")
