# AI-generated code, checked by running. Run from the E2_4 folder.
d <- read.csv("data/transfer_shift_synthetic.csv")
cat("rows:", nrow(d), "missing:", sum(is.na(d)), "\n")
tab <- table(d$night_shift, d$new_hypertension)
tab <- tab[c("1", "0"), c("1", "0")]
print(tab)
risk <- tab[, 1] / rowSums(tab)
rd <- risk[1] - risk[2]
se_rd <- sqrt(sum(risk * (1 - risk) / rowSums(tab)))
cat(sprintf("risks %.3f %.3f; RD %.3f, unpooled Wald CI %.3f to %.3f\n",
            risk[1], risk[2], rd, rd - 1.96 * se_rd,
            rd + 1.96 * se_rd))
or <- tab[1, 1] * tab[2, 2] / (tab[1, 2] * tab[2, 1])
se_or <- sqrt(sum(1 / tab))
cat(sprintf("RR %.3f; OR %.3f, log-scale Wald CI %.3f to %.3f\n",
            risk[1] / risk[2], or,
            exp(log(or) - 1.96 * se_or),
            exp(log(or) + 1.96 * se_or)))
cat("Pearson chi-square, no Yates: p =",
    chisq.test(tab, correct = FALSE)$p.value, "\n")
cat("Pearson chi-square, Yates default: p =",
    chisq.test(tab)$p.value, "\n")
cat(R.version.string, "\n")
