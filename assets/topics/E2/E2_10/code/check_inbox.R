# AI-generated code, checked by running: R 4.3.3, base R only.
# Run from the topic folder: Rscript code/check_inbox.R
d <- read.csv("data/inbox_synthetic.csv")
cat("rows read:", nrow(d), " columns:", ncol(d), "\n")
cat("missing per column:\n"); print(colSums(is.na(d)))
cat("spam (positive class = 1):", sum(d$spam == 1),
    " prevalence:", mean(d$spam), "\n")
print(table(score = d$phat))

counts <- function(t, strict = FALSE) {
  flag <- if (strict) d$phat > t else d$phat >= t
  c(tp = sum(flag & d$spam == 1), fp = sum(flag & d$spam == 0),
    fn = sum(!flag & d$spam == 1), tn = sum(!flag & d$spam == 0))
}
for (t in c(0.9, 0.7, 0.5, 0.3, 0.1)) {
  k <- counts(t)
  cat(sprintf(paste0("t=%.1f TP %d FP %d FN %d TN %d sens %.3f ",
                     "spec %.3f prec %.3f acc %.3f ",
                     "cost2/1 %d cost1/20 %d\n"),
              t, k["tp"], k["fp"], k["fn"], k["tn"],
              k["tp"]/146, k["tn"]/854, k["tp"]/(k["tp"]+k["fp"]),
              (k["tp"]+k["tn"])/1000,
              2*k["fp"]+k["fn"], k["fp"]+20*k["fn"]))
}
cat("majority baseline (deliver all) accuracy:", 854/1000, "\n")

# AUC: pairwise, ties one half; higher score = more likely spam.
sp <- d$phat[d$spam == 1]; gd <- d$phat[d$spam == 0]
cmp <- outer(sp, gd, function(a, b) (a > b) + 0.5*(a == b))
cat(sprintf("AUC = %.4f  reversed score AUC = %.4f\n",
            mean(cmp), 1 - mean(cmp)))

# Calibration: the six score values are the bins.
for (p in sort(unique(d$phat), decreasing = TRUE)) {
  sel <- d$phat == p
  cat(sprintf("bin %.2f n %3d mean phat %.2f observed %.3f\n",
              p, sum(sel), mean(d$phat[sel]), mean(d$spam[sel])))
}
cat(sprintf("Brier = %.4f  prevalence baseline = %.4f\n",
            mean((d$phat - d$spam)^2),
            mean((mean(d$spam) - d$spam)^2)))

# Defaults: >= includes a bin equal to t; > excludes it.
cat("t=0.58 with >= : TP", counts(0.58)["tp"],
    " with > : TP", counts(0.58, strict = TRUE)["tp"], "\n")
# Swapped positive class: precision at t=0.5 becomes the NPV.
k <- counts(0.5)
cat(sprintf("swapped positive precision = %d/%d = %.3f\n",
            k["tn"], k["tn"]+k["fn"], k["tn"]/(k["tn"]+k["fn"])))
