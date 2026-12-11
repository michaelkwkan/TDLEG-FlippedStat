# AI-generated code, checked by running (R 4.3.3, base R only).
d <- read.csv("data/transfer_library_synthetic.csv")
s <- read.csv("data/transfer_seed_accuracies_synthetic.csv")
cat("rows/cols:", nrow(d), ncol(d),
    "missing:", sum(is.na(d)), "\n")
tp <- d$tp; fp <- d$fp; fn <- d$fn; tn <- d$tn; n <- tp + fp + fn + tn
cat(sprintf("n = %d, prevalence = %.3f, baseline = %.3f\n",
            n, (tp + fn) / n, (tn + fp) / n))
cat(sprintf("sensitivity %.3f, precision %.3f, accuracy %.3f\n",
            tp / (tp + fn), tp / (tp + fp), (tp + tn) / n))
cat(sprintf("cost (FN twice FP) = %d; seed mean %.4f, sd %.4f\n",
            fp + 2 * fn, mean(s$accuracy), sd(s$accuracy)))
