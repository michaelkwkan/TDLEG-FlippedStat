# AI-generated code, checked by running (base R).
# Run from the topic folder. No randomness, so no seed is needed.
d <- read.csv("data/reminder_trial_synthetic.csv")
cat("rows:", nrow(d), " missing:", sum(d$missed == -999), "\n")
tab <- table(factor(d$group, c("reminder", "control")), d$missed)
tab <- tab[, c("1", "0")]  # event column first, so ORs face the event
print(tab)
p <- tab[, 1] / rowSums(tab)
cat("risks reminder/control:", sprintf("%.4f", p), "\n")
rd <- p[1] - p[2]; se <- sqrt(sum(p * (1 - p) / rowSums(tab)))
cat("RD Wald unpooled 95% CI:", sprintf("%.4f", rd + c(-1, 1) * 1.96 * se), "\n")
rr <- p[1] / p[2]; orr <- (tab[1,1] * tab[2,2]) / (tab[1,2] * tab[2,1])
cat("RR:", sprintf("%.4f", rr), " sample OR:", sprintf("%.4f", orr), "\n")
selog <- sqrt(1/tab[1,1] - 1/200 + 1/tab[2,1] - 1/200)
cat("RR Wald log 95% CI:", sprintf("%.4f", exp(log(rr) + c(-1,1)*1.96*selog)), "\n")
cat("OR Wald log 95% CI:", sprintf("%.4f", exp(log(orr) + c(-1,1)*1.96*sqrt(sum(1/tab)))), "\n")
cat("NNT:", sprintf("%.4f", 1 / abs(rd)), "-> report 13\n")
cat("chisq Yates p:", sprintf("%.4f", chisq.test(tab)$p.value),
    " no Yates p:", sprintf("%.4f", chisq.test(tab, correct = FALSE)$p.value), "\n")
ft <- fisher.test(tab)  # conditional MLE odds ratio, exact CI
cat("Fisher exact p:", sprintf("%.4f", ft$p.value),
    " cond. MLE OR:", sprintf("%.4f", ft$estimate), "\n")
