# Classic one-way ANOVA + assumption checks (base R)
d <- read.csv("data/quiz_formats_synthetic.csv")
d$format <- factor(d$format, levels = c("A", "B", "C"))
cat("rows:", nrow(d), " missing:", sum(is.na(d)), "\n")
print(tapply(d$score, d$format, function(x) c(n = length(x),
      mean = mean(x), sd = sd(x))))
fit <- aov(score ~ format, data = d)          # classic pooled-variance F
print(summary(fit))
print(oneway.test(score ~ format, data = d, var.equal = FALSE))  # Welch
res <- residuals(fit)
print(shapiro.test(res))                       # normality of residuals
print(bartlett.test(score ~ format, data = d)) # equal variances (normality-sensitive)
med <- tapply(d$score, d$format, median)       # Brown-Forsythe Levene:
z <- abs(d$score - med[d$format])              # ANOVA on |x - group median|
print(summary(aov(z ~ d$format)))
cat(R.version.string, "\n")
