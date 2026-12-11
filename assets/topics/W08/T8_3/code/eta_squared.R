# AI-generated code, checked by running. Topic 8.3.5 eta-squared.
# Run from this topic folder: Rscript code/eta_squared.R
cat(R.version.string, "\n")  # base R only; no packages needed
# No randomness in this calculation, so no seed is needed.
d <- read.csv("data/eta_groups_synthetic.csv")  # synthetic data
cat("rows in file:", nrow(d), "\n")                # n/missing first
cat("missing scores (coded -999):", sum(d$score_marks == -999), "\n")
d$score_marks[d$score_marks == -999] <- NA
d <- na.omit(d)
cat("analysed n per group:", as.integer(table(d$group)), "\n")
for (g in c("A", "B", "C")) {
  v <- d$score_marks[d$group == g]
  cat(sprintf("group %s: mean = %.3f  SD = %.3f\n", g, mean(v), sd(v)))
}
fit <- aov(score_marks ~ group, data = d)          # one-way ANOVA
ss <- summary(fit)[[1]][["Sum Sq"]]
cat(sprintf("SS_between = %.1f  SS_within = %.1f  SS_total = %.1f\n",
            ss[1], ss[2], sum(ss)))
eta2 <- ss[1]/sum(ss)                              # ordinary eta-squared
ms_w <- ss[2]/57
cat(sprintf("eta-squared = %.4f  omega-squared = %.4f\n",
            eta2, (ss[1] - 2*ms_w)/(sum(ss) + ms_w)))
cat(sprintf("F test: F(2,57) = %.3f  p = %.5f\n",
            summary(fit)[[1]][["F value"]][1], summary(fit)[[1]][["Pr(>F)"]][1]))
# Note: aov uses Type I sums of squares; order matters if unbalanced.
