# Audit metrics by group (base R). Run from topic folder.
d <- read.csv("data/screening_audit_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
wald <- function(p, n) {            # Wald 95% CI, no correction
  h <- 1.959964 * sqrt(p * (1 - p) / n)
  c(p - h, p + h)
}
for (g in c("A", "B")) {
  s <- d[d$group == g, ]
  tp <- sum(s$condition == 1 & s$flagged == 1)
  fn <- sum(s$condition == 1 & s$flagged == 0)
  fp <- sum(s$condition == 0 & s$flagged == 1)
  tn <- sum(s$condition == 0 & s$flagged == 0)
  ppv <- tp / (tp + fp)
  cat(sprintf("Group %s n=%d TP=%d FN=%d FP=%d TN=%d\n",
              g, nrow(s), tp, fn, fp, tn))
  cat(sprintf(" prev=%.4f acc=%.4f tpr=%.4f fpr=%.4f\n",
              mean(s$condition), (tp + tn) / nrow(s),
              tp / (tp + fn), fp / (fp + tn)))
  cat(sprintf(" ppv=%.4f sel=%.4f Wald95 ppv (%.4f, %.4f)\n",
              ppv, mean(s$flagged),
              wald(ppv, tp + fp)[1], wald(ppv, tp + fp)[2]))
}
# PPV difference: prop.test applies the Yates continuity
# correction by default (correct = TRUE); compare with the
# unpooled Wald interval printed by the Python program.
print(prop.test(c(450, 90), c(500, 180))$conf.int)
