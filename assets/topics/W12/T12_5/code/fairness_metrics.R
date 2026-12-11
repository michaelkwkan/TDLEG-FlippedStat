# Fairness metrics by group (base R). Run from topic folder.
d <- read.csv("data/shortlist_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
wald <- function(p, n) {            # Wald 95% CI, no correction
  h <- 1.959964 * sqrt(p * (1 - p) / n)
  c(p - h, p + h)
}
for (g in c("A", "B")) {
  s <- d[d$group == g, ]
  tp <- sum(s$qualified == 1 & s$flagged == 1)
  fn <- sum(s$qualified == 1 & s$flagged == 0)
  fp <- sum(s$qualified == 0 & s$flagged == 1)
  tn <- sum(s$qualified == 0 & s$flagged == 0)
  sens <- tp / (tp + fn); prec <- tp / (tp + fp)
  cat(sprintf("Group %s n=%d TP=%d FN=%d FP=%d TN=%d\n",
              g, nrow(s), tp, fn, fp, tn))
  cat(sprintf(" base=%.4f sens=%.4f fpr=%.4f prec=%.4f sel=%.4f\n",
              mean(s$qualified), sens, fp / (fp + tn),
              prec, mean(s$flagged)))
  cat(sprintf(" Wald95 sens (%.4f, %.4f) prec (%.4f, %.4f)\n",
              wald(sens, tp + fn)[1], wald(sens, tp + fn)[2],
              wald(prec, tp + fp)[1], wald(prec, tp + fp)[2]))
}
cat(sprintf("selection ratio B/A = %.4f\n", 0.17 / 0.38))
# Sensitivity difference: prop.test applies Yates correction
# by default (correct = TRUE); compare with the Wald interval.
print(prop.test(c(320, 80), c(400, 100))$conf.int)
