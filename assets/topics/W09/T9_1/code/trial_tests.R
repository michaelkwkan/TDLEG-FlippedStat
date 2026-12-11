# AI-generated code, checked by running (R 4.3.3).
d <- read.csv("data/trial_synthetic.csv")
cat(R.version.string, "\n")
cat("rows", nrow(d), "missing", sum(is.na(d)), "\n")
print(table(d$arm))
print(round(tapply(d$improvement, d$arm, mean), 3))
print(round(tapply(d$improvement, d$arm, sd), 3))  # sd: n-1
fit <- aov(improvement ~ arm, data = d)
s <- summary(fit)[[1]]
cat(sprintf("ANOVA F(2,117)=%.3f p=%.4f eta2=%.4f\n",
            s[["F value"]][1], s[["Pr(>F)"]][1],
            s[["Sum Sq"]][1] / sum(s[["Sum Sq"]])))
w <- oneway.test(improvement ~ arm, data = d, var.equal = FALSE)
cat(sprintf("Welch ANOVA F=%.3f df=%.1f p=%.4f\n",
            w$statistic, w$parameter[2], w$p.value))
pr <- combn(c("A", "B", "C"), 2, simplify = FALSE)
raw <- sapply(pr, function(p) t.test(
  d$improvement[d$arm == p[2]], d$improvement[d$arm == p[1]])$p.value)
# t.test default is Welch (var.equal = FALSE).
cat("Welch raw p B-A C-A C-B:", sprintf("%.4f", raw), "\n")
cat("Holm p:", sprintf("%.4f", p.adjust(raw, "holm")), "\n")
tab <- table(d$arm, d$responder); print(tab)
cs <- chisq.test(tab)  # Yates applies only to 2x2, not here
cat(sprintf("chi2(2)=%.3f p=%.4f min expected=%.2f\n",
            cs$statistic, cs$p.value, min(cs$expected)))
cat("Shapiro p by arm:", sprintf("%.3f", tapply(
  d$improvement, d$arm, function(x) shapiro.test(x)$p.value)), "\n")
cat(sprintf("Bartlett p=%.3f\n",
            bartlett.test(improvement ~ arm, data = d)$p.value))
