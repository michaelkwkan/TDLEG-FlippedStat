d <- read.csv("data/hk_parcel_screening_synthetic.csv")
cat("rows", nrow(d), "damaged", sum(d$damaged), "\n")
score <- function(pred, label) {
  a <- d$damaged
  tp <- sum(a == 1 & pred == 1); fn <- sum(a == 1 & pred == 0)
  fp <- sum(a == 0 & pred == 1); tn <- sum(a == 0 & pred == 0)
  cat(sprintf("%-20s TP=%d FN=%d FP=%d TN=%d\n", label, tp, fn, fp, tn))
  cat(sprintf("  acc=%.4f recall=%.3f precision=%.3f\n",
              (tp+tn)/nrow(d), tp/(tp+fn), tp/(tp+fp)))
}
score(d$flagged, "screening flag")
score(d$claim_paid, "with claim_paid")
cat(sprintf("majority baseline accuracy = %.3f\n", mean(d$damaged == 0)))
cat(R.version.string, "\n")
