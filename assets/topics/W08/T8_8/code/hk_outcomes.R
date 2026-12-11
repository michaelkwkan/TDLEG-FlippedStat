# AI-generated code, checked by running. Topic 8.8.2 Holm/Bonferroni.
# Run from this topic folder: Rscript code/hk_outcomes.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/hk_tutorial_outcomes_synthetic.csv")
cat("rows in file:", nrow(d), "\n")                  # counts first
cat("missing values:", sum(is.na(d)), "\n")
cat("family size m =", nrow(d),
    " all prespecified:", all(d$prespecified == 1), "\n")
o <- order(d$p_value); p <- d$p_value[o]
cat("sorted p:", paste(sprintf("%.3f", p), collapse = " "), "\n")
bonf <- p.adjust(p, method = "bonferroni")  # method named
holm <- p.adjust(p, method = "holm")        # method named
cat("Bonferroni adjusted:", paste(sprintf("%.3f", bonf),
    collapse = " "), "\n")
cat("Holm adjusted:      ", paste(sprintf("%.3f", holm),
    collapse = " "), "\n")
# Default trap: p.adjust(p) silently uses method = "holm".
cat("p.adjust default:   ", paste(sprintf("%.3f", p.adjust(p)),
    collapse = " "), " (= Holm)\n")
cat("Holm thresholds:    ", paste(sprintf("%.4f",
    0.05 / (6:1)), collapse = " "), "\n")
cat("reject at FWER 0.05, Bonferroni:", sum(bonf <= 0.05),
    " Holm:", sum(holm <= 0.05), "\n")
