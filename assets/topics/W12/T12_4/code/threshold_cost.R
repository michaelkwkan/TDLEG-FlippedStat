d <- read.csv("data/payments_synthetic.csv")
rule <- function(pred, label) {
  a <- d$actual_fraud
  tp <- sum(a == 1 & pred == 1); fn <- sum(a == 1 & pred == 0)
  fp <- sum(a == 0 & pred == 1); tn <- sum(a == 0 & pred == 0)
  cat(sprintf("%-16s acc=%.3f recall=%.3f precision=%s alerts=%d cost=%d\n",
              label, (tp+tn)/nrow(d), tp/(tp+fn),
              if (tp+fp > 0) sprintf("%.3f", tp/(tp+fp)) else "undefined",
              tp+fp, 50*fn + fp))
}
rule(rep(0, nrow(d)), "flag no one")
rule(d$flagged, "vendor threshold")
rule(d$flagged_low, "lower threshold")
cat("cost unit: 1 false alarm; a missed fraud costs 50 units\n")
cat(R.version.string, "\n")
