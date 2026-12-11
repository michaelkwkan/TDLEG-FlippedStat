# 4.3.1 Transform incomes: log10, sqrt, reciprocal (base R)
cat(R.version.string, "\n")
d <- read.csv("data/income_synthetic.csv")
x <- d$monthly_income_hkd_thousand
cat(sprintf("rows=%d missing=%d valid n=%d\n", nrow(d), sum(is.na(x)), sum(!is.na(x))))
cat(sprintf("income HK$k: mean=%.2f median=%.2f min=%.1f max=%.1f\n",
            mean(x), median(x), min(x), max(x)))
lg <- log10(x)   # explicit base 10; log(x) alone is natural log in R
cat(sprintf("log10: mean=%.4f median=%.4f min=%.4f max=%.4f\n",
            mean(lg), median(lg), min(lg), max(lg)))
cat(sprintf("ln mean=%.4f  (log() default base e; exp(mean ln)=%.2f)\n",
            mean(log(x)), exp(mean(log(x)))))
cat(sprintf("sqrt: mean=%.4f median=%.4f\n", mean(sqrt(x)), median(sqrt(x))))
cat(sprintf("reciprocal: min=%.4f (from max %.1f) max=%.4f (from min %.1f)\n",
            min(1/x), max(x), max(1/x), min(x)))
h1 <- hist(x, breaks=seq(0,180,20), plot=FALSE)$counts
h2 <- hist(lg, breaks=seq(0.8,2.4,0.2), plot=FALSE)$counts
cat("hist income width20 counts:", paste(h1, collapse=","), " sum", sum(h1), "\n")
cat("hist log10 width0.2 counts:", paste(h2, collapse=","), " sum", sum(h2), "\n")
