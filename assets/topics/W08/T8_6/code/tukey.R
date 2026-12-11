# Tukey HSD follow-up + Bonferroni comparison (base R)
d <- read.csv("data/quiz_formats_synthetic.csv")
d$format <- factor(d$format, levels = c("A", "B", "C"))
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
fit <- aov(score ~ format, data = d)
print(TukeyHSD(fit, conf.level = 0.95))        # simultaneous, familywise 95%
print(pairwise.t.test(d$score, d$format, pool.sd = TRUE,
                      p.adjust.method = "bonferroni"))
print(pairwise.t.test(d$score, d$format, pool.sd = TRUE,
                      p.adjust.method = "none"))  # unadjusted, for contrast
cat(R.version.string, "\n")
