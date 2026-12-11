# Method transfer: canteen queue model card (checked by running).
# Run from the topic folder: Rscript code/transfer_canteen.R
cat(R.version.string, "\n")
d <- read.csv("data/transfer_canteen_synthetic.csv",
              stringsAsFactors = FALSE)
cat("rows", nrow(d), "cols", ncol(d), "missing", sum(is.na(d)), "\n")
for (i in seq_len(nrow(d))) {
  r <- d[i, ]
  cat(sprintf("%s thr %.2f n %d prev %.3f sens %.3f prec %.3f acc %.3f cost %d\n",
      r$scope, r$threshold, r$n, r$positives / r$n,
      r$tp / (r$tp + r$fn), r$tp / (r$tp + r$fp),
      (r$tp + r$tn) / r$n, r$fp + 3 * r$fn))
}
cat("No AUC or Brier column: write MISSING on the card, do not invent.\n")
cat("No randomness, so no seed is needed.\n")
