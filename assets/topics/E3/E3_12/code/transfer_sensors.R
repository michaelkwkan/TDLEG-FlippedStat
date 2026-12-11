# AI-generated code, checked by running (R 4.3.3, base R)
cat(R.version.string, "\n")
d <- read.csv("data/transfer_sensors_synthetic.csv")
p <- d$p_value
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " p below 0.05:", sum(p < 0.05), "\n")
cat("Bonferroni alpha 0.05 rejections:",
    sum(p.adjust(p, "bonferroni") <= 0.05), "\n")
cat("Holm alpha 0.05 rejections:",
    sum(p.adjust(p, "holm") <= 0.05), "\n")
bh <- p.adjust(p, "BH")
cat("Benjamini-Hochberg q 0.10 rejections:", sum(bh <= 0.10), "\n")
cat("adjusted BH, first 8:", sprintf("%.3f", bh[1:8]), "\n")
cat("p.adjust(p) default is Holm; rejections at 0.05:",
    sum(p.adjust(p) <= 0.05), "\n")
cat("No randomness, so no seed is needed.\n")
