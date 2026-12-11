df <- read.csv("data/clinics_transfer_synthetic.csv")
xcols <- c("age", "bmi", "q1", "q2", "q3", "q4")
cat("rows:", nrow(df), "clinics:", length(unique(df$clinic)), "\n")
cat("missing bmi:", sum(is.na(df$bmi)), "\n")

fit_predict <- function(tr, te, alpha) {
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
                t(Ztr) %*% (tr$risk_score - mean(tr$risk_score)))
  as.numeric(mean(tr$risk_score) + Zte %*% beta)
}

alphas <- c(0.1, 1, 10, 100, 1000)
outer <- inner_best <- c()
for (k in sort(unique(df$outer_fold))) {
  te <- df[df$outer_fold == k, ]
  tr <- df[df$outer_fold != k, ]
  clinics <- sort(unique(tr$clinic))
  scores <- sapply(alphas, function(a) {
    errs <- c()
    for (j in 1:3) {
      val <- clinics[seq(j, length(clinics), by = 3)]
      va <- tr[tr$clinic %in% val, ]
      tr_in <- tr[!tr$clinic %in% val, ]
      errs <- c(errs, va$risk_score - fit_predict(tr_in, va, a))
    }
    sqrt(mean(errs^2))
  })
  best <- which.min(scores)
  rmse <- sqrt(mean((te$risk_score - fit_predict(tr, te, alphas[best]))^2))
  outer <- c(outer, rmse)
  inner_best <- c(inner_best, scores[best])
  cat(sprintf("outer fold %d: %d clinics, chosen alpha %g, outer RMSE %.4f\n",
              k, length(unique(te$clinic)), alphas[best], rmse))
}
cat(sprintf("outer mean RMSE %.4f (fold range %.4f to %.4f)\n",
            mean(outer), min(outer), max(outer)))
cat(sprintf("inner-best mean RMSE %.4f (do not report this)\n",
            mean(inner_best)))
cat("fits: 4 outer x (3 inner x 5 alphas + 1 refit) = 64\n")
