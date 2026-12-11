# Model-card metrics from confusion counts (AI-generated code, checked
# by running). Base R only. Run from the topic folder:
#   Rscript code/model_card_metrics.R
cat(R.version.string, "\n")
d <- read.csv("data/metrics_synthetic.csv", stringsAsFactors = FALSE)
cat("rows", nrow(d), "cols", ncol(d), "missing", sum(is.na(d)), "\n")
show_row <- function(r) {
  sens <- r$tp / (r$tp + r$fn); prec <- r$tp / (r$tp + r$fp)
  acc <- (r$tp + r$tn) / r$n;   cost <- r$fp + 2 * r$fn
  cat(sprintf("%s %s thr %.2f n %d prev %.3f sens %.3f prec %.3f acc %.3f cost %d\n",
      r$scope, r$model, r$threshold, r$n, r$positives / r$n,
      sens, prec, acc, cost))
  stopifnot(abs(acc - r$accuracy) < 5e-4, cost == r$cost_fp_plus_2fn)
}
for (i in seq_len(nrow(d))) show_row(d[i, ])
r35 <- d[d$scope == "overall" & d$model == "logistic" &
         d$threshold == 0.35, ]
cat(sprintf("flag rate at 0.35: %.3f of %d departures\n",
    (r35$tp + r35$fp) / r35$n, r35$n))
cat(sprintf("majority baseline accuracy: %.3f (never flags)\n",
    1 - 110 / 301))
cat("AUC and Brier are file values only: counts cannot recompute them.\n")
cat("No randomness, so no seed is needed.\n")
