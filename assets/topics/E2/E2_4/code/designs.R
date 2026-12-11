# AI-generated code, checked by running. Run from the E2_4 folder.
d <- read.csv("data/drinks_cohort_synthetic.csv")
cc <- read.csv("data/drinks_casecontrol_synthetic.csv")
cat("cohort rows:", nrow(d), "missing:", sum(is.na(d)), "\n")
cat("case-control rows:", nrow(cc),
    "missing:", sum(is.na(cc)), "\n")
tab <- table(d$daily_sugary_drinks, d$new_diabetes)
tab <- tab[c("1", "0"), c("1", "0")]  # exposed row first
print(tab)
risk <- tab[, 1] / rowSums(tab)
rd <- risk[1] - risk[2]
se_rd <- sqrt(sum(risk * (1 - risk) / rowSums(tab)))
cat(sprintf("risks %.3f %.3f; RD %.3f, unpooled Wald CI %.3f to %.3f\n",
            risk[1], risk[2], rd, rd - 1.96 * se_rd,
            rd + 1.96 * se_rd))
cat(sprintf("NNH %.1f, reciprocal Wald CI %.1f to %.1f\n",
            1 / rd, 1 / (rd + 1.96 * se_rd),
            1 / (rd - 1.96 * se_rd)))
rr <- risk[1] / risk[2]
se_rr <- sqrt(1 / tab[1, 1] - 1 / sum(tab[1, ]) +
              1 / tab[2, 1] - 1 / sum(tab[2, ]))
cat(sprintf("RR %.3f, log-scale Wald CI %.3f to %.3f\n", rr,
            exp(log(rr) - 1.96 * se_rr),
            exp(log(rr) + 1.96 * se_rr)))
or <- tab[1, 1] * tab[2, 2] / (tab[1, 2] * tab[2, 1])
se_or <- sqrt(sum(1 / tab))
cat(sprintf("OR %.3f, log-scale Wald CI %.3f to %.3f\n", or,
            exp(log(or) - 1.96 * se_or),
            exp(log(or) + 1.96 * se_or)))
print(chisq.test(tab, correct = FALSE))  # Pearson, no Yates
print(chisq.test(tab))  # R default: Yates in a 2x2 table
ft <- fisher.test(tab)
cat(sprintf("Fisher exact p %.4f; exact conditional OR %.3f, CI %.3f to %.3f\n",
            ft$p.value, ft$estimate, ft$conf.int[1],
            ft$conf.int[2]))
tab_cc <- table(cc$daily_sugary_drinks, cc$case)[c("1", "0"), c("1", "0")]
naive <- tab_cc[, 1] / rowSums(tab_cc)
or_cc <- tab_cc[1, 1] * tab_cc[2, 2] /
  (tab_cc[1, 2] * tab_cc[2, 1])
cat(sprintf("case-control naive risks %.3f %.3f (artefacts); OR %.3f\n",
            naive[1], naive[2], or_cc))
cat(R.version.string, "\n")
