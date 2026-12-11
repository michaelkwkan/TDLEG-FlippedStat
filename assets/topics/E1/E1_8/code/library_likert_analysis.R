# Library-hours Likert item: distribution first (base R)
d <- read.csv("data/library_survey_synthetic.csv")
cat("rows:", nrow(d), " blank/missing:", sum(is.na(d$library_hours)),
    " not applicable (99):", sum(d$library_hours == 99, na.rm = TRUE), "\n")
x <- d$library_hours
x[x == 99] <- NA                       # 99 is a code, not a score
valid <- x[!is.na(x)]
cat("valid n:", length(valid), "\n")
# Ordered factor keeps levels 1..5 in order, zeros included
tab <- table(factor(valid, levels = 1:5, ordered = TRUE))
print(tab)
cat("percent of valid:", round(100 * tab / sum(tab), 1), "\n")
cat(sprintf("agree (4-5): %.1f%% of valid, %.1f%% of all asked\n",
            100 * mean(valid >= 4), 100 * sum(valid >= 4) / nrow(d)))
cat(sprintf("median %.1f  Q1 %.1f  Q3 %.1f (quantile type 7, R default)\n",
            median(valid), quantile(valid, 0.25), quantile(valid, 0.75)))
cat(sprintf("coded mean %.2f  sd %.2f (equal-spacing assumption!)\n",
            mean(valid), sd(valid)))
cat(R.version.string, "\n")
