# AI-generated code, checked by running (R 4.3.3, base R)
cat(R.version.string, "\n")
d <- read.csv("data/screen_synthetic.csv")
p <- d$p_value
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)),
    " p below 0.05:", sum(p < 0.05), "\n")
cat("family size m:", length(p), "(full family, nothing selected out)\n")
bonf <- p.adjust(p, method = "bonferroni")
holm <- p.adjust(p, method = "holm")
bh   <- p.adjust(p, method = "BH")
cat("Bonferroni alpha 0.05 rejections:", sum(bonf <= 0.05), "\n")
cat("Holm alpha 0.05 rejections:", sum(holm <= 0.05), "\n")
cat("Benjamini-Hochberg q 0.10 rejections:", sum(bh <= 0.10), "\n")
cat("adjusted BH, first 8:", sprintf("%.3f", bh[1:8]), "\n")
cat("adjusted Holm, first 8:", sprintf("%.3f", holm[1:8]), "\n")
# Default trap: no method named means Holm, not BH
default_adj <- p.adjust(p)
cat("p.adjust(p) default is Holm; rejections at 0.05:",
    sum(default_adj <= 0.05), "\n")
cat("default adjusted, first 8:", sprintf("%.3f", default_adj[1:8]), "\n")
# Dependence sensitivity: Benjamini-Yekutieli at q 0.10
by <- p.adjust(p, method = "BY")
cat("Benjamini-Yekutieli q 0.10 rejections:", sum(by <= 0.10), "\n")
# Warning only: BH on the 7 winners is invalid (selected family)
w <- p[p < 0.05]
cat("INVALID winners-only BH q 0.10 rejections:",
    sum(p.adjust(w, method = "BH") <= 0.10), "of", length(w), "\n")
cat("Assumption: BH needs independent true-null p-values or PRDS.\n")
cat("Guarantee: unconditional expectation over repetitions of the\n")
cat("procedure, not a statement about this realised list.\n")
cat("No randomness, so no seed is needed.\n")
