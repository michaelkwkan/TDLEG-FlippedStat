# AI-generated code, checked by running. Topic 8.3.4 risk difference.
# Run from this topic folder: Rscript code/risk_difference.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/risk_trial_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")                # n/missing first
cat("missing event values:", sum(is.na(d$event)), "\n")
x1 <- sum(d$event[d$group == "treatment"]); n1 <- sum(d$group == "treatment")
x2 <- sum(d$event[d$group == "control"]);   n2 <- sum(d$group == "control")
cat("events/n: treatment =", x1, "/", n1, " control =", x2, "/", n2, "\n")
p1 <- x1/n1; p2 <- x2/n2; rd <- p1 - p2
cat(sprintf("risks: treatment = %.4f  control = %.4f  RD = %.4f\n", p1, p2, rd))
se <- sqrt(p1*(1-p1)/n1 + p2*(1-p2)/n2)            # unpooled Wald SE
cat(sprintf("95%% Wald CI (unpooled SE): (%.4f, %.4f)\n",
            rd - qnorm(0.975)*se, rd + qnorm(0.975)*se))
pp <- (x1+x2)/(n1+n2); sep <- sqrt(pp*(1-pp)*(1/n1 + 1/n2))  # pooled, for test
cat(sprintf("pooled z test: z = %.4f  p = %.4f\n", rd/sep, 2*pnorm(-abs(rd/sep))))
tab <- matrix(c(x1, n1-x1, x2, n2-x2), nrow = 2, byrow = TRUE)
# Defaults compared: chisq.test applies Yates correction by default (2x2).
cat(sprintf("chi-square no Yates: p = %.4f; default Yates: p = %.4f\n",
            chisq.test(tab, correct = FALSE)$p.value, chisq.test(tab)$p.value))
cat(sprintf("Fisher exact test: p = %.4f\n", fisher.test(tab)$p.value))
cat(sprintf("risk ratio = %.4f  NNT = %.1f\n", p1/p2, 1/abs(rd)))
