# Crossover trial: paired analysis (base R)
d <- read.csv("data/crossover_synthetic.csv")
cat("rows:", nrow(d), " missing cells:", sum(is.na(d)), "\n")
print(table(d$sequence))
d$diff <- d$score_b - d$score_a
cat(sprintf("diff mean %.2f sd %.2f se %.2f\n",
            mean(d$diff), sd(d$diff),
            sd(d$diff) / sqrt(nrow(d))))
cat(sprintf("corr(A, B) %.3f\n", cor(d$score_a, d$score_b)))
print(round(tapply(d$diff, d$sequence, mean), 2))
# Paired t: paired = TRUE must be set explicitly
paired <- t.test(d$score_b, d$score_a, paired = TRUE)
cat(sprintf("Paired t = %.2f, df = %.0f, p = %.2g\n",
            paired$statistic, paired$parameter, paired$p.value))
cat(sprintf("Paired 95%% CI (%.2f, %.2f) marks\n",
            paired$conf.int[1], paired$conf.int[2]))
# Fingerprint: pairing dropped (R defaults paired = FALSE, Welch)
un <- t.test(d$score_b, d$score_a)
cat(sprintf("Unpaired Welch t = %.2f, df = %.2f, p = %.3f\n",
            un$statistic, un$parameter, un$p.value))
# Carry-over screen: two-period totals by sequence (Welch)
d$total <- d$score_a + d$score_b
print(round(tapply(d$total, d$sequence, mean), 2))
tot <- t.test(total ~ sequence, data = d)
cat(sprintf("Totals Welch t = %.2f, df = %.2f, p = %.3f\n",
            tot$statistic, tot$parameter, tot$p.value))
cat(R.version.string, "\n")
