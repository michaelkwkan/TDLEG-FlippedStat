# AI-generated code, checked by running (R 4.3.3).
# Independent recomputation from summaries, not the AI code path.
d <- read.csv("data/trial_synthetic.csv")
cat(R.version.string, "\n")
cat("rows", nrow(d), "unique ids", length(unique(d$participant_id)),
    "missing", sum(is.na(d)), "\n")
print(table(d$arm))  # one row per participant, independent arms
means <- c(5.2, 7.1, 7.8); sds <- c(4.0, 4.2, 4.5); n <- 40
grand <- mean(means)
ssb <- sum(n * (means - grand)^2); ssw <- sum((n - 1) * sds^2)
f <- (ssb / 2) / (ssw / 117)
cat(sprintf("SSB=%.1f SSW=%.2f F(2,117)=%.3f p=%.4f\n",
            ssb, ssw, f, pf(f, 2, 117, lower.tail = FALSE)))
tab <- matrix(c(18, 22, 26, 14, 29, 11), nrow = 3, byrow = TRUE)
cs <- chisq.test(tab, correct = FALSE)
cat(sprintf("chi2(2)=%.3f p=%.4f\n", cs$statistic, cs$p.value))
score_p <- c(0.041594, 0.007822, 0.474161)
cat("Holm score p:", sprintf("%.4f", p.adjust(score_p, "holm")), "\n")
resp_p <- c(0.066457, 0.009274, 0.467834)  # unpooled Wald z, named
cat("Holm responder p:",
    sprintf("%.4f", p.adjust(resp_p, "holm")), "\n")
cat("one family of six, smallest Holm p:",
    sprintf("%.4f", min(p.adjust(c(score_p, resp_p), "holm"))), "\n")
cat("paired test refused: no participant appears in two arms\n")
