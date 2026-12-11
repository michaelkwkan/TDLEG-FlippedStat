# AI-generated code, checked by running. Synthetic data only.
# Run from the topic folder: Rscript code/scatter_correlation.R
cat(R.version.string, "\n")
d <- read.csv("data/study_hours_synthetic.csv")
cat("rows", nrow(d), "missing hours", sum(is.na(d$study_hours)),
    "missing score", sum(is.na(d$score)), "\n")
cat("groups", paste(names(table(d$group)), table(d$group)), "\n")
h <- d$study_hours; s <- d$score
cat(sprintf("means hours %.2f score %.2f\n", mean(h), mean(s)))
cat(sprintf("sd (n-1) hours %.4f score %.4f\n", sd(h), sd(s)))
cat("quartiles hours (type 7)", quantile(h, c(.25, .5, .75)), "\n")
cat("quartiles score (type 7)", quantile(s, c(.25, .5, .75)), "\n")
cat(sprintf("Pearson r pooled %.4f  r^2 %.4f\n", cor(h, s), cor(h, s)^2))
cat(sprintf("Spearman rho pooled %.4f\n",
            cor(h, s, method = "spearman")))
for (g in c("A", "B", "C")) {
  i <- d$group == g
  cat(sprintf("group %s n %d mean hours %.2f mean score %.2f r %.4f\n",
              g, sum(i), mean(h[i]), mean(s[i]), cor(h[i], s[i])))
}
cat("quadrants ++ -- +- -+ :",
    sum(h > mean(h) & s > mean(s)), sum(h < mean(h) & s < mean(s)),
    sum(h > mean(h) & s < mean(s)), sum(h < mean(h) & s > mean(s)), "\n")
keep <- !((h == 1.2 & s == 43) | (h == 7.2 & s == 85))
cat(sprintf("r without both extreme points %.4f (n %d)\n",
            cor(h[keep], s[keep]), sum(keep)))
x <- seq(0, 10, by = 0.5); y <- 25 - (x - 5)^2
cat(sprintf("parabola n %d Pearson r %.4f Spearman %.4f\n",
            length(x), cor(x, y), cor(x, y, method = "spearman")))
cat(sprintf("y=x^2, x=1..10 Pearson r %.4f Spearman %.4f\n",
            cor(1:10, (1:10)^2),
            cor(1:10, (1:10)^2, method = "spearman")))
# No randomness, so no seed is needed.
