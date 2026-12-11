d <- read.csv("data/payments_synthetic.csv")
score <- function(pred, label) {
  a <- d$actual_fraud
  tp <- sum(a == 1 & pred == 1); fn <- sum(a == 1 & pred == 0)
  fp <- sum(a == 0 & pred == 1); tn <- sum(a == 0 & pred == 0)
  cat(sprintf("%-22s TP=%d FN=%d FP=%d TN=%d\n", label, tp, fn, fp, tn))
  cat(sprintf("  acc=%.3f recall=%.3f precision=%.3f\n",
              (tp+tn)/nrow(d), tp/(tp+fn), tp/(tp+fp)))
}
score(d$refund_issued, "with refund_issued")
score(d$flagged, "leak removed (flagged)")
cat("refund_issued = 1 for", sum(d$refund_issued == 1), "rows;",
    sum(d$refund_issued == 1 & d$actual_fraud == 1), "of them fraud\n")
cat(R.version.string, "\n")
